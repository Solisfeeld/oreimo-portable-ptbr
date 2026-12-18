#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v15: "vidas" 1 px menos comprimida (x 438–457; número em 461 →
# 3 px de folga), mesma altura visível de "bloco". Medido (≥ 40 % de branco sobre o fundo): "bloco" y 156–162 (hastes
# 7 linhas; corpo 158–162 = 5 linhas), "vidas" y 184–190 no "d" (7 linhas; pingo do i em 183) e corpo 186–190 (5 linhas):
# as alturas JÁ são iguais (mesmo corpo 10); a menor presença vinha da compactação horizontal (84 %). v15 = v14 com a
# compactação 84 % → 91 % (fonte, corpo, espaçamento −0,45 e base 191 iguais; altura e centro vertical iguais).
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v15_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim 458.5 --vidas-base 191 --vidas-corpo 10 --vidas-fonte arred_negrito --vidas-espaco -0.45 --vidas-escala 0.91 2>/dev/null | sed 's/^.*vidas (/   vidas (/'
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v15.png
