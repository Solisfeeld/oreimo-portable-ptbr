#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v16: "bloco" com o MESMO tratamento de "vidas" da v15
# (M+ Rounded Bold, corpo 10, espaçamento −0,45 px, largura a 91 %), centrado em x 418 e na mesma base (163) — as
# alturas em pixels já eram iguais (hastes 7 linhas, corpo 5 linhas); a diferença era óptica (só "vidas" comprimida).
# "vidas", número, círculos, cores e contador azul: iguais à v15.
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v16_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim 458.5 --vidas-base 191 --vidas-corpo 10 --vidas-fonte arred_negrito --vidas-espaco -0.45 --vidas-escala 0.91 --bloco-fonte arred_negrito --bloco-espaco -0.45 --bloco-escala 0.91 2>/dev/null | cat
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v16.png
