#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — anexo 22 (fumaça acima do P + pé do P). Só leitura.
Colunas: EN (ROTTEN), A, B, C, retoque do Mike (anexo 22), nova candidata.
  1  ícones 1× (quatro fundos) e 3× (xadrez/preto/branco/cinza)
  2  ícones 6× nos quatro fundos
  3  fumaça acima do P a 12× (quatro fundos), 24× e 48×
  4  pé do P a 12× (quatro fundos), 24× e 48×
  5  máscara isolada do P, contorno vermelho e fumaça isolados, sobreposição retoque × nova, mapas e máscaras das regiões
O retoque é mostrado na resolução nativa do anexo (≈3×), amostrado pelo registro REG22; fora da área do anexo = fundo da linha.
  build/venv/bin/python folha_podre_fumaca_pe_P_anexo22_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, rgba  # noqa: E402

D = C / "podre_fumaca_pe_P_anexo22_03dez"; V0 = C / "podre_fumaca_P_03dez"; LE = C / "podre_lado_esquerdo_03dez"
ANEXO = IF / "referencias_mike/ORN149_ref_fumaca_P_e_pe_anexo22_03dez.png"
NOVA = D / "ORN149_ornament_anexo22.png"
ICONES = {"EN (ROTTEN)": B / "en/image_ornament__ORN149.gim.png", "A": V0 / "A/ORN149_ornament_A.png",
          "B (base)": V0 / "B/ORN149_ornament_B.png", "C": V0 / "C/ORN149_ornament_C.png"}
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
F12, F24, F48 = (44, 0, 76, 16), (52, 0, 68, 12), (58, 0, 68, 8)
P12, P24, P48 = (48, 26, 64, 42), (52, 30, 60, 40), (53, 33, 59, 40)
K = 8
med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); SX, SY, TX, TY = (med["registro_anexo"][k] for k in ("sx", "sy", "tx", "ty"))
AN = np.array(Image.open(ANEXO).convert("RGB")).astype(float); HA, WA = AN.shape[:2]


def fundo_arr(h, w, fundo, esc):
    if fundo == "xadrez":
        yy, xx = np.mgrid[:h, :w]; q = max(4, min(8, esc * 2))
        return np.where(((yy // q) + (xx // q)) % 2, 196, 232)[..., None].repeat(3, -1).astype(float)
    return np.broadcast_to(np.array(fundo, float), (h, w, 3)).copy()


def retoque(caixa, esc, fundo="xadrez", grade=True):
    """anexo 22 em vizinho mais próximo na grade (caixa × esc); fora do anexo = fundo"""
    x0, y0, x1, y1 = caixa; j = np.arange((x1 - x0) * esc); i = np.arange((y1 - y0) * esc)
    x = x0 + (j + 0.5) / esc - 0.5; y = y0 + (i + 0.5) / esc - 0.5
    u = np.round((x + 0.5) * SX - 0.5 + TX).astype(int); v = np.round((y + 0.5) * SY - 0.5 + TY).astype(int)
    ok = ((u >= 0) & (u < WA))[None, :] & ((v >= 0) & (v < HA))[:, None]
    o = AN[np.clip(v, 0, HA - 1)[:, None], np.clip(u, 0, WA - 1)[None, :]]
    o = np.where(ok[..., None], o, fundo_arr(len(i), len(j), fundo, esc))
    if grade and esc >= 12:
        o[::esc] *= 0.86; o[:, ::esc] *= 0.86
    return Image.fromarray(np.clip(np.round(o), 0, 255).astype(np.uint8))


def quatro(ims):
    w = sum(i.width for i in ims) + 6 * 3; o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def linha(caixa, esc, fv):
    return [cel(p, esc, caixa, fundo=fv) for p in ICONES.values()] + [retoque(caixa, esc, fv), cel(NOVA, esc, caixa, fundo=fv)]


def comp_preto(p):
    a = rgba(p); return a[..., :3] * a[..., 3:] / 255


def anexo_8x(caixa):
    """anexo amostrado bilinear na grade 8× da caixa (para isolinhas)"""
    x0, y0, x1, y1 = caixa; j = np.arange((x1 - x0) * K); i = np.arange((y1 - y0) * K)
    x = x0 + (j + 0.5) / K - 0.5; y = y0 + (i + 0.5) / K - 0.5
    U = (x + 0.5) * SX - 0.5 + TX; Vv = (y + 0.5) * SY - 0.5 + TY; VV, UU = np.meshgrid(Vv, U, indexing="ij")
    ok = (UU >= 0) & (UU <= WA - 1) & (VV >= 0) & (VV <= HA - 1)
    return np.stack([ndi.map_coordinates(AN[..., k], [VV, UU], order=1, mode="nearest") for k in range(3)], -1), ok


def icone_8x(p, caixa):
    x0, y0, x1, y1 = caixa; c = comp_preto(p)
    j = np.arange((x1 - x0) * K); i = np.arange((y1 - y0) * K)
    x = x0 + (j + 0.5) / K - 0.5; y = y0 + (i + 0.5) / K - 0.5; VV, UU = np.meshgrid(y, x, indexing="ij")
    return np.stack([ndi.map_coordinates(c[..., k], [VV, UU], order=1, mode="nearest") for k in range(3)], -1)


def borda(m):
    return m & ~ndi.binary_erosion(m)


def sobrepor(caixa, canal, limiar, fundo_img):
    """isolinha do retoque (ciano) × nova candidata (amarelo); coincidência = branco; sobre a nova esmaecida (vizinho, 8×)"""
    an, ok = anexo_8x(caixa); nv = icone_8x(NOVA, caixa)
    ma = borda(an[..., canal] > limiar) & ok; mn = borda(nv[..., canal] > limiar)
    ma = ndi.binary_dilation(ma); mn = ndi.binary_dilation(mn)
    x0, y0, x1, y1 = caixa; base = np.kron(comp_preto(fundo_img)[y0:y1, x0:x1], np.ones((K, K, 1))) * 0.45
    base[~ok] = (40, 40, 60)
    base[ma] = (0, 230, 255); base[mn] = (255, 230, 0); base[ma & mn] = (255, 255, 255)
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


def masc_8x(m8, caixa, cor=(255, 255, 255)):
    x0, y0, x1, y1 = caixa; s = m8[y0 * K:y1 * K, x0 * K:x1 * K]; o = np.zeros(s.shape + (3,), np.uint8); o[s] = cor
    return Image.fromarray(o)


def isolada_vermelha_anexo(caixa):
    """aproximação da camada vermelha do retoque: (R − G) em vermelho puro (o branco das letras some)"""
    x0, y0, x1, y1 = caixa; im = np.array(retoque(caixa, K, (0, 0, 0), grade=False)).astype(float)
    r = np.clip(im[..., 0] - im[..., 1], 0, 255); o = np.zeros_like(im); o[..., 0] = r * 239 / 255
    return Image.fromarray(o.astype(np.uint8))


def main():
    f, p = med["fumaca"], med["pe_P"]
    nomes = list(ICONES) + ["retoque do Mike (anexo 22)", "nova candidata"]
    nota = [f"Base = B (podre_fumaca_P_03dez, sha256 09128248…). Só duas regiões mudam: fumaça acima do P ({f['px_alterados']} px, y {f['caixa'][0]}–{f['caixa'][1]}, "
            f"x {f['caixa'][2]}–{f['caixa'][3]}) e pé do P ({p['px_alterados']} px, y {p['caixa'][0]}–{p['caixa'][1]}, x {p['caixa'][2]}–{p['caixa'][3]}). Fora delas: idêntica a B.",
            f"Diferença média ao retoque na zona da fumaça (canal R): B {f['dif_ao_anexo_R_media_zona']['B']} → nova {f['dif_ao_anexo_R_media_zona']['nova']}. "
            "Retoque: anexo nativo (≈3×) registrado na grade; é opaco e cobre só x ≈ 29–79, y ≈ 2–52 (fora dele = fundo da linha)."]
    # 1 — ícones
    ic1 = [quatro([cel(q, 1, fundo=fv) for fv in FUNDOS.values()]) for q in ICONES.values()]
    ic1.append(quatro([cel(D / "anexo22_na_grade_128.png", 1, fundo=fv) for fv in FUNDOS.values()]))
    ic1.append(quatro([cel(NOVA, 1, fundo=fv) for fv in FUNDOS.values()]))
    lin = [("1×\nxadrez / preto /\nbranco / cinza\n(retoque: média 3×3\nna grade 128)", ic1)]
    lin += [(f"3× {n}", linha((0, 0, 128, 128), 3, fv)) for n, fv in FUNDOS.items()]
    folha(nomes, lin, "ORN149 PODRE — anexo 22: fumaça acima do P + pé do P (03/12) — candidata, não formalizada",
          D / "ORN149_PODRE_anexo22_1_icones_03dez.png", nota)
    folha(nomes, [(f"6× {n}", linha((0, 0, 128, 128), 6, fv)) for n, fv in FUNDOS.items()],
          "ORN149 PODRE — anexo 22 — 6× (quatro fundos)", D / "ORN149_PODRE_anexo22_2_6x_03dez.png", nota)
    # 3 — fumaça
    lin = [(f"fumaça do P 12×\n{n}\ny 0–15, x 44–75", linha(F12, 12, fv)) for n, fv in FUNDOS.items()]
    lin += [(f"fumaça do P 24×\n{n}\ny 0–11, x 52–67", linha(F24, 24, fv)) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [(f"fumaça do P 48×\n{n}\ny 0–7, x 58–67", linha(F48, 48, fv)) for n, fv in (("preto", (0, 0, 0)), ("cinza", (128, 128, 128)))]
    folha(nomes, lin, "ORN149 PODRE — anexo 22: fumaça acima do P (12×, 24×, 48×)", D / "ORN149_PODRE_anexo22_3_fumaca_03dez.png",
          nota + [f"Fumaça: núcleo {f['px_nucleo']} px (onde o retoque difere de B > 12 no R) + anel de transição {f['px_anel']} px a meio peso; cor = vermelho da base; "
                  f"alfa somado {f['alfa_soma']['B']} → {f['alfa_soma']['nova']}. Fumaça da cabeça (cópia do EN) e branco do P intactos."])
    # 4 — pé
    lin = [(f"pé do P 12×\n{n}\ny 26–41, x 48–63", linha(P12, 12, fv)) for n, fv in FUNDOS.items()]
    lin += [(f"pé do P 24×\n{n}\ny 30–39, x 52–59", linha(P24, 24, fv)) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [(f"pé do P 48×\n{n}\ny 33–39, x 53–58", linha(P48, 48, fv)) for n, fv in (("preto", (0, 0, 0)), ("cinza", (128, 128, 128)))]
    ba, bn = p["bordas_antes"], p["bordas_novo"]
    folha(nomes, lin, "ORN149 PODRE — anexo 22: pé do P (12×, 24×, 48×)", D / "ORN149_PODRE_anexo22_4_pe_P_03dez.png",
          nota + ["Borda direita da haste (px) B → nova: " + ", ".join(f"y {y}: {ba[y][1]}→{bn[y][1]}" for y in ("31.0", "33.0", "35.5", "36.5", "37.5", "38.5")) +
                  f"; base {ba['base_y']}→{bn['base_y']}; borda esquerda inalterada em y 30–38,5 (canto inferior, y 39: {ba['39.0'][0]}→{bn['39.0'][0]}, pela base nova).",
                  "O retoque estreita a haste em y 33–36 (cintura ≈57,2) e a abre de novo em y 37–38,5 (≈57,7): é a protuberância lateral; o polígono segue isso, suavizado."])
    # 5 — camadas, máscaras, sobreposição
    m = np.load(D / "mascaras.npz"); CP = (44, 0, 76, 44); CF = (48, 0, 80, 14)
    an8, ok8 = anexo_8x(CP); ma8 = np.zeros((128 * K, 128 * K), bool)
    ma8[CP[1] * K:CP[3] * K, CP[0] * K:CP[2] * K] = (an8[..., 1] > 128) & ok8
    preto = (0, 0, 0)
    col = ["B (base)", "retoque do Mike", "nova candidata", "diferença / referência"]
    lin = [("máscara isolada do P\n8×, y 0–43, x 44–75\n(retoque: branco G > 128)",
            [masc_8x(m["P8_antes"], CP), masc_8x(ma8, CP), masc_8x(m["P8_novo"], CP),
             Image.open(D / "P_8x_pe.png").convert("RGB").resize((256, 320), Image.NEAREST)]),
           ("contorno vermelho e\nfumaça isolados\n8×, y 0–13, x 48–79",
            [cel(D / "contorno_fumaca_B.png", K, CF, fundo=preto, grade=False), isolada_vermelha_anexo(CF),
             cel(D / "contorno_fumaca_novo.png", K, CF, fundo=preto, grade=False), cel(V0 / "vortice.png", K, CF, fundo=preto, grade=False)]),
           ("sobreposição do contorno\nretoque (ciano) × nova\n(amarelo); branco = igual\nletra: G > 128",
            [sobrepor(CP, 1, 128, V0 / "B/ORN149_ornament_B.png"), retoque(CP, K, preto, grade=False), sobrepor(CP, 1, 128, NOVA),
             masc_8x(ma8 ^ m["P8_novo"], CP, (255, 120, 0))]),
           ("sobreposição da fumaça\n(R > 60 sobre preto)\nciano = retoque,\namarelo = candidata",
            [sobrepor(CF, 0, 60, V0 / "B/ORN149_ornament_B.png"), retoque(CF, K, preto, grade=False), sobrepor(CF, 0, 60, NOVA),
             cel(NOVA, K, CF, fundo=preto, grade=False)]),
           ("mapas dos px alterados\nlaranja = fumaça\nazul = pé do P (2×)",
            [cel(V0 / "B/ORN149_ornament_B.png", 2, fundo=preto), cel(D / "anexo22_na_grade_128.png", 2, fundo=(40, 40, 60)),
             cel(D / "px_alterados_fumaca.png", 2, fundo=preto), cel(D / "px_alterados_pe_P.png", 2, fundo=preto)]),
           ("máscaras das regiões\n(2×) fumaça / pé",
            [cel(V0 / "B/ORN149_ornament_B.png", 2, fundo=preto), cel(D / "anexo22_na_grade_128.png", 2, fundo=(40, 40, 60)),
             cel(D / "mascara_regiao_fumaca.png", 2, fundo=preto), cel(D / "mascara_regiao_pe_P.png", 2, fundo=preto)])]
    folha(col, lin, "ORN149 PODRE — anexo 22: máscaras, camadas isoladas, sobreposições e mapas", D / "ORN149_PODRE_anexo22_5_camadas_03dez.png",
          ["Linha 1, última coluna: máscara 8× do P (y 24–43, x 48–63): branco = igual, vermelho = saiu, azul = entrou. Linha 3, última coluna: XOR retoque × nova (laranja).",
           "Linha 2: retoque = aproximação da camada vermelha (R − G); referência = vórtice (inalterado). Sobreposições sobre o ícone esmaecido; azul-escuro = fora do anexo.",
           "Linhas 5–6: B e o retoque na grade 128 para orientação; mapas e máscaras sobre preto (fumaça e pé separados)."])
    for n in ("1_icones", "2_6x", "3_fumaca", "4_pe_P", "5_camadas"):
        q = D / f"ORN149_PODRE_anexo22_{n}_03dez.png"; q.chmod(0o444); dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)


if __name__ == "__main__":
    main()
