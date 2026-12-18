#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 2 (bd_gbg = bd_sbg, mesma imagem no JP), v4: mesmo TRATAMENTO tipográfico
# do D1 v16 em "bloco" e "vidas" (M+ Rounded Bold, espaçamento −0,45 px, largura a 91 %), preservando a altura e a posição
# de cada rótulo do D2 v3: "bloco" corpo 10, centro x 418, base 163; "vidas" corpo 7,6, fim x 451,5, base 190 (à esquerda
# do número, que no D2 continua no tamanho JP — d2_bd_zano_v1, desenho JP deslocado 1 px). Arte pastel do D2 intacta.
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d2_v4_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 2 --vidas-fim 451.5 --vidas-base 190 --vidas-corpo 7.6 --vidas-fonte arred_negrito --vidas-espaco -0.45 --vidas-escala 0.91 --bloco-fonte arred_negrito --bloco-espaco -0.45 --bloco-escala 0.91 2>/dev/null
for f in $TMP/d2_bd_*_v3.png; do mv "$f" "$N/recursos/$(basename "$f" _v3.png)_v4.png"; done
ls $N/recursos/d2_bd_*_v4.png
