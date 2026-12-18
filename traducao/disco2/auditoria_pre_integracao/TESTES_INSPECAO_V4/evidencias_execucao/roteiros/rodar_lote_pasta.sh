#!/usr/bin/env bash
# Fase 7 — lote com ISO de inspeção de PASTA INTEIRA (ferramentas/iso_inspecao_pasta_d2.py, cópia adaptada).
# PLANO.tsv: cena<TAB>de(v4|jp)<TAB>modo(normal|record)<TAB>N(parar_apos | ate_bloco)<TAB>extra(lados p/ record)
set -uo pipefail
ROOT=/home/mike/Documentos/Oreimo
cd "$ROOT"
BASE=testes/inspecao_v4_f7
REG=$BASE/registro_isos.tsv
CONF=traducao/disco2/auditoria_pre_integracao/BUILD_TESTE_V4/fase6_evidencias/scripts/conferir_inspecao.py
while IFS=$'\t' read -r CENA DE MODO N EXTRA; do
  [ -z "$CENA" ] && continue; [[ "$CENA" == \#* ]] && continue
  D=$BASE/pasta_${DE}_$CENA; mkdir -p "$D"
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
      normal)
        TESTE=teste_cena
        ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" ferramentas/ppsspp/cenarios/teste_cena.py "$D/execucao" \
            --iso "$ISOA" --cenas _AKYO_0000A --novo-jogo --parar-apos "$N" > "$D/execucao.log" 2>&1; RC=$?
        [ -d "$D/execucao/caixas" ] && python3 ferramentas/ppsspp/folha_contato.py "$D/execucao/caixas" 4 >> "$D/execucao.log" 2>&1 ;;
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
