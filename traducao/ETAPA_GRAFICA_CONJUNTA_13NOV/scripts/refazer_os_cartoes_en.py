#!/usr/bin/env python3
"""Etapa gráfica (lote 8): cartões de personagem dos Cenários extras do DISCO 2 (image_title/os01–os07) a partir da
VERSÃO INGLESA (decisão do Mike, 15/11: reaproveitar os nomes do EN, sem redesenhar). Cópia isolada.

  build/venv/bin/python refazer_os_cartoes_en.py PASTA_SAIDA

Verificado: os cartões EN têm as mesmas dimensões (128×212) e o mesmo formato (P8) dos JP, e os nomes (Kirino,
Kuroneko, Saori, Manami, Ayase, Kanako, Sena) são os adotados na tradução (GLOSSARIO; bd_smenu). Mas a arte EN não é
idêntica à JP fora do nome (requantização: diferenças de até ~24 em 74–385 pixels por cartão; alfa diferente em
alguns pixels da borda). Para preservar integralmente a ilustração e a transparência japonesas:
  * base = cartão JP do Disco 2 (todos os pixels e o canal alfa);
  * região do nome = onde EN e JP diferem de verdade (kanji retirado + nome novo + halo), limitada à coluna do nome
    e alargada 3 px; só ali entram os pixels do EN, sem nova renderização (letras, contorno/halo e a arte repintada
    por baixo são os do EN);
  * as cores dessa região vão para a paleta do cartão JP (vizinho mais próximo) → 256 cores, P8 sem perda; o erro
    dessa passagem é medido e impresso.
os08–os14 ("???") e os_bg não mudam.
"""
import glob
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
from textura_jp import textura  # noqa: E402

NOMES = {1: "Kirino", 2: "Kuroneko", 3: "Saori", 4: "Manami", 5: "Ayase", 6: "Kanako", 7: "Sena"}


def main(saida):
    sai = Path(saida); sai.mkdir(parents=True, exist_ok=True)
    for k, nome in NOMES.items():
        J = np.array(textura(2, f"image_title/image_title/os{k:02d}.gim.gz"))
        EN = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d2/en/*__os{k:02d}.gim.gz.png"))[0]).convert("RGBA"))
        j, e = J.astype(int), EN.astype(int)
        dif = np.abs(j[..., :3] - e[..., :3]).max(-1)
        dentro = (J[..., 3] > 250) & (EN[..., 3] > 250)
        # texto: branco no EN e não no JP (nome novo) ou branco no JP e não no EN (kanji retirado)
        bj, be = j[..., :3].min(-1) > 215, e[..., :3].min(-1) > 215
        texto = (bj ^ be) & dentro & (dif > 40)
        n, lab, st, _ = cv2.connectedComponentsWithStats(texto.astype(np.uint8), 8)
        texto = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 4])
        ys, xs = np.where(texto)
        x0, x1, y0, y1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
        col = np.zeros(texto.shape, bool)
        col[max(0, y0):y1, max(0, x0):x1] = True
        reg = (cv2.dilate(((dif > 14) & col).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > 0) & col & dentro
        out = J.copy()
        out[reg, :3] = EN[reg, :3]
        pal = np.unique(J.reshape(-1, 4), axis=0).astype(float)
        px = out[reg].astype(float)
        idx = ((px[:, None, :3] - pal[None, :, :3]) ** 2).sum(2) + (pal[None, :, 3] < 250) * 1e9
        esc = pal[idx.argmin(1)]
        err = np.abs(esc[:, :3] - px[:, :3]).max(1)
        out[reg] = esc.astype(np.uint8)
        fora = ~reg
        assert (out[fora] == J[fora]).all()
        Image.fromarray(out, "RGBA").save(sai / f"d2_os{k:02d}_v2_en.png")
        print(f"d2_os{k:02d}_v2_en.png | {nome}: região do nome x {x0}–{x1} y {y0}–{y1}, {int(reg.sum())} px do EN; "
              f"passagem à paleta JP: erro mediano {np.median(err):.0f}, p99 {np.percentile(err, 99):.0f}, máx {err.max():.0f}; "
              f"fora da região: idêntico ao JP; cores {len(np.unique(out.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main(sys.argv[1])
