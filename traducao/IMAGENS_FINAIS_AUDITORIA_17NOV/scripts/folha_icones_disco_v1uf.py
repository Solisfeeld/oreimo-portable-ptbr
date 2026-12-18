#!/usr/bin/env python3
"""Folha de prova da V1UF (V1U com folga de 1 px da borda) — 22/11. V1 aprovada × V1U × V1UF.
A: 6 ícones a 1×.  B: círculos a 12×.  C: palavra a 24× com marcação: tinta do D (magenta), pixels de borda que tocam a tinta
(vermelho = lado, amarelo = só canto/diagonal), pixels livres entre o D e a borda (ciano).  D: 6 matrizes extraídas + sobreposição."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import icones_disco_v1_unificado as U  # noqa: E402
import icones_disco_v1u_folga as F  # noqa: E402
from folha_icones_disco_v1u import txt, pilha, lado, rot, z, grade, FB, FT, FP  # noqa: E402

OUT = U.OUT; FOLHA = OUT / "folhas/ICONES_Disco_V1UF_folga_22nov.png"


def marcar(im, box, e, x0, y0, M, inter, cor_t):
    """im já ampliada (crop box, escala e); marca D, contatos e pixels livres da palavra em (x0, y0)"""
    d = ImageDraw.Draw(im); W = np.zeros(inter.shape); W[y0:y0 + 3, x0:x0 + 10] = M; t = W > 0.1
    o4 = F.vizinhos(t, False) & ~inter; o8 = F.vizinhos(t, True) & ~inter & ~o4
    D = np.zeros_like(t); D[y0:y0 + 3, x0:x0 + 2] = t[y0:y0 + 3, x0:x0 + 2]
    livre = np.zeros_like(t); livre[y0:y0 + 3, x0 - 1] = True; livre[y0 - 1, x0:x0 + 2] = True   # lado esquerdo e topo do D
    livre &= inter & ~t

    def caixa(x, y, cor, lw):
        X, Y = (x - box[0]) * e, (y - box[1]) * e
        if 0 <= X < im.width and 0 <= Y < im.height:
            d.rectangle([X + lw // 2, Y + lw // 2, X + e - 1 - lw // 2, Y + e - 1 - lw // 2], outline=cor, width=lw)
    for m, cor, lw in ((D, (230, 0, 230), 3), (livre, (0, 200, 230), 3), (o4, (230, 0, 0), 4), (o8, (240, 200, 0), 4)):
        for y, x in zip(*np.where(m)):
            caixa(x, y, cor, lw)
    return im


def main():
    occ = U.ocorrencias(); R, M, _ = U.matriz(False)
    v1u = json.load(open(OUT / "candidatas/_ICONES_DISCO_V1U/v1u.json"))["icones"]; uf = json.load(open(OUT / "candidatas/_ICONES_DISCO_V1UF/v1uf.json"))
    ks = list(occ); nomes = ["V1 aprovada", "V1U (anterior)", "V1UF (candidata)"]; V = {}; G = {}
    for k in ks:
        V[k] = [Image.open(OUT / f"candidatas/_ICONES_FINAIS_22nov/{k}_FINAL_APROVADO_22nov.png").convert("RGB"),
                Image.open(OUT / v1u[k]["arquivo"]).convert("RGB"), Image.open(OUT / uf["icones"][k]["arquivo"]).convert("RGB")]
        G[k] = U.geom(k, occ)
    blocos = [txt(["ÍCONES 144×80 — círculo 'Disco': V1 aprovada × V1U × V1UF (folga de 1 px da borda) — 22/11"], FB),
              txt(["V1UF = a MESMA matriz da V1U (palavra da V1 do D1, 3×10, nenhuma letra alterada); só a posição muda: 1 linha abaixo, x131 nos 6.",
                   "Na linha da V1U não existe coluna com folga: em x131 o D toca a borda à esquerda; em x132 o 'o' toca à direita (o interior tem 12 px",
                   "nas linhas da altura de x e 11 px na linha do topo do D). Descendo 1 linha a tinta toda fica com ≥ 1 px livre de lado/cima/baixo.",
                   "CUSTO: some a linha de separação entre palavra e número — a última linha da palavra fica colada no topo do número (ver B/C)."])]
    linhas = [lado([txt([k], FT, larg=170)] + [rot(V[k][i], nomes[i]) for i in range(3)], 24) for k in ks]
    blocos += [txt(["A — 1× (tamanho real)"], FB), pilha(linhas, 6)]
    linhas = []
    for k in ks:
        y = v1u[k]["palavra"]["y"][0]; box = (125, y - 4, 144, y + 15)
        linhas.append(lado([txt([k], FT, larg=170)] + [rot(grade(z(V[k][i], box, 12), 12), nomes[i]) for i in range(3)], 18))
    blocos += [txt(["B — círculos a 12× (vizinho mais próximo)"], FB), pilha(linhas, 8)]
    linhas = []
    for k in ks:
        y = v1u[k]["palavra"]["y"][0]; box = (127, y - 2, 144, y + 6); _, inter, cx, cy = G[k]
        pos = [None, (v1u[k]["palavra"]["x"][0], y), (uf["icones"][k]["palavra"]["x"][0], uf["icones"][k]["palavra"]["y"][0])]
        cels = []
        for i in range(3):
            im = grade(z(V[k][i], box, 24), 24)
            if pos[i]:
                im = marcar(im, box, 24, pos[i][0], pos[i][1], M, inter, None)
            cels.append(rot(im, nomes[i]))
        fd = uf["icones"][k]["folga_D"]; c4 = uf["icones"][k]["contato_ortogonal"]; c8 = uf["icones"][k]["contato_so_diagonal"]
        nota = txt([k, "", "V1UF:", f"D → borda (lado/cima): {fd['px_livres_ortogonal']} px livre", f"D → borda (canto/diagonal): {fd['px_livres_diagonal']} px",
                    "contato de lado: " + ("nenhum" if not c4 else str(c4)),
                    "só canto: " + (", ".join(f"({c['x']},{c['y']}) {c['cobertura']:.2f}" for c in c8) or "nenhum")], FT, larg=300)
        linhas.append(lado([nota] + cels, 14))
    blocos += [txt(["C — palavra a 24× (x127–143). Magenta = tinta do D · ciano = pixel livre entre o D e a borda · vermelho = borda tocando a",
                    "tinta pelo lado · amarelo = borda tocando só pelo canto (diagonal). Na V1 aprovada não há marcação (matriz diferente no D2)."], FB),
               pilha(linhas, 8)]
    # D — matrizes extraídas + sobreposição
    E = 30; mats = []; lin = []
    for k in ks:
        r = uf["icones"][k]; x0, y0 = r["palavra"]["x"][0], r["palavra"]["y"][0]; cc = np.array(R[k]["cor_circulo"], float)
        Wk = U.cob(np.array(V[k][2]).astype(float), cc)[y0:y0 + 3, x0:x0 + 10]; mats.append(Wk)
        im = Image.fromarray((Wk * 255).astype(np.uint8)).convert("RGB").resize((10 * E, 3 * E), Image.NEAREST); d = ImageDraw.Draw(im)
        for a in range(3):
            for b in range(10):
                d.text((b * E + 3, a * E + 8), "%02d" % round(Wk[a, b] * 99), font=FP, fill=(200, 0, 0))
        lin.append(lado([txt([k, f"origem x{x0} y{y0}"], FT, larg=230), grade(im, E)], 10))
    st = np.stack(mats); dmax = float(np.abs(st - st[0]).max()); dM = float(np.abs(st - M).max())
    E2 = 40; can = Image.new("RGB", (12 * E2, 5 * E2), (60, 60, 60)); can.paste(Image.fromarray((M * 255).astype(np.uint8)).convert("RGB").resize((10 * E2, 3 * E2), Image.NEAREST), (E2, E2))
    d = ImageDraw.Draw(can); cores = [(0, 160, 0), (0, 200, 90), (90, 220, 0), (255, 120, 0), (230, 60, 0), (255, 190, 0)]
    for i, Wk in enumerate(mats):
        for a in range(3):
            for b in range(10):
                if Wk[a, b] > 0.1:
                    o_ = i * 3; d.rectangle([E2 + b * E2 + o_, E2 + a * E2 + o_, E2 + (b + 1) * E2 - 1 - o_, E2 + (a + 1) * E2 - 1 - o_], outline=cores[i])
    leg = [f"{k}: palavra x{uf['icones'][k]['palavra']['x'][0]} y{uf['icones'][k]['palavra']['y'][0]}–{uf['icones'][k]['palavra']['y'][1]}; "
           f"número a partir de y{uf['icones'][k]['topo_numero']}; Δcentro {uf['icones'][k]['centro_palavra_menos_cx']:+.2f} px; "
           f"{uf['icones'][k]['px_alterados_vs_V1']} px ≠ V1; número intacto: {'sim' if uf['icones'][k]['linhas_numero_intactas'] else 'NÃO'}" for k in ks]
    blocos += [txt(["D — as 6 matrizes extraídas das saídas V1UF (cobertura ×99) e sobreposição"], FB), pilha(lin, 6),
               lado([rot(can, "sobreposição: 6 contornos (verde = D1, laranja = D2)"), txt(
                   [f"Diferença máxima entre as 6 matrizes: {dmax:.4f}; para a matriz-mestra: {dM:.4f}", "(0 no D1; no D2 = arredondamento 8 bits do laranja) — mesma matriz pixel a pixel.", ""] + leg, FT, larg=1066)], 20)]
    folha = pilha(blocos, 14); folha.save(FOLHA); print(FOLHA, folha.size, dmax, dM)


if __name__ == "__main__":
    main()
