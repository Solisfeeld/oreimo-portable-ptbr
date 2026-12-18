#!/usr/bin/env python3
"""Retomada 16/11 — bd_pmenu v3, Discos 1 e 2: o tratamento do "Continuar" v2 aplicado às 5 palavras.

Régua de cada palavra = a legenda inglesa do próprio botão no JP (Continue, Chara select, Title, Next, Retry):
maiúscula 14–15 px, haste 3–4 px, letras separadas por ~1–1,5 px, cobertura 0,50–0,66. As palavras da v1 já tinham a
escala da maiúscula do inglês, mas as letras encostadas (o negrito 0,25 fechava os vãos) e pingos/acentos fundidos.
v3: MESMO gerador da v1 (Anton 16, mesma base, centrada na coluna, reta), com, por palavra, PARAM = (corpo, espaçamento,
negrito) e o vão entre pingo/acento e a letra aberto (≥ VAO px). "Continuar" = exatamente a v2 (1,1 / 0,40).
Personagens: MESMO tratamento e MESMO corpo das outras (pedido do Mike: não diminuir a fonte para caber; o texto pode
passar da mancha, como no original). A mancha tem 80 px úteis na altura do texto: no estado normal (vazado) a parte da
letra que passa da mancha branca não aparece — como o "Chara select" do JP; no selecionado aparece inteira.
(Uma 1ª tentativa com corpo 14,5 para caber foi descartada — `_intermediarias/pmenu/*_DESCARTADA_*`.)
Manchas: as da v1 (= JP), sem alteração.

  pmenu_v3.py DISCO SAIDA.png [--conferir]
"""
import argparse, contextlib, glob, io, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(E / "scripts"))
import refazer_menus_bloco as rmb  # noqa: E402

PARAM = {"Continuar": (16, 1.10, 0.40), "Personagens": (16, 1.10, 0.40), "Título": (16, 1.10, 0.40),
         "Próximo": (16, 1.10, 0.40), "Repetir": (16, 1.10, 0.40)}
DESCE = {"Personagens": 0}          # ajuste da base (px) para manter o centro vertical quando o corpo muda
SEPARA = "iíóáéúj"                   # letras com pingo/acento: vão aberto entre a marca e o corpo
VAO = 1.2
VAO_LAT = 1.0                        # vão lateral mínimo (px) entre um acento/pingo e a letra vizinha


GRADE = "í"                         # marcas cujo vão é alinhado à grade de 1× (o í do Título; o i do Continuar já se separava)


def c_marca(texto, xa):
    return MARCA_X.get(xa, "")


MARCA_X = {}


def palavra(tamanho, fonte, tam, texto, base, cx, espaco, negrito, K=8):
    """igual a imagens_texto.tinta_linha, + vão garantido entre pingo/acento e a letra"""
    import arte_texto as at
    f = ImageFont.truetype(str(at.FONTES[fonte]), int(round(tam * K)))
    total = f.getlength(texto) + (len(texto) - 1) * espaco * K
    x0 = cx * K - total / 2
    L = Image.new("L", (tamanho[0] * K, tamanho[1] * K), 0); d = ImageDraw.Draw(L)
    cols = []
    for i, c in enumerate(texto):
        xi = x0 + f.getlength(texto[:i]) + i * espaco * K
        d.text((xi, base * K), c, font=f, anchor="ls", fill=255)
        if c in SEPARA:
            cols.append((int(xi), int(xi + f.getlength(c))))
            MARCA_X[int(xi)] = c
    a0 = np.array(L)
    r = int(round(negrito * K))
    a = cv2.dilate(a0, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) if r > 0 else a0.copy()
    # acento/pingo × letra VIZINHA (ex.: o acento do í encostava na barra do T): abre VAO_LAT px de lado, aparando só a
    # ponta da letra vizinha que chega perto da marca
    for xa, xb in cols:
        sub = a0[:, xa:xb] > 127
        linhas = np.nonzero(sub.any(1))[0]
        if len(linhas) == 0: continue
        vazias = [y for y in range(linhas.min(), linhas.max()) if not sub[y].any()]
        if not vazias: continue
        y_fim_marca = vazias[0]
        marca = np.zeros_like(a0, bool); marca[:y_fim_marca, xa:xb] = a0[:y_fim_marca, xa:xb] > 127
        marca_d = cv2.dilate(marca.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
        perto = cv2.dilate(marca_d.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(VAO_LAT * K) + 1,) * 2)) > 0
        zona = np.zeros_like(perto); zona[:, :xa - 1] = True; zona[:, xb + 1:] = True    # só as letras vizinhas
        a[perto & zona & ~marca_d] = 0
        if MARCA_X.get(xa, "") in GRADE:
            # lateral alinhada à grade de 1×: a coluna de pixel à esquerda e à direita da marca fica vazia nas linhas da marca
            ys_m, xs_m = np.nonzero(marca_d)
            y0m, y1m = (ys_m.min() // K) * K, ((ys_m.max() // K) + 1) * K
            for j in ((xs_m.min() // K) - 1, (xs_m.max() // K) + 1):
                fatia = a[y0m:y1m, j * K:(j + 1) * K]
                fatia[~marca_d[y0m:y1m, j * K:(j + 1) * K]] = 0
    for xa, xb in cols:
        sub = a0[:, xa:xb] > 127
        linhas = np.nonzero(sub.any(1))[0]
        if len(linhas) == 0:
            continue
        vazias = [y for y in range(linhas.min(), linhas.max()) if not sub[y].any()]
        if not vazias:
            continue
        # só o primeiro trecho vazio de cima (entre a marca e o corpo)
        ini = vazias[0]; fim = ini
        while fim + 1 in vazias: fim += 1
        meio = (ini + fim) / 2
        meia = max(VAO * K / 2, (fim - ini + 1) / 2 + r)
        a[int(meio - meia):int(meio + meia) + 1, xa - r - 2:xb + r + 2] = 0
        if c_marca(texto, xa) in GRADE:
            # vão alinhado à grade de 1×: uma linha INTEIRA de pixel vazia (o vão de ~1,4 px caía entre duas linhas e a
            # redução as preenchia pela metade — o acento do í ficava colado na haste)
            j = int(meio // K)
            a[j * K:(j + 1) * K, xa - r - 2:xb + r + 2] = 0
    return np.array(Image.fromarray(a).resize(tamanho, Image.BOX))


def gerar(disco, param=PARAM):
    import imagens_texto as it
    orig = it.tinta_linha

    def tinta_patch(tamanho, fonte, tam, texto, base, x=None, cx=None, espaco=0.0, negrito=0.0, K=8):
        if texto not in param:
            return orig(tamanho, fonte, tam, texto, base, x=x, cx=cx, espaco=espaco, negrito=negrito, K=K)
        corpo, esp, neg = param[texto]
        return palavra(tamanho, fonte, corpo, texto, base + DESCE.get(texto, 0), cx, esp, neg, K)

    it.tinta_linha = tinta_patch
    try:
        it.VERDE = rmb.VERDE_JP + (255,); it.VERDE_EN = rmb.VERDE_JP
        if disco == 1:
            with contextlib.redirect_stdout(io.StringIO()):
                p = it.menus_bloco()["bd_pmenu.gim"]
        else:
            import disco2_imagens as d2
            with contextlib.redirect_stdout(io.StringIO()):
                menus = d2._gerador_disco1("menus_bloco")
            p = Image.fromarray(d2._verde_para(np.array(menus["bd_pmenu.gim"]), (128, 256), rmb.ROSA_JP, it.VERDE_EN, (255, 255, 255)), "RGBA")
    finally:
        it.tinta_linha = orig
    jp = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{disco}/jp/*__bd_pmenu.gim.png"))[0]).convert("RGBA"))
    return np.array(rmb.na_paleta(p, jp))


def transborda(out, disco):
    """estado SELECIONADO: a parte da letra que passa da mancha é desenhada na cor do texto (como o "Chara select" do JP,
    que sai da mancha); o gerador antigo só recoloria pixels da mancha e cortava a letra. Mesma máscara da palavra
    (palavra() com os mesmos parâmetros, base e centro da coluna). Estado normal (vazado): fora da mancha não há o que
    vazar — fica como no JP."""
    import imagens_texto as it  # noqa: F401  (FONTES)
    out = out.copy()
    n_px = {}
    for li, texto in enumerate(PARAM):
        corpo, esp, neg = PARAM[texto]
        m = palavra((128, 56), "anton", corpo, texto, 33 + DESCE.get(texto, 0), 61.5, esp, neg) / 255.0
        R = out[li * 56:(li + 1) * 56, 128:256].astype(float)
        sat = R[..., :3].max(-1) - R[..., :3].min(-1)
        txt = (sat > 60) & (R[..., 3] > 250)
        cor = np.median(R[txt][:, :3], 0) if txt.any() else np.array([255, 0, 255])
        a_mancha = R[..., 3] / 255
        if not ((m >= 0.5) & (a_mancha < 0.5)).any():
            n_px[texto] = 0
            continue                     # a palavra não passa da mancha: nada muda (Continuar fica = v2)
        fora = (m > 0) & (R[..., 3] < 255)
        a_novo = np.maximum(a_mancha, m)
        # cor pré-multiplicada: letra sobre o que houver (mancha parcial na borda)
        rgb = (R[..., :3] * a_mancha[..., None] * (1 - m[..., None]) + cor * m[..., None]) / np.maximum(a_novo[..., None], 1e-6)
        R[fora, :3] = rgb[fora]; R[fora, 3] = a_novo[fora] * 255
        out[li * 56:(li + 1) * 56, 128:256] = R.round().clip(0, 255).astype(np.uint8)
        n_px[texto] = int(((m >= 0.5) & (a_mancha < 0.5)).sum())
    return out, n_px


def folga(a, li):
    """texto (coluna selecionada) × mancha útil nas linhas do texto"""
    R = a[li * 56:(li + 1) * 56, 128:256].astype(int); al = R[..., 3] > 128
    sat = R[..., :3].max(-1) - R[..., :3].min(-1); t = (sat > 60) & al
    ys = np.nonzero(t.any(1))[0]; xs = np.nonzero(t.any(0))[0]
    ext = [np.nonzero(al[y])[0] for y in range(ys.min(), ys.max() + 1)]
    return xs.max() + 1 - xs.min(), xs.min() - max(e.min() for e in ext), min(e.max() for e in ext) - xs.max()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--conferir", action="store_true")
    a = ap.parse_args()
    v2 = np.array(Image.open(E / f"RETOMADA_CORRECOES_15NOV/recursos/d{a.disco}_bd_pmenu_v2.png").convert("RGBA"))
    out = gerar(a.disco)
    out, n_px = transborda(out, a.disco)
    jp = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{a.disco}/jp/*__bd_pmenu.gim.png"))[0]).convert("RGBA"))
    out = np.array(rmb.na_paleta(Image.fromarray(out, "RGBA"), jp))
    print(f"  selecionado: px de letra desenhados FORA da mancha (antes cortados): {n_px}")
    if a.conferir:
        v1 = np.array(Image.open(E / f"RECURSOS_CORRIGIDOS/imagens/d{a.disco}_bd_pmenu_v1.png").convert("RGBA"))
        base = gerar(a.disco, {})
        print(f"  conferência: gerador sem mudanças × v1: {int((np.abs(base.astype(int) - v1.astype(int)).max(-1) > 0).sum())} px")
    print(f"Disco {a.disco}: Continuar (linha 0) × v2: {int((np.abs(out[:56].astype(int) - v2[:56].astype(int)).max(-1) > 0).sum())} px diferentes")
    for li, n in enumerate(PARAM):
        w, fe, fd = folga(out, li)
        corpo, esp, neg = PARAM[n]
        print(f"  {n:<12} corpo {corpo} espaçamento {esp:+.2f} negrito {neg:.2f} → largura {w} px, folga na mancha E/D {fe}/{fd} px")
    Image.fromarray(out, "RGBA").save(a.saida)
    print(f"  cores {len(np.unique(out.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
