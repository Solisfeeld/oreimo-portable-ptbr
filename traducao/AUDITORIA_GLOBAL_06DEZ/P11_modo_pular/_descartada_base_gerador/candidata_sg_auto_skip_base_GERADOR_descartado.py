#!/usr/bin/env python3
"""P11 — CANDIDATA (não formalizada): sg_auto_skip do D2 com o texto PT transladado verticalmente para a linha de base do EN/JP.

Reproduz exatamente o gerador aprovado `imagens_texto.indicadores()` (parte sg_auto_skip) sobre o JP do Disco 2, como faz
`disco2_imagens._gerador_disco1("indicadores")`, mudando SÓ a caixa vertical de cada faixa por um deslocamento inteiro (dy).
Com dy = 0 o resultado tem de ser idêntico ao recurso vigente (conferido pelo script contra o PNG de referência dado).
Nada no pipeline vigente é alterado.

Uso: candidata_sg_auto_skip_base.py SAIDA.png REF_ATUAL.png DY0,DY1,DY2
"""
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import imagens_texto as it  # noqa: E402
import disco2_imagens as d2  # noqa: E402
import arte_texto as at  # noqa: E402
from arte_texto import Estilo  # noqa: E402


def gerar(dys):
    antes = it.JP
    it.JP = d2.JP2
    try:
        a = np.array(it.jp("sg_auto_skip.gim"))
    finally:
        it.JP = antes
    rgb = a[..., :3].astype(int)
    amarelo = (rgb[..., 0] > rgb[..., 1] - 40) & (rgb[..., 0] > 110) & (a[..., 3] > 0) & (rgb[..., 2] < 170)
    amarelo[:, :37] = False
    for y in range(a.shape[0]):
        dentro = a[y, 37:106, 3] > 0
        if not amarelo[y].any() or not dentro.any():
            continue
        cands = [tuple(v) for v, m in zip(a[y, 37:106], ~amarelo[y, 37:106] & dentro) if m]
        cor = Counter(cands).most_common(1)[0][0] if cands else tuple(a[y, 20])
        a[y, 37:106][dentro] = cor
    im = Image.fromarray(a, "RGBA")
    est = Estilo("geometrica_demi", 13, tam_min=8, cor=(255, 255, 0, 255), alinhar="esq", espaco=0.3)
    for k, t in enumerate(["modo pular", "modo auto", "pular e auto"]):
        dy = dys[k]
        at.escrever(im, (38, k * 18 + 3 + dy, 104, k * 18 + 17 + dy), t, est)
    return im


def main():
    saida, ref, dys = Path(sys.argv[1]), Path(sys.argv[2]), [int(v) for v in sys.argv[3].split(",")]
    zero = np.array(gerar([0, 0, 0])).astype(int)
    r = np.array(Image.open(ref).convert("RGBA")).astype(int)
    dif = int((np.abs(zero - r).max(-1) > 0).sum())
    print(f"reprodução com dy=0 × referência: {dif} px diferentes (máx {int(np.abs(zero - r).max())})")
    im = gerar(dys)
    saida.parent.mkdir(parents=True, exist_ok=True)
    im.save(saida)
    print(saida, "dy =", dys)


if __name__ == "__main__":
    main()
