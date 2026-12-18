#!/bin/bash
# Uso: d1_lote.sh SESSAO PREFIXO ISO_NOME INICIO_TXT PLANO1.json [PLANO2.json ...]   (08/12/2026)
# Partidas normais do D1 em sequência na MESMA sessão do PPSSPP isolado (servidor_comandos já PRONTO, jogo no título depois de um fim).
# Para cada plano: título → START → ○ (Novo jogo; o cursor fica em "Novo jogo") → confere cena = 1 (AKYO_0000A) → piloto →
# se parou no título: separa a partida (rotas_separar_partida_08dez.py), registra (rotas_registrar_partidas_08dez.py) e guarda o
# cartão em build/checkpoints/D1_ROTAS_08dez_<nº>_pos_<plano>. Qualquer outra saída: para o lote e deixa o emulador aberto.
# Para interromper entre partidas: criar SESSAO/PARAR_LOTE (o piloto em curso termina normalmente).
cd /home/mike/Documentos/Oreimo
S=$1; PRE=$2; ISO=$3; INI=$4; shift 4
A=traducao/AUDITORIA_GLOBAL_06DEZ/scripts
C=build/ppsspp/config/ppsspp/PSP/SAVEDATA
for P in "$@"; do
  [ -f "$S/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE: lote interrompido antes de $P"; exit 0; }
  N=$(basename "$P" .json)
  R=$(python3 ferramentas/ppsspp/cmd.py "$S" "wait 4" "press start 6" "wait 3" "shot titulo_antes_$N" "press circle 4" "wait 4" "read 0x08B0D1E4 4" --prazo 60 | grep "read 0x08B0D1E4")
  echo "$(date +%T) $N novo jogo: $R"
  case "$R" in *'"01000000"'*) ;; *) echo "$(date +%T) cena ≠ 1 depois do Novo jogo; lote parado"; exit 1;; esac
  M=$(wc -l < "$S/piloto_log.tsv")
  cp "$P" "$S/"
  python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/$N.json" --prazo 5600 > "$S/piloto_$N.out" 2>&1
  OUT=$(tail -1 "$S/piloto_$N.out")
  echo "$(date +%T) $N piloto: $(echo "$OUT" | cut -c1-200)"
  case "$OUT" in *'"parou": "titulo"'*) ;; *) echo "$(date +%T) piloto não parou no título; lote parado"; exit 1;; esac
  python3 $A/rotas_separar_partida_08dez.py "$S" "$S/$N.json" "$PRE" "$M"
  python3 $A/rotas_registrar_partidas_08dez.py 1 "$ISO" "$INI" "$(dirname "$S")/${PRE}_$N"
  K=build/checkpoints/D1_ROTAS_08dez_${N}
  sleep 8   # gravação do cartão ao chegar ao título
  mkdir -p "$K" && cp -a "$C" "$K/" && (cd "$K/SAVEDATA" && find . -type f | sort | xargs sha256sum) > "$K/SHA256SUMS.txt"
  printf '# Checkpoint %s (08/12/2026)\nCartão isolado depois da partida normal do D1 do plano %s (sessão contínua %s, prefixo %s).\nRegistro: AG/ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv.\n' "$(basename "$K")" "$N" "$(basename "$S")" "$PRE" > "$K/META.md"
  echo "$(date +%T) $N checkpoint $K"
done
echo "$(date +%T) lote concluído"
