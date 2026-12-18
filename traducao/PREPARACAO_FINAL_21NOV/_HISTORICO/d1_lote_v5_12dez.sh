#!/bin/bash
# Uso: d1_lote.sh ISO PREFIXO INICIO_TXT PLANO1.json [PLANO2.json ...]   (08/12/2026; v5 11/12: DISCO=2 para o D2, v4.1 em PF/_HISTORICO/d1_lote_v4.1_11dez.sh; v4 11/12: PARAR_LOTE antes de reabrir + margem de 3 GiB; v4.1 11/12: contagem do piloto_log sem mensagem de erro; v3 em PF/_HISTORICO/d1_lote_v3_11dez.sh; v1 em PF/_HISTORICO/d1_lote_v1_08dez.sh)
# Partidas normais do D1 em sequência no PPSSPP isolado. O lote abre a sua própria sessão (testes/visuais/etapaE_08dez/<PREFIXO>r<k>)
# e a mantém entre partidas: fim → título → START → ○ (Novo jogo; o cursor fica em "Novo jogo") → confere cena = 1 → piloto.
# Partida que para no título: separa (rotas_separar_partida_08dez.py), registra (rotas_registrar_partidas_08dez.py) e guarda o cartão
# em build/checkpoints/D1_ROTAS_08dez_<plano>. Qualquer outra saída (ex. TimeoutError = PPSSPP travado, s87 07:39): encerra o emulador
# isolado, abre sessão nova (r<k+1>) e repete o MESMO plano desde o Novo jogo (o cartão só muda nos fins); 4ª falha seguida = para (v3: eram 2; travamentos a cada ~8 min às 12h30–13h30 de 08/12).
# Interromper entre partidas: criar o arquivo PARAR_LOTE na pasta etapaE_08dez.
# v5 (11/12): DISCO=2 no ambiente = D2 (oráculo de cena 0x08B0B1E4; boot com 4 START como novo_jogo.sh; registro disco 2;
# checkpoint build/checkpoints/D2_ROTAS_11dez_<plano>). Sem DISCO (ou DISCO=1) o comportamento do D1 é o mesmo da v4.1.
cd /home/mike/Documentos/Oreimo
ISO=$1; PRE=$2; INI=$3; shift 3
A=traducao/AUDITORIA_GLOBAL_06DEZ/scripts
C=build/ppsspp/config/ppsspp/PSP/SAVEDATA
BASE=testes/visuais/etapaE_08dez
k=0; S=""; PID=""
DISCO=${DISCO:-1}
if [ "$DISCO" = 2 ]; then CENA=0x08B0B1E4; KPRE=D2_ROTAS_11dez; else CENA=0x08B0D1E4; KPRE=D1_ROTAS_08dez; fi

encerrar() {
  [ -n "$S" ] && timeout 30 python3 ferramentas/ppsspp/cmd.py "$S" "quit" --prazo 20 > /dev/null 2>&1
  for i in $(seq 1 15); do pgrep -x PPSSPPSDL > /dev/null || break; sleep 2; done
  if pgrep -x PPSSPPSDL > /dev/null; then
    echo "$(date +%T) emulador isolado não saiu; kill -9"; kill -9 $(pgrep -x PPSSPPSDL); sleep 3
  fi
  for p in $(pgrep -f "servidor_comandos.py --porta"); do kill "$p" 2>/dev/null; done
  [ -n "$PID" ] && wait "$PID" 2>/dev/null
  S=""; PID=""
}

abrir() {
  k=$((k + 1)); S=$BASE/${PRE}r${k}; mkdir -p "$S"
  ferramentas/ppsspp/rodar_ppsspp.sh "$ISO" ferramentas/ppsspp/cenarios/servidor_comandos.py "$S" > "$S/rodar.log" 2>&1 &
  PID=$!
  for i in $(seq 1 90); do [ -f "$S/PRONTO" ] && break; sleep 2; done
  [ -f "$S/PRONTO" ] || { echo "$(date +%T) sessão $S não ficou pronta"; return 1; }
  if [ "$DISCO" = 2 ]; then   # D2: 4 START até a tela do título; o 5º (menu) vem do novo_jogo (mesma sequência do novo_jogo.sh)
    python3 ferramentas/ppsspp/cmd.py "$S" "wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" \
      "press start 6" "wait 3" "shot titulo_boot" --prazo 120 > /dev/null
  else
  python3 ferramentas/ppsspp/cmd.py "$S" "wait 10" "press start 6" "wait 3" "press start 6" "wait 3" "press start 6" "wait 3" \
    "press start 6" "wait 3" "press start 6" "wait 3" "press start 6" "wait 3" "shot titulo_boot" --prazo 120 > /dev/null
  fi
  echo "$(date +%T) sessão $S aberta (título)"
}

novo_jogo() {   # do título (fim de partida ou boot) ao Novo jogo; devolve 0 se a cena for 1
  local r
  r=$(python3 ferramentas/ppsspp/cmd.py "$S" "wait 4" "press start 6" "wait 3" "shot titulo_antes_$1" "press circle 4" "wait 4" \
      "read $CENA 4" --prazo 60 | grep "read $CENA")
  echo "$(date +%T) $1 novo jogo: $r"
  case "$r" in *'"01000000"'*) return 0;; *) return 1;; esac
}

abrir || exit 1
for P in "$@"; do
  N=$(basename "$P" .json)
  tent=0
  while :; do
    [ -f "$BASE/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE: lote interrompido antes de $N"; encerrar; exit 0; }
    LIVRE=$(df -B1G --output=avail /home | tail -1 | tr -d ' ')   # v4 (11/12): margem de espaço
    [ "$LIVRE" -lt 3 ] && { echo "$(date +%T) espaço livre ${LIVRE} GiB < 3 GiB: lote parado antes de $N"; encerrar; exit 3; }
    tent=$((tent + 1))
    ok=0
    if novo_jogo "$N"; then
      M=$( [ -f "$S/piloto_log.tsv" ] && wc -l < "$S/piloto_log.tsv" || echo 0)   # v4.1: sem a mensagem de arquivo inexistente
      cp "$P" "$S/"
      python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/$N.json" --prazo 5600 > "$S/piloto_$N.out" 2>&1
      OUT=$(tail -1 "$S/piloto_$N.out")
      echo "$(date +%T) $N piloto: $(echo "$OUT" | cut -c1-200)"
      case "$OUT" in *'"parou": "titulo"'*) ok=1;; esac
    fi
    if [ $ok = 1 ]; then
      python3 $A/rotas_separar_partida_08dez.py "$S" "$S/$N.json" "$(basename "$S")" "$M"
      python3 $A/rotas_registrar_partidas_08dez.py "$DISCO" "$(basename "$ISO")" "$INI" "$BASE/$(basename "$S")_$N"
      sleep 8   # gravação do cartão ao chegar ao título
      K=build/checkpoints/${KPRE}_${N}
      mkdir -p "$K" && cp -a "$C" "$K/" && (cd "$K/SAVEDATA" && find . -type f | sort | xargs sha256sum) > "$K/SHA256SUMS.txt"
      printf '# Checkpoint %s (08/12/2026)\nCartão isolado depois da partida normal do D%s do plano %s (sessão %s).\nRegistro: AG/ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv.\n' \
        "$(basename "$K")" "$DISCO" "$N" "$(basename "$S")" > "$K/META.md"
      echo "$(date +%T) $N checkpoint $K"
      break
    fi
    echo "$(date +%T) $N falhou (tentativa $tent); reabrindo o emulador isolado"
    encerrar
    [ $tent -ge 4 ] && { echo "$(date +%T) $N falhou 4 vezes; lote parado"; exit 1; }
    [ -f "$BASE/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE: lote interrompido antes de repetir $N"; exit 0; }   # v4: antes de reabrir
    abrir || exit 1
  done
done
encerrar
echo "$(date +%T) lote concluído"
