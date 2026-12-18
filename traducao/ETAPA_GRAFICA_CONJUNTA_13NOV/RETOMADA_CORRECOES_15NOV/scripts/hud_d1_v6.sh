#!/usr/bin/env bash
# Retomada 16/11 (3ª correção do Mike) — HUD do quebra-blocos do DISCO 1: "vidas" do TAMANHO DE "bloco" e número
# MAIOR que na v5 (7×9).
#   "vidas" = exatamente a especificação de "bloco": M+ Rounded 1c Medium, corpo 10, sem espaçamento negativo, sem
#   estreitar (23,9 px de largura, 7,6 de altura — "bloco" mede 24,4 × 7,6).
#   Limite físico: o círculo vai de x 435 a 474 na altura do 残 e o jogo desenha o número numa célula FIXA
#   (x 453–468, y 176–195, programa). "vidas" inteira ocupa x 437,5–461,5 → lado a lado sobram ~5 px para o
#   número. Para o número crescer, ele sobe no canto direito da célula e "vidas" fica embaixo à esquerda
#   (as colunas 457–461 são divididas: o número em cima, o fim do "s" embaixo).
#   Prévia (_a–_d, em _intermediarias/hud_d1_v6_degrau): o número em cima e "vidas" embaixo parece expoente
#   ("vidas³") e o "v" encosta na borda → descartado. Versão escolhida: lado a lado, "vidas" com o espaçamento
#   0,3 px mais justo (22,7 px; a mesma altura de "bloco") e o número MAIS ALTO (12 px; v5 = 9) com a largura que
#   sobra (7 px), alinhado pela base com "vidas".
# Uso: hud_d1_v6.sh SUFIXO VIDAS_FIM VIDAS_BASE ESPACO ESC_X ESC_Y LIN_BASE   (escalas dos algarismos 14×19;
#      LIN_BASE = última linha do algarismo na célula, 0–19)
set -euo pipefail
SUF=$1; VF=$2; VB=$3; ESP=$4; ESC=$5; ESCY=$6; LB=$7
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v6_tmp; mkdir -p $TMP
$PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim $VF --vidas-base $VB --vidas-corpo 10 --vidas-fonte arred_medio --vidas-espaco $ESP --vidas-escala 1 2>/dev/null | sed 's/^/   /'
mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v6$SUF.png
ESC=$ESC ESCY=$ESCY LB=$LB OUT=$N/recursos/d1_bd_zano_v6$SUF.png $PY - <<'PYEOF'
import os, sys, numpy as np
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura
from PIL import Image
ESC, ESCY, LIN_BASE = float(os.environ["ESC"]), float(os.environ["ESCY"]), int(os.environ["LB"])
z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim")).astype(np.float32)
pal = np.unique(z.reshape(-1, 4), axis=0)
pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
out = np.zeros_like(z)
h, w = int(round(19 * ESCY)), int(round(14 * ESC))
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
Image.fromarray(o, "RGBA").save(os.environ["OUT"])
print(f"   {os.path.basename(os.environ['OUT'])} | algarismos {w}×{h} px, tela x {453 + 16 - w}–468, y {176 + LIN_BASE + 1 - h}–{176 + LIN_BASE}")
PYEOF
# Versão adotada (recursos/d1_bd_gbg_v6.png + d1_bd_zano_v6.png):
#   hud_d1_v6.sh "" 458.9 191 -0.45 0.5 0.63 15
# (1ª tentativa, −0,3 / fim 459,8: no PPSSPP a folga ficou em 2 px, igual ao espaço entre letras — "vidas3";
#  guardada em _intermediarias/hud_d1_v6_folga/*_1a*)
# 16/11, rodada seguinte: o Mike aprovou "vidas" como estava NA FOLHA QUE ELE VIU (H3 = a 1ª tentativa, −0,3 / fim
# 459,8). A variante −0,45 (_f) não foi vista por ele e foi descartada; recursos/d1_bd_gbg_v6.png voltou a ser a 1ª
# tentativa ("vidas" fixo daqui em diante: M+ Rounded Medium 10, −0,3 px, x 437,1–459,8, base 191).
