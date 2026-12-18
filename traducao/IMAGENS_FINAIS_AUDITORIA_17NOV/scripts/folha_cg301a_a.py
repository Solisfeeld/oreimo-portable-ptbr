#!/usr/bin/env python3
"""CG301A — folha do "a" reconstruído com partes autênticas (21/11): a rejeitado × a novo × o, e, n, h originais em 1×, 6×, 12× e 24×,
mapa de origem dos pixels, medidas e sequências "na", "ra", "ta", "ana" com as letras originais. Só estudo.
Vãos nas sequências: PROVISÓRIOS, pelo par original de geometria parecida (n→a como n→o "no" 2 px; r→a como "ro" 1; t→a como "to" 1;
a→n como "ou" 2) — o kerning par a par é a etapa seguinte.
  build/venv/bin/python folha_cg301a_a.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import cg301a_metricas as M  # noqa: E402
import cg301a_a_reconstrucao as R  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
GUIAS = {118: (0, 90, 255), 123: (0, 170, 0), 139: (220, 0, 220)}
VAOS_PROV = {"na": 2, "ra": 1, "ta": 1, "an": 2}


def com_guias(m, pal, esc):
    im = FG.img(m, pal, esc)
    if esc >= 6:
        d = ImageDraw.Draw(im)
        for y, cor in GUIAS.items():
            d.line([(0, (y - 115) * esc), (im.size[0], (y - 115) * esc)], fill=cor, width=max(1, esc // 6))
    return im


def mapa_origem(a, fonte, esc=24):
    cores = {"e": (255, 220, 120), "n": (150, 200, 255), "o": (190, 240, 160), "M": (255, 120, 120), ".": (255, 255, 255)}
    h, w = a.shape; im = Image.new("RGB", (w * esc + 44, h * esc), "white"); d = ImageDraw.Draw(im)
    for y in range(h):
        d.text((2, y * esc + 6), str(R.Y0 + y), fill=(120, 120, 120))
        for x in range(w):
            d.rectangle([44 + x * esc, y * esc, 44 + (x + 1) * esc - 1, (y + 1) * esc - 1], fill=cores[fonte[y, x]], outline=(210, 210, 210))
            if a[y, x] > 0.02:
                d.text((44 + x * esc + 8, y * esc + 6), str(min(9, int(round(a[y, x] * 9)))), fill=(0, 0, 0))
    return im


def compor(seq, g):
    nuc = {c: np.where((m > 0.5).any(0))[0] for c, m in g.items()}
    W = np.zeros((26, 120)); x = 4; fim = None; prev = None
    for c in seq:
        m = g[c]; n0, n1 = nuc[c].min(), nuc[c].max(); xn = x if prev is None else fim + 1 + VAOS_PROV[prev + c]
        x0 = xn - n0; sl = W[:, x0:x0 + m.shape[1]]; W[:, x0:x0 + m.shape[1]] = 1 - (1 - sl) * (1 - m); fim = xn + n1 - n0; prev = c
    return W[:, :fim + 5]


def main():
    g = FG.glifos(); pal = FG.paleta(); a_novo = np.load(G.DEST / "a_reconstruido.npy"); a, fonte = R.montar()
    rej = np.load(C.OUT / "candidatas/_HISTORICO_CG30x/CG301A_glifos_REJEITADOS_21nov/glifos_v2.npz")["a_manual"]
    W0 = G.original_w(); h = W0[115:141, 158:176]
    refs = [("EN o", g["o"]), ("EN e", g["e"]), ("EN n", g["n"]), ("EN h", h)]
    med = {nome: M.medir(m, nome) for nome, m in [("a rejeitado", rej), ("variante A (miolo reto)", np.load(G.DEST / "a_reconstruido_varA_miolo_reto.npy")), ("a NOVO", a_novo)] + refs}
    P = [rot("CG301A — “a” RECONSTRUÍDO COM PARTES AUTÊNTICAS DO ORIGINAL (estudo; nada aprovado) · a rejeitado × a novo × o, e, n, h originais", 2600, FL.FB, 30),
         rot("origem dos pixels: arco superior esquerdo + terminal = “e” original · arco superior direito (ombro) + haste direita = “n” original · barra do bojo = topo do “o” original · "
             "topo arredondado, lados, miolo, fechamento e base do bojo = “o” original · MANUAL: 3 pixels (1 fantasma de antisserrilhado removido no terminal; 2 no topo do arco para alisar a junção e+n)", 2600),
         rot("linhas-guia: azul = topo das ascendentes (y 118) · verde = topo das minúsculas (y 123) · magenta = linha de base (borda de baixo da y 138)", 2600)]
    for nome, m in med.items():
        P.append(rot(f"{nome}: largura núcleo {m['largura_nucleo']} / tinta {m['largura_tinta']} · y {m['topo']}–{m['base']} ({m['altura_nucleo']} linhas; tinta {m['topo_tinta']}–{m['base_tinta']}) · "
                     f"hastes em y 131: {m['hastes_y131']} · espessuras na coluna central: {m['espessura_coluna_central']} · contraforma fechada {m['contraforma']['area']} px "
                     f"({m['contraforma']['largura']}×{m['contraforma']['altura']}) · antisserrilhado {m['px_intermediarios']} px ({m['razao_intermediarios_nucleo']} por px de núcleo)", 2600))
    varA = np.load(G.DEST / "a_reconstruido_varA_miolo_reto.npy")
    itens = [("a REJEITADO", rej), ("variante A (miolo reto)", varA), ("a NOVO", a_novo)] + refs
    for esc in (1, 6, 12):
        P.append(rot(f"{esc}×", 2600, FL.FB, 22))
        P.append(lado([pilha([rot(t, max(110, m.shape[1] * esc)), com_guias(m, pal, esc)], 0) for t, m in itens], 30 if esc == 1 else 12))
    P.append(rot("24×: a NOVO ao lado do o (bojo) e do n (haste/ombro) originais", 2600, FL.FB, 22))
    P.append(lado([pilha([rot(t, m.shape[1] * 24), com_guias(m, pal, 24)], 0) for t, m in (("a NOVO", a_novo), ("EN o", g["o"]), ("EN n", g["n"]))], 12))
    P.append(rot("mapa de origem (amarelo = e · azul = n · verde = o · vermelho = edição manual) e valores de cobertura 0–9", 2600, FL.FB, 22))
    P.append(mapa_origem(a, fonte))
    g2 = dict(g); g2["a"] = a_novo
    P.append(rot("SEQUÊNCIAS com letras ORIGINAIS (n, r, t) e o a novo — vãos provisórios pelo par original parecido (no 2 · ro 1 · to 1 · ou 2); kerning manual = etapa seguinte", 2600, FL.FB, 22))
    for esc in (1, 6, 12):
        P.append(lado([pilha([rot(f"{s} {esc}×", max(90, compor(s, g2).shape[1] * esc)), FG.img(compor(s, g2), pal, esc)], 0) for s in ("na", "ra", "ta", "ana")], 30 if esc == 1 else 14))
    P.append(rot("referência do original, mesma escala: “no”, “ro”, “to”, “ou” extraídos da textura (x 112–144, 194–255, 228–255, 365–397)", 2600, FL.FB, 20))
    orig = Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")
    P.append(lado([pilha([rot(t + " 6×", (cx[2] - cx[0]) * 6), orig.crop(cx).resize(((cx[2] - cx[0]) * 6, (cx[3] - cx[1]) * 6), Image.NEAREST)], 0)
                   for t, cx in (("no", (110, 115, 146, 141)), ("ro", (352, 115, 382, 141)), ("to", (226, 115, 257, 141)), ("ou", (364, 115, 399, 141)))], 14))
    out = FL.F / "CG301A_a_reconstruido.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)
    json.dump(med, open(G.DEST / "a_reconstruido_medidas.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
