#!/bin/bash
# Uso: d1_lote.sh ISO PREFIXO INICIO_TXT PLANO1.json [PLANO2.json ...]   (08/12/2026; v7 12/12: rota que falha 4 vezes fica BLOQUEADA
# (EST/bloqueadas.tsv) e o lote segue com as rotas independentes — pedido de 12/12 §6; as dependentes (inicio "continuar" depois
# dela, ou "carregar" de um espaço que ela devia gravar) são puladas e registradas; v6 em PF/_HISTORICO/d1_lote_v6_12dez.sh;
# v6 12/12: árvore de ramificações + recuperação
# de travamentos pelo SAVE DO PRÓPRIO JOGO — v5 em PF/_HISTORICO/d1_lote_v5_12dez.sh; v5 11/12: DISCO=2 para o D2; v4.1 11/12: contagem
# do piloto_log sem mensagem de erro; v4 11/12: PARAR_LOTE antes de reabrir + margem de 3 GiB; v3 e v1 em PF/_HISTORICO/)
# Partidas normais do D1 em sequência no PPSSPP isolado. O lote abre a sua própria sessão (testes/visuais/etapaE_08dez/<PREFIXO>r<k>)
# e a mantém entre partidas: fim → título → START → ○ (Novo jogo; o cursor fica em "Novo jogo") → confere cena = 1 → piloto.
# Partida que para no título: separa (rotas_separar_partida_08dez.py), registra (rotas_registrar_partidas_08dez.py) e guarda o cartão
# em build/checkpoints/D1_ROTAS_08dez_<plano>. Qualquer outra saída (ex. TimeoutError = PPSSPP travado): encerra o emulador
# isolado, abre sessão nova (r<k+1>) e repete o MESMO plano; 4 falhas seguidas sem progresso = para.
# Interromper entre partidas: criar o arquivo PARAR_LOTE na pasta etapaE_08dez.
# v5 (11/12): DISCO=2 no ambiente = D2 (oráculo de cena 0x08B0B1E4; boot com 4 START; registro disco 2; checkpoint
# build/checkpoints/D2_ROTAS_11dez_<plano>). Sem DISCO (ou DISCO=1) o comportamento do D1 é o mesmo.
# v6 (12/12; SÓ D1 — o save do jogo usa a sequência mapeada do D1 em ferramentas/ppsspp/checkpoint.py). Campos opcionais do plano
# (planos sem eles = comportamento da v5):
#   "inicio": "novo" (padrão) | "continuar" (segue a partida em andamento, depois de um passo que salvou) | "carregar" (do título:
#             Continue → "slot_carregar"; confere cena e bloco contra o save gravado por este lote)
#   "salvar_no_fim": k   o piloto tem de parar no alvo ("parar" {cena, bloco}, uma caixa de texto antes da ramificação); o lote salva
#             no espaço k (START → Save) e guarda o rastro da partida até ali (para registrar depois as ramificações carregadas dele)
#   "salvar_a_cada_seg": N, "slot_salvar": k   save periódico do jogo (piloto.py) só em caixa de texto comum; num travamento o lote
#             carrega o último save e continua o mesmo plano, em vez de Novo jogo
# Toda partida registrada leva o rastro inteiro desde o Novo jogo (trechos antes de saves + trecho final), com linhas "retomada".
# Estado do lote (rastros e posições dos saves): testes/visuais/etapaE_08dez/<PREFIXO>_estado/.
cd /home/mike/Documentos/Oreimo
ISO=$1; PRE=$2; INI=$3; shift 3
A=traducao/AUDITORIA_GLOBAL_06DEZ/scripts
H="python3 $A/rotas_arvore_12dez.py"
C=build/ppsspp/config/ppsspp/PSP/SAVEDATA
BASE=testes/visuais/etapaE_08dez
EST=$BASE/${PRE}_estado; mkdir -p "$EST"
k=0; S=""; PID=""
DISCO=${DISCO:-1}
if [ "$DISCO" = 2 ]; then CENA=0x08B0B1E4; KPRE=D2_ROTAS_11dez; else CENA=0x08B0D1E4; KPRE=D1_ROTAS_08dez; fi
PREF=$EST/prefixo_atual.tsv   # rastro da partida em andamento anterior a esta sessão (vazio = começou nesta sessão)
GM=0                          # linha do piloto_log desta sessão em que a partida em andamento começa (ou foi retomada)
ULT_SLOT=""                   # último espaço salvo por este lote (para repetir um passo "continuar")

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
  if [ "$DISCO" = 2 ]; then
    python3 ferramentas/ppsspp/cmd.py "$S" "wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" \
      "press start 6" "wait 3" "shot titulo_boot" --prazo 120 > /dev/null
  else
  python3 ferramentas/ppsspp/cmd.py "$S" "wait 10" "press start 6" "wait 3" "press start 6" "wait 3" "press start 6" "wait 3" \
    "press start 6" "wait 3" "press start 6" "wait 3" "press start 6" "wait 3" "shot titulo_boot" --prazo 120 > /dev/null
  fi
  echo "$(date +%T) sessão $S aberta (título)"
}

nlinhas() { [ -f "$S/piloto_log.tsv" ] && wc -l < "$S/piloto_log.tsv" || echo 0; }

novo_jogo() {   # do título (fim de partida ou boot) ao Novo jogo; devolve 0 se a cena for 1
  local r
  r=$(python3 ferramentas/ppsspp/cmd.py "$S" "wait 4" "press start 6" "wait 3" "shot titulo_antes_$1" "press circle 4" "wait 4" \
      "read $CENA 4" --prazo 60 | grep "read $CENA")
  echo "$(date +%T) $1 novo jogo: $r"
  case "$r" in *'"01000000"'*) : > "$PREF"; GM=$(nlinhas); return 0;; *) return 1;; esac
}

carregar_slot() {   # $1 = nome do plano, $2 = espaço; do título: Continue → espaço; confere a posição contra $EST/slot$2.pos
  local esp pos
  [ -f "$EST/slot$2.pos" ] || { echo "$(date +%T) $1 sem save registrado no espaço $2"; return 1; }
  python3 ferramentas/ppsspp/cmd.py "$S" "wait 4" "press start 6" "wait 3" "shot titulo_antes_carregar_$1" "carregar $2" \
    "shot carregado_$1" --prazo 120 > "$EST/carregar_$1.out" 2>&1
  esp=$(cat "$EST/slot$2.pos"); pos=$($H pos_de_saida "$EST/carregar_$1.out" "$S/$1.json")
  echo "$(date +%T) $1 carregar espaço $2: esperado [$esp] obtido [${pos% *}]"
  [ "${pos% *}" = "$esp" ] || return 1
  cp "$EST/slot$2.tsv" "$PREF"
  $H marca "$PREF" "carregou espaço $2 em ${esp/ /@} (save gravado nesta árvore/retomada; sessão $(basename "$S"))"
  GM=$(nlinhas)
  return 0
}

abrir || exit 1
for P in "$@"; do
  N=$(basename "$P" .json)
  INICIO=$($H campo "$P" inicio novo); SLOTC=$($H campo "$P" slot_carregar ""); SNF=$($H campo "$P" salvar_no_fim "")
  SREC=$($H campo "$P" slot_salvar 5)
  tent=0; modo=$INICIO; rec_slot=$SLOTC
  if { [ "$INICIO" = continuar ] && [ "$CADEIA_RUIM" = 1 ]; } || { [ "$INICIO" = carregar ] && [[ " $SLOT_RUIM " == *" $SLOTC "* ]]; }; then
    echo "$(date +%T) $N NÃO executada: depende de uma rota bloqueada neste lote (inicio $INICIO${SLOTC:+, espaço $SLOTC})"
    printf '%s\t%s\tdependente\t%s\n' "$(date +%F_%T)" "$N" "inicio $INICIO${SLOTC:+ espaço $SLOTC}" >> "$EST/bloqueadas.tsv"
    BLOQ="$BLOQ $N"; [ -n "$SNF" ] && SLOT_RUIM="$SLOT_RUIM $SNF"
    continue
  fi
  [ "$INICIO" != continuar ] && CADEIA_RUIM=0
  while :; do
    [ -f "$BASE/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE: lote interrompido antes de $N"; encerrar; exit 0; }
    LIVRE=$(df -B1G --output=avail /home | tail -1 | tr -d ' ')
    [ "$LIVRE" -lt 3 ] && { echo "$(date +%T) espaço livre ${LIVRE} GiB < 3 GiB: lote parado antes de $N"; encerrar; exit 3; }
    tent=$((tent + 1))
    ok=0; pronto=0
    cp "$P" "$S/"
    $H enriquecer "$S/$N.json" "$ISO" > /dev/null
    case "$modo" in
      novo) novo_jogo "$N" && pronto=1;;
      continuar) pronto=1; echo "$(date +%T) $N continua a partida em andamento";;
      carregar) carregar_slot "$N" "$rec_slot" && pronto=1;;
    esac
    if [ $pronto = 1 ]; then
      M=$(nlinhas)
      python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/$N.json" --prazo 5600 > "$S/piloto_$N.out" 2>&1
      OUT=$(tail -1 "$S/piloto_$N.out")
      echo "$(date +%T) $N piloto: $(echo "$OUT" | cut -c1-200)"
      case "$OUT" in
        *'"parou": "titulo"'*) [ -z "$SNF" ] && ok=1;;
        *'"parou": "alvo"'*) [ -n "$SNF" ] && ok=2;;
      esac
    fi
    if [ $ok = 2 ]; then   # ponto de ramificação: save do jogo no espaço SNF + rastro até aqui
      python3 ferramentas/ppsspp/cmd.py "$S" "salvar $SNF" "shot salvo_$N" --prazo 120 > "$EST/salvar_$N.out" 2>&1
      r=$($H pos_de_saida "$EST/salvar_$N.out" "$S/$N.json")
      echo "$(date +%T) $N salvar espaço $SNF: [$r]"
      case "$r" in *" OK")
        $H log_atual "$PREF" "$S/piloto_log.tsv" "$GM" "$EST/slot$SNF.tsv"
        printf '     0.0\tsave_jogo\t%s\t%s\tslot\t%s\n' ${r% *} "$SNF" >> "$EST/slot$SNF.tsv"
        echo "${r% *}" > "$EST/slot$SNF.pos"; ULT_SLOT=$SNF; SLOT_RUIM=" ${SLOT_RUIM} "; SLOT_RUIM=${SLOT_RUIM// $SNF / }
        break;;
      esac
      ok=0
    fi
    if [ $ok = 1 ]; then
      $H log_atual "$PREF" /dev/null 0 "$EST/prefixo_$N.tsv"
      python3 $A/rotas_separar_partida_08dez.py "$S" "$S/$N.json" "$(basename "$S")" "$GM" --prefixo "$EST/prefixo_$N.tsv"
      python3 $A/rotas_registrar_partidas_08dez.py "$DISCO" "$(basename "$ISO")" "$INI" "$BASE/$(basename "$S")_$N"
      sleep 8   # gravação do cartão ao chegar ao título
      K=build/checkpoints/${KPRE}_${N}
      mkdir -p "$K" && cp -a "$C" "$K/" && (cd "$K/SAVEDATA" && find . -type f | sort | xargs sha256sum) > "$K/SHA256SUMS.txt"
      printf '# Checkpoint %s (08/12/2026)\nCartão isolado depois da partida normal do D%s do plano %s (sessão %s).\nRegistro: AG/ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv.\n' \
        "$(basename "$K")" "$DISCO" "$N" "$(basename "$S")" > "$K/META.md"
      echo "$(date +%T) $N checkpoint $K"
      : > "$PREF"
      break
    fi
    # falha: de onde repetir? (1) save periódico desta tentativa; (2) o save de que esta partida partiu; (3) Novo jogo
    sv=""
    [ $pronto = 1 ] && sv=$($H ultimo_save "$S/piloto_log.tsv" "$M")
    if [ -n "$sv" ]; then
      set -- $sv   # linha cena bloco espaço   (o "set --" troca os argumentos posicionais: a lista de planos já foi lida pelo for)
      $H cortar_ate "$PREF" "$S/piloto_log.tsv" "$GM" "$1" "$EST/slot$4.tsv"
      echo "$2 $3" > "$EST/slot$4.pos"
      echo "$(date +%T) $N falhou (tentativa $tent) depois do save do jogo em $2@$3 (espaço $4): repete desse save"
      modo=carregar; rec_slot=$4; tent=0
    elif [ "$modo" = continuar ] && [ -n "$ULT_SLOT" ]; then
      echo "$(date +%T) $N falhou (tentativa $tent); a partida em andamento se perdeu: repete do save do espaço $ULT_SLOT"
      modo=carregar; rec_slot=$ULT_SLOT
    else
      echo "$(date +%T) $N falhou (tentativa $tent); reabrindo o emulador isolado"
    fi
    encerrar
    if [ $tent -ge 4 ]; then   # v7: registra, preserva o cartão como está (só muda nos fins e nos saves já conferidos) e segue
      echo "$(date +%T) $N falhou 4 vezes: rota BLOQUEADA temporariamente (EST/bloqueadas.tsv); o lote segue com as rotas independentes"
      printf '%s\t%s\t%s\t%s\n' "$(date +%F_%T)" "$N" "falhou 4 vezes (modo $modo)" "$(echo "$OUT" | cut -c1-120)" >> "$EST/bloqueadas.tsv"
      BLOQ="$BLOQ $N"; [ -n "$SNF" ] && SLOT_RUIM="$SLOT_RUIM $SNF"; CADEIA_RUIM=1
      : > "$PREF"
      [ -f "$BASE/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE: lote interrompido depois de bloquear $N"; exit 0; }
      abrir || exit 1
      continue 2
    fi
    [ -f "$BASE/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE: lote interrompido antes de repetir $N"; exit 0; }
    abrir || exit 1
  done
done
encerrar
if [ -n "$BLOQ" ]; then echo "$(date +%T) lote concluído com rotas bloqueadas ou dependentes não executadas:$BLOQ"; exit 1; fi
echo "$(date +%T) lote concluído"
