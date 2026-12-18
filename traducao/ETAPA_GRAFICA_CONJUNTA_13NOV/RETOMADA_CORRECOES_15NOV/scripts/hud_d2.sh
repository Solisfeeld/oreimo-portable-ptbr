#!/usr/bin/env bash
# Retomada 15/11 — correção 2: HUD do quebra-blocos do DISCO 2 (bd_gbg / bd_sbg) e dígitos das vidas (bd_zano).
#   * "bloco" no singular (decisão do Mike), no círculo azul, acima do contador (como "block" no JP);
#   * 「残」 → "vidas": o contador começa em 3, perde 1 a cada bola que cai, a partida acaba em 0 e o item "1up" da
#     Ajuda devolve uma — são vidas restantes ("left" do EN = "restantes", não "esquerda");
#   * "vidas" pequeno, na horizontal, à ESQUERDA do número e dentro do círculo, como o "left" do EN: M+ Rounded Bold
#     corpo 7,6 com −0,3 px, terminando em x 451,5 (2 px antes do "0", o dígito mais largo — visto no L8e/R15) de espaçamento (a 1ª tentativa, Medium 7,25, ficava fraca perto do "left" inglês);
#   * bd_zano: os 10 dígitos deslocados 1 px para a direita dentro da célula (16 px; o desenho ocupa x 1–14 → 2–15),
#     sem reamostragem — é toda a folga que a textura dá; a posição da célula na tela é do programa do jogo.
# Gerador: ../scripts/refazer_hud_minijogo.py --versao v3 (limpeza do texto JP e paleta como nas versões anteriores).
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
$PY $E/scripts/refazer_hud_minijogo.py $E/RETOMADA_CORRECOES_15NOV/recursos --versao v3 --vidas-fim 451.5 --vidas-base 190 --vidas-corpo 7.6 --vidas-fonte arred_negrito --vidas-espaco -0.3 2>/dev/null
$PY - <<'PYEOF'
import sys, numpy as np
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura
from PIL import Image
a = np.array(textura(2, "image_block/game_sharing/bd_zano.gim"))
assert not (a[:, 15, 3] > 0).any(), "coluna 15 não está vazia"
b = np.zeros_like(a); b[:, 1:] = a[:, :-1]
Image.fromarray(b, "RGBA").save("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/d2_bd_zano_v1.png")
op = b[..., 3] > 40
print("d2_bd_zano_v1.png | dígitos agora em x", np.where(op.any(0))[0].min(), "–", np.where(op.any(0))[0].max(), "| cores", len(np.unique(b.reshape(-1, 4), axis=0)))
PYEOF
