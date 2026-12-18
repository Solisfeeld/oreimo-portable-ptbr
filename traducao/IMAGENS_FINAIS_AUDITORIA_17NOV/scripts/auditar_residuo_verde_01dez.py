#!/usr/bin/env python3
"""Auditoria (01/12, pedido do Mike) — SÓ LEITURA: resíduo VERDE da conversão verde → laranja nos balões do D2.
No D2 o anel é laranja (R > G > B); nenhuma mistura natural de anel laranja, branco, sombra cinza ou letra preta tem G > R. Pixel do PT com
G − R ≥ 3 e G − B ≥ 12 (α > 0) onde o JP não tem verde (vizinhança 3 × 3) = sobra do anel verde do tukkomi que a etapa 3 da cadeia
(verde: G > R + 8 e G > B + 8) não converteu. Classe: "no branco" (≥ 85 % dos 8 vizinhos brancos) ou "junto ao anel/borda".
Universo: linhas image_tukkomi do D2 no manifesto indicado + reservados não formalizados (candidata mais recente).
Saída: IF/auditoria_residuo_verde_01dez/{d2.tsv,resumo.json} (recusa sobrescrever).
Uso: build/venv/bin/python auditar_residuo_verde_01dez.py [MANIFESTO] [NOME=PNG ...]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; OUT = IF / "auditoria_residuo_verde_01dez"


def verde(a):
    a = a.astype(int); return (a[..., 1] - a[..., 0] >= 3) & (a[..., 1] - a[..., 2] >= 12) & (a[..., 3] > 0)


def residuos(a, j):
    jv = ndi.binary_dilation(verde(j), np.ones((3, 3), bool))
    m = verde(a) & ~jv
    branco = (a[..., :3].min(-1) >= 235) & (a[..., 3] >= 100)
    viz = ndi.convolve(branco.astype(int), np.ones((3, 3), int), mode="constant") - branco
    no_branco = m & (viz >= 7)
    return m, no_branco


def main():
    args = [x for x in sys.argv[1:] if "=" not in x]; extra = dict(x.split("=", 1) for x in sys.argv[1:] if "=" in x)
    man = Path(args[0]) if args else IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_aj.tsv"
    univ = []
    for l in man.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3]:
            univ.append((c[1][:-4], "aprovado (" + man.stem[-8:] + ")", Path(c[5])))
    for n, p in extra.items():
        univ.append((n, "reservado (candidata)", Path(p)))
    OUT.mkdir(exist_ok=False); L = ["balão\tsituação\tarquivo\tresiduo_px\tno_branco_px\tjunto_anel_px\tpixels"]; res = {}
    for n, sit, p in univ:
        a = np.array(Image.open(p).convert("RGBA")); j = np.array(Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA"))
        m, nb = residuos(a, j); ys, xs = np.where(m)
        px = [f"({x},{y}) {a[y, x, 0]:02x}{a[y, x, 1]:02x}{a[y, x, 2]:02x}/{a[y, x, 3]:02x}{'*' if nb[y, x] else ''}" for y, x in zip(ys, xs)]
        res[n] = dict(situacao=sit, total=int(m.sum()), no_branco=int(nb.sum()))
        L.append("\t".join(map(str, [n, sit, p, int(m.sum()), int(nb.sum()), int((m & ~nb).sum()), " ".join(px[:40])])))
    (OUT / "d2.tsv").write_text("\n".join(L) + "\n", encoding="utf-8")
    resumo = dict(baloes=len(res), com_residuo=sorted(k for k, v in res.items() if v["total"]), no_branco=sorted(k for k, v in res.items() if v["no_branco"]),
                  px_total=sum(v["total"] for v in res.values()))
    (OUT / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False))


if __name__ == "__main__":
    main()
