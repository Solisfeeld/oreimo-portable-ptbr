#!/usr/bin/env bash
# Fase 12 (complemento 3): saltos remapeados ainda não exercitados — _GSEN_0011A 702@192 → 284 (sem o Record 49);
# _GSEN_0025A 702@193 → 241 (sem o Record 55 na janela @188) e 702@327 → 353 (após a condicional @326, no ramo do Record 55).
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f12; R=$B/roteiros/percorrer_f12.py; X=$B/iso_e_testes.sh
$X _GSEN_0011A f11 \
  "sem_record|$R|--cadeia _GSEN_0011A --foco _GSEN_0011A:170-195 _GSEN_0011A:280-290 --ate _GSEN_0011A:285"
$X _GSEN_0024A f11 \
  "cadeia_R54_sem_R55|$R|--cadeia _GSEN_0024A _GSEN_0025A _GSEN_0027E --foco _GSEN_0025A:184-246 --escolher _GSEN_0024A:301:left _GSEN_0025A:57:right --ate _GSEN_0027E:3 --max 3000" \
  "cadeia_R54_R55_ate_0027E|$R|--cadeia _GSEN_0024A _GSEN_0025A _GSEN_0027E --foco _GSEN_0025A:184-200 _GSEN_0025A:250-360 --escolher _GSEN_0024A:301:left _GSEN_0025A:57:right _GSEN_0025A:188:left --ate _GSEN_0027E:3 --max 3000"
echo "##### fim $(date +%T)"
