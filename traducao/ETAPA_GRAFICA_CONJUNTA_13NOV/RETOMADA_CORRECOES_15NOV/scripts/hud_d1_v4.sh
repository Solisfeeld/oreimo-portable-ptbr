#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 1 pela referência do Mike (imagem editada por ele):
#   * círculo azul: "bloco" no singular, centrado com o contador (sem mudança em relação à v3);
#   * círculo vermelho: "vidas" na HORIZONTAL, à esquerda do número; número um pouco MENOR, à direita.
# O número é desenhado pelo jogo a partir de bd_zano.gim (6 células de 16×20 px, algarismos 0–5 em x 1–14, y 1–19).
# A posição da célula na tela é do programa (x 453–468, y 176–195); por isso o número diminui DENTRO da célula:
# cada algarismo é reduzido a 80 % (19 → 15 px de altura, 14 → 11 de largura), encostado embaixo e à direita
# (x 458–468, y 181–195 na tela). Com isso "vidas" (M+ Rounded Bold 7,4, −0,3 px) vai de x 438 a 455,5 — 1 px da
# borda do círculo e 2,5 px do número —, com a base em y 194.
# Só o Disco 1. O Disco 2 tem o mesmo HUD (outras cores) e a mesma textura de dígitos: correspondência registrada,
# nada alterado nele nesta rodada.
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v4_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim 455.5 --vidas-base 194 --vidas-corpo 7.4 --vidas-fonte arred_negrito --vidas-espaco -0.3 2>/dev/null
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v4.png
$PY - <<'PYEOF'
import sys, numpy as np
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura
from PIL import Image
z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim")).astype(np.float32)
pal = np.unique(z.reshape(-1, 4), axis=0)
pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
out = np.zeros_like(z)
for i in range(6):
    cel = pre(z[20 * i:20 * i + 20])
    g = cel[1:20, 1:15]                                            # algarismo (19×14), pré-multiplicado
    big = np.stack([np.array(Image.fromarray(g[..., c]).resize((14 * 8, 19 * 8), Image.BICUBIC)) for c in range(4)], -1)
    small = np.stack([np.array(Image.fromarray(big[..., c]).resize((11, 15), Image.BOX)) for c in range(4)], -1)
    dst = np.zeros((20, 16, 4), np.float32)
    dst[5:20, 5:16] = small                                         # encostado embaixo e à direita
    a = np.clip(dst[..., 3:], 0, 255)
    rgb = np.where(a > 0, dst[..., :3] * 255 / np.maximum(a, 1e-6), 0)
    out[20 * i:20 * i + 20] = np.concatenate([np.clip(rgb, 0, 255), a], -1)
# paleta original (P4/P8 do JP): cada pixel vai para a cor mais próxima (pré-multiplicada)
flat = out.reshape(-1, 4)
idx = ((pre(flat)[:, None] - pre(pal.astype(np.float32))[None]) ** 2).sum(2).argmin(1)
o = pal[idx].reshape(out.shape).astype(np.uint8)
Image.fromarray(o, "RGBA").save("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/d1_bd_zano_v2.png")
op = o[..., 3] > 40
print("d1_bd_zano_v2.png | algarismo 2: x", np.where(op[40:60].any(0))[0].min(), "–", np.where(op[40:60].any(0))[0].max(), " y", 40 + np.where(op[40:60].any(1))[0].min(), "–", 40 + np.where(op[40:60].any(1))[0].max(), "| cores", len(np.unique(o.reshape(-1, 4), axis=0)), "(original", len(pal), ")")
PYEOF
