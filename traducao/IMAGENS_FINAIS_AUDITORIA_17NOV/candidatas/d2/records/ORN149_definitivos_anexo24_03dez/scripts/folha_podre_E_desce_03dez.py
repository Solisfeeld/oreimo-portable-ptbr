#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — E mais baixo, EN × A × B × C × D. Só leitura.
  1  ícones 1× (quatro fundos) e 3× (xadrez/preto/branco/cinza)
  2  ícones 6× nos quatro fundos
  3  região R–E a 12× (quatro fundos) e 24× (preto, xadrez)
  4  lettering branco isolado, contorno+fumaça isolados, máscaras 8× R–E (espaçamento), mapas dos px alterados e regiões
  build/venv/bin/python folha_podre_E_desce_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, FS  # noqa: E402

D = C / "podre_E_desce_03dez"; K = 8
V = {"EN (ROTTEN)": B / "en/image_ornament__ORN149.gim.png", "A — atual": D / "A/ORN149_ornament_A.png",
     "B — +0,5 px": D / "B/ORN149_ornament_B.png", "C — +1,0 px": D / "C/ORN149_ornament_C.png", "D — +1,5 px": D / "D/ORN149_ornament_D.png"}
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
RE12, RE24, CAM = (86, 26, 128, 72), (96, 30, 126, 68), (86, 24, 128, 72)
REF = dict(P_O=2.481, O_D=2.158, D_R=1.754)        # menor distância entre letras vizinhas (px), mesmas máscaras 8×


def quatro(p, esc):
    ims = [cel(p, esc, fundo=f) for f in FUNDOS.values()]; w = sum(i.width for i in ims) + 6 * 3
    o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def espaco(R8, E8, EA8, med):
    """8×: R cinza, E branco, contorno do E atual (A) em vermelho, menor distância R–E em amarelo"""
    x0, y0, x1, y1 = CAM; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K))
    o = np.zeros((R8[s].shape[0], R8[s].shape[1], 3), np.uint8); o[R8[s]] = (150, 150, 150); o[E8[s]] = (255, 255, 255)
    bA = EA8[s] & ~ndi.binary_erosion(EA8[s]); o[ndi.binary_dilation(bA)] = (255, 60, 60)
    dist, ind = ndi.distance_transform_edt(~R8, return_indices=True); dd = np.where(E8, dist, np.inf)
    ey, ex = np.unravel_index(np.argmin(dd), dd.shape); ry, rx = ind[0][ey, ex], ind[1][ey, ex]
    im = Image.fromarray(o); dr = ImageDraw.Draw(im)
    dr.line([(ex - x0 * K, ey - y0 * K), (rx - x0 * K, ry - y0 * K)], fill=(255, 230, 0), width=3)
    dr.text((6, 6), f"menor distância R–E: {med['menor_distancia_px']:.2f} px".replace(".", ","), font=FS, fill=(255, 230, 0))
    dr.text((6, 24), f"folga horizontal mín./mediana: {med['folga_horizontal_px']['min']:.2f} / {med['folga_horizontal_px']['mediana']:.2f} px".replace(".", ","), font=FS, fill=(255, 230, 0))
    return im


def main():
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); L = np.load(D / "letras_E_8x.npz")
    nomes, ps = list(V), list(V.values()); e = med["espaco_R_E"]; g = med["E_geom"]
    f = lambda v: f"{v:.2f}".replace(".", ",")
    nota = ["Só o E desce (translação vertical pura na grade 8×; x, desenho, tamanho, peso e inclinação idênticos). Cabinho do E transladado junto; contorno e vórtice recalculados no entorno.",
            "Menor distância R–E: " + ", ".join(f"{n} {f(e[n]['menor_distancia_px'])}" for n in "ABCD") +
            f" px  (referência das outras letras: P–O {f(REF['P_O'])}, O–D {f(REF['O_D'])}, D–R {f(REF['D_R'])}; média {f(np.mean(list(REF.values())))}).",
            "Centro do E (y): " + ", ".join(f"{n} {f(g[n]['centro'][0])}" for n in "ABCD") + "  — reta pelos centros de P, O, D, R prevê 52,59 (≈ C).",
            "px alterados: " + ", ".join(f"{n} {med[n]['px_alterados']}" for n in "BCD") + "; fora da região: idênticas à A (sha256 cc4b2865…). Pé do P, fumaça do P, personagem, caveira e junção intactos."]
    lin = [("1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in ps])] + [(f"3× {n}", [cel(p, 3, fundo=fv) for p in ps]) for n, fv in FUNDOS.items()]
    folha(nomes, lin, "ORN149 PODRE — E mais baixo: EN × A × B × C × D (03/12) — candidatas, não formalizadas", D / "ORN149_PODRE_E_desce_1_icones_03dez.png", nota)
    folha(nomes, [(f"6× {n}", [cel(p, 6, fundo=fv) for p in ps]) for n, fv in FUNDOS.items()], "ORN149 PODRE — E mais baixo — 6×",
          D / "ORN149_PODRE_E_desce_2_6x_03dez.png", nota)
    lin = [(f"R–E 12× {n}\ny 26–71, x 86–127", [cel(p, 12, RE12, fundo=fv) for p in ps]) for n, fv in FUNDOS.items()]
    lin += [(f"R–E 24× {n}\ny 30–67, x 96–125", [cel(p, 24, RE24, fundo=fv) for p in ps]) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    folha(nomes, lin, "ORN149 PODRE — E mais baixo: região R–E (12× e 24×)", D / "ORN149_PODRE_E_desce_3_R_E_03dez.png", nota)
    preto = (0, 0, 0); cx = lambda p: cel(p, 6, CAM, fundo=preto, grade=False)
    col = ["A — atual", "B — +0,5 px", "C — +1,0 px", "D — +1,5 px"]
    lin = [("lettering branco\nisolado (6×)", [cx(D / f"{n}/lettering_{n}.png") for n in "ABCD"]),
           ("contorno vermelho\ne fumaça isolados\n(6×, sobre preto)", [cx(D / f"{n}/contorno_fumaca_{n}.png") for n in "ABCD"]),
           ("espaçamento R–E\n(máscaras 8×)\nR cinza, E branco,\nE atual em vermelho,\nmenor distância\nem amarelo", [espaco(L["R"], L[f"E_{n}"], L["E_A"], e[n]) for n in "ABCD"]),
           ("px alterados (6×)\nlaranja", [cx(D / "A/ORN149_ornament_A.png")] + [cx(D / f"{n}/px_alterados_{n}.png") for n in "BCD"]),
           ("região aplicada (6×)\nbranco", [cx(D / "A/ORN149_ornament_A.png")] + [cx(D / f"{n}/mascara_regiao_{n}.png") for n in "BCD"])]
    folha(col, lin, "ORN149 PODRE — E mais baixo: camadas isoladas, espaçamento R–E e mapas (y 24–71, x 86–127)", D / "ORN149_PODRE_E_desce_4_camadas_03dez.png",
          nota[:2] + ["Linhas 4–5, coluna A: a própria A, para orientação (nada muda nela)."])
    for n in ("1_icones", "2_6x", "3_R_E", "4_camadas"):
        q = D / f"ORN149_PODRE_E_desce_{n}_03dez.png"; q.chmod(0o444); dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)


if __name__ == "__main__":
    main()
