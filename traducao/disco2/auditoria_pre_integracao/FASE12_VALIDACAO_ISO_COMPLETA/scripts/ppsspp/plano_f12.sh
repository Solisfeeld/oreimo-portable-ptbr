#!/usr/bin/env bash
# Fase 12: plano de execuções no PPSSPP (perfil descartável build/ppsspp_f12; uma execução por vez; cada ISO de inspeção é
# criada, conferida, usada e apagada por iso_e_testes.sh). Índices = blocos EMITIDOS da ISO de ensaio F11 (ou JP, na base jp).
# uso: plano_f12.sh [GRUPO...]   (sem argumento: todos, na ordem)
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f12; R=$B/roteiros/percorrer_f12.py; X=$B/iso_e_testes.sh

g_ckur18b_jp() {   # controle JP da janela 1301@77 (JP: janela 78–81, destino 83, 702@82 → 114)
  $X _CKUR_0018B jp \
    "JP_A_sem_escolha|$R|--cadeia _CKUR_0018B _CKUR_0019A --foco _CKUR_0018B:36-44 _CKUR_0018B:64-93 _CKUR_0018B:112-118 --ate _CKUR_0019A:30" \
    "JP_B_escolha_ultima_81|$R|--cadeia _CKUR_0018B --foco _CKUR_0018B:36-44 _CKUR_0018B:64-93 --escolher _CKUR_0018B:77:left:81 --ate _CKUR_0018B:88"
}
g_ckur18b_f11_a2() {   # repetição da execução A com a troca de cena para _CKUR_0019A reconhecida (703@125 após 702@84 → 116)
  $X _CKUR_0018B f11 \
    "A2_sem_escolha_cadeia_0019A|$R|--cadeia _CKUR_0018B _CKUR_0019A --foco _CKUR_0018B:36-45 _CKUR_0018B:64-95 _CKUR_0018B:114-125 --ate _CKUR_0019A:30"
}
g_gsen0003a() {    # Record 47 (obtido em _GSEN_0000A@86) na janela 1301@65 (66–67 → 69); escala @53 e @76; caixas @19 @54 @62
  $X _GSEN_0000A f11 \
    "cadeia_R47_escolha_ultima_67|$R|--cadeia _GSEN_0000A _GSEN_0001T _GSEN_0002A _GSEN_0003A --foco _GSEN_0003A:14-115 --escolher _GSEN_0003A:65:left:67 --ate _GSEN_0003A:113"
  $X _GSEN_0003A f11 \
    "sem_record|$R|--cadeia _GSEN_0003A --foco _GSEN_0003A:14-115 --ate _GSEN_0003A:113"
}
g_gsen0009t() {    # réplica 1400@162 (+14 → 165, +18 → 176); caixas @160 @185; @187 (＝); 0008A@35
  $X _GSEN_0008A f11 \
    "cadeia_0008A_0009T_sem_replica|$R|--cadeia _GSEN_0008A _GSEN_0009T _GSEN_0010A --foco _GSEN_0008A:30-40 _GSEN_0009T:155-220 --ate _GSEN_0010A:3"
  $X _GSEN_0009T f11 \
    "replica_162|$R|--cadeia _GSEN_0009T _GSEN_0010A --foco _GSEN_0009T:155-220 --replicas _GSEN_0009T:162 --ate _GSEN_0010A:3"
}
g_gsen0011a() {    # Record 49 (obtido na própria cena @144) → ramo 193…283 com @279; 0012A@94; 0013T réplica 1400@115 (+18 → 133) com @127
  $X _GSEN_0011A f11 \
    "cadeia_R49_0012A_0013T_replica115|$R|--cadeia _GSEN_0011A _GSEN_0012A _GSEN_0013T --foco _GSEN_0011A:170-195 _GSEN_0011A:275-286 _GSEN_0011A:305-310 _GSEN_0012A:90-98 _GSEN_0013T:112-147 --escolher _GSEN_0011A:172:left --replicas _GSEN_0013T:115 --ate _GSEN_0013T:143"
  $X _GSEN_0013T f11 \
    "sem_replica|$R|--cadeia _GSEN_0013T _GSEN_0014G --foco _GSEN_0013T:112-162 --ate _GSEN_0013T:158 _GSEN_0014G:3 --max 1800"
}
g_gsen0019a() {    # Record 51 (obtido na própria cena @22) → ramo 46…123 com @110
  $X _GSEN_0019A f11 \
    "R51_escolha|$R|--cadeia _GSEN_0019A --foco _GSEN_0019A:38-50 _GSEN_0019A:105-126 --escolher _GSEN_0019A:40:left --ate _GSEN_0019A:125" \
    "sem_record|$R|--cadeia _GSEN_0019A --foco _GSEN_0019A:38-50 _GSEN_0019A:120-126 --ate _GSEN_0019A:126"
}
g_gsen0025a() {    # cadeia real 0024A → 0025A (Record 55 na 3ª janela de 0024A) e Record 55 na janela 1301@188 → ramo 194…240 com @200
  $X _GSEN_0024A f11 \
    "cadeia_R55_0025A|$R|--cadeia _GSEN_0024A _GSEN_0025A --foco _GSEN_0025A:186-245 --escolher _GSEN_0024A:301:left _GSEN_0025A:188:left --ate _GSEN_0025A:242"
}
g_lineares() {     # caixas novas em trechos sem desvio; escala de _FAYA_0006G@73
  $X _CKUR_0000A f11 "linear|$R|--cadeia _CKUR_0000A --foco _CKUR_0000A:176-200 --ate _CKUR_0000A:198"
  $X _CKUR_0018A f11 "linear|$R|--cadeia _CKUR_0018A --foco _CKUR_0018A:36-45 _CKUR_0018A:68-96 --ate _CKUR_0018A:96"
  $X _FAYA_0027A f11 "linear|$R|--cadeia _FAYA_0027A --foco _FAYA_0027A:48-56 --ate _FAYA_0027A:55"
  $X _FAYA_0006G f11 "linear|$R|--cadeia _FAYA_0006G --foco _FAYA_0006G:68-77 --ate _FAYA_0006G:76"
  $X _GSEN_0015A f11 "linear|$R|--cadeia _GSEN_0015A --foco _GSEN_0015A:5-16 --ate _GSEN_0015A:15"
}

GRUPOS=${*:-g_ckur18b_jp g_ckur18b_f11_a2 g_gsen0003a g_gsen0009t g_gsen0011a g_gsen0019a g_gsen0025a g_lineares}
for G in $GRUPOS; do
  echo "##### $G $(date +%T)"
  $G
done
echo "##### fim $(date +%T)"
