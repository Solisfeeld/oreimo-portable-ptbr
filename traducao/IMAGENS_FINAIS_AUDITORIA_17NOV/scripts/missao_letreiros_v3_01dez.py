#!/usr/bin/env python3
"""Letreiros de missão — v3 (01/12, adendo do Mike): o critério do D2 também no D1. CANDIDATAS; nada formalizado; v1 e v2 preservadas.

D1 — palavra de baixo com as letras da PRÓPRIA linha inglesa do D1 (desenho, peso, largura, contraformas e antisserrilhado do inglês,
pixel a pixel, no tamanho original — "Fracassada!" cabe sem reduzir): S/u/c/s ("Success!"), F/a/i/r ("Failure!"), C/o/m/p/l/e/t
("Complete!"); "n" = "u" girado 180°, "d" = "p" girado 180°, "I" = "l" (os glifos que faltam no inglês). Espaçamento = vão do inglês
do D1 (inteiro, sem reamostrar). "!" = a do inglês de cada letreiro (1:1). "Missão" = a da v2/01/12 (Archivo, inalterada).
Posição vertical por letreiro (¼ px) para o brilho não ser cortado nas bordas além do JP (1 linha livre entre as linhas, como no JP);
brilho = imagens_texto.halo_jp com o deslocamento calibrado ao JP; borda transparente do JP.
D2 — inalterado (a v2 já usa as letras do inglês do D2): candidatas/missao_01dez_v2/d2.
Referência do Figma para o D1: amostra E (a mais próxima do inglês do D1; IoU 0,828 no trecho "Complet").
Saída: candidatas/missao_01dez_v3/d1/<rec>.png + medidas.json (0444). Recusa sobrescrever.
  build/venv/bin/python missao_letreiros_v3_01dez.py"""
import json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402
import missao_letreiros_v2_01dez as V  # noqa: E402

OUT = M.IF / "candidatas/missao_01dez_v3"; SS = M.SS
FONTE_EN_D1 = {"S": ("bd_mclear", 9), "u": ("bd_mlost", 61), "c": ("bd_mclear", 47), "e": ("bd_mcomp", 105), "s": ("bd_mclear", 101),
               "F": ("bd_mlost", 9), "a": ("bd_mlost", 23), "i": ("bd_mlost", 41), "l": ("bd_mcomp", 96), "r": ("bd_mlost", 80),
               "C": ("bd_mcomp", 11), "o": ("bd_mcomp", 31), "m": ("bd_mcomp", 49), "p": ("bd_mcomp", 77), "t": ("bd_mcomp", 123)}


def linha_en(rec):
    c = M.cob(M.jp_png("1", rec)); _, (b0, b1) = M.linhas(c); return M.corta(c, b0, b1)


def base_en(rec):
    cb = linha_en(rec); lab, n = ndi.label(cb > 0.5, np.ones((3, 3))); bs = []
    for i in range(1, n + 1):
        ys = np.where(lab == i)[0]
        if 15 <= ys.max() - ys.min() <= 24:
            bs.append(ys.max())
    return int(np.median(bs))


def glifo_en(ch):
    rec, x0 = FONTE_EN_D1[ch]; cb = linha_en(rec); lab, n = ndi.label(cb > 0.5, np.ones((3, 3)))
    cand = [i for i in range(1, n + 1) if np.where(lab == i)[1].min() == x0]
    i0 = max(cand, key=lambda i: (lab == i).sum())               # o componente principal (no 'i', a haste, não o pingo)
    xs0 = np.where(lab == i0)[1]; sel = lab == i0
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if i != i0 and len(ys) < 60 and xs.min() >= xs0.min() - 1 and xs.max() <= xs0.max() + 1:
            sel |= lab == i
    outros = (cb > 0.5) & ~sel
    dsel = cv2.distanceTransform((~sel).astype(np.uint8), cv2.DIST_L2, 5); dout = cv2.distanceTransform((~outros).astype(np.uint8), cv2.DIST_L2, 5)
    g = np.where((dsel <= 1.5) & (dsel < dout), cb, 0); ys, xs = np.where(g > 0)
    return g[ys.min():ys.max() + 1, xs.min():xs.max() + 1], int(ys.max() - base_en(rec))


def glifo_pt(ch):
    if ch in FONTE_EN_D1:
        return glifo_en(ch)
    if ch == "n":
        g, d = glifo_en("u"); return np.rot90(g, 2).copy(), d
    if ch == "d":
        g, _ = glifo_en("p"); return np.rot90(g, 2).copy(), 0
    if ch == "I":
        return glifo_en("l")
    raise KeyError(ch)


def palavra_1x(rec, texto, gap, base, W=256, H=88):
    """composição a 1× com os pixels do inglês (sem reamostrar): cada glifo à distância horizontal mínima `gap` (inteira) do anterior"""
    gl = [glifo_pt(ch) for ch in texto]
    ex, _ = M.exclamacao_en(M.jp_png("1", rec)); gl.append((ex, 0))
    out = np.zeros((H, W)); prev = None; x = M.X0
    for g, desc in gl:
        h, w = g.shape; y1 = base + desc; t = np.zeros((H, W + 40)); t[y1 - h + 1:y1 + 1, :w] = g
        b = t > 0.5
        if prev is not None:
            rd = np.array([np.where(r)[0].max() if r.any() else -999 for r in prev])
            le = np.array([np.where(r)[0].min() if r.any() else 999 for r in b])
            x = int((rd - le).max() + 1 + gap)
        t2 = np.zeros((H, W + 40)); t2[:, x:x + w] = t[:, :w]; out = np.maximum(out, t2[:, :W]); prev = t2[:, :W] > 0.5
    return out


def para_ss(c):
    return np.clip(np.repeat(np.repeat(c, SS, 0), SS, 1) * 255, 0, 255).astype(np.uint8)    # vizinho: a 1× volta idêntico


def main():
    assert not OUT.exists(), OUT
    p1 = V.P1["D1"]["parametros"]; M.D1["gap_missao"] = p1["missao"]["vao_param"]
    M.D1["missao"]["topo"] = 5; mis5 = M.missao("1"); jp = {rec: np.array(M.it.jp(rec + ".gim")) for rec, _ in M.RECS}
    cap = glifo_en("l")[0].shape[0]                               # altura do "l"/"I" do inglês
    meta = M.metas_en("1")
    # vão (inteiro) e deslocamento do brilho: os que deixam vão médio e perfil do brilho mais perto do inglês/JP (posição padrão)
    misc = np.roll(mis5, 3 * SS, 0); base0 = 80; res = {}
    for gap in (1, 2, 3):
        for dsl in np.arange(0, 1.51, 0.25):
            V.DESLOC["1"] = dsl; vs, ps = [], []
            for rec, txt in M.RECS:
                o = V.compor_d1(rec, np.maximum(misc, para_ss(palavra_1x(rec, txt, gap, base0))))
                c = M.cob(o); _, (b0, b1) = M.linhas(c); vs.append(M.medir(M.corta(c, b0, b1))["vao_medio"])
                ps.append(np.abs(V.perfil_alfa(o) - V.perfil_alfa(jp[rec])).mean())
            res[(gap, float(dsl))] = (abs(np.mean(vs) - meta["vao"]), float(np.mean(ps)), float(np.mean(vs)))
    gap = min((1, 2, 3), key=lambda g: res[(g, 0.0)][0])
    dsl = min(np.arange(0, 1.51, 0.25), key=lambda d: res[(gap, float(d))][1]); V.DESLOC["1"] = float(dsl)
    med = dict(D1=dict(vao_px=gap, vao_medio_resultante=round(res[(gap, float(dsl))][2], 2), meta_vao_en=round(meta["vao"], 2), desloc_brilho_px=float(dsl),
                       altura_I_l_px=int(cap), posicao={}))
    (OUT / "d1").mkdir(parents=True)
    for rec, txt in M.RECS:
        bj = V.borda_alfa(jp[rec]); melhor = None
        for topo in np.arange(5, 10.01, 0.25):
            mis = np.roll(mis5, int(round((topo - 5) * SS)), 0)
            fim = np.where((mis > 127).any(1))[0].max() / SS
            base = int(np.ceil(fim + 1 + cap))                       # topo do "I"/"l" uma linha abaixo de "Missão" (1 linha livre)
            o = V.borda_jp(V.compor_d1(rec, np.maximum(mis, para_ss(palavra_1x(rec, txt, gap, base)))), jp[rec]); ba = V.borda_alfa(o)
            exc = max(ba["linha1"] - bj["linha1"], ba["penultima"] - bj["penultima"], 0)
            if melhor is None or exc < melhor[0]:
                melhor = (exc, float(topo), base, o, ba)
        exc, topo, base, o, ba = melhor
        p = OUT / f"d1/{rec}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        med["D1"]["posicao"][rec] = dict(missao_topo_y=topo, base_palavra_y=base, excesso_borda_sobre_jp=int(exc))
        med["D1"][rec] = dict(png=str(p), borda=ba, borda_jp=bj)
    j = OUT / "medidas.json"; j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=int)); j.chmod(0o444)
    print(json.dumps({k: v for k, v in med["D1"].items() if k not in [r for r, _ in M.RECS]}, ensure_ascii=False))
    for rec, _ in M.RECS:
        print(rec, "borda nova", med["D1"][rec]["borda"], "JP", med["D1"][rec]["borda_jp"])


if __name__ == "__main__":
    main()
