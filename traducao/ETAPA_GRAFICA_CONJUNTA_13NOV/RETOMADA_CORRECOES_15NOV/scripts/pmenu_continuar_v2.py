#!/usr/bin/env python3
"""Retomada 16/11 — bd_pmenu, SÓ "Continuar" (linha 0), Discos 1 e 2: escala e peso da legenda inglesa "Continue" do JP.

Medido (medir_continuar.py, coluna selecionada): "Continue" JP — maiúscula 15/14 px (D1/D2), altura-x 12/11, haste 4/3 px,
7 letras separadas por ~1 px, cobertura 0,56–0,59. "Continuar" v1 — maiúscula 15, altura-x 12, haste 3 px, letras
ENCOSTADAS (2 blocos), cobertura 0,64–0,65. → a escala já é a do inglês (não aumentar); diferença real: espaçamento (o
negrito de 0,25 px fechava os vãos) e haste um pouco mais leve.
v2: o MESMO gerador da v1 (imagens_texto.menus_bloco → refazer_menus_bloco, Anton 16, mesma base, centrado na coluna, reto),
com SÓ "Continuar" trocado: espaçamento (era −0,1) e negrito (era 0,25), e o pingo do i separado da haste
(vão ≥ 1,2 px, como no "Continue"; com o negrito ele se fundia). A linha 0 gerada
substitui a linha 0 da v1; as linhas 1–4 (Personagens/Título/Próximo/Repetir) ficam idênticas à v1, byte a byte.
Mancha: a da v1 (= JP), sem alteração.

  pmenu_continuar_v2.py DISCO SAIDA.png [--espaco 1.1] [--negrito 0.40] [--conferir]
"""
import argparse, contextlib, glob, io, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(E / "scripts"))
import refazer_menus_bloco as rmb  # noqa: E402


def gerar(disco, espaco, negrito):
    import imagens_texto as it
    orig = it.tinta_linha

    def tinta(tamanho, fonte, tam, texto, base, x=None, cx=None, espaco_=0.0, negrito_=0.0, K=8, **kw):
        return orig(tamanho, fonte, tam, texto, base, x=x, cx=cx, espaco=espaco_, negrito=negrito_, K=K)

    def tinta_patch(tamanho, fonte, tam, texto, base, x=None, cx=None, espaco=0.0, negrito=0.0, K=8):
        if texto != "Continuar":
            return orig(tamanho, fonte, tam, texto, base, x=x, cx=cx, espaco=espaco, negrito=negrito, K=K)
        return continuar(it, tamanho, fonte, tam, texto, base, cx, ESP, NEG, K)

    global ESP, NEG
    ESP, NEG = espaco, negrito
    it.tinta_linha = tinta_patch
    try:
        import arte_texto as at
        it.VERDE = rmb.VERDE_JP + (255,); it.VERDE_EN = rmb.VERDE_JP
        if disco == 1:
            with contextlib.redirect_stdout(io.StringIO()):
                menus = it.menus_bloco()
            p = menus["bd_pmenu.gim"]
        else:
            import disco2_imagens as d2
            with contextlib.redirect_stdout(io.StringIO()):
                menus = d2._gerador_disco1("menus_bloco")
            p = Image.fromarray(d2._verde_para(np.array(menus["bd_pmenu.gim"]), (128, 256), rmb.ROSA_JP, it.VERDE_EN, (255, 255, 255)), "RGBA")
    finally:
        it.tinta_linha = orig
    jp = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{disco}/jp/*__bd_pmenu.gim.png"))[0]).convert("RGBA"))
    return np.array(rmb.na_paleta(p, jp))


def continuar(it, tamanho, fonte, tam, texto, base, cx, espaco, negrito, K=8, VAO_I=1.2):
    """igual a imagens_texto.tinta_linha (mesma fonte, corpo, base, centro, espaçamento e negrito), mas com o pingo do i
    SEPARADO da haste: depois do negrito, abre-se entre o pingo e a haste um vão de pelo menos VAO_I px (a 1×) — no
    "Continue" do JP o pingo é nitidamente solto; com o negrito ele se fundia e a palavra parecia "ContInuar"."""
    import cv2
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype(str(__import__("arte_texto").FONTES[fonte]), tam * K)
    total = f.getlength(texto) + (len(texto) - 1) * espaco * K
    x0 = cx * K - total / 2
    L = Image.new("L", (tamanho[0] * K, tamanho[1] * K), 0); d = ImageDraw.Draw(L)
    cols_i = []
    for i, c in enumerate(texto):
        xi = x0 + f.getlength(texto[:i]) + i * espaco * K
        d.text((xi, base * K), c, font=f, anchor="ls", fill=255)
        if c == "i":
            cols_i.append((int(xi), int(xi + f.getlength(c))))
    a0 = np.array(L)
    r = int(round(negrito * K))
    a = cv2.dilate(a0, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    for xa, xb in cols_i:
        sub = a0[:, xa:xb] > 127
        linhas = np.nonzero(sub.any(1))[0]
        # vão original entre o pingo (em cima) e a haste: a primeira sequência de linhas vazias dentro do i
        vazias = [y for y in range(linhas.min(), linhas.max()) if not sub[y].any()]
        if not vazias:
            continue
        meio = (min(vazias) + max(vazias)) / 2
        meia = max(VAO_I * K / 2, (max(vazias) - min(vazias) + 1) / 2 + r)
        a[int(meio - meia):int(meio + meia) + 1, xa - r - 2:xb + r + 2] = 0
    return np.array(Image.fromarray(a).resize(tamanho, Image.BOX))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--espaco", type=float, default=1.1); ap.add_argument("--negrito", type=float, default=0.40)
    ap.add_argument("--conferir", action="store_true", help="regenera com os parâmetros da v1 e compara com a v1")
    a = ap.parse_args()
    v1 = np.array(Image.open(E / f"RECURSOS_CORRIGIDOS/imagens/d{a.disco}_bd_pmenu_v1.png").convert("RGBA"))
    if a.conferir:
        r = gerar(a.disco, -0.1, 0.25)
        print(f"Disco {a.disco}: gerador com os parâmetros da v1 × v1: {int((np.abs(r.astype(int) - v1.astype(int)).max(-1) > 0).sum())} px diferentes")
    novo = gerar(a.disco, a.espaco, a.negrito)
    out = v1.copy()
    out[0:56] = novo[0:56]
    Image.fromarray(out, "RGBA").save(a.saida)
    d = np.abs(out.astype(int) - v1.astype(int)).max(-1) > 0
    ys, xs = np.nonzero(d)
    print(f"Disco {a.disco}: Continuar espaçamento {a.espaco:+.2f} (v1 −0,10), negrito {a.negrito:.2f} (v1 0,25); px mudados {d.sum()} "
          f"(y {ys.min()}–{ys.max()}); linhas 1–4 idênticas: {not d[56:].any()}; cores {len(np.unique(out.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
