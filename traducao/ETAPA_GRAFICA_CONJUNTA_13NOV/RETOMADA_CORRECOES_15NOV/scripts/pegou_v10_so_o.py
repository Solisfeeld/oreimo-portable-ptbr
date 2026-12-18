#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v10, passo 2: preserva a v9 pixel a pixel fora do "o".
Dentro da faixa do "o" (x 67–94) toma os pixels da saída bruta do pegou_v10.py que diferem da v9 (diferença > 20, só a mancha
principal, dilatada 2 px) e os mapeia para a cor mais próxima da PRÓPRIA paleta da v9 (distância RGBA pré-multiplicada).
Fora disso, idêntico à v9 (a requantização da paleta mexia de leve no quadro todo).

  pegou_v10_so_o.py BRUTA V9 SAIDA      (pastas com D1/…png, D2/…png)
"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

X0, X1 = 67, 95          # faixa do "o" nos três cut-ins (o novo ocupa x 70–91 a 1×)


def main():
    bruta, v9, sai = map(Path, sys.argv[1:4])
    for p in sorted(bruta.glob("D*/*.png")):
        rel = p.relative_to(bruta)
        a = np.array(Image.open(p).convert("RGBA")).astype(np.int32)
        b = np.array(Image.open(v9 / rel).convert("RGBA")).astype(np.int32)
        d = np.abs(a - b).max(2) > 20                       # mudança forte = o desenho do "o" (o ruído de paleta é fraco)
        d[:, :X0] = False; d[:, X1:] = False
        n, lab, st, _ = cv2.connectedComponentsWithStats(d.astype(np.uint8), 8)
        d = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 20])   # tira pontos soltos de ruído
        zona = cv2.dilate(d.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        zona[:, :X0] = False; zona[:, X1:] = False
        pal = np.unique(b.reshape(-1, 4), axis=0)
        pm = lambda c: np.concatenate([c[..., :3] * c[..., 3:4] / 255.0, c[..., 3:4]], -1)
        pp = pm(pal.astype(np.float64))
        out = b.copy()
        ys, xs = np.where(zona)
        px = pm(a[ys, xs].astype(np.float64))
        dist = ((px[:, None, :] - pp[None, :, :]) ** 2).sum(-1)
        idx = dist.argmin(1)
        out[ys, xs] = pal[idx]
        err = np.sqrt(dist[np.arange(len(idx)), idx])
        (sai / rel).parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(out.astype(np.uint8), "RGBA").save(sai / rel)
        fora = (np.abs(out - b).max(2) > 0) & ~zona
        print(f"{rel}: zona {zona.sum()} px, mudados {int((np.abs(out - b).max(2) > 0).sum())}, fora da zona {int(fora.sum())}, "
              f"erro de paleta médio {err.mean():.1f} máx {err.max():.1f}, cores {len(np.unique(out.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
