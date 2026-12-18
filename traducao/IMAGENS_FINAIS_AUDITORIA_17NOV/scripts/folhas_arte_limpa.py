#!/usr/bin/env python3
"""Folhas (20/11) da ARTE LIMPA dos Extras — uma por disco: JP original · melhor fonte da arte · B1 (só pixels originais; buraco =
não recuperado, mostrado em xadrez neutro, sem marcações) · B2 (B1 + inversão matemática aproximada) · mapa de origem — em 1:1 e
zoom 8× (vizinho mais próximo) da faixa, em duas metades. Lê candidatas/_testes_ETBG/medidas_arte_limpa.json.
Saídas: folhas/D1_arte_limpa.png, folhas/D2_arte_limpa.png
  build/venv/bin/python folhas_arte_limpa.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; T = OUT / "candidatas/_testes_ETBG"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
B = ROOT / "build/imagens"
JP = {"1": B / "jp/image_title__image_title__et_bg.gim.gz.png", "2": B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png"}


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=14):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def xadrez(im):
    """transparente → xadrez neutro de 1 px (não é marcação: é 'sem dado')"""
    a = np.array(im.convert("RGBA")); y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    q = np.where((x + y) % 2 == 0, 205, 232).astype(np.uint8); bg = np.stack([q] * 3 + [np.full_like(q, 255)], -1)
    al = a[..., 3:] / 255; o = (a[..., :3] * al + bg[..., :3] * (1 - al)).astype(np.uint8); return Image.fromarray(o)


def main():
    med = json.load(open(T / "medidas_arte_limpa.json"))
    d2 = Image.open(JP["2"]).convert("RGB")
    for d, nome in (("1", "et_bg.gim.gz"), ("2", "et_bg2.gim.gz")):
        m = med[f"d{d}/{nome}"]; fx0, fx1 = m["faixa_x"]
        jp = Image.open(JP[d]).convert("RGB")
        if d == "1":
            # fonte: D2 et_bg2 recortado e deslocado (−51, −15) para as coordenadas do D1 (só reposicionado; pixels originais)
            fonte = Image.new("RGB", jp.size, (255, 255, 255)); fonte.paste(d2.crop((0, 0, 512, 272)), (51, 15))
            nome_fonte = "Fonte: D2 image_title/et_bg2.gim.gz (mesma arte), reposicionada (+51,+15)"
        else:
            fonte = Image.new("RGB", jp.size, (235, 235, 235)); ImageDraw.Draw(fonte).text((20, 120), "nenhuma fonte com a mesma arte\n(ver folha das fontes pesquisadas)", fill="black", font=FT)
            nome_fonte = "Fonte: NENHUMA encontrada (local nem internet)"
        b1 = xadrez(Image.open(T / f"d{d}_B1_arte_so_original.png")); b2 = xadrez(Image.open(T / f"d{d}_B2_arte_com_matematica.png"))
        mapa = Image.open(T / f"d{d}_MAPA_origem.png").convert("RGB")
        painel = [("JP original", jp), (nome_fonte, fonte), ("B1 — arte limpa só com pixels originais (xadrez = não recuperado)", b1),
                  ("B2 — B1 + inversão matemática (aproximada)", b2), ("Mapa de origem", mapa)]
        nat = lado([pilha([rot(n, 512, FT, 40) if len(n) > 60 else rot(n, 512), im], 0) for n, im in painel])
        meio = (fx0 + fx1) // 2; zs = []
        for x0, x1 in ((fx0 - 6, meio + 4), (meio - 4, min(479, fx1 + 7))):
            zs.append(pilha([pilha([rot(f"{n.split(' — ')[0].split(':')[0]} — 8× (x {x0}–{x1 - 1}, y 148–181)", (x1 - x0) * 8),
                                    im.crop((x0, 148, x1, 182)).resize(((x1 - x0) * 8, 34 * 8), Image.NEAREST)], 0) for n, im in painel], 4))
        txt = [f"Faixa removida: linhas 161–173, x {fx0 - 2}–{fx1 + 2} ({m['regiao_da_faixa_px']} px), coração e texto incluídos.",
               f"VERDE — outra textura original do jogo: {m['outra_textura_D2_px']} px" + (" (D2 et_bg2, mesma ilustração deslocada −51,−15; coluna aceita só se a arte acima "
               "da faixa for a mesma; pixel aceito só se compatível com o JP pela camada medida)" if d == "1" else " (nenhuma textura dos dois discos mostra essas linhas descobertas)"),
               f"AZUL — inversão matemática da camada rosa (só em B2): {m['matematico_aproximado_px']} px; NÃO é recuperação exata: medida no D1 contra a arte verdadeira, "
               f"erro mediano 8–10 níveis, p90 28–37, máximo 67–146 (a faixa deixa passar 24 % da arte; o erro da paleta P8 é ampliado ~4×; o pontilhado aparece como pontos).",
               f"VERMELHO — NÃO RECUPERADO (sem fonte verificável; não preenchido): B1 {m['nao_recuperado_B1_px']} px · B2 {m['nao_recuperado_B2_px']} px. "
               "Inclui as linhas 164–172 sob o texto JP, a borda quase opaca (linha 163), o coração e as pontas arredondadas. CINZA = JP original.",
               "Nenhum pixel foi preenchido por vizinhos, médias, interpolação, clonagem ou desfoque. Ilustração externa: nenhuma correspondente (ver folha das fontes)."]
        folha = pilha([rot(f"DISCO {d} — image_title/{nome} — ARTE LIMPA (sem faixa rosa, sem texto) e origem de cada pixel", 2700, FB, 30), nat] +
                      [rot(t, 2700) for t in txt] + zs, 8)
        folha.save(OUT / f"folhas/D{d}_arte_limpa.png"); print(d, folha.size)


if __name__ == "__main__":
    main()
