#!/usr/bin/env bash
# Fase 7 — v2 de rodar_lote_pasta.sh (o v1 ficou como estava, usado no lote 3).
# Diferenças: modo normal usa roteiros/teste_cena_f7.py (--espera-extra 2.5 antes de cada captura) e há modo replica.
# PLANO.tsv: cena<TAB>de(v4|jp)<TAB>modo(normal|replica|record|percorrer)<TAB>N(parar_apos | ate_bloco)<TAB>extra(blocos 1400 p/ replica | lados p/ record | args do percorrer_f7.py)
# SUF=<sufixo> no ambiente: pasta de saída pasta_<de>_<CENA><SUF> (não sobrescreve resultados de lotes anteriores)
set -uo pipefail
ROOT=/home/mike/Documentos/Oreimo
cd "$ROOT"
BASE=testes/inspecao_v4_f7
REG=$BASE/registro_isos.tsv
CONF=traducao/disco2/auditoria_pre_integracao/BUILD_TESTE_V4/fase6_evidencias/scripts/conferir_inspecao.py
while IFS=$'\t' read -r CENA DE MODO N EXTRA; do
  [ -z "$CENA" ] && continue; [[ "$CENA" == \#* ]] && continue
  D=$BASE/pasta_${DE}_${CENA}${SUF:-}; mkdir -p "$D"
  ISO=build/iso_teste/Oreimo_D2_f7_pasta_${DE}_${CENA}.iso
  echo "=== $CENA ($DE, $MODO) $(date +%T)"
  if [ -e "$ISO" ]; then echo "!!! $ISO já existe — pulada"; continue; fi
  python3 $BASE/ferramentas/iso_inspecao_pasta_d2.py "$CENA" "$ISO" --de "$DE" > "$D/build.log" 2>&1
  RCB=$?
  if [ $RCB -ne 0 ] || [ ! -f "$ISO" ]; then
    echo "!!! build falhou ($RCB)"; tail -3 "$D/build.log"
    printf "%s\t%s\t-\t-\t%s\tBUILD_FALHOU\t-\t%s\t-\n" "$CENA" "$ISO" "$(date +%F_%T)" "$RCB" >> "$REG"
    [ -f "$ISO" ] && rm -f "$ISO"; continue
  fi
  SHA=$(sha256sum "$ISO" | cut -c1-64); TAM=$(stat -c %s "$ISO"); CRI=$(date +%F_%T)
  if [ "$DE" = v4 ]; then
    python3 "$CONF" "$ISO" "$CENA" > "$D/conferencia.txt" 2>&1
    grep -q "TEXTO IDÊNTICO À V4" "$D/conferencia.txt" && CF=IDENTICO || CF=DIFERENTE
  else CF=JP_ORIGINAL; fi
  ISOA=$(realpath "$ISO"); RC=""
  if [ "$CF" != DIFERENTE ]; then
    case "$MODO" in
      normal|replica)
        if [ "$MODO" = replica ]; then TESTE="teste_cena_f7+replica@$EXTRA"; REP="--replica-em $EXTRA"; else TESTE=teste_cena_f7; REP=""; fi
        ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" $BASE/roteiros/teste_cena_f7.py "$D/execucao" \
            --espera-extra 2.5 $REP --iso "$ISOA" --cenas _AKYO_0000A --novo-jogo --parar-apos "$N" > "$D/execucao.log" 2>&1; RC=$?
        [ -d "$D/execucao/caixas" ] && python3 ferramentas/ppsspp/folha_contato.py "$D/execucao/caixas" 4 >> "$D/execucao.log" 2>&1 ;;
      percorrer)
        TESTE="percorrer_f7[$EXTRA]"
        ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" $BASE/roteiros/percorrer_f7.py "$D/percorrer" \
            --iso "$ISOA" --ate-bloco "$N" --max 1500 $EXTRA > "$D/percorrer.log" 2>&1; RC=$?
        tail -1 "$D/percorrer.log" | cut -c1-400 ;;
      record)
        TESTE="record_oraculo[$EXTRA]"
        for LADO in $EXTRA; do
          ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" $BASE/roteiros/record_oraculo.py "$D/record_$LADO" \
              --iso "$ISOA" --lados $LADO --ate-bloco "$N" > "$D/record_$LADO.log" 2>&1; RC="$RC$?,"
          tail -1 "$D/record_$LADO.log"
        done ;;
    esac
  else TESTE=-; fi
  rm -f "$ISO"; AP=$([ -e "$ISO" ] && echo NAO || echo SIM)
  printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" "$CENA" "$ISO" "$TAM" "$SHA" "$CRI" "$CF" "$TESTE" "$RC" "$AP" >> "$REG"
  echo "    conferência=$CF teste=$TESTE rc=$RC apagada=$AP $(date +%T)"
  tail -2 "$D/execucao.log" 2>/dev/null
done < "$1"
echo "=== fim $(date +%T)"
