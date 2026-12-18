#!/usr/bin/env python3
"""Auditoria do contorno colorido dos balões traduzidos (30/11, pedido do Mike) — SÓ LEITURA; não altera nada.
Universo: balões do manifesto 22NOV_u (D1 242, D2 81 + KIFK_0028TD) + os 9 reservados do D2 (baloes_reservados_29nov/final).

Onde o texto PT sai da forma do balão, o compositor desenha: letra preta → contorno branco (~3 px) → anel na cor da borda do
balão (D1 verde, D2 laranja) por baixo do balão. Procura-se, comparando com o JP original da mesma textura:
 1) INTERRUPÇÃO: pixel branco NOVO (branco no PT, não no JP) com vizinho (8-viz.) que não é branco, nem letra, nem anel/borda
    colorida — ou seja, o branco encosta direto em transparência ou em sombra cinza. Mesmo teste no JP: o que já existe no JP
    (mesma posição, mesma classe) é arte original e é descartado.
 2) COR INDEVIDA: pixel cromático (croma > 40, α > 60) com matiz a > 30° da cor da borda do balão JP e matiz que não existe no JP.
 3) ESPESSURA: nas colunas/linhas com interrupção, a largura do anel adjacente (0 = falha); medida de referência = mediana do
    anel no mesmo balão.
Saída: JSON + TSV em auditoria_contorno_baloes_30nov/ (recusa sobrescrever).
Uso: build/venv/bin/python auditar_contorno_baloes_30nov.py"""
import colorsys, json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path("/home/mike/Documentos/Oreimo"); IF = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
MAN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_u.tsv"; RES = IF / "candidatas/d2/baloes_reservados_29nov/final"
JP = {"1": [ROOT / "build/imagens/jp", ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/png/d1/jp"],
      "2": [ROOT / "build/imagens/disco2/jp"]}
OUT = IF / "auditoria_contorno_baloes_30nov"
K8 = np.ones((3, 3), bool)


def universo():
    u = []
    for l in MAN.read_text().splitlines()[1:]:
        c = l.split("\t")
        if c[3].startswith("image_tukkomi/") or c[1] == "KIFK_0028TD.gim":
            u.append((c[0], c[1].replace(".gim", ""), Path(c[5]), "manifesto 22NOV_u"))
    for p in sorted(RES.glob("*_v1.png")):
        u.append(("2", p.name.replace("_v1.png", ""), p, "reservado 29/11"))
    return u


def hue(a):
    rgb = a[..., :3] / 255.0; mx = rgb.max(-1); mn = rgb.min(-1); d = np.maximum(mx - mn, 1e-6)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h


def classes(a):
    croma = a[..., :3].max(-1) - a[..., :3].min(-1); al = a[..., 3]
    branco = (a[..., :3].min(-1) >= 225) & (al >= 40)           # inclui o branco translúcido do degradê dos balões
    letra = (al >= 236) & (croma < 30)          # acromático OPACO: letra e seu antisserrilhado sobre o branco, □ (a sombra é semitransparente)
    colorido = (croma >= 40) & (al >= 100)
    return branco, letra, colorido, croma


def cor_borda(j):
    _, _, col, croma = classes(j)
    m = col & (j[..., 3] >= 230) & (croma >= 120)
    return float(np.median(hue(j)[m])) if m.any() else None


def dist_h(h, h0):
    d = np.abs(h - h0) % 360; return np.minimum(d, 360 - d)


def auditar(d, nome, pt_path):
    jpp = next(q / f"image_tukkomi__{nome}.gim.png" for q in JP[d] if (q / f"image_tukkomi__{nome}.gim.png").exists())
    j = np.array(Image.open(jpp).convert("RGBA")).astype(int)
    p = np.array(Image.open(pt_path).convert("RGBA")).astype(int)
    assert j.shape == p.shape, (nome, j.shape, p.shape)
    h0 = cor_borda(j)
    bj, lj, cj, _ = classes(j); bp, lp, cp, crp = classes(p)
    hp = hue(p)
    anel_p = cp & (dist_h(hp, h0) <= 30) if h0 is not None else cp
    novo_branco = bp & ~bj
    # vizinhos 'ruins' do branco: nem branco, nem letra, nem anel/borda colorida
    K4 = ndi.generate_binary_structure(2, 1)
    def falhas(b, l, anel, a):
        # vizinho 4-conexo do branco que é SOMBRA ESCURA (acromática, média < 170, semitransparente) ou TRANSPARÊNCIA:
        # é onde o anel colorido deveria separar o branco do lado de fora (no JP: branco → anel → sombra)
        cr = a[..., :3].max(-1) - a[..., :3].min(-1)
        fora = (a[..., 3] < 40) | ((cr < 24) & (a[..., :3].mean(-1) < 170) & (a[..., 3] < 236))
        return fora & ndi.binary_dilation(b & (a[..., 3] >= 200), K4)
    anel_j = cj & (dist_h(hue(j), h0) <= 30) if h0 is not None else cj
    fp = falhas(bp, lp, anel_p, p)
    fj = falhas(bj, lj, anel_j, j)
    inter = fp & ~(fj & (np.abs(p - j).max(-1) <= 8))
    lab0, n0 = ndi.label(inter, K8); ok = np.zeros(n0 + 1, bool)   # só trechos que encostam no contorno colorido (até 2 px)
    ok[np.unique(lab0[inter & ndi.binary_dilation(anel_p, iterations=2)])] = True; ok[0] = False; inter = ok[lab0]
    # cor indevida
    if h0 is not None:
        hj_pres = np.zeros(36, bool); hj_pres[(hue(j)[cj] // 10).astype(int) % 36] = True
        viz = hj_pres | np.roll(hj_pres, 1) | np.roll(hj_pres, -1)
        indevida = cp & (crp > 40) & (p[..., 3] > 60) & (dist_h(hp, h0) > 30) & ~viz[(hp // 10).astype(int) % 36] \
            & (np.abs(p - j).max(-1) > 8)
    else:
        indevida = np.zeros_like(cp)
    # espessura do anel por componente de interrupção
    lab, n = ndi.label(inter, K8); comps = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        y0, y1, x0, x1 = max(ys.min() - 4, 0), ys.max() + 5, max(xs.min() - 4, 0), xs.max() + 5
        comps.append(dict(px=int(len(ys)), y=[int(ys.min()), int(ys.max())], x=[int(xs.min()), int(xs.max())],
                          anel_no_entorno=int(anel_p[y0:y1, x0:x1].sum()),
                          tipos=sorted({("transparente" if p[y, x, 3] < 64 else "sombra cinza" if crp[y, x] < 24 else
                                         "outra cor") for y, x in zip(ys, xs)})))
    return dict(disco=d, recurso=nome, png=str(pt_path), matiz_borda_jp=None if h0 is None else round(h0, 1),
                branco_novo_px=int(novo_branco.sum()), anel_px=int((anel_p & ~anel_j).sum()),
                interrupcoes=comps, cor_indevida_px=int(indevida.sum()),
                cor_indevida_pos=[[int(y), int(x)] for y, x in zip(*np.where(indevida))][:20])


def main():
    OUT.mkdir(exist_ok=True); js = OUT / "auditoria.json"; assert not js.exists(), js
    res = [dict(origem=o, **auditar(d, n, p)) for d, n, p, o in universo()]
    js.write_text(json.dumps(res, ensure_ascii=False, indent=1)); (OUT / "auditoria.json").chmod(0o444)
    linhas = ["disco\trecurso\torigem\tmatiz_borda\tbranco_novo_px\tinterrupcoes\tpx_interrupcao\tcor_indevida_px"]
    for r in res:
        linhas.append(f"{r['disco']}\t{r['recurso']}\t{r['origem']}\t{r['matiz_borda_jp']}\t{r['branco_novo_px']}\t"
                      f"{len(r['interrupcoes'])}\t{sum(c['px'] for c in r['interrupcoes'])}\t{r['cor_indevida_px']}")
    t = OUT / "auditoria.tsv"; t.write_text("\n".join(linhas) + "\n"); t.chmod(0o444)
    tot = lambda d: [r for r in res if r["disco"] == d]
    for d in ("1", "2"):
        rs = tot(d)
        print(f"D{d}: {len(rs)} balões; com texto fora do balão (branco novo > 0): {sum(r['branco_novo_px'] > 0 for r in rs)}; "
              f"com interrupção: {sum(bool(r['interrupcoes']) for r in rs)}; com cor indevida: {sum(r['cor_indevida_px'] > 0 for r in rs)}")
    for r in res:
        if r["interrupcoes"] or r["cor_indevida_px"]:
            print(r["disco"], r["recurso"], r["origem"], "| interrupções:",
                  [(c["px"], c["y"], c["x"], c["tipos"]) for c in r["interrupcoes"]], "| cor indevida:", r["cor_indevida_px"], r["cor_indevida_pos"][:5])


if __name__ == "__main__":
    main()
