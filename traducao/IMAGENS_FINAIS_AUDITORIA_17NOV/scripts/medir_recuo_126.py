#!/usr/bin/env python3
"""Mede, para o ORN126 (JP, EN e PT), o recuo entre a borda interna da faixa verde e a 1ª letra, AO LONGO DO EIXO
INCLINADO do campo (14,9°): percorre a linha central do texto (± 4 px) e acha o último pixel verde antes da 1ª tinta."""
import sys
import numpy as np, cv2
from PIL import Image
TH = np.radians(14.9); U = np.array([np.cos(TH), np.sin(TH)]); N = np.array([-np.sin(TH), np.cos(TH)])


def letras(a):
    dark = (a[..., :3].max(-1) < 225) & (a[..., 3] > 200) & (np.abs(a[..., 0] - a[..., 1]) < 25)
    yy, xx = np.mgrid[0:128, 0:128]
    zona = (yy > 18 + 0.25 * xx) & (yy < 52 + 0.25 * xx) & (xx > 10)
    k, lab, st, _ = cv2.connectedComponentsWithStats((dark & zona).astype(np.uint8), 8)
    return np.isin(lab, [i for i in range(1, k) if st[i][3] < 20 and st[i][2] < 60 and st[i][4] >= 3])


def recuo(a):
    a = a.astype(int); m = letras(a)
    ys, xs = np.where(m); s = (xs + 0.5) * U[0] + (ys + 0.5) * U[1]; t = (xs + 0.5) * N[0] + (ys + 0.5) * N[1]
    s0 = s.min(); tl = np.median(t)
    verde = (a[..., 1] > a[..., 0] + 60) & (a[..., 3] > 200)
    bs = []
    for tt in np.arange(tl - 4, tl + 4.01, 1):
        ult = None
        for ss in np.arange(s0 - 40, s0, 0.1):
            x, y = ss * U[0] + tt * N[0], ss * U[1] + tt * N[1]
            if 0 <= int(x) < 128 and 0 <= int(y) < 128 and verde[int(y), int(x)]:
                ult = ss
        if ult is not None:
            bs.append(ult)
    b = float(np.median(bs))
    i = s.argmin()
    return dict(recuo=float(s0 - b), s0=float(s0), t=float(tl), borda=b, primeiro_px=(int(xs[i]), int(ys[i])),
                fim=float(s.max()), ultimo_px=(int(xs[s.argmax()]), int(ys[s.argmax()])))


if __name__ == "__main__":
    for p in sys.argv[1:]:
        r = recuo(np.array(Image.open(p).convert("RGBA")))
        print(p.split("/")[-1], {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})
