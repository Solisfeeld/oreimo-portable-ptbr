#!/usr/bin/env python3
"""ICON0 D1 — "aumentar o corpo das letras em 1 pixel para baixo" (Mike, 18/11), feito NOS PIXELS da versão aprovada como base
(candidatas/_HISTORICO_ICON0/ICON0_figma_cedilha_1px.png = "candidata ajustada (final)" da comparação dele), sem refazer nada:
  * para cada letra (as letras são separadas por colunas sem tinta), escolhe-se a linha mais baixa do corpo que é só haste
    (praticamente igual às linhas vizinhas — repeti-la não engrossa nenhuma barra) e essa linha é REPETIDA; o que está
    abaixo dela, na coluna da letra, desce 1 px (no Ç isso leva junto a cedilha, pixel a pixel, sem mudar o desenho);
  * topo das letras, acentos (til do Ã), largura, espaçamento, espessura das barras e traço verde ficam idênticos.
  build/venv/bin/python icon0_corpo_mais_1px.py
"""
import json, shutil
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent
BASE = OUT / "candidatas/_HISTORICO_ICON0/ICON0_figma_cedilha_1px.png"
SAI = OUT / "candidatas/d1"; HIST = OUT / "candidatas/_HISTORICO_ICON0"
LIMIAR_NUCLEO = 0.6
Y_TOPO, Y_BASE, Y_FIM = 64, 72, 77              # corpo das versais (linhas 64–72) e última linha antes do traço (78)


def main():
    img = Image.open(BASE); modo = img.mode
    a = np.array(img.convert("RGB")).astype(int)
    lum = a.mean(-1); cov = np.clip((255 - lum) / (255 - lum[63:78].min()), 0, 1)
    # letras = grupos de colunas com tinta no corpo (linhas 64–73)
    # letras: núcleos de tinta sólida (cobertura ≥ 0,35) no corpo; cada letra leva as colunas de antisserrilhado até a metade
    # do vão para a vizinha (as letras de uma palavra se tocam só pelo antisserrilhado)
    tem = (cov[Y_TOPO:Y_BASE + 1] >= LIMIAR_NUCLEO).any(0)
    nucleos = []; x = 0
    while x < 144:
        if tem[x]:
            x0 = x
            while x < 144 and tem[x]:
                x += 1
            nucleos.append([x0, x - 1])
        else:
            x += 1
    letras = []
    for i, (n0, n1) in enumerate(nucleos):
        e = 0 if i == 0 else (nucleos[i - 1][1] + n0) // 2 + 1
        d = 143 if i == len(nucleos) - 1 else (n1 + nucleos[i + 1][0]) // 2
        letras.append((e, d))
    out = a.copy(); escolhas = []
    for x0, x1 in letras:
        seg = a[:, x0:x1 + 1]
        # linha r (66..71) só-haste: diferença máxima para as vizinhas r−1 e r+1; escolhe a mais baixa entre as de menor diferença
        difs = {r: max(int(np.abs(seg[r] - seg[r + 1]).max()), int(np.abs(seg[r] - seg[r - 1]).max())) for r in range(66, 71)}
        iguais = [rr for rr, d in difs.items() if d <= 40]                # só haste: igual às vizinhas (± antisserrilhado)
        r = max(iguais) if iguais else min(difs, key=lambda rr: (difs[rr], -rr))
        novo = seg.copy()
        novo[r + 1:Y_FIM + 1] = seg[r:Y_FIM]                # repete a linha r e desce o resto 1 px (até a linha 77)
        out[:, x0:x1 + 1] = novo
        escolhas.append(dict(colunas=[x0, x1], linha_repetida=r, diferenca_vizinhas=difs[r]))
    out = np.clip(out, 0, 255).astype(np.uint8)
    atual = SAI / "ICON0.PNG"
    if atual.exists() and not (HIST / "ICON0_figma_corpo_esticado_ERRADO.png").exists():
        shutil.copy2(atual, HIST / "ICON0_figma_corpo_esticado_ERRADO.png")
    Image.fromarray(out, "RGB").convert(modo).save(atual)
    base = a.astype(np.uint8)
    dif = (out != base).any(-1); ys, xs = np.where(dif)
    lum2 = out.astype(float).mean(-1); cov2 = np.clip((255 - lum2) / (255 - lum2[63:78].min()), 0, 1)
    info = dict(base=str(BASE.relative_to(OUT)), letras=len(letras), escolhas=escolhas,
                pixels_diferentes=int(dif.sum()), linhas_com_diferenca=[int(ys.min()), int(ys.max())] if dif.any() else None,
                linhas_0_a_66_identicas=bool((out[:67] == base[:67]).all()),
                traco_identico=bool((out[78:] == base[78:]).all()),
                colunas_com_tinta_antes=[int(np.where((cov[62:78] > 0.02).any(0))[0].min()), int(np.where((cov[62:78] > 0.02).any(0))[0].max())],
                colunas_com_tinta_depois=[int(np.where((cov2[62:78] > 0.02).any(0))[0].min()), int(np.where((cov2[62:78] > 0.02).any(0))[0].max())],
                ultima_linha_com_tinta=int(np.where((cov2[62:78] > 0.02).any(1))[0].max()) + 62)
    json.dump(info, open(SAI / "medidas_ICON0_corpo_mais_1px.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
