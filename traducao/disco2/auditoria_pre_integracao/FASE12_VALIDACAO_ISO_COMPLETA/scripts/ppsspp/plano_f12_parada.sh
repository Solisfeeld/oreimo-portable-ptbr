#!/usr/bin/env bash
# Fase 12 (complemento 4): parada em _GSEN_0025A@288 (ramo do Record 55, após o fade branco 511@289). Controle na ISO JP
# (mesmo caminho, índices JP: 0024A 1301@299; 0025A @57 e @188) e repetição na ISO de ensaio, com limite de parada de 400 s.
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f12; R=$B/roteiros/percorrer_f12.py; X=$B/iso_e_testes.sh
$X _GSEN_0024A jp \
  "JP_cadeia_R54_R55_ate_0027E|$R|--cadeia _GSEN_0024A _GSEN_0025A _GSEN_0027E --foco _GSEN_0025A:184-200 _GSEN_0025A:250-360 --escolher _GSEN_0024A:299:left _GSEN_0025A:57:right _GSEN_0025A:188:left --ate _GSEN_0027E:3 --max 3600 --parado 400"
$X _GSEN_0024A f11 \
  "cadeia_R54_R55_ate_0027E_p400|$R|--cadeia _GSEN_0024A _GSEN_0025A _GSEN_0027E --foco _GSEN_0025A:184-200 _GSEN_0025A:250-360 --escolher _GSEN_0024A:301:left _GSEN_0025A:57:right _GSEN_0025A:188:left --ate _GSEN_0027E:3 --max 3600 --parado 400"
echo "##### fim $(date +%T)"
