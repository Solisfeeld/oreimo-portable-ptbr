#!/usr/bin/env bash
# Fase 7 — inspeção visual das 43 entradas V4 do Disco 2 (autorizada pelo Mike).
# Uma ISO temporária por vez: gera -> confere texto = V4 -> registra hash -> testa no PPSSPP isolado -> folha
# de contato -> apaga só a ISO temporária que este script criou. Nada em traducao/, entrega/ ou ISOs existentes.
#
# Uso: testes/inspecao_v4_f7/rodar_lote.sh PLANO.tsv
#   PLANO.tsv: cena<TAB>modo<TAB>parar_apos<TAB>extra   (modo = normal | replica | historico)
set -uo pipefail
ROOT=/home/mike/Documentos/Oreimo
cd "$ROOT"
BASE=testes/inspecao_v4_f7
REG=$BASE/registro_isos.tsv
CONF=traducao/disco2/auditoria_pre_integracao/BUILD_TESTE_V4/fase6_evidencias/scripts/conferir_inspecao.py
[ -f "$REG" ] || printf "cena\tiso\tbytes\tsha256\tcriada\tconferencia\tteste\trc\tapagada\n" > "$REG"
while IFS=$'\t' read -r CENA MODO N EXTRA; do
  [ -z "$CENA" ] && continue; [[ "$CENA" == \#* ]] && continue
  D=$BASE/$CENA; mkdir -p "$D"
  ISO=build/iso_teste/Oreimo_D2_f7_inspecao_${CENA}.iso
  echo "=== $CENA ($MODO) $(date +%T)"
  if [ -e "$ISO" ]; then echo "!!! $ISO já existe — não sobrescrevo; cena pulada"; continue; fi
  python3 ferramentas/construir.py --disco 2 --base-jp --inspecao "$CENA" \
      --dir-saida build/saida_inspecao_f7 --saida "$ISO" > "$D/build.log" 2>&1
  RCB=$?
  if [ $RCB -ne 0 ] || [ ! -f "$ISO" ]; then
    echo "!!! build falhou ($RCB)"; printf "%s\t%s\t-\t-\t%s\tBUILD_FALHOU\t-\t%s\t-\n" "$CENA" "$ISO" "$(date +%F_%T)" "$RCB" >> "$REG"
    [ -f "$ISO" ] && rm -f "$ISO"; continue
  fi
  SHA=$(sha256sum "$ISO" | cut -c1-64); TAM=$(stat -c %s "$ISO"); CRI=$(date +%F_%T)
  python3 "$CONF" "$ISO" "$CENA" > "$D/conferencia.txt" 2>&1
  if grep -q "TEXTO IDÊNTICO À V4" "$D/conferencia.txt"; then CF=IDENTICO; else CF=DIFERENTE; fi
  RC=-; TESTE=-
  if [ "$CF" = IDENTICO ]; then
    ISOA=$(realpath "$ISO")
    case "$MODO" in
      normal)
        TESTE=teste_cena
        ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" ferramentas/ppsspp/cenarios/teste_cena.py "$D/execucao" \
            --iso "$ISOA" --cenas _AKYO_0000A --novo-jogo --parar-apos "$N" > "$D/execucao.log" 2>&1; RC=$? ;;
      replica)
        TESTE="teste_cena+replica@$EXTRA"
        ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" $BASE/roteiros/teste_cena_replica.py "$D/execucao" \
            --replica-em $EXTRA --iso "$ISOA" --cenas _AKYO_0000A --novo-jogo --parar-apos "$N" > "$D/execucao.log" 2>&1; RC=$? ;;
      record)
        TESTE="record_oraculo[$EXTRA]"; RC=""
        for LADO in $EXTRA; do
          ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" $BASE/roteiros/record_oraculo.py "$D/record_$LADO" \
              --iso "$ISOA" --lados $LADO --ate-bloco "$N" > "$D/record_$LADO.log" 2>&1; RC="$RC$?,"
          tail -1 "$D/record_$LADO.log"
        done ;;
      historico)
        TESTE=historico_titulo
        ferramentas/ppsspp/rodar_ppsspp.sh "$ISOA" $BASE/roteiros/historico_titulo.py "$D/historico" \
            --iso "$ISOA" --ate-caixa 1 --paginas 3 > "$D/historico.log" 2>&1; RC=$? ;;
    esac
    [ -d "$D/execucao/caixas" ] && python3 ferramentas/ppsspp/folha_contato.py "$D/execucao/caixas" 4 >> "$D/execucao.log" 2>&1
  fi
  rm -f "$ISO"; AP=$([ -e "$ISO" ] && echo NAO || echo SIM)
  printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" "$CENA" "$ISO" "$TAM" "$SHA" "$CRI" "$CF" "$TESTE" "$RC" "$AP" >> "$REG"
  echo "    conferência=$CF teste=$TESTE rc=$RC apagada=$AP $(date +%T)"
  tail -2 "$D/execucao.log" 2>/dev/null; tail -1 "$D/historico.log" 2>/dev/null
done < "$1"
echo "=== fim $(date +%T)"
