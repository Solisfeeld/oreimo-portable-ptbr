#!/usr/bin/env bash
# Fase 12 (complemento 2): _GSEN_0009T sem réplica em modo auto, com o quadro de ~1,2 s antes de cada troca (p/), para a
# narração @187 (_GSEN_0009T JP@184, a do '＝'), cujo último quadro coincide com a transição de tela.
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f12; R=$B/roteiros/percorrer_f12.py; X=$B/iso_e_testes.sh
$X _GSEN_0009T f11 \
  "auto_sem_replica_pm|$R|--cadeia _GSEN_0009T _GSEN_0010A --auto _GSEN_0009T --foco _GSEN_0009T:155-220 --ate _GSEN_0010A:3 --max 2400"
