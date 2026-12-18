#!/usr/bin/env python3
"""Folha de prova da candidata V1U (V1 unificada) dos círculos 'Disco' nos 6 ícones 144×80 — 22/11.
A: V1 aprovada × V3 rejeitada × V1U, ícones a 1×.  B/C: círculos a 12× e 24× (vizinho mais próximo).  D: as 6 matrizes 3×10 extraídas
das saídas, ampliadas, + sobreposição (contornos de tinta > 0,1 das 6 + centros dos círculos) + diferença máxima entre elas."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import icones_disco_v1_unificado as U  # noqa: E402

OUT = U.OUT; FOLHA = OUT / "folhas/ICONES_Disco_V1U_22nov.png"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
FP = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 11)
CINZA = (238, 238, 238)


def txt(lin, fonte=FT, cor=(0, 0, 0), larg=1500):
    h = sum(fonte.getbbox(t or " ")[3] + 6 for t in lin); im = Image.new("RGB", (larg, h + 6), "white"); d = ImageDraw.Draw(im); y = 3
    for t in lin:
        d.text((8, y), t, font=fonte, fill=cor); y += fonte.getbbox(t or " ")[3] + 6
    return im


def pilha(ims, gap=10, fundo="white"):
    W = max(i.width for i in ims); H = sum(i.height for i in ims) + gap * (len(ims) - 1); o = Image.new("RGB", (W, H), fundo); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.height + gap
    return o


def lado(ims, gap=14, fundo="white"):
    H = max(i.height for i in ims); W = sum(i.width for i in ims) + gap * (len(ims) - 1); o = Image.new("RGB", (W, H), fundo); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + gap
    return o


def rot(im, t):
    return pilha([txt([t], FT, larg=max(im.width, FT.getbbox(t)[2] + 16)), im], 2)


def z(im, box, e):
    c = im.crop(box); return c.resize((c.width * e, c.height * e), Image.NEAREST)


def grade(im, e, cor=(255, 255, 255)):
    im = im.copy(); d = ImageDraw.Draw(im)
    for x in range(0, im.width, e):
        d.line([(x, 0), (x, im.height)], fill=(60, 60, 60) if e >= 20 else (120, 120, 120))
    for y in range(0, im.height, e):
        d.line([(0, y), (im.width, y)], fill=(60, 60, 60) if e >= 20 else (120, 120, 120))
    return im


def main():
    res = json.load(open(OUT / "candidatas/_ICONES_DISCO_V1U/v1u.json")); occ = U.ocorrencias(); R = json.load(open(OUT / "candidatas/_DISCO_CIRCULOS/circulos.json"))
    M = np.array(res["matriz"]); ks = list(occ)
    V = {}
    for k in ks:
        V[k] = [Image.open(OUT / f"candidatas/_ICONES_FINAIS_22nov/{k}_FINAL_APROVADO_22nov.png").convert("RGB"),
                Image.open(OUT / f"candidatas/_ICONES_DISCO_V3/{k}_Disco_V3_22nov.png").convert("RGB"),
                Image.open(OUT / res["icones"][k]["arquivo"]).convert("RGB")]
    nomes = ["V1 aprovada", "V3 REJEITADA", "V1U (candidata)"]
    blocos = [txt(["ÍCONES 144×80 — círculo 'Disco': V1 aprovada × V3 rejeitada × V1U (V1 unificada, candidata única) — 22/11"], FB),
              txt(["V1U = a palavra da V1 do D1 (3 linhas × 10 colunas, D1_INSDIR linhas 47–49, x131–140) copiada SEM redimensionar e sem redesenho",
                   "nos 6 ícones. D1: bit a bit igual à V1 (md5 idênticos). D2: só as 3 linhas da palavra mudam (20/23/20 px); número, círculo, legendas = V1.",
                   "Retoque de vales entre letras: testado e DESCARTADO (deixava as letras em blocos). Pingo do 'i' não forçado."])]
    # A — 1×
    linhas = []
    for k in ks:
        linhas.append(lado([txt([k], FT, larg=170)] + [rot(V[k][i], nomes[i]) for i in range(3)], 24))
    blocos += [txt(["A — 1× (tamanho real)"], FB), pilha(linhas, 6)]
    # B/C — círculos 12× e 24×
    for e in (12, 24):
        linhas = []
        for k in ks:
            info = res["icones"][k]; y0 = info["palavra"]["y"][0]; box = (125, y0 - 4, 144, y0 + 15) if e == 12 else (127, y0 - 2, 144, y0 + 6)
            linhas.append(lado([txt([k], FT, larg=170)] + [rot(grade(z(V[k][i], box, e), e), nomes[i]) for i in range(3)], 18))
        tit = "B — círculos a 12× (vizinho mais próximo)" if e == 12 else "C — palavra a 24× (linhas da palavra −2 … +6, x127–143)"
        blocos += [txt([tit], FB), pilha(linhas, 8)]
    # D — matrizes extraídas + sobreposição
    E = 30; mats = []; cents = []
    for k in ks:
        info = res["icones"][k]; x0, y0 = info["palavra"]["x"][0], info["palavra"]["y"][0]; cc = np.array(R[k]["cor_circulo"], float)
        Wk = U.cob(np.array(V[k][2]).astype(float), cc)[y0:y0 + 3, x0:x0 + 10]; mats.append(Wk)
        _, _, cx, cy = U.geom(k, occ); cents.append((k, cx - x0, cy - y0))
        im = Image.fromarray((Wk * 255).astype(np.uint8)).convert("RGB").resize((10 * E, 3 * E), Image.NEAREST); d = ImageDraw.Draw(im)
        for r in range(3):
            for c in range(10):
                d.text((c * E + 3, r * E + 8), "%02d" % round(Wk[r, c] * 99), font=FP, fill=(200, 0, 0))
        mats_img = grade(im, E)
        cents[-1] = cents[-1] + (mats_img,)
    st = np.stack(mats); dmax = float(np.abs(st - st[0]).max()); dM = float(np.abs(st - M).max())
    lin = [lado([txt([c[0], "origem x%d y%d" % (res['icones'][c[0]]['palavra']['x'][0], res['icones'][c[0]]['palavra']['y'][0])], FT, larg=230), c[3]], 10) for c in cents]
    # sobreposição: contornos da tinta (> 0,1) das 6 sobre a mestra + centros dos círculos (relativos à origem da palavra)
    E2 = 40
    can = Image.new("RGB", (12 * E2, 8 * E2), (60, 60, 60)); can.paste(Image.fromarray((M * 255).astype(np.uint8)).convert("RGB").resize((10 * E2, 3 * E2), Image.NEAREST), (E2, E2))
    d = ImageDraw.Draw(can); cores = [(0, 160, 0), (0, 200, 90), (90, 220, 0), (255, 120, 0), (230, 60, 0), (255, 190, 0)]
    for i, Wk in enumerate(mats):
        for r in range(3):
            for c in range(10):
                if Wk[r, c] > 0.1:
                    o_ = i * 3; d.rectangle([E2 + c * E2 + o_, E2 + r * E2 + o_, E2 + (c + 1) * E2 - 1 - o_, E2 + (r + 1) * E2 - 1 - o_], outline=cores[i])
    for i, (k, rx, ry, _) in enumerate(cents):
        px, py = E2 + (rx + 0.5) * E2, E2 + (ry + 0.5) * E2; d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=cores[i], outline=(255, 255, 255))
    leg = [f"{k}: centro do círculo em ({rx:+.2f}, {ry:+.2f}) px da origem da palavra; centro da palavra − cx = {res['icones'][k]['centro_palavra_menos_cx']:+.2f} px"
           for k, rx, ry, _ in cents]
    blocos += [txt(["D — as 6 matrizes extraídas das saídas (cobertura do branco ×99) e sobreposição"], FB), pilha(lin, 6),
               lado([rot(can, "sobreposição: 6 contornos (verde = D1, laranja = D2) + centros"), txt(
                   [f"Diferença máxima entre as 6 matrizes: {dmax:.4f} (0 no D1; ≤ 1/255 no D2 = arredondamento",
                    "da cor laranja em 8 bits) — mesma matriz pixel a pixel.", f"Diferença máxima para a matriz-mestra: {dM:.4f}.", ""] + leg + [
                    "", "Alinhamento: linha = centro do círculo arredondado; coluna = posição inteira com o centro",
                    "da palavra a < 1 px do centro e menor contato com o contorno → x131 nos 6.",
                    "D2 raiz/save: x130 (centro −0,56 px) encostaria o canto do D no contorno claro",
                    "(cobertura 0,53/0,66); x131 (centro +0,44 px) só toca um pixel de contorno quase laranja (0,11).",
                    "D2 INSDIR: a linha arredondada (48) encostaria a palavra no topo do '2' → fica na 47,",
                    "com 1 linha de separação como no D1. Contato do D com o contorno: D1 0,32 · D2 INSDIR 0,27.",
                    "LIMITE FÍSICO: o círculo do D2 é 1 px menor no canto superior esquerdo; a mesma matriz cabe",
                    "inteira no interior dos 6, mas não há folga de 1 px em toda a volta em nenhum deles (nem na V1)."], FT, larg=900)], 20)]
    folha = pilha(blocos, 14); FOLHA.parent.mkdir(exist_ok=True); folha.save(FOLHA); print(FOLHA, folha.size, "dmax", dmax, "dM", dM)


if __name__ == "__main__":
    main()
