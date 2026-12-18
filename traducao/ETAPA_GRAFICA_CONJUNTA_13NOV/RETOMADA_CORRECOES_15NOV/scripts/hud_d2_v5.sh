#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 2, v5: os dois balões refinados como no Disco 1 (v14–v18), medidos no D2.
# Fundo/rótulos (bd_gbg = bd_sbg): "bloco" = v4 (Bold 10, −0,45, 91 %, centro 418, base 163); "vidas" passa do corpo 7,6
# para 10 (mesma altura de "bloco"), mesmo tratamento, base 191, x 438–457 (3 px depois da borda laranja, que começa em
# x 435 nas linhas de "vidas" — medido no JP do D2) → 3 px até o número (x 461).
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d2_v5_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 2 --vidas-fim 458.5 --vidas-base 191 --vidas-corpo 10 --vidas-fonte arred_negrito --vidas-espaco -0.45 --vidas-escala 0.91 --bloco-fonte arred_negrito --bloco-espaco -0.45 --bloco-escala 0.91 2>/dev/null | sed 's/^.*bloco:/   bloco:/'
for f in $TMP/d2_bd_*_v3.png; do mv "$f" "$N/recursos/$(basename "$f" _v3.png)_v5.png"; done
