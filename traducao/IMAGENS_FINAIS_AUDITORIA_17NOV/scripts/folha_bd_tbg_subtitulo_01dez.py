#!/usr/bin/env python3
"""Folha do subtítulo do bd_tbg (D2), 01/12: JP × PT atual × PT corrigida.
 1) textura inteira 1× e logotipo 3×;  2) subtítulo 10× (e 20× no início/fim);  3) medições (tamanho, posição, espessura, cor);
 4) destaque: na PT atual, em vermelho, os restos do romaji JP (sujeira) e pixels soltos; na corrigida, o mapa do que mudou vs JP
    (vermelho = limpo para o branco, verde = texto PT novo, cinza = intacto).
Medidas e folha: recusa sobrescrever.  build/venv/bin/python folha_bd_tbg_subtitulo_01dez.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bd_tbg_subtitulo_01dez as B  # noqa: E402

IF = B.IF; F = IF / "folhas"; SAI = F / "D2_bd_tbg_subtitulo_JP_PTatual_PTcorrigida_01dez.png"
MED = IF / "candidatas/d2/medidas_bd_tbg_subtitulo_comparacao_01dez.json"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
K8 = np.ones((3, 3), bool)


def ler(p):
    return np.array(Image.open(p).convert("RGBA"))


def runs(v):
    out = []; i = 0
    while i < len(v):
        if v[i]:
            k = i
            while k < len(v) and v[k]:
                k += 1
            out.append((i, k)); i = k
        else:
            i += 1
    return out


def medir(a, texto, quad):
    """texto/quad: máscaras booleanas. c = cobertura de tinta pela queda do verde (núcleo JP G = 100 → c = 1)"""
    c = np.clip((255 - a[..., 1].astype(float)) / 155, 0, 1)
    ct = np.where(texto, c, 0)
    ys, xs = np.where(ct > 0.1)
    rows = ct.sum(1); faixa_x = [y for y in range(ys.min(), ys.max() + 1) if rows[y] > 0.35 * rows.max()]
    xh0, xh1 = min(faixa_x), max(faixa_x)
    solid = ct >= 0.5; ysol = np.where(solid.any(1))[0]
    asc = int(ysol.min()); desc = int(ysol.max())
    # espessura: traços verticais (corridas horizontais curtas na faixa da altura-x) e horizontais (corridas verticais curtas)
    hv = [ct[y, i:k].sum() for y in range(xh0, xh1 + 1) for i, k in runs(ct[y] > 0.1) if k - i <= 4]
    vh = [ct[i:k, x].sum() for x in range(xs.min(), xs.max() + 1) for i, k in runs(ct[:, x] > 0.1) if k - i <= 3 and i >= xh0 - 1]
    cq = np.where(quad, c, 0); yq, xq = np.where(cq >= 0.5)
    nucleo = a[texto & (c >= 0.9)][:, :3]
    return dict(quadrado=dict(x=[int(xq.min()), int(xq.max())], y=[int(yq.min()), int(yq.max())], lado_px=[int(xq.max() - xq.min() + 1), int(yq.max() - yq.min() + 1)]),
                texto_x=[int(xs.min()), int(xs.max())], largura_px=int(xs.max() - xs.min() + 1),
                topo_ascendentes_y=asc, altura_x_linhas=[xh0, xh1], altura_x_px=xh1 - xh0 + 1, linha_de_base_y=xh1,
                ascendente_px=xh1 - asc + 1, proporcao_altura_x_ascendente=round((xh1 - xh0 + 1) / (xh1 - asc + 1), 2),
                fundo_descendentes_y=desc, espessura_traco_vertical_px=round(float(np.median(hv)), 2), espessura_traco_horizontal_px=round(float(np.median(vh)), 2),
                tinta_total=round(float(ct.sum()), 1), px_solidos_c90=int((texto & (c >= 0.9)).sum()),
                cor_nucleo=[int(v) for v in np.median(nucleo, 0)] if len(nucleo) else None,
                vao_quadrado_texto_px=int(xs.min() - xq.max() - 1))


def soltos(a, zona):
    nw = (a[..., :3] != 255).any(-1) & zona
    lab, n = ndi.label(nw, K8); tam = ndi.sum(nw, lab, range(1, n + 1))
    return np.isin(lab, [i + 1 for i, t in enumerate(tam) if t <= 2])


def amp(x, k):
    return np.array(Image.fromarray(x).resize((x.shape[1] * k, x.shape[0] * k), Image.NEAREST))


def rot(img, t):
    h = 26; out = np.full((img.shape[0] + h, max(img.shape[1], 10), 3), 255, np.uint8); out[h:, :img.shape[1]] = img[..., :3]
    im = Image.fromarray(out); ImageDraw.Draw(im).text((2, 4), t, fill=(0, 0, 0), font=FT); return np.array(im)


def col(rows, gap=14):
    W = max(r.shape[1] for r in rows); o = []
    for r in rows:
        z = np.full((r.shape[0], W, 3), 255, np.uint8); z[:, :r.shape[1]] = r; o += [z, np.full((gap, W, 3), 255, np.uint8)]
    return np.vstack(o[:-1])


def lin(imgs, gap=16):
    H = max(i.shape[0] for i in imgs); o = []
    for i in imgs:
        z = np.full((H, i.shape[1], 3), 255, np.uint8); z[:i.shape[0]] = i; o += [z, np.full((H, gap, 3), 255, np.uint8)]
    return np.hstack(o[:-1])


def main():
    assert not SAI.exists() and not MED.exists()
    j, p, n = ler(B.JP), ler(B.ATUAL), ler(B.SAI)
    romaji, calig = B.mascaras_jp(j); prot = ndi.binary_dilation(calig, K8)
    zona = np.zeros(romaji.shape, bool); zona[B.FAIXA] = True; zona &= ~prot
    # ■: JP / corrigida = componente do ■ do JP; PT atual = o seu ■ (x 215–223, y 95–103)
    qj = np.zeros_like(zona); qj[B.QUAD] = True
    qp = np.zeros_like(zona); qp[95:104, 215:224] = True
    nwj = (j[..., :3] != 255).any(-1); nwp = (p[..., :3] != 255).any(-1); nwn = (n[..., :3] != 255).any(-1)
    restos = zona & nwj & (p == j).all(-1) & nwp & ~qp                     # pixels do romaji JP que ficaram iguais na PT atual
    texto_j = zona & nwj & ~qj
    texto_p = zona & nwp & ~qp & ~restos
    texto_n = zona & nwn & ~qj
    sj, sp, sn = soltos(j, zona & ~qj), soltos(p, zona & ~qp), soltos(n, zona & ~qj)
    med = {"JP": medir(j, texto_j, qj), "PT atual": medir(p, texto_p, qp), "PT corrigida": medir(n, texto_n, qj)}
    med["restos_romaji_JP_na_PT_atual_px"] = int(restos.sum()); med["restos_romaji_JP_na_corrigida_px"] = int((zona & nwj & (n == j).all(-1) & nwn & ~qj & ~(B.texto(j.shape[:2]) > 0)).sum())   # (texto PT novo que coincide com a cor do JP não é resto)
    med["pixels_soltos_1_2px"] = {"JP": int(sj.sum()), "PT atual": int(sp.sum()), "PT corrigida": int(sn.sum())}
    mud = (n != j).any(-1); limpo = mud & ~(B.texto(j.shape[:2]) > 0) & nwj
    med["corrigida_vs_JP"] = dict(px_alterados=int(mud.sum()), px_limpos_para_branco=int(limpo.sum()), px_texto_pt=int((mud & ~limpo).sum()), fora_da_faixa=int((mud & ~zona & ~qj).sum()))
    MED.write_text(json.dumps(med, ensure_ascii=False, indent=1)); MED.chmod(0o444)

    V = [("JP original", j), ("PT atual (F14)", p), ("PT corrigida", n)]
    rows = [np.array(Image.new("RGB", (10, 10), "white"))]
    rows = [rot(lin([x[..., :3] for _, x in V]), "1) textura inteira 512×272, 1× — JP | PT atual | PT corrigida")]
    lg = (slice(20, 150), slice(110, 370))
    for nm, x in V:
        rows.append(rot(amp(x[lg][..., :3], 3), f"{nm} — logotipo (x 110–369, y 20–149), 3×"))
    sb = (slice(90, 110), slice(208, 358))
    for nm, x in V:
        rows.append(rot(amp(x[sb][..., :3], 10), f"2) {nm} — subtítulo (x 208–357, y 90–109), 10×"))
    for nm, x in V:
        rows.append(rot(lin([amp(x[92:108, 212:262][..., :3], 20), np.full((320, 6, 3), 90, np.uint8), amp(x[92:108, 306:356][..., :3], 20)], gap=60), f"{nm} — início (x 212–261) | fim (x 306–355) do subtítulo, 20× — dois recortes separados"))
    # 4) destaques
    def destaque(x, m, cor):
        z = x[..., :3].copy(); z[m] = cor; return z
    rows.append(rot(amp(destaque(p, restos | sp, (230, 0, 0))[sb], 10), f"4) PT atual — vermelho: {int(restos.sum())} px de restos do romaji JP + {int(sp.sum())} px soltos (1–2 px) — somem na corrigida"))
    mapa = np.full(j.shape[:3], 205, np.uint8)[..., :3]; mapa[nwj & ~mud] = (150, 150, 150); mapa[mud & ~limpo] = (0, 170, 0); mapa[limpo] = (230, 0, 0)
    mapa[~nwj & ~mud] = 255
    rows.append(rot(amp(mapa[sb], 10), "4) PT corrigida × JP — vermelho: limpo para o branco do fundo; verde: texto PT novo; cinza: pixels do JP intactos (logotipo, ■)"))
    t = ["3) Medições (c = cobertura de tinta pela queda do verde; núcleo do JP 255,100,169 → c = 1):"]
    for nm in ("JP", "PT atual", "PT corrigida"):
        m = med[nm]
        t.append(f"  {nm}: ■ x {m['quadrado']['x'][0]}–{m['quadrado']['x'][1]}, y {m['quadrado']['y'][0]}–{m['quadrado']['y'][1]} ({m['quadrado']['lado_px'][0]}×{m['quadrado']['lado_px'][1]} px) · vão ■→texto {m['vao_quadrado_texto_px']} px · "
                 f"texto x {m['texto_x'][0]}–{m['texto_x'][1]} ({m['largura_px']} px) · topo ascend. y {m['topo_ascendentes_y']} · altura-x {m['altura_x_px']} px (y {m['altura_x_linhas'][0]}–{m['altura_x_linhas'][1]}) · "
                 f"base y {m['linha_de_base_y']} · ascendente {m['ascendente_px']} px (x/asc {m['proporcao_altura_x_ascendente']})")
        t.append(f"        traço vertical {m['espessura_traco_vertical_px']} px · horizontal {m['espessura_traco_horizontal_px']} px · tinta total {m['tinta_total']} · px sólidos {m['px_solidos_c90']} · núcleo {m['cor_nucleo']} · descendentes até y {m['fundo_descendentes_y']}")
    t += [f"  Restos do romaji JP: PT atual {med['restos_romaji_JP_na_PT_atual_px']} px, corrigida {med['restos_romaji_JP_na_corrigida_px']}. Pixels soltos (1–2 px) na faixa: JP {med['pixels_soltos_1_2px']['JP']}, "
          f"PT atual {med['pixels_soltos_1_2px']['PT atual']}, corrigida {med['pixels_soltos_1_2px']['PT corrigida']}.",
          f"  Corrigida × JP: {med['corrigida_vs_JP']['px_alterados']} px alterados ({med['corrigida_vs_JP']['px_limpos_para_branco']} limpos, {med['corrigida_vs_JP']['px_texto_pt']} de texto PT); fora da faixa do subtítulo: "
          f"{med['corrigida_vs_JP']['fora_da_faixa']}. Logotipo rosa e ■: byte a byte o JP.",
          "  Fonte: Jost (geométrica estilo Futura, OFL), corpo 10,75 px, peso 525 — parâmetros AJUSTADOS ao próprio romaji do JP (\"kise kae block kuzushi\"); cor = mistura linear",
          "  branco → núcleo do JP pela cobertura (o antisserrilhado do JP segue essa reta, desvio ≤ 1,9). A largura maior vem só do texto PT (25 caracteres contra 22)."]
    im = Image.new("RGB", (1500, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.insert(len(V) * 3 + 1, np.array(im))
    tit = Image.new("RGB", (1500, 34), "white"); ImageDraw.Draw(tit).text((4, 4), "D2 bd_tbg — subtítulo do quebra-blocos: JP × PT atual × PT corrigida (01/12; candidata, não formalizada)", fill=(0, 0, 0), font=FB)
    Image.fromarray(col([np.array(tit)] + rows)).save(SAI); SAI.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False, indent=1)); print(SAI)


if __name__ == "__main__":
    main()
