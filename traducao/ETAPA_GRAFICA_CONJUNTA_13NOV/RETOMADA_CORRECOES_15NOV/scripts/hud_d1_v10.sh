#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v10: só mais espaço entre "vidas" e o número (pedido do Mike).
# O número (bd_zano v9, 7×16, x 462–468) já encosta na borda direita da célula fixa do motor (x 468) → não há como
# movê-lo para a direita. Então "vidas" anda para a esquerda, MESMA fonte/corpo/espaçamento/base da v6
# (M+ Rounded Medium 10, −0,3 px, base y 191): só o fim muda (v6: 459,8).
# Uso: hud_d1_v10.sh SUFIXO VIDAS_FIM
set -euo pipefail
SUF=$1; VF=$2
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v10_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim $VF --vidas-base 191 --vidas-corpo 10 --vidas-fonte arred_medio --vidas-espaco -0.3 --vidas-escala 1 2>/dev/null | sed 's/^/   /'
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v10$SUF.png
