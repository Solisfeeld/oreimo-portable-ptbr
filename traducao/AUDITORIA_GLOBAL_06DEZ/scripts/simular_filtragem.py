#!/usr/bin/env python3
"""SIMULAÇÃO (não é captura do jogo) da amostragem bilinear da GPU sobre RGBA não pré-multiplicado.

Reproduz o efeito de sprite escalado / resolução interna > 1×: cada pixel de saída interpola os 4 texels vizinhos (RGB e alfa
separadamente) e depois mistura com o fundo: saída = rgb·a + fundo·(1−a). Mostra o "sangramento" do RGB dos texels transparentes.

Uso: simular_filtragem.py SAIDA.png ESCALA x0,y0,x1,y1 R,G,B rot=arquivo.png [rot=arquivo.png ...]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rotulos import fonte  # noqa: E402


def bilinear(tex, s):
    h, w = tex.shape[:2]
    H, W = int(round(h * s)), int(round(w * s))
    v = (np.arange(H) + 0.5) / s - 0.5
    u = (np.arange(W) + 0.5) / s - 0.5
    v0 = np.clip(np.floor(v).astype(int), 0, h - 1); v1 = np.clip(v0 + 1, 0, h - 1); fv = np.clip(v - np.floor(v), 0, 1)
    u0 = np.clip(np.floor(u).astype(int), 0, w - 1); u1 = np.clip(u0 + 1, 0, w - 1); fu = np.clip(u - np.floor(u), 0, 1)
    t = tex.astype(float)
    a = t[v0][:, u0] * (1 - fu)[None, :, None] + t[v0][:, u1] * fu[None, :, None]
    b = t[v1][:, u0] * (1 - fu)[None, :, None] + t[v1][:, u1] * fu[None, :, None]
    return a * (1 - fv)[:, None, None] + b * fv[:, None, None]


def compor(tex, s, fundo):
    f = bilinear(tex, s)
    al = f[..., 3:4] / 255.0
    out = f[..., :3] * al + np.array(fundo, float)[None, None] * (1 - al)
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def main():
    saida, s = Path(sys.argv[1]), float(sys.argv[2])
    rec = tuple(int(v) for v in sys.argv[3].split(","))
    fundo = tuple(int(v) for v in sys.argv[4].split(","))
    itens = [a.split("=", 1) for a in sys.argv[5:]]
    ims = []
    for rot, arq in itens:
        tex = np.array(Image.open(arq).convert("RGBA").crop(rec))
        o = Image.fromarray(compor(tex, s, fundo))
        ims.append((rot, o.resize((o.width * 4, o.height * 4), Image.NEAREST)))
    w = max(i.width for _, i in ims); h = max(i.height for _, i in ims)
    folha = Image.new("RGB", (len(ims) * (w + 8) + 8, h + 40), (40, 40, 40))
    d = ImageDraw.Draw(folha)
    d.text((8, 2), f"SIMULAÇÃO bilinear ×{s} (não é captura), fundo {fundo}, ampliada 4×", fill=(255, 220, 120), font=fonte(11))
    for k, (rot, im) in enumerate(ims):
        x = 8 + k * (w + 8)
        d.text((x, 18), rot, fill=(255, 255, 255), font=fonte(11))
        folha.paste(im, (x, 34))
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida)
    print(saida, folha.size)


if __name__ == "__main__":
    main()
