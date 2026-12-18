#!/usr/bin/env python3
"""Letreiros de missão — v2 (01/12, refinamento pedido pelo Mike). CANDIDATAS; nada formalizado; v1 (candidatas/missao_01dez) preservada.

D2 — palavras de baixo no DESENHO DO INGLÊS. As amostras do Figma do Mike são todas no estilo do inglês (Gill Sans Ultra Bold, fonte
comercial ausente); a mais próxima do inglês é a amostra A (1ª imagem; IoU 0,604 no trecho "Complet", a mais pesada). Nenhuma fonte livre
reproduz esse desenho (a melhor, Bowlby One — a anterior —, IoU 0,725 contra o inglês). Por isso as letras vêm da PRÓPRIA linha inglesa
do D2 (como a "!"): S/u/c/e/s ("Success!"), F/a/i/r ("Failure!"), C/o/m/p/l/t ("Complete!"), com o antisserrilhado; "n" = "u" girado 180°,
"d" = "p" girado 180°, "I" = "l" (no desenho do inglês as três saem assim: mesma haste, mesmo bojo). Espaçamento = o vão médio do inglês;
peso, contraformas e proporções = os do inglês. Escala única nos 4 = a maior em que "Fracassada!" cabe com o brilho dentro da textura.
"!" = a do inglês de cada letreiro, na mesma escala das letras.
D1 — tipografia INALTERADA (a da candidata 01/12); só a posição vertical das duas linhas, para o brilho não ser cortado nas bordas
(exclusivo da PT: no JP o brilho chega à borda já fraco) + a borda transparente do JP (linha/coluna da borda que é transparente no JP fica
transparente na PT).
"Missão": a da candidata 01/12 nos dois discos (mesmas medidas).
Saída: candidatas/missao_01dez_v2/d{1,2}/<rec>.png + medidas.json (0444). Recusa sobrescrever.
  build/venv/bin/python missao_letreiros_v2_01dez.py"""
import json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402

OUT = M.IF / "candidatas/missao_01dez_v2"; V1 = M.OUT
P1 = json.loads((V1 / "medidas.json").read_text())
SS = M.SS
# letra → (letreiro EN, x0 do componente na linha inglesa)
FONTE_EN = {"S": ("bd_mclear", 10), "u": ("bd_mlost", 85), "c": ("bd_mclear", 64), "e": ("bd_mcomp", 144), "s": ("bd_mclear", 131),
            "F": ("bd_mlost", 12), "a": ("bd_mlost", 34), "i": ("bd_mlost", 58), "l": ("bd_mcomp", 131), "r": ("bd_mlost", 113),
            "C": ("bd_mcomp", 11), "o": ("bd_mcomp", 37), "m": ("bd_mcomp", 62), "p": ("bd_mcomp", 104), "t": ("bd_mcomp", 167)}


# ---------------------------------------------------------------- glifos do inglês (D2)
def linha_en(rec):
    c = M.cob(M.jp_png("2", rec)); _, (b0, b1) = M.linhas(c); return M.corta(c, b0, b1)


def base_en(rec):
    cb = linha_en(rec); lab, n = ndi.label(cb > 0.5, np.ones((3, 3))); bs = []
    for i in range(1, n + 1):
        ys = np.where(lab == i)[0]
        if 15 <= ys.max() - ys.min() <= 23:
            bs.append(ys.max())
    return int(np.median(bs))


def glifo_en(ch):
    rec, x0 = FONTE_EN[ch]; cb = linha_en(rec); lab, n = ndi.label(cb > 0.5, np.ones((3, 3)))
    i0 = [i for i in range(1, n + 1) if np.where(lab == i)[1].min() == x0][0]
    xs0 = np.where(lab == i0)[1]; sel = lab == i0
    for i in range(1, n + 1):                       # pingo do i
        ys, xs = np.where(lab == i)
        if i != i0 and len(ys) < 60 and xs.min() >= xs0.min() - 1 and xs.max() <= xs0.max() + 1:
            sel |= lab == i
    outros = (cb > 0.5) & ~sel
    dsel = cv2.distanceTransform((~sel).astype(np.uint8), cv2.DIST_L2, 5); dout = cv2.distanceTransform((~outros).astype(np.uint8), cv2.DIST_L2, 5)
    g = np.where((dsel <= 1.5) & (dsel < dout), cb, 0); ys, xs = np.where(g > 0)
    return g[ys.min():ys.max() + 1, xs.min():xs.max() + 1], int(ys.max() - base_en(rec))


def glifo_pt(ch):
    if ch in FONTE_EN:
        return glifo_en(ch)
    if ch == "n":
        g, d = glifo_en("u"); return np.rot90(g, 2).copy(), d
    if ch == "d":
        g, _ = glifo_en("p"); return np.rot90(g, 2).copy(), 0
    if ch == "I":
        return glifo_en("l")
    raise KeyError(ch)


def exclamacao(rec):
    c = M.cob(M.jp_png("2", rec)); ex, _ = M.exclamacao_en(M.jp_png("2", rec))
    # quanto o '!' desce abaixo da base do inglês
    _, (b0, b1) = M.linhas(c); cb = M.corta(c, b0, b1); ys = np.where((cb > 0.5)[:, -40:].any(1))[0]
    return ex, 0


def no_canvas(g, desc, escala, W, H, base):
    h, w = g.shape
    gg = cv2.resize(g.astype(np.float32), (max(1, int(round(w * SS * escala))), max(1, int(round(h * SS * escala)))), interpolation=cv2.INTER_CUBIC)
    gg = np.clip(gg * 255, 0, 255).astype(np.uint8)
    m = np.zeros((H * SS, W * SS), np.uint8); y1 = int(round((base + desc * escala) * SS)); x = W * SS // 4
    m[y1 - gg.shape[0]:y1, x:x + gg.shape[1]] = gg
    return m


def palavra_d2(rec, texto, escala, gap):
    W, H, base = M.D2["W"], M.D2["H"], M.D2["base_baixo"]
    gl = [no_canvas(*glifo_pt(ch), escala, W, H, base) for ch in texto]
    ex, _ = M.exclamacao_en(M.jp_png("2", rec)); gl.append(no_canvas(ex, 0, escala, W, H, base))
    return M.montar(gl, gap, M.X0, W, H)



# ---------------------------------------------------------------- brilho com deslocamento calibrado (mesmas funções de cada disco)
DESLOC = {"1": 0.0, "2": 0.0}


def compor_d1(rec, m):
    W, H = M.D1["W"], M.D1["H"]; alfa = (M.baixa(m, W, H) * 255).round().astype(np.uint8)
    camada = np.zeros((H, W, 4), np.uint8); camada[..., :3] = 255; camada[..., 3] = alfa
    xs = np.where((alfa > 127).any(0))[0]; a = np.array(M.it.jp(rec + ".gim"))
    # = imagens_texto.halo_jp com a distância somada de DESLOC["1"] (px)
    t_ = camada.astype(float); nucleo_jp = (a[..., :3].min(2) > 235) & (a[..., 3] > 230)
    curva = M.it.perfil_halo(a.astype(float), nucleo_jp)
    dd = cv2.distanceTransform((t_[..., 3] < 128).astype(np.uint8), cv2.DIST_L2, 5) + DESLOC["1"]
    alf = np.interp(dd, range(len(curva)), curva, right=0)
    dist_jp = cv2.distanceTransform((~nucleo_jp).astype(np.uint8), cv2.DIST_L2, 5)
    anel = (dist_jp >= 2) & (dist_jp <= 7) & (a[..., 3] > 60); perf = np.zeros((W, 3))
    for x in range(W):
        z = anel[:, max(0, x - 15):x + 15]
        perf[x] = a[:, max(0, x - 15):x + 15][z][:, :3].mean(0) if z.any() else np.nan
    cols = np.where(~np.isnan(perf[:, 0]))[0]; pos = 10 + (np.arange(W) - xs.min()) / max(xs.max() - xs.min(), 1) * 237
    halo = np.zeros(camada.shape, np.uint8)
    for c in range(3):
        halo[..., c] = np.interp(pos, cols, perf[cols, c])[None, :].repeat(H, 0).astype(np.uint8)
    halo[..., 3] = alf.astype(np.uint8)
    im = Image.fromarray(halo, "RGBA"); im.alpha_composite(Image.fromarray(camada, "RGBA"))
    return np.array(M.it.na_paleta_jp(rec + ".gim", im))


def compor_d2(rec, m):
    """= missao_letreiros_01dez.compor_d2 com a distância somada de DESLOC["2"] (o --desloc-brilho de refazer_missao_d2)"""
    return _compor_d2_com(rec, m, cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 5) / SS)


def _compor_d2_com(rec, m, d4):
    jp = M.jp_png("2", rec); H, W = jp.shape[:2]; M.R2.LINHA_INGLESA = False; tab = M.R2.perfil(jp)
    cobm = cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)
    dist = cv2.resize(d4, (W, H), interpolation=cv2.INTER_AREA) + DESLOC["2"]
    halo = np.stack([np.interp(dist, tab[:, 0], tab[:, k]) for k in range(1, 5)], -1)
    halo[..., 3] = np.where(dist > 11.5, 0, halo[..., 3])
    let_j = (jp[..., :3].min(2) > 235) & (jp[..., 3] > 230)
    dj = cv2.distanceTransform((~let_j).astype(np.uint8), cv2.DIST_L2, 5)
    perto = (dj >= 1.5) & (dj <= 4) & ~let_j & (jp[..., 3] > 100)
    cent, cols = [], []
    for x0 in range(0, W, 16):
        mm = perto.copy(); mm[:, :x0] = False; mm[:, x0 + 16:] = False
        if mm.sum() >= 10:
            cent.append(x0 + 8); cols.append(np.median(jp[mm][:, :3].astype(float), 0))
    cols = np.array(cols); media = cols.mean(0)
    desvio = np.stack([np.interp(np.arange(W), cent, cols[:, k] - media[k]) for k in range(3)], -1)
    peso = np.clip((8 - dist) / 4, 0, 1)[..., None]
    halo[..., :3] = np.clip(halo[..., :3] + desvio[None] * peso, 0, 255)
    out = np.zeros((H, W, 4)); c = cobm[..., None]
    out[..., :3] = 255 * c + halo[..., :3] * (1 - c); out[..., 3] = 255 * cobm + halo[..., 3] * (1 - cobm)
    o = out.round().clip(0, 255).astype(np.uint8)
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    un, inv = np.unique(o.reshape(-1, 4).astype(float), axis=0, return_inverse=True)
    idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8); o[o[..., 3] == 0] = 0
    return o


def perfil_alfa(a):
    let = (a[..., :3].min(2) > 235) & (a[..., 3] > 230); dt = cv2.distanceTransform((~let).astype(np.uint8), cv2.DIST_L2, 5)
    return np.array([float(a[..., 3][(dt > k - 0.5) & (dt <= k + 0.5)].mean()) for k in range(1, 11)])

# ---------------------------------------------------------------- borda transparente do JP
def borda_jp(o, jp):
    o = o.copy()
    for sl in ((0, slice(None)), (-1, slice(None)), (slice(None), 0), (slice(None), -1)):
        if (jp[sl][..., 3] == 0).all():
            o[sl] = 0
    return o


def borda_alfa(o):
    a = o[..., 3].astype(int); return dict(linha0=int(a[0].max()), linha1=int(a[1].max()), penultima=int(a[-2].max()), ultima=int(a[-1].max()),
                                         col_dir=int(a[:, -2:].max()), col_esq=int(a[:, :2].max()))


def main():
    assert not OUT.exists(), OUT
    med = dict(D1={}, D2={})
    # ---------- D1: tipografia da candidata 01/12; só a posição vertical
    p1 = P1["D1"]["parametros"]; M.D1["gap_missao"] = p1["missao"]["vao_param"]
    corpo, gap, r = p1["corpo_baixo"], p1["vao_param"], p1["negrito_px"]
    cap = M.cap_de(M.glifo("I", M.ANTON, corpo, M.D1["W"], M.D1["H"], 60))
    M.D1["missao"]["topo"] = 5; mis5 = M.missao("1")
    # deslocamento do brilho do D1: o que leva o perfil de alfa por distância (núcleo branco → brilho) mais perto do JP, nos 4
    M.D1["base_baixo"] = 80; misc = np.roll(mis5, 3 * SS, 0)
    def erro1(dsl):
        DESLOC["1"] = dsl; e = []
        for rec, txt in M.RECS:
            b, _e = M.palavra("1", rec, txt, corpo, gap, r); o = compor_d1(rec, np.maximum(misc, b))
            e.append(np.abs(perfil_alfa(o) - perfil_alfa(np.array(M.it.jp(rec + ".gim")))).mean())
        return float(np.mean(e))
    DESLOC["1"] = min(np.arange(0, 1.51, 0.25), key=erro1); med["D1"]["desloc_brilho_px"] = float(DESLOC["1"])
    (OUT / "d1").mkdir(parents=True); med["D1"]["posicao"] = {}
    for rec, txt in M.RECS:
        # posição vertical POR LETREIRO (¼ px): menor excesso de brilho na 2ª e na penúltima linha em relação ao JP; 1 linha livre entre
        # "Missão" e a palavra de baixo (como no JP); a tipografia não muda
        jp1 = np.array(M.it.jp(rec + ".gim")); bj = borda_alfa(jp1); melhor = None
        for topo in np.arange(5, 10.01, 0.25):
            mis = np.roll(mis5, int(round((topo - 5) * SS)), 0)
            fim = np.where((mis > 127).any(1))[0].max() / SS
            M.D1["base_baixo"] = int(np.ceil(fim + 1 + cap))
            b, _e = M.palavra("1", rec, txt, corpo, gap, r)
            o = borda_jp(compor_d1(rec, np.maximum(mis, b)), jp1); ba = borda_alfa(o)
            exc = max(ba["linha1"] - bj["linha1"], ba["penultima"] - bj["penultima"], 0)
            if melhor is None or exc < melhor[0]:
                melhor = (exc, float(topo), M.D1["base_baixo"], o, ba)
        exc, topo, base, o, ba = melhor
        p = OUT / f"d1/{rec}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        med["D1"]["posicao"][rec] = dict(missao_topo_y=topo, base_palavra_y=base, excesso_sobre_jp=int(exc))
        med["D1"][rec] = dict(png=str(p), borda=ba, borda_jp=bj, borda_v1=borda_alfa(np.array(Image.open(V1 / f"d1/{rec}.png").convert("RGBA"))))
    # ---------- D2: letras do inglês
    W, H = M.D2["W"], M.D2["H"]; mis2 = M.missao("2")
    metas = M.metas_en("2"); gap2 = 2.0; escala = 1.0
    for _ in range(4):
        escala = 1.0
        while True:
            b = palavra_d2("bd_mlost", "Fracassada", escala, gap2)
            if np.where((M.baixa(b, W, H) > 0.5).any(0))[0].max() <= 243:
                break
            escala -= 0.005
        res = []
        for rec, txt in M.RECS:
            o = compor_d2(rec, np.maximum(mis2, palavra_d2(rec, txt, escala, gap2)))
            c = M.cob(o); _, (b0, b1) = M.linhas(c); res.append(M.medir(M.corta(c, b0, b1)))
        gap2 += metas["vao"] - M.media([x["vao_medio"] for x in res])
    def erro2(dsl):
        DESLOC["2"] = dsl; e = []
        for rec, txt in M.RECS:
            o = compor_d2(rec, np.maximum(mis2, palavra_d2(rec, txt, escala, gap2)))
            e.append(np.abs(perfil_alfa(o) - perfil_alfa(M.jp_png("2", rec))).mean())
        return float(np.mean(e))
    DESLOC["2"] = min(np.arange(0, 1.51, 0.25), key=erro2)
    med["D2"]["parametros"] = dict(escala_glifos_en=round(escala, 3), vao_param=round(gap2, 3), meta_vao_en=round(metas["vao"], 2), desloc_brilho_px=float(DESLOC["2"]))
    (OUT / "d2").mkdir(parents=True)
    for rec, txt in M.RECS:
        o = borda_jp(compor_d2(rec, np.maximum(mis2, palavra_d2(rec, txt, escala, gap2))), M.jp_png("2", rec))
        p = OUT / f"d2/{rec}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        med["D2"][rec] = dict(png=str(p), borda=borda_alfa(o), borda_jp=borda_alfa(M.jp_png("2", rec)))
    j = OUT / "medidas.json"; j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=int)); j.chmod(0o444)
    print(json.dumps({"D1": med["D1"]["posicao"], "D2": med["D2"]["parametros"]}, ensure_ascii=False))
    for d in ("D1", "D2"):
        for rec, _ in M.RECS:
            print(d, rec, "borda PT", med[d][rec]["borda"], "JP", med[d][rec]["borda_jp"])


if __name__ == "__main__":
    main()
