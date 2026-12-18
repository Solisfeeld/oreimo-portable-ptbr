#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — disposição das letras pelo anexo 24. Só leitura.
Colunas: JP original | EN (ROTTEN) | PT atual | retoque do Mike (anexo 24) | PT com as letras reposicionadas.
  1  ícones 1× (quatro fundos) e 3× (xadrez/preto/branco/cinza)
  2  ícones 6× nos quatro fundos
  3  lettering completo a 12× (quatro fundos) e 24× (duas metades, preto e xadrez)
  4  letras brancas isoladas, contorno e fumaça isolados, máscaras antes × depois, nova composição × anexo, mapas
O retoque aparece em resolução nativa (6×) amostrado pelo registro; nas linhas 1× usa a média 6×6 na grade 128.
  build/venv/bin/python folha_podre_lettering_anexo24_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, rgba, FS  # noqa: E402

D = C / "podre_lettering_anexo24_03dez"; K = 8
ANEXO = IF / "referencias_mike/ORN149_ref_lettering_anexo24_03dez.png"
ATUAL = C / "podre_lettering_anexo23_03dez/ORN149_ornament_anexo23.png"; NOVA = D / "ORN149_ornament_anexo24.png"
JP, EN = B / "jp/image_ornament__ORN149.gim.png", B / "en/image_ornament__ORN149.gim.png"
COL = ["JP original", "EN (ROTTEN)", "PT atual", "retoque do Mike (anexo 24)", "PT reposicionado"]
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
LET12, MEIA1, MEIA2, CAM = (44, 0, 128, 72), (44, 0, 92, 48), (80, 18, 128, 70), (44, 0, 128, 72)
CORES = {"P": (0, 255, 255), "O": (255, 255, 0), "D": (0, 255, 0), "R": (255, 0, 255), "E": (0, 140, 255)}
med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); RG = med["registro_anexo"]
SX, SY, TX, TY = RG["sx"], RG["sy"], RG["tx"], RG["ty"]
AN = np.array(Image.open(ANEXO).convert("RGB")).astype(float); HA, WA = AN.shape[:2]
L = np.load(D / "letras_8x.npz")


def fundo_arr(h, w, fundo, esc):
    if fundo == "xadrez":
        yy, xx = np.mgrid[:h, :w]; q = max(4, min(8, esc * 2))
        return np.where(((yy // q) + (xx // q)) % 2, 196, 232)[..., None].repeat(3, -1).astype(float)
    return np.broadcast_to(np.array(fundo, float), (h, w, 3)).copy()


def retoque(caixa, esc, fundo="xadrez", grade=True):
    x0, y0, x1, y1 = caixa; j = np.arange((x1 - x0) * esc); i = np.arange((y1 - y0) * esc)
    x = x0 + (j + 0.5) / esc - 0.5; y = y0 + (i + 0.5) / esc - 0.5
    u = np.floor((x + 0.5) * SX + TX).astype(int); v = np.floor((y + 0.5) * SY + TY).astype(int)
    ok = ((u >= 0) & (u < WA))[None, :] & ((v >= 0) & (v < HA))[:, None]
    o = np.where(ok[..., None], AN[np.clip(v, 0, HA - 1)[:, None], np.clip(u, 0, WA - 1)[None, :]], fundo_arr(len(i), len(j), fundo, esc))
    if grade and esc >= 12:
        o[::esc] *= 0.86; o[:, ::esc] *= 0.86
    return Image.fromarray(np.clip(np.round(o), 0, 255).astype(np.uint8))


def linha(caixa, esc, fv):
    ims = [cel(p, esc, caixa, fundo=fv) for p in (JP, EN, ATUAL)] + [retoque(caixa, esc, fv), cel(NOVA, esc, caixa, fundo=fv)]
    return ims


def quatro(ims):
    w = sum(i.width for i in ims) + 6 * 3; o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def borda(m, it=1):
    return m & ~ndi.binary_erosion(m, iterations=it)


def mascaras(caixa, esc=8, so_antes=False):
    """8×: antes em cinza (preenchido), depois em branco translúcido com contorno na cor da letra"""
    x0, y0, x1, y1 = caixa; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K)); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3))
    for k in "PODRE":
        o[L[f"antes_{k}"][s]] = (110, 110, 110)
    if so_antes:
        for k in "PODRE":
            o[ndi.binary_dilation(borda(L[f"antes_{k}"][s]), iterations=1)] = CORES[k]
        return Image.fromarray(o.clip(0, 255).astype(np.uint8))
    for k in "PODRE":
        n = L[f"novo_{k}"][s]; o[n] = o[n] * 0.4 + 150
    for k in "PODRE":
        o[ndi.binary_dilation(borda(L[f"novo_{k}"][s]), iterations=1)] = CORES[k]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8))


def sobre_anexo(caixa):
    """anexo nativo (6×) esmaecido + contornos: cinza = posição atual, cor = posição nova"""
    x0, y0, x1, y1 = caixa; u0, v0 = int(round(x0 * SX + TX)), int(round(y0 * SY + TY))
    u1, v1 = min(WA, int(round(x1 * SX + TX))), min(HA, int(round(y1 * SY + TY)))
    o = np.zeros((int(round(y1 * SY + TY)) - v0, int(round(x1 * SX + TX)) - u0, 3)); vv0 = max(0, v0)
    o[vv0 - v0:v1 - v0, :u1 - u0] = AN[vv0:v1, u0:u1] * 0.55
    for pref, cor in (("antes", None), ("novo", 1)):
        for k in "PODRE":
            b = borda(L[f"{pref}_{k}"], 2); ys, xs = np.nonzero(b)
            u = ((xs + 0.5) / K) * SX - 0.5 + TX - u0; v = ((ys + 0.5) / K) * SY - 0.5 + TY - v0
            ok = (u >= 0) & (u < o.shape[1]) & (v >= 0) & (v < o.shape[0])
            o[v[ok].astype(int), u[ok].astype(int)] = (150, 150, 150) if cor is None else CORES[k]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8))


def vermelho_anexo(caixa, esc):
    im = np.array(retoque(caixa, esc, (0, 0, 0), grade=False)).astype(float); r = np.clip(im[..., 0] - im[..., 1], 0, 255)
    o = np.zeros_like(im); o[..., 0] = r * 239 / 255; return Image.fromarray(o.astype(np.uint8))


def branco_anexo(caixa, esc):
    im = np.array(retoque(caixa, esc, (0, 0, 0), grade=False)).astype(float); w = np.clip((im[..., 1] - 60) / 170, 0, 1) * ((im[..., 0] - im[..., 1]) < 60)
    return Image.fromarray((np.dstack([w] * 3) * 255).astype(np.uint8))


def tabela():
    """imagem com as tabelas de transformações e de espaçamentos"""
    rel, tot, ap = med["medida_relativa_a_candidata_anexo23"], med["medida_a_partir_das_mascaras_aprovadas"], med["aplicado_sobre_as_mascaras_aprovadas"]
    linhas = ["1) o que o retoque mudou em relação à candidata do anexo 23 (medida no anexo 24):",
              "letra   dx (px)  dy (px)   ângulo   escala livre (conf.)", "-----   -------  -------   ------   --------------------"]
    for k in "PODRE":
        m = rel[k]; linhas.append(f"{k:<5}   {m['dx']:+7.3f}  {m['dy']:+7.3f}  {m['theta']:+6.2f}°   {m['escala_livre']['escala']:.3f}")
    linhas += ["", "2) transformação APLICADA, a partir das máscaras 8× aprovadas (candidata cc4b2865…, antes do anexo 23) — uma única reamostragem:",
               "letra  modo                                   dx (px)  dy (px)  ângulo   (medido)", "-----  -------------------------------------  -------  -------  -------  --------"]
    for k in "PODRE":
        a, m = ap[k], tot[k]
        linhas.append(f"{k:<5}  {a['modo']:<37}  {a['dx']:+7.3f}  {a['dy']:+7.3f}  {a['theta']:+6.2f}°"
                      + (f"   ({m['dx']:+.3f} / {m['dy']:+.3f} / {m['theta']:+.2f}°)" if a["modo"] != "rotação + translação (1 reamostragem)" else "") + f"   escala livre {m['escala_livre']['escala']:.3f}")
    linhas += ["", "ângulo > 0 = anti-horário na tela; em torno do centroide da letra; escala aplicada = 1,000 (rígido; a escala livre ≈0,97 vale para todas, inclusive o P)", "",
               "espaçamento (menor distância entre máscaras / folga horizontal mín. / mediana), px:   aprovadas (cc4b) | anexo 23 | NOVO"]
    E = med["espacos"]
    for par in E["novo"]:
        t = []
        for q in ("aprovadas_cc4b", "antes", "novo"):
            a = E[q][par]; fa = a["folga_horizontal_px"] or {}
            t.append(f"{a['menor_distancia_px']:4.2f} / {fa.get('min', float('nan')):4.2f} / {fa.get('mediana', float('nan')):4.2f}")
        linhas.append(f"  {par}:  " + "   |   ".join(t))
    G = med["geometria"]
    linhas += ["", "centro (y, x) e eixo principal (°):   aprovadas (cc4b) | anexo 23 | NOVO        área 8× (cc4b → novo)"]
    for k in "PODRE":
        t = [f"({G[q][k]['centro'][0]:5.2f}, {G[q][k]['centro'][1]:6.2f}) {G[q][k]['eixo_principal_graus']:5.1f}°" for q in ("aprovadas_cc4b", "antes", "novo")]
        linhas.append(f"  {k}: " + "  |  ".join(t) + f"    {med['area_8x'][k][0]} → {med['area_8x'][k][2]}")
    from PIL import ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
    im = Image.new("RGB", (1500, 22 * len(linhas) + 16), (30, 30, 30)); d = ImageDraw.Draw(im)
    for i, t in enumerate(linhas):
        d.text((10, 8 + 22 * i), t.replace(".", ",").replace("cc4b2865…", "cc4b2865...").replace("...", "…"), font=f, fill=(235, 235, 235))
    return im


def main():
    m = med; e0, e1 = m["espacos"]["antes"], m["espacos"]["novo"]; fx = lambda v: f"{v:.2f}".replace(".", ",")
    nota = [f"Base = PT atual = candidata do anexo 23 (sha256 e93fae7e…). Anexo 24 registrado a ≈6× (rms {fx(m['registro_anexo']['rms_vermelhidao'])}). Só as letras se movem (máscaras 8× aprovadas, uma reamostragem);",
            "Mudança pedida no anexo 24 (rel. à candidata do anexo 23): " + "  ".join(
                f"{k}: {m['medida_relativa_a_candidata_anexo23'][k]['dx']:+.2f} / {m['medida_relativa_a_candidata_anexo23'][k]['dy']:+.2f} px, {m['medida_relativa_a_candidata_anexo23'][k]['theta']:+.1f}°".replace(".", ",") for k in "PODRE")
            + "  (aplicada a partir das máscaras aprovadas; tabela na folha 6)",
            "Menor distância entre letras (cand. anexo 23 → novo): " + ", ".join(f"{p} {fx(e0[p]['menor_distancia_px'])}→{fx(e1[p]['menor_distancia_px'])}" for p in e0) +
            f" px.  px alterados {m['px_alterados']}; fora da região idêntica; pé do P, fumaça do P, personagem, caveira e junção intactos."]
    ic1 = [quatro([cel(p, 1, fundo=fv) for fv in FUNDOS.values()]) for p in (JP, EN, ATUAL)]
    ic1 += [quatro([cel(D / "anexo24_na_grade_128.png", 1, fundo=fv) for fv in FUNDOS.values()]), quatro([cel(NOVA, 1, fundo=fv) for fv in FUNDOS.values()])]
    lin = [("1×\nxadrez / preto /\nbranco / cinza", ic1)] + [(f"3× {n}", linha((0, 0, 128, 128), 3, fv)) for n, fv in FUNDOS.items()]
    folha(COL, lin, "ORN149 PODRE — disposição das letras pelo anexo 24 (03/12) — candidata, não formalizada", D / "ORN149_PODRE_anexo24_1_icones_03dez.png", nota)
    folha(COL, [(f"6× {n}", linha((0, 0, 128, 128), 6, fv)) for n, fv in FUNDOS.items()], "ORN149 PODRE — anexo 24 — 6×",
          D / "ORN149_PODRE_anexo24_2_6x_03dez.png", nota)
    lin = [(f"lettering 12× {n}\ny 0–71, x 44–127", linha(LET12, 12, fv)) for n, fv in FUNDOS.items()]
    folha(COL, lin, "ORN149 PODRE — anexo 24: lettering completo a 12×", D / "ORN149_PODRE_anexo24_3_lettering_12x_03dez.png", nota)
    lin = [(f"24× {n}\nP–O–D\ny 0–47, x 44–91", linha(MEIA1, 24, fv)) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [(f"24× {n}\nD–R–E\ny 18–69, x 80–127", linha(MEIA2, 24, fv)) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    folha(COL, lin, "ORN149 PODRE — anexo 24: lettering a 24× (duas metades)", D / "ORN149_PODRE_anexo24_4_lettering_24x_03dez.png", nota)
    preto = (0, 0, 0); c4 = lambda p: cel(p, 6, CAM, fundo=preto, grade=False)
    diff_l = np.abs(rgba(D / "lettering_novo.png")[..., 3] - rgba(D / "lettering_antes.png")[..., 3])
    dimg = np.zeros((128, 128, 4)); dimg[..., 0] = 255; dimg[..., 1] = 150; dimg[..., 3] = diff_l
    col = ["PT atual", "PT reposicionado", "retoque do Mike", "diferença / referência"]
    lin = [("letras brancas\nisoladas (6×)", [c4(D / "lettering_antes.png"), c4(D / "lettering_novo.png"), branco_anexo(CAM, 6), cel(dimg, 6, CAM, fundo=preto, grade=False)]),
           ("contorno vermelho\ne fumaça isolados\n(6×, sobre preto)", [c4(D / "contorno_fumaca_antes.png"), c4(D / "contorno_fumaca_novo.png"), vermelho_anexo(CAM, 6), c4(NOVA)]),
           ("máscaras 8×\ncol. 1: atual\ncol. 2: cinza = atual,\nclaro + contorno = novo", [mascaras(CAM, so_antes=True), mascaras(CAM), sobre_anexo(CAM), retoque(CAM, 8, preto, grade=False)]),
           ("mapas (6×)\npx alterados (laranja) /\nregião aplicada (branco)", [c4(ATUAL), c4(D / "px_alterados.png"), c4(D / "anexo24_na_grade_128.png"), c4(D / "mascara_regiao.png")])]
    folha(col, lin, "ORN149 PODRE — anexo 24: letras e efeitos isolados, sobreposições e mapas (y 0–71, x 44–127)", D / "ORN149_PODRE_anexo24_5_camadas_03dez.png",
          nota[:1] + ["Linha 1: retoque = brancura do anexo (inclui os traços grosseiros do Paint, que não entram no desenho); diferença = cobertura branca que mudou.",
                      "Linha 2: retoque = aproximação da camada vermelha (R − G); referência = PT reposicionado inteiro.",
                      "Linha 3, col. 3: anexo nativo (≈6×) com os contornos das máscaras: cinza = posição atual, cor = posição nova (P ciano, O amarelo, D verde, R magenta, E azul)."])
    folha(["medidas"], [("transformações\ne espaçamentos", [tabela()])], "ORN149 PODRE — anexo 24: tabela por letra",
          D / "ORN149_PODRE_anexo24_6_tabela_03dez.png", [])
    for n in ("1_icones", "2_6x", "3_lettering_12x", "4_lettering_24x", "5_camadas", "6_tabela"):
        q = D / f"ORN149_PODRE_anexo24_{n}_03dez.png"; q.chmod(0o444); dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)


if __name__ == "__main__":
    main()
