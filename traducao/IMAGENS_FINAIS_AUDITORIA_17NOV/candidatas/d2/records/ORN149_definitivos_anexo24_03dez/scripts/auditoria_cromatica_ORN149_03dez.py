#!/usr/bin/env python3
"""ORN149 — auditoria cromática do vermelho: JP × EN × PT atual (E reposicionado, 9d5f15b5…) × PT com o tom corrigido (candidata
experimental podre_vermelho_03dez). SÓ LEITURA dos PNGs; grava auditoria_cromatica.json e a folha J na pasta da candidata.
Regiões equivalentes nos PNGs originais 128×128 (não nas folhas); estatística em pré-multiplicado e em cor reta (α > 8); fundos iguais.
  build/venv/bin/python auditoria_cromatica_ORN149_03dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_letras_cabinhos_02dez as LCB  # noqa: E402
import podre_derivados_final_02dez as DF  # noqa: E402
from folha_podre_derivados_definitivos_02dez import cel, folha, FS  # noqa: E402

REC = DF.REC; B = DF.B; D = REC / "podre_vermelho_03dez"
V = {"JP": B / "jp/image_ornament__ORN149.gim.png", "EN": B / "en/image_ornament__ORN149.gim.png",
     "PT atual": REC / "podre_E_posicao_03dez/ORN149_ornament_E_posicao.png", "PT corrigido": D / "ORN149_ornament_vermelho.png"}
CENTRO = (66.4, 63.7)


def ld(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def hsv(rgb):
    r, g, b = [rgb[..., i] / 255 for i in range(3)]; mx = np.maximum.reduce([r, g, b]); mn = np.minimum.reduce([r, g, b]); c = mx - mn
    h = np.where(c == 0, 0, np.where(mx == r, ((g - b) / np.maximum(c, 1e-9)) % 6, np.where(mx == g, (b - r) / np.maximum(c, 1e-9) + 2, (r - g) / np.maximum(c, 1e-9) + 4))) * 60
    return np.where(h > 180, h - 360, h), np.where(mx > 0, c / np.maximum(mx, 1e-9), 0), mx


def lab(rgb):
    c = np.asarray(rgb, float) / 255; c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]); xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def regioes(I, pers, cranH):
    jp, en, pt = I["JP"], I["EN"], I["PT atual"]
    cl = np.array(Image.open(REC / "podre_E_posicao_03dez/lettering_E_posicao.png").convert("RGBA"))[..., 3] / 255
    hh = np.array(Image.open(REC / "podre_E_posicao_03dez/contorno_fumaca_E_posicao.png").convert("RGBA"))[..., 3] / 255
    zJE = np.abs(pm(jp) - pm(en)).max(-1) > 20
    L = ndi.binary_dilation(zJE, iterations=2) | ndi.binary_dilation((cl > 0.05) | (hh > 0.02), iterations=2)
    Y, X = np.mgrid[:128, :128]; r = np.hypot(Y - CENTRO[0], X - CENTRO[1]); anel = lambda m, b: ndi.binary_dilation(m, iterations=b) & ~m
    livre = ~L & ~pers & ~cranH
    R = {"brilho central (r < 36)": (r < 36) & livre, "traços do vórtice (36 ≤ r < 54)": (r >= 36) & (r < 54) & livre,
         "extremidades do vórtice (r ≥ 54)": (r >= 54) & livre, "auréola da personagem (anel 1–3 px)": anel(pers, 3) & ~L & ~cranH,
         "olhos e sorriso": pers & (Y < 52) & (X < 55) & (en[..., 0] > 150) & (en[..., 0] - en[..., 1] > 80),
         "personagem (corpo, não vermelho)": ndi.binary_erosion(pers, iterations=2) & ~((en[..., 0] > 150) & (en[..., 0] - en[..., 1] > 80)),
         "iluminação junto à caveira (anel 1–3 px; JP tem o kanji em cima)": anel(cranH, 3) & ~pers & ~ndi.binary_dilation((cl > 0.05) | (hh > 0.02), iterations=1),
         "iluminação da mão (anel 1–3 px, y 52–80, x 70–100)": anel(pers, 3) & (Y >= 52) & (Y <= 80) & (X >= 70) & (X <= 100) & ~ndi.binary_dilation((cl > 0.05) | (hh > 0.02), iterations=1) & ~cranH}
    # bordas e fumaça das letras: máscaras próprias de cada versão (formas diferentes) → comparação de distribuição
    zonas = {"JP": ndi.binary_dilation(zJE, iterations=3), "EN": ndi.binary_dilation(zJE, iterations=3)}
    zonas["PT atual"] = zonas["PT corrigido"] = ndi.binary_dilation((cl > 0.05) | (hh > 0.02), iterations=2)
    let = {}
    for n, a in I.items():
        branco = (a[..., 3] == 255) & (a[..., 1:3].min(-1) >= 230) & zonas[n] & ~cranH
        dist = ndi.distance_transform_edt(~branco); verm = (a[..., 0] - a[..., 1:3].max(-1)) > 60
        let[n] = {"borda vermelha das letras (≤ 1,5 px)": verm & (dist <= 1.5) & zonas[n] & ~pers & ~cranH,
                  "cabinhos de fumaça / transição (1,5–6 px)": verm & (dist > 1.5) & (dist <= 6) & zonas[n] & ~pers & ~cranH}
    return R, let, r


def stats(a, mk):
    p = pm(a)[mk]; al = a[mk, 3]; vis = al > 8; rgb = a[mk][vis, :3]; w = al[vis] / 255
    if not mk.any():
        return None
    h, s, v = hsv(rgb); med = np.median(rgb, 0) if vis.any() else np.zeros(3)
    bandas = {}
    for lo, hi in ((1, 32), (32, 96), (96, 192), (192, 255), (255, 256)):
        q = (al >= lo) & (al < hi)
        if q.any():
            bandas[f"{lo}-{hi - 1}"] = dict(n=int(q.sum()), reto_mediano=np.median(a[mk][q][:, :3], 0).round(1).tolist())
    return dict(n=int(mk.sum()), alfa_medio=round(float(al.mean()), 1), transparentes=int((al == 0).sum()),
                histograma_alfa=np.histogram(al, bins=[0, 1, 32, 96, 160, 224, 255, 256])[0].tolist(),
                premult_medio=p[:, :3].mean(0).round(1).tolist(), reto_mediano=med.round(1).tolist(),
                HSV_ponderado=dict(H=round(float((h * w).sum() / w.sum()), 1), S=round(float((s * w).sum() / w.sum()), 3), V=round(float((v * w).sum() / w.sum()), 3)) if vis.any() else None,
                Lab_reto_mediano=lab(med).round(1).tolist(),
                sobre_preto=p[:, :3].mean(0).round(1).tolist(), sobre_branco=(p[:, :3] + 255 * (1 - p[:, 3:] / 255)).mean(0).round(1).tolist(),
                sobre_cinza_128=(p[:, :3] + 128 * (1 - p[:, 3:] / 255)).mean(0).round(1).tolist(),
                vermelho_forte_opaco=int(((a[mk, 0] > 180) & (a[mk, 1] < 60) & (a[mk, 3] == 255)).sum()),
                tons_distintos=int(len(np.unique(a[mk].reshape(-1, 4), axis=0))), reto_por_faixa_de_alfa=bandas)


def main():
    I = {n: ld(p) for n, p in V.items()}
    _, _, _, _, _, pers, cranH, _ = LCB.fundo_e_mascaras()
    R, let, r = regioes(I, pers, cranH)
    res = dict(versoes={n: str(p) for n, p in V.items()}, regioes={}, letras={})
    de = lambda a, b: round(float(np.linalg.norm(lab(a) - lab(b))), 2)
    for k, mk in R.items():
        e = {n: stats(a, mk) for n, a in I.items()}
        par = {f"{x}−EN": round(float(np.abs(pm(I[x]) - pm(I["EN"])).max(-1)[mk].mean()), 2) for x in ("JP", "PT atual", "PT corrigido")}
        dE = {f"ΔE76 {x}×EN (cor reta mediana)": de(e[x]["reto_mediano"], e["EN"]["reto_mediano"]) for x in ("JP", "PT atual", "PT corrigido")}
        res["regioes"][k] = dict(px=int(mk.sum()), por_versao=e, dif_media_px_a_px_premult=par, **dE)
    for k in next(iter(let.values())):
        e = {n: stats(I[n], let[n][k]) for n in I}
        res["letras"][k] = dict(por_versao=e, **{f"ΔE76 {x}×EN": de(e[x]["reto_mediano"], e["EN"]["reto_mediano"]) for x in ("JP", "PT atual", "PT corrigido")})
    # tons opacos de vermelho puro (fora das letras)
    livre = R["brilho central (r < 36)"] | R["traços do vórtice (36 ≤ r < 54)"] | R["extremidades do vórtice (r ≥ 54)"] | R["auréola da personagem (anel 1–3 px)"]
    res["vermelhos_opacos_mais_frequentes"] = {}
    for n, a in I.items():
        s = livre & (a[..., 3] == 255) & ((a[..., 0] - a[..., 1:3].max(-1)) > 150)
        v, c = np.unique(a[s][:, :3].astype(int), axis=0, return_counts=True); o = np.argsort(-c)[:5]
        res["vermelhos_opacos_mais_frequentes"][n] = [[v[i].tolist(), int(c[i])] for i in o]
    (D / "auditoria_cromatica.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    folha_J(I, R, let, res)
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "por_versao"} for k, v in res["regioes"].items()}, ensure_ascii=False, indent=1))


def amostras(I, R, let, res):
    """faixas de amostra: cada tom com RGB/RGBA/HSV (cor reta mediana; o quadrado mostra a cor sobre preto com o alfa mediano)"""
    itens = [("vermelho opaco do fundo", None), ("brilho central (r<36)", R["brilho central (r < 36)"]), ("traços do vórtice", R["traços do vórtice (36 ≤ r < 54)"]),
             ("extremidades", R["extremidades do vórtice (r ≥ 54)"]), ("auréola", R["auréola da personagem (anel 1–3 px)"]),
             ("olhos e sorriso", R["olhos e sorriso"]), ("borda das letras", "borda vermelha das letras (≤ 1,5 px)"), ("fumaça/transição", "cabinhos de fumaça / transição (1,5–6 px)")]
    out = {}
    for n, a in I.items():
        im = Image.new("RGB", (330, 60 * len(itens)), (70, 70, 70)); d = ImageDraw.Draw(im)
        for i, (rot, mk) in enumerate(itens):
            if mk is None:
                cor = res["vermelhos_opacos_mais_frequentes"][n][0][0] + [255]
            else:
                m = let[n][mk] if isinstance(mk, str) else mk; q = a[m]; q = q[q[..., 3] > 8]
                cor = np.median(q[:, :3], 0).round().astype(int).tolist() + [int(np.median(q[:, 3]))]
            h, s, v = hsv(np.array(cor[:3], float)[None])
            d.rectangle([4, 60 * i + 4, 54, 60 * i + 54], fill=tuple(int(round(c * cor[3] / 255)) for c in cor[:3]), outline=(200, 200, 200))
            d.rectangle([58, 60 * i + 4, 108, 60 * i + 54], fill=tuple(cor[:3]))
            d.text((114, 60 * i + 4), rot, font=FS, fill=(255, 230, 120))
            d.text((114, 60 * i + 21), f"RGBA {tuple(cor)}", font=FS, fill=(230, 230, 230))
            d.text((114, 60 * i + 38), f"HSV {float(h[0]):.1f}° {float(s[0]):.3f} {float(v[0]):.3f}", font=FS, fill=(230, 230, 230))
        out[n] = im
    return out


def folha_J(I, R, let, res):
    cols = list(I); ims = list(I.values())
    lin = [(f"ícone {e}×\nxadrez", [cel(a, e) for a in ims]) for e in (1, 3, 6)]
    for nome, f in (("preto", (0, 0, 0)), ("branco", (255, 255, 255)), ("cinza 128", (128, 128, 128))):
        lin.append((f"3× sobre {nome}", [cel(a, 3, fundo=f) for a in ims]))
    am = amostras(I, R, let, res); lin.append(("amostras\n(quadrado esq. = sobre\npreto com o alfa;\ndir. = cor reta)", [am[n] for n in cols]))
    lin.append(("brilho central 6×\ny 34–100, x 30–100\nsobre preto", [cel(a, 6, (30, 34, 100, 100), (0, 0, 0)) for a in ims]))
    lin.append(("contorno + fumaça 12×\nP–O, y 4–40, x 52–92", [cel(a, 12, (52, 4, 92, 40)) for a in ims]))
    lin.append(("traços do vórtice 12×\ny 84–124, x 84–124", [cel(a, 12, (84, 84, 124, 124)) for a in ims]))
    lin.append(("dissipação 24×\ny 100–124, x 104–127\nsobre branco", [cel(a, 24, (104, 100, 127, 124), (255, 255, 255)) for a in ims]))
    lin.append(("auréola e olhos 24×\ny 24–48, x 14–40", [cel(a, 24, (14, 24, 40, 48), (0, 0, 0)) for a in ims]))
    inten = lambda a: np.dstack([pm(a)[..., 0]] * 3 + [np.full((128, 128), 255.0)])
    alf = lambda a: np.dstack([a[..., 3]] * 3 + [np.full((128, 128), 255.0)])
    lin.append(("intensidade do vermelho\n(R pré-mult.) 3×", [cel(inten(a), 3) for a in ims]))
    lin.append(("alfa 3×\n(branco = opaco)", [cel(alf(a), 3) for a in ims]))
    rg = res["regioes"]; vt = rg["traços do vórtice (36 ≤ r < 54)"]["por_versao"]
    folha(cols, lin, "ORN149 PODRE — auditoria cromática do vermelho: JP × EN × PT atual × PT com o tom corrigido (candidata experimental)",
          D / "ORN149_PODRE_auditoria_cromatica_J_03dez.png",
          [f"Vermelho opaco mais frequente fora das letras — JP {res['vermelhos_opacos_mais_frequentes']['JP'][0]} · EN {res['vermelhos_opacos_mais_frequentes']['EN'][0]} · "
           f"PT atual {res['vermelhos_opacos_mais_frequentes']['PT atual'][0]} · PT corrigido {res['vermelhos_opacos_mais_frequentes']['PT corrigido'][0]}  ([R,G,B], px)",
           f"Traços do vórtice, cor reta mediana — JP {vt['JP']['reto_mediano']} · EN {vt['EN']['reto_mediano']} · PT atual {vt['PT atual']['reto_mediano']} · "
           f"PT corrigido {vt['PT corrigido']['reto_mediano']}; ΔE76 PT atual×EN {rg['traços do vórtice (36 ≤ r < 54)']['ΔE76 PT atual×EN (cor reta mediana)']} → "
           f"corrigido {rg['traços do vórtice (36 ≤ r < 54)']['ΔE76 PT corrigido×EN (cor reta mediana)']}",
           "Correção = só a cor reta do vermelho de fundo (alfa idêntico); personagem, caveira, letras, contorno e fumaça não mudam de estrutura."])


if __name__ == "__main__":
    main()
