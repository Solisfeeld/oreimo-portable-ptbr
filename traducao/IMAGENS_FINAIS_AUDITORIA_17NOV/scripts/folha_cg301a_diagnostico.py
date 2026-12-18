#!/usr/bin/env python3
"""CG301A — folha de DIAGNÓSTICO (21/11): estrutura, cores, tipografia, glifos disponíveis/faltantes, diagramação esquemática e fundo.
Só leitura do original; NÃO gera candidata.
  build/venv/bin/python folha_cg301a_diagnostico.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
VERDE = (139, 213, 38)
LETRAS = [("A", 89, 109), ("n", 112, 127), ("o", 130, 144), ("t", 147, 157), ("h", 159, 174), ("e", 176, 191), ("r", 194, 204), ("S", 210, 226),
          ("t", 228, 238), ("o", 240, 255), ("r", 258, 268), ("y", 270, 286), ("i", 329, 333), ("f", 336, 346), ("r", 353, 363), ("o", 365, 380),
          ("u", 383, 397), ("t", 400, 410), ("e", 412, 426)]
LARG = {"H": 17, "i": 5, "s": 14, "t": 11, "ó": 15, "r": 11, "a": 15, "l": 5, "e": 16, "n": 16, "v": 15}   # estimativas pelas larguras do original


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def amostra(cor, txt):
    bx = Image.new("RGB", (52, 28), (0, 0, 0)); bx.paste(Image.new("RGB", (50, 26), cor), (1, 1)); return lado([bx, rot(txt, 2400)], 12)


def main():
    jp = Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB"); en = Image.open(C.EN2 / "image_event__CG301A.gim.png").convert("RGB")
    P = [rot("CG301A — DIAGNÓSTICO (sem candidata): banner verde “⚠ Another Story    if route”", 2600, FL.FB, 30),
         rot("JP e EN são IDÊNTICOS (o inglês faz parte do design original japonês; o EN não traduziu). Textura 512×272, 36 cores, totalmente opaca; enchimento branco à direita (x 480–511).", 2600),
         lado([pilha([rot("JP 1×", 480), jp.crop((0, 0, 480, 272))], 0), pilha([rot("EN 1× (idêntico)", 480), en.crop((0, 0, 480, 272))], 0),
               pilha([rot("JP 2× (banner)", 960), z(jp, (0, 100, 480, 160), 2)], 0)], 16),
         rot("1. ESTRUTURA E CORES", 2600, FL.FB, 24),
         amostra(VERDE, "y 112–143 (32 linhas): faixa verde OPACA e LISA (139,213,38) — o logotipo cinza fica ESCONDIDO sob ela; texto branco SEM sombra (só antisserrilhado branco→verde, 15 tons)"),
         amostra((250, 250, 250), "y 144–147: linha branca (o logotipo cinza claro aparece através dela) — não será tocada"),
         amostra((179, 228, 114), "y 148–151: faixa verde clara (179,228,114) — não será tocada"),
         amostra((238, 238, 238), "fora da faixa: fundo branco + logotipo cinza (238–254) — não será tocado; x 0–479 = banner, x 480–511 = enchimento branco")]
    a = np.array(jp).astype(int); cores, cnt = np.unique(a.reshape(-1, 3), axis=0, return_counts=True); o = np.argsort(-cnt)
    pal = Image.new("RGB", (2600, 70), "white"); dp = ImageDraw.Draw(pal)
    for k, i in enumerate(o):
        x = 10 + k * 70; dp.rectangle([x, 4, x + 60, 40], fill=tuple(cores[i].tolist()), outline=(0, 0, 0)); dp.text((x, 44), str(int(cnt[i])), fill=(0, 0, 0))
    P += [rot("paleta completa (36 cores, por frequência; número = pixels): branco, verde da faixa, cinzas do logotipo, verde claro e os tons branco→verde do antisserrilhado do texto", 2600), pal]
    g = z(jp, (50, 110, 432, 146), 6); dg = ImageDraw.Draw(g)
    for c, x0, x1 in LETRAS:
        dg.rectangle([(x0 - 50) * 6, (116 - 110) * 6, (x1 - 50 + 1) * 6 - 1, (139 - 110) * 6], outline=(220, 0, 0), width=2)
    for y, cor in ((117, (0, 0, 255)), (123, (0, 160, 0)), (138, (220, 0, 220))):
        dg.line([0, (y - 110) * 6, g.size[0], (y - 110) * 6], fill=cor, width=2)
    P += [rot("2. TIPOGRAFIA (6×): sans-serif grotesca BLACK; azul = topo das maiúsculas/ascendentes (y 117–118 → 22 px), verde = topo das minúsculas (y 123 → 16 px), magenta = linha de base (y 138); descendente do y até y 142", 2600, FL.FB, 22), g,
          rot("hastes 5 px (n, h, u, i, t, f) · larguras: A 21 · S 17 · n/h/e/o 15–16 · u 15 · t/r/f 11 · i 5 · y 17 · vãos entre letras 1–2 px (o próprio original encosta no antisserrilhado em “to”, “ry”, “ro”) · espaço entre palavras 5–6 px (“r S”, “f r”) · vão “Story”→“if” 42 px · ícone ⚠ x 55–82, texto a partir de x 89", 2600),
          rot("3. GLIFOS PARA “História alternativa”", 2600, FL.FB, 22),
          rot("DISPONÍVEIS no original (máscara branca exata — o fundo é liso, a extração não perde nada): i, t, r, e, n, o (base do ó)", 2600),
          rot("A CONSTRUIR com partes do original (mesma haste de 5 px, mesmo antisserrilhado): l = haste do h (altura 22) · H = duas hastes do h + barra com a espessura da barra do A/e · v = metade esquerda do y espelhada (o y desta fonte é um v com cauda) · ó = o + agudo desenhado pixel a pixel no peso da fonte", 2600),
          rot("A DESENHAR À MÃO (não há parte equivalente): a (dois andares; terminal no estilo do e/r; haste direita do u/n) · s (minúscula com o desenho do S original, redesenhada em 16 px com haste de 5 px — NÃO redimensionar o S, o que afinaria o traço)", 2600)]
    lay = Image.new("RGB", (480 * 3, 40 * 3), (255, 255, 255)); dl = ImageDraw.Draw(lay); dl.rectangle([0, 0, 480 * 3, 32 * 3], fill=VERDE)
    dl.polygon([(55 * 3, 28 * 3), (68 * 3, 4 * 3), (82 * 3, 28 * 3)], fill=(255, 255, 255)); x = 89
    for pal_ in ("História", "alternativa"):
        for ch in pal_:
            h = 22 if ch in "Hitló" else 16; dl.rectangle([x * 3, (26 - h) * 3, (x + LARG[ch]) * 3 - 1, 26 * 3], outline=(255, 255, 255), width=2); x += LARG[ch] + 2
        x += 4
    P += [rot(f"4. DIAGRAMAÇÃO PROPOSTA (esquema de caixas — NÃO é candidata): “⚠ História alternativa” como peça única, começando em x 89 como o original; larguras estimadas pelas do original; fim ≈ x {x - 6} (o original vai até 426 com “if route”)", 2600, FL.FB, 22),
          pilha([rot("original 3×", 1440), z(jp, (0, 108, 480, 148), 3)], 0), pilha([rot("esquema 3× (caixas brancas = letras; altas = H, i, t, l, ó)", 1440), lay], 0),
          rot("5. FUNDO A RECONSTRUIR: só a faixa verde sob o texto (y 112–143, x 86–430) → verde liso (139,213,38) EXATO, sem inferência; ícone ⚠, linha branca, faixa verde clara e logotipo intactos", 2600, FL.FB, 22)]
    out = FL.F / "CG301A_DIAGNOSTICO.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
