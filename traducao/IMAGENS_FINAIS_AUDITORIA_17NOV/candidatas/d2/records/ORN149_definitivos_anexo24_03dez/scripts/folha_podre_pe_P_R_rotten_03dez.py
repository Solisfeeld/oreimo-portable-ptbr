#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — pé do P inspirado no R de ROTTEN. Só leitura.
Colunas: R de ROTTEN (EN) | antes (anexo 22) | depois.
  1  ícones 1× e 3× (quatro fundos) + P inteiro a 12× (xadrez/preto/cinza)
  2  pé a 24× e 48×, isolinhas (antes × depois × R do EN), máscara 8× do P, mapa e região dos px alterados
  build/venv/bin/python folha_podre_pe_P_R_rotten_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, rgba  # noqa: E402

D = C / "podre_pe_P_R_rotten_03dez"
EN = B / "en/image_ornament__ORN149.gim.png"; ANT = C / "podre_fumaca_pe_P_anexo22_03dez/ORN149_ornament_anexo22.png"
NOVA = D / "ORN149_ornament_pe_P_R.png"; PS = [EN, ANT, NOVA]
COL = ["R de ROTTEN (EN) — referência", "antes (anexo 22)", "depois (pé novo)"]
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
P12, P24, P48, ISO = (42, 0, 66, 42), (50, 28, 62, 42), (54, 34, 61, 41), (52, 33, 61, 41)


def quatro(p, esc):
    ims = [cel(p, esc, fundo=f) for f in FUNDOS.values()]; w = sum(i.width for i in ims) + 6 * 3
    o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def isolinhas(caixa, esc=32):
    """isolinha G = 128 (branco da letra sobre preto), bilinear; ciano = antes, amarelo = depois, magenta = R do EN; sobre o 'depois' esmaecido"""
    x0, y0, x1, y1 = caixa; j = np.arange((x1 - x0) * esc); i = np.arange((y1 - y0) * esc)
    VV, UU = np.meshgrid(y0 + (i + 0.5) / esc - 0.5, x0 + (j + 0.5) / esc - 0.5, indexing="ij")
    def m(p):
        a = rgba(p); w = a[..., 1] * a[..., 3] / 255; s = ndi.map_coordinates(w, [VV, UU], order=1) > 128
        return ndi.binary_dilation(s & ~ndi.binary_erosion(s))
    a = rgba(NOVA); c = a[..., :3] * a[..., 3:] / 255
    o = np.kron(c[y0:y1, x0:x1], np.ones((esc, esc, 1))) * 0.4; o[::esc] += 25; o[:, ::esc] += 25
    me, ma, mn = m(EN), m(ANT), m(NOVA)
    o[me] = (255, 60, 255); o[ma] = (0, 230, 255); o[mn] = (255, 230, 0); o[ma & mn] = (255, 255, 255)
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))


def main():
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); p = med["pe_P"]; iso = med["isolinha_G128"]
    fx = lambda d, y: f"{d[y][1]:.2f}".replace(".", ",")
    nota = [f"Base = anexo 22 (sha256 bdb751b0…). Só muda o pé do P: {p['px_alterados']} px (y {p['caixa'][0]}–{p['caixa'][1]}, x {p['caixa'][2]}–{p['caixa'][3]}); "
            "fora disso, idêntica byte a byte.",
            "Letra não deslocada nem redimensionada; borda esquerda, haste acima de y 36,4, bojo e topo idênticos.",
            "Borda direita (isolinha G = 128) antes → depois: " + ", ".join(f"y {y.replace('.0', '').replace('.', ',')}: {fx(iso['P_antes'], y)}→{fx(iso['P_novo'], y)}" for y in ("36.0", "37.0", "38.0", "38.5", "39.0")) + ".",
            f"R do EN (mesma régua; o pé dele fica 1 px mais baixo): y 37: {fx(iso['R_EN'], '37.0')}, y 38: {fx(iso['R_EN'], '38.0')}, 39: {fx(iso['R_EN'], '39.0')}, 39,5: {fx(iso['R_EN'], '39.5')}.",
            "Mesma lógica do R: cintura, curva côncava e ponta à direita com a base subindo até ela; sem gota, bulbo ou filete.",
            "O contorno vermelho acompanha o pé; nenhum px de contorno perde alfa."]
    lin = [("1×\nxadrez / preto /\nbranco / cinza", [quatro(q, 1) for q in PS])] + [(f"3× {n}", [cel(q, 3, fundo=fv) for q in PS]) for n, fv in FUNDOS.items()]
    lin += [(f"P 12× {n}\ny 0–41, x 42–65", [cel(q, 12, P12, fundo=fv) for q in PS]) for n, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)))]
    folha(COL, lin, "ORN149 PODRE — pé do P inspirado no R de ROTTEN (03/12) — antes × depois — candidata, não formalizada",
          D / "ORN149_PODRE_pe_P_R_1_icones_12x_03dez.png", nota)
    lin = [(f"pé 24× {n}\ny 28–41, x 50–61", [cel(q, 24, P24, fundo=fv) for q in PS]) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"), ("branco", (255, 255, 255)))]
    lin += [(f"pé 48× {n}\ny 34–40, x 54–60", [cel(q, 48, P48, fundo=fv) for q in PS]) for n, fv in (("preto", (0, 0, 0)), ("cinza", (128, 128, 128)))]
    preto = (0, 0, 0)
    lin += [("isolinhas 32×\nmagenta = R do EN\nciano = antes\namarelo = depois\nbranco = igual",
             [isolinhas(ISO), Image.open(D / "P_8x_pe.png").convert("RGB").resize((256, 320), Image.NEAREST), cel(D / "lettering_P_novo.png", 8, (44, 0, 66, 42), fundo=preto, grade=False)]),
            ("px alterados (2× e 16×)\n/ região aplicada",
             [cel(D / "px_alterados_pe_P.png", 2, fundo=preto), cel(D / "px_alterados_pe_P.png", 16, P24, fundo=preto), cel(D / "mascara_regiao_pe_P.png", 16, P24, fundo=preto)])]
    folha(COL, lin, "ORN149 PODRE — pé do P: 24×, 48×, isolinhas, máscara e mapas", D / "ORN149_PODRE_pe_P_R_2_detalhes_03dez.png",
          nota + ["Linha 'isolinhas': col. 1 = sobreposição (y 33–40, x 52–60); col. 2 = máscara 8× do P (y 24–43, x 48–63; azul = entrou, vermelho = saiu);",
                  "col. 3 = lettering branco isolado do P novo (8×). Última linha: mapa dos px alterados (azul) inteiro 2× e no pé 16×; região aplicada 16×."])
    for n in ("1_icones_12x", "2_detalhes"):
        q = D / f"ORN149_PODRE_pe_P_R_{n}_03dez.png"; q.chmod(0o444); dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)


if __name__ == "__main__":
    main()
