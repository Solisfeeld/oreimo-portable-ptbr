#!/usr/bin/env python3
"""FOLHA (22/11) — selos Disco V4 (reduzido proporcionalmente) × EN × V3. Vizinho mais próximo. Só leitura.
1) EN · V3 (deslocado) · V4, D1 e D2, 1×, 4×, 12×, 24×
2) sobreposição das áreas de texto (12×): contorno da tinta do EN (vermelho) sobre o V4 e do V4 (azul) sobre o EN
3) margens por linha (tinta → borda opaca do círculo, esq./dir.) e posição vertical: EN × V4
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import disco_en_o as DV  # noqa: E402
from folha_disco_v3 import sobre, z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_DISCO"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def tinta(a, cor):
    return (DV.cobertura(a, cor) * (a[..., 3] == 255) > 0.04) & (np.arange(48)[:, None] < 17) & (np.arange(48)[:, None] >= 5)


def margens_linha(t, op):
    out = []
    for y in range(5, 17):
        xs = np.where(t[y])[0]
        if not len(xs):
            out.append((y, None, None)); continue
        L, R = xs.min(), xs.max()
        while L - 1 >= 0 and op[y, L - 1]:
            L -= 1
        while R + 1 < 64 and op[y, R + 1]:
            R += 1
        out.append((y, int(xs.min() - L), int(R - xs.max())))
    return out


def main():
    R = json.load(open(SAI / "V4_reduzido.json")); s = R["escala_comum"]
    P = [rot(f"SELOS 'Disco 1/2' — V4: 'Disc' do EN + 'o' construído, REDUZIDO PROPORCIONALMENTE (escala {s}, −{R['reducao_pct']} %, igual nos 2 discos), no lugar de 'Disc' (22/11; candidata)", 3000, FL.FB, 24),
         rot(f"mesma linha de base e eixo de 'Disc'; margens até a borda do círculo ≥ às do EN (esq. 1, dir. 2); número, círculo, rabicho, bordas e alfa = EN; 0 cores novas (rampa original). "
             f"Método validado: re-rasterizar o 'Disc' em escala 1,0 reproduz o EN (correlação {R['D1']['validacao_escala1']['correlacao']}).", 3000, FL.FT, 18)]
    ims = {}
    for d in "12":
        a, _ = DV.textura(d)
        ims[d] = [("EN original", a), ("V3 anterior (desce 3 linhas)", np.array(Image.open(SAI / f"D{d}_sg_title_disc_V3_Disc_original_mais_o_22nov.png").convert("RGBA"))),
                  (f"V4 reduzido ({s})", np.array(Image.open(SAI / R[f"D{d}"]["arquivo"]).convert("RGBA")))]
    for e in (1, 4, 12, 24):
        P.append(rot(f"{e}×", 200, FL.FB, 22))
        for d in "12":
            P.append(lado([pilha([rot(f"D{d} — {n}", max(380, 64 * e)), grade(z(sobre(im), e), e)], 2) for n, im in ims[d]], 30))
    # sobreposição (12×)
    P.append(rot("SOBREPOSIÇÃO DAS ÁREAS DE TEXTO (12×) — esquerda: contorno da tinta do EN (vermelho) sobre o V4 · direita: contorno do V4 (azul) sobre o EN · linhas tracejadas = topo e base da tinta", 3000, FL.FB, 22))
    linhas = []
    for d in "12":
        cor = DV.COR[d]; a = ims[d][0][1].astype(int); v = ims[d][2][1].astype(int); op = a[..., 3] == 255
        te, tv = tinta(a, cor), tinta(v, cor)
        quad = []
        for base, cont, c in ((v, te, (230, 30, 30)), (a, tv, (40, 110, 255))):
            im = np.array(sobre(base)).repeat(12, 0).repeat(12, 1)
            borda = cont & ~binary_erosion(cont)
            m = borda.repeat(12, 0).repeat(12, 1); fino = m & ~binary_erosion(m, iterations=3); im[fino] = c
            ys = np.where(cont.any(1))[0]
            for y in (ys.min() * 12, (ys.max() + 1) * 12 - 1):
                im[y, ::6] = c
            quad.append(Image.fromarray(im))
        linhas.append(lado([pilha([rot(f"D{d} EN (contorno) sobre V4", 768), quad[0]], 2), pilha([rot(f"D{d} V4 (contorno) sobre EN", 768), quad[1]], 2)], 30))
    P.append(lado(linhas, 60))
    # margens e posição vertical
    P.append(rot("MARGENS POR LINHA (px opacos livres entre a tinta e a borda do círculo; esq./dir.) e POSIÇÃO VERTICAL", 3000, FL.FB, 22))
    for d in "12":
        cor = DV.COR[d]; a = ims[d][0][1].astype(int); v = ims[d][2][1].astype(int); op = a[..., 3] == 255
        me, mv = margens_linha(tinta(a, cor), op), margens_linha(tinta(v, cor), op)
        txt = "   ".join(f"l{y}: EN {'—' if l is None else f'{l}/{r}'} · V4 {'—' if l2 is None else f'{l2}/{r2}'}" for (y, l, r), (_, l2, r2) in zip(me, mv))
        r_ = R[f"D{d}"]
        P.append(rot(f"D{d}  {txt}", 3000, FL.FT, 16))
        P.append(rot(f"D{d}  tinta EN x {r_['tinta_EN']['x']} y {r_['tinta_EN']['y']} · V4 x {r_['tinta_V4']['x']} y {r_['tinta_V4']['y']} · eixo EN {r_['eixo_EN']} · V4 {r_['eixo_V4']} · "
                     f"base EN = V4 (linha 16) · vão palavra–número {r_['vao_palavra_numero_linhas']} linha(s) = EN · margem mínima EN {r_['margens_EN']['esq']}/{r_['margens_EN']['dir']} · V4 {r_['margens_V4']['esq']}/{r_['margens_V4']['dir']}", 3000, FL.FT, 16))
    o = FO / "DISCO_V4_reduzido_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
