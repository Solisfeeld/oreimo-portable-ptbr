#!/usr/bin/env python3
"""CG301A — folha de ESTUDO dos glifos "a" e "s" (21/11). Só estudo: nenhuma arte final.
Letras originais = máscara branca extraída do próprio CG301A (fundo liso → extração exata). Composição sobre o verde liso (139,213,38);
cor de cada pixel = verde + w·(branco − verde), ajustada para a cor MAIS PRÓXIMA da paleta original (só os tons branco→verde do texto).
Vãos entre núcleos (w > 0,5): os medidos no original quando o par existe (to 1, ro 1, or 2, ot 2, th 1, he 1, er 2, ou 2, ut 2, te 1, St 1,
ry 1, an 2, no 2, if 2); pares novos com "a"/"s": 2 px (o padrão das letras redondas×hastes do original) — a decidir no estudo.
  build/venv/bin/python folha_cg301a_glifos.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LETRAS = {"A": (89, 109), "n": (112, 127), "o": (130, 144), "t": (147, 157), "h": (159, 174), "e": (176, 191), "r": (194, 204), "S": (210, 226),
          "i": (329, 333), "f": (336, 346), "u": (383, 397), "y": (270, 286)}
VAOS = {"to": 1, "ro": 1, "or": 2, "ot": 2, "th": 1, "he": 1, "er": 2, "ou": 2, "ut": 2, "te": 1, "St": 1, "ry": 1, "an": 2, "no": 2, "if": 2,
        "fr": 2, "es": 2, "st": 2}


def glifos():
    W = G.original_w(); g = {}
    for c, (x0, x1) in LETRAS.items():
        m = W[115:141, x0 - 1:x1 + 2].copy()
        g[c] = m
    Z = np.load(G.DEST / "glifos.npz"); g["a"] = Z["a"]; g["s"] = Z["s"]
    return g


def paleta():
    a = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")).astype(int)
    cores = np.unique(a[112:144, 86:430].reshape(-1, 3), axis=0); return cores      # só as cores que existem dentro da faixa (texto + verde)


def para_cor(w, pal):
    ideal = G.VERDE + w[..., None] * (255 - G.VERDE); d = np.abs(ideal[..., None, :] - pal[None, None]).max(-1)
    return pal[d.argmin(-1)].astype(np.uint8)


def compor(texto, g, vao_padrao=2):
    nuc = {c: np.where((m > 0.5).any(0))[0] for c, m in g.items()}
    W = np.zeros((26, 12 + sum(m.shape[1] + 3 for m in (g[c] for c in texto if c != " ")) + 8 * texto.count(" ")))
    x = 4; prev = None; fim = None
    for c in texto:
        if c == " ":
            x = fim + 1 + 6; prev = None; continue
        m = g[c]; n0, n1 = nuc[c].min(), nuc[c].max()
        xn = x if prev is None else fim + 1 + VAOS.get(prev + c, vao_padrao)
        x0 = xn - n0; sl = W[:, x0:x0 + m.shape[1]]; W[:, x0:x0 + m.shape[1]] = 1 - (1 - sl) * (1 - m)
        fim = xn + (n1 - n0); prev = c
    return W[:, :fim + 6]


def img(W, pal, esc=1):
    im = Image.fromarray(para_cor(W, pal)); return im.resize((im.size[0] * esc, im.size[1] * esc), Image.NEAREST) if esc > 1 else im


def main():
    g = glifos(); pal = paleta()
    P = [rot("CG301A — ESTUDO MANUAL DOS GLIFOS “a” e “s” (não é arte final) · fonte: a própria letra branca do CG301A", 2600, FL.FB, 30),
         rot("método: esqueleto + pena elíptica calibrada no “o” original (6,0 × 4,5 px; erro médio 0,023/px); o esqueleto do S ajustado ao “S” original (erro médio 0,03/px) e levado à caixa das minúsculas com a MESMA pena → “s”; “a” de dois andares com haste do “u”, topo do “o”, terminal em corte horizontal; cores = só a paleta branco→verde original", 2600)]
    for esc in (1, 6, 12):
        lin = []
        for c in ("o", "e", "u", "n", "a", "s", "S"):
            lin.append(pilha([rot(f"{'NOVO ' if c in 'as' else 'orig. '}{c} {esc}×", max(110, g[c].shape[1] * esc)), img(g[c], pal, esc)], 0))
        P += [rot(f"isolados {esc}× — originais o, e, u, n | NOVOS a, s | original S", 2600, FL.FB, 22), lado(lin, 10 if esc > 1 else 24)]
    P.append(rot("24× — NOVO a ao lado do o e do u originais; NOVO s ao lado do S original (mesma linha de base y 138)", 2600, FL.FB, 22))
    P.append(lado([pilha([rot(t, g[c].shape[1] * 24), img(g[c], pal, 24)], 0) for t, c in (("orig. o", "o"), ("NOVO a", "a"), ("orig. u", "u"))], 12))
    P.append(lado([pilha([rot(t, g[c].shape[1] * 24), img(g[c], pal, 24)], 0) for t, c in (("NOVO s", "s"), ("orig. S", "S"), ("orig. e", "e"))], 12))
    seqs = ["rota", "rosa", "nas", "este", "ria", "sorte", "tia", "assa"]
    P.append(rot("SEQUÊNCIAS CURTAS sobre o verde liso — 1×, 3× e 6× · referência: palavras originais “route” e “Story” montadas pelo mesmo processo (prova de que a montagem reproduz o original)", 2600, FL.FB, 22))
    ref = [("orig. route", compor("route", g)), ("orig. Story", compor("Story", g))]
    for esc in (1, 3, 6):
        itens = [pilha([rot(t, max(120, W.shape[1] * esc)), img(W, pal, esc)], 0) for t, W in ref + [(s_, compor(s_, g)) for s_ in seqs]]
        P.append(rot(f"{esc}×", 2600, FL.FB, 20)); P.append(lado(itens, 14 if esc > 1 else 24) if esc < 6 else pilha([lado(itens[:5], 14), lado(itens[5:], 14)], 8))
    out = FL.F / "CG301A_estudo_glifos_a_s.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
