#!/usr/bin/env bash
# Retomada 16/11 (2ª correção do Mike) — HUD do quebra-blocos do DISCO 1: "vidas" no LUGAR e no TAMANHO do 「残」;
# quem diminui é o número.
#   残 no JP: x 440–451, y 181–191 (11 px de altura). Nessa altura o círculo só oferece x 436 → 468 (fim da célula
#   do número), 32 px para palavra + número. "vidas" na altura cheia do kanji mediria 27–36 px (7 fontes medidas)
#   → não cabe com número nenhum ao lado. Solução: número bem menor e "vidas" com o máximo de altura que sobra.
#   * "vidas": M+ Rounded Bold (a família de "bloco"), base na linha do kanji (y 191), ascendente ≈ 9 px (kanji 11;
#     a v4 recusada tinha ~6), largura das letras a 80 % para caber; vai de x 437 a 458,5 (1 px à esquerda após a 1ª captura: o "0" ficava quase encostado) — cobre a área do kanji;
#   * número (bd_zano, 0–5): algarismos a 47 % (19 → 9 px de altura), na mesma base de "vidas" (y 182–191 na tela),
#     encostados à direita da célula (x 461–468); 2,5 px de folga entre a palavra e o número.
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v5_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim 458.5 --vidas-base 191 --vidas-corpo 11.3 --vidas-fonte arred_negrito --vidas-espaco -0.3 --vidas-escala 0.8 2>/dev/null
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v5.png
$PY - <<'PYEOF'
import sys, numpy as np
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura
from PIL import Image
ESC, LIN_BASE = 0.47, 15          # escala dos algarismos; última linha do algarismo na célula (tela y 176 + 15 = 191)
z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim")).astype(np.float32)
pal = np.unique(z.reshape(-1, 4), axis=0)
pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
out = np.zeros_like(z)
h, w = int(round(19 * ESC)), int(round(14 * ESC))
for i in range(6):
    g = pre(z[20 * i + 1:20 * i + 20, 1:15])
    big = np.stack([np.array(Image.fromarray(g[..., c]).resize((14 * 8, 19 * 8), Image.BICUBIC)) for c in range(4)], -1)
    small = np.stack([np.array(Image.fromarray(big[..., c]).resize((w, h), Image.BOX)) for c in range(4)], -1)
    dst = np.zeros((20, 16, 4), np.float32)
    dst[LIN_BASE + 1 - h:LIN_BASE + 1, 16 - w:16] = small
    a = np.clip(dst[..., 3:], 0, 255)
    rgb = np.where(a > 0, dst[..., :3] * 255 / np.maximum(a, 1e-6), 0)
    out[20 * i:20 * i + 20] = np.concatenate([np.clip(rgb, 0, 255), a], -1)
flat = out.reshape(-1, 4)
o = pal[((pre(flat)[:, None] - pre(pal.astype(np.float32))[None]) ** 2).sum(2).argmin(1)].reshape(out.shape).astype(np.uint8)
Image.fromarray(o, "RGBA").save("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/d1_bd_zano_v3.png")
op = o[..., 3] > 40
print(f"d1_bd_zano_v3.png | algarismos {w}×{h} px, na célula x {16 - w}–15, y {LIN_BASE + 1 - h}–{LIN_BASE} (tela x {453 + 16 - w}–468, y {176 + LIN_BASE + 1 - h}–{176 + LIN_BASE}) | cores {len(np.unique(o.reshape(-1, 4), axis=0))}")
PYEOF
