#!/usr/bin/env bash
# Fase 9 — suíte existente do projeto com o módulo oficial e com o experimental. Saída: ../resultados/suite/
set -uo pipefail
ROOT=/home/mike/Documentos/Oreimo; cd "$ROOT"
H=traducao/disco2/auditoria_pre_integracao/FASE9_PATCH_RECORD_EXPERIMENTAL; S=$H/resultados/suite; mkdir -p $S
RUN="python3 -I $H/testes/_rodar_com_modulo.py"
for MODO in oficial experimental; do
  for T in "teste_roundtrip_disco1|testes/teste_roundtrip_disco1.py" "teste_quebra|testes/teste_quebra.py" \
           "teste_humana_disco2|testes/teste_humana_disco2.py" "teste_auditoria_d2|testes/teste_auditoria_d2.py" \
           "verificar_recursos_finais_entrega_d1|testes/verificar_recursos_finais.py entrega/Oreimo_Disco1_PTBR.iso"; do
    N=${T%%|*}; C=${T#*|}
    echo "=== $MODO $N $(date +%T)"
    $RUN $MODO $C > $S/${N}__$MODO.txt 2>&1; RC=$?
    echo "rc=$RC" >> $S/${N}__$MODO.txt
    echo "    rc=$RC | $(grep -E 'RESUMO|OK|FALHA|aprovad|falh' $S/${N}__$MODO.txt | tail -1 | cut -c1-160)"
  done
done
ls build/iso_teste | grep -c roundtrip_tmp || true
