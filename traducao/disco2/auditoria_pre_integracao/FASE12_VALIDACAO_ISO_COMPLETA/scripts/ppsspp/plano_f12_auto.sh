#!/usr/bin/env bash
# Fase 12 (complemento): Conversa a Dois _GSEN_0009T em modo auto (--auto): o roteiro não aperta ○ na cena T,
# para cada caixa terminar de aparecer e o jogo avançar sozinho; o último quadro (u/) de cada caixa é o texto completo.
# Motivo: nas execuções do plano principal o ○ a cada 1,5 s adiantava a fala antes do fim (último quadro incompleto).
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f12; R=$B/roteiros/percorrer_f12.py; X=$B/iso_e_testes.sh
echo "##### auto_0009T $(date +%T)"
$X _GSEN_0009T f11 \
  "auto_sem_replica|$R|--cadeia _GSEN_0009T _GSEN_0010A --auto _GSEN_0009T --foco _GSEN_0009T:155-220 --ate _GSEN_0010A:3 --max 2400" \
  "auto_replica_162|$R|--cadeia _GSEN_0009T _GSEN_0010A --auto _GSEN_0009T --foco _GSEN_0009T:155-220 --replicas _GSEN_0009T:162 --ate _GSEN_0010A:3 --max 2400"
echo "##### cadeia_0025A_R54_R55 $(date +%T)"
# 0025A: sem escolha na janela 1301@57 o caminho é 61 → 161 … 703@185 → _GSEN_0027E (não passa pela janela @188).
# Como na Fase 10 (C2): Record 54 (direita) na janela @57 → 96 … 702@160 → 186; Record 55 na janela @188 → 194 … @200 @201.
$X _GSEN_0024A f11 \
  "cadeia_R54_R55_0025A|$R|--cadeia _GSEN_0024A _GSEN_0025A --foco _GSEN_0025A:55-62 _GSEN_0025A:184-245 --escolher _GSEN_0024A:301:left _GSEN_0025A:57:right _GSEN_0025A:188:left --ate _GSEN_0025A:242 --max 3000"
echo "##### fim $(date +%T)"
