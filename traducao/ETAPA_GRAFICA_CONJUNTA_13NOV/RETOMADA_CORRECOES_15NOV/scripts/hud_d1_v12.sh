#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v12 (candidata única desta rodada): borda → 3 px → "vidas" → 4 px → número.
# Coordenadas reais (simulação = captura PPSSPP, diferença ≤ 1): vermelho do círculo começa em x 435; número (bd_zano v10 =
# desenho JP do 残 7×16, traço reforçado, centro y 188, todos começando em x 461) → "vidas" tem de caber em x 438–456 (19 px).
# Sem compactar, "vidas" com 1 px entre letras mede no mínimo 21 px. Solução pedida pelo Mike: compactação horizontal
# discreta, mantendo altura, fonte e espessura visual: M+ Rounded 1c (mesma família), corpo 10 (mesma altura), base 191,
# espaçamento −0,45 px, largura a 84 %; o peso Bold compensa o afinamento das hastes da compactação (peso visual do corpo
# 52,0 × 50,5 da "vidas" Medium sem compactar; a Medium compactada a 86 % cairia para 43,3).
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v12_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim 457.5 --vidas-base 191 --vidas-corpo 10 --vidas-fonte arred_negrito --vidas-espaco -0.45 --vidas-escala 0.84 2>/dev/null | sed 's/^.*vidas (/   vidas (/'
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v12.png
