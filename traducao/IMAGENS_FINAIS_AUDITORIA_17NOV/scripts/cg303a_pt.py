#!/usr/bin/env python3
"""CG303A — PT-BR COMPOSTO À MÃO (20/11): "Mudança de perspectiva" / "Visão do Kyousuke". Nada é integrado.
Fundo: candidatas/_fundos_limpos_CG30x/CG303A_fundo_limpo_v2.png (borda da silhueta refeita à mão, ver cg303a_fundo.py).
Faixa superior: a camada original "Changing Perspective" é a MESMA (mesmos pixels de máscara, mesma posição) nos 10 arquivos, então
"Mudança de perspectiva" usa a composição aprovada no CG302A (mesmos glifos, vãos e posição); revisada sobre esta faixa.
Faixa inferior: glifos da composição JP (i s o y u e, a do ã, d) + montados para as letras que só o EN tem, com o traçado do JP:
  K = haste do P do JP (9|4, topo 2) + diagonais do K do EN "Kirino" (linha −10 rebaixada ao antisserrilhado das maiúsculas JP);
  k = haste do h do JP (4|9, ascendente) + diagonais do k do EN "Kanako" (diagonais 9);
  V = V do EN "Kirino" (traço 9), linha −10 rebaixada como acima e sem a coluna de sombra do EN;
  ã = a do JP + til nas linhas −10/−9 (corpo intacto).
Vãos: tabela de pares (JP; para K-y, y-o, o-u, u-k, k-e o kerning medido no EN do próprio CG303A) e ajuste por par para manter o
vão VISUAL (tinta > 0,15) igual ao da composição original (0–1 px entre letras, 5 px entre palavras).
Posição: inferior começa onde começa o texto original (x 321), base y 244. Saída: candidatas/_pt_CG30x/CG303A_pt_manual.png
  build/venv/bin/python cg303a_pt.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402
import cg302a_pt as Q  # noqa: E402
import et_bg_camadas as CAM  # noqa: E402

N = "CG303A"; ALT = P.ALT
VAOS_303 = {"Ky": 1, "yo": 1, "ou": 1, "us": 1, "su": 1, "uk": 2, "ke": 1, "Vi": 1, "is": 1, "sã": 1, "ão": 1, "do": 1}


def limpa_bordas(gw):
    for borda, viz in ((0, 1), (gw.shape[1] - 1, gw.shape[1] - 2)):
        gw[:, borda] = np.where(gw[:, viz] >= 0.9, gw[:, borda], 0)
    return np.where(gw < 0.12, 0, gw)


def glifos():
    G = Q.glifos_jp()
    M = np.load(C.TST / "mascaras.npz"); info = json.load(open(C.TST / "mascaras.json"))
    def en(k, ch):
        w = M[k]; off = 15 - P.BASE_MASC.get(k, 14); wn = np.zeros((ALT + 2, w.shape[1]))
        for rr in range(w.shape[0]):
            if 0 <= rr + off < ALT + 2:
                wn[rr + off] = w[rr]
        s = [x for x in P.segmentar(w, info[k]["texto"]) if x[0] == ch][0]; n0, n1 = s[3]
        return wn[:, n0 - 1:n1 + 2].copy()
    G["y"] = dict(w=limpa_bordas(en("AS", "y")), fonte="AS 'Another Story if route' (composição JP)")
    topo_jp = float(G["P"]["w"][5, 1])                     # antisserrilhado da linha −10 nas maiúsculas JP (0,2)
    Pw = G["P"]["w"]; cheiaP, aaP = Pw[:, 1].copy(), Pw[:, 2].copy(); aaP[6:16] = np.median(Pw[13:16, 2])   # haste pura (sem as barras do P)
    # K
    k1 = en("KI", "K"); k1[5] = np.minimum(k1[5], topo_jp); k1[:5] = 0
    K = k1.copy(); K[:, 0] = 0; K[:, 1] = cheiaP; K[:, 2] = np.maximum(aaP, np.where(np.arange(ALT + 2) >= 9, k1[:, 2] * (k1[:, 3] > 0.5), 0))
    G["K"] = dict(w=limpa_bordas(K), fonte="haste do P (JP) + diagonais do K do EN 'Kirino'")
    # k
    h = G["h"]["w"]; ka = en("KA", "k"); kk = ka.copy(); kk[:5] = 0
    kk[:, 1] = h[:, 0]; kk[:, 2] = np.maximum(h[:, 1], np.where(np.arange(ALT + 2) >= 10, ka[:, 2] * (ka[:, 3] > 0.5), 0)); kk[:, 0] = 0
    G["k"] = dict(w=limpa_bordas(kk), fonte="haste do h (JP) + diagonais do k do EN 'Kanako'")
    # V
    v = en("KI", "V"); v[5] = np.minimum(v[5], topo_jp); v[:5] = 0; v[:, -1] = 0
    G["V"] = dict(w=limpa_bordas(v), fonte="V do EN 'Kirino' (linha −10 = antisserrilhado das maiúsculas JP)")
    # ã
    a = G["a"]["w"].copy(); cols = np.where((a > 0.5).any(0))[0]; c0 = int(cols.min())
    for rr, cc, val in ((5, c0, 0.3), (5, c0 + 1, 1.0), (5, c0 + 2, 0.8), (5, c0 + 3, 0.2), (5, c0 + 5, 0.9),
                        (6, c0, 0.9), (6, c0 + 1, 0.2), (6, c0 + 3, 0.8), (6, c0 + 4, 1.0), (6, c0 + 5, 0.3)):
        a[rr, cc] = max(a[rr, cc], val)
    G["ã"] = dict(w=a, fonte="a (JP 'an intermission') + til nas linhas −10/−9")
    return G


def compor_inf(G, texto, ajustes=None):
    old = Q.vao
    def vao(a, b):
        return VAOS_303.get(a + b, old(a, b))
    Q.vao = vao
    try:
        return Q.compor(G, texto, ajustes)
    finally:
        Q.vao = old


def main():
    G = glifos()
    bg = np.array(Image.open(C.SAI / f"{N}_fundo_limpo_v2.png").convert("RGBA")).astype(int); jp = C.jp(N)
    Ws, ps = Q.compor(G, "Mudança de perspectiva"); Wi, pi = compor_inf(G, "Visão do Kyousuke")
    ts = np.where((Ws > 0.5).any(0))[0]; ti = np.where((Wi > 0.5).any(0))[0]
    o1, m1, ox1 = P.aplicar(bg, Ws, 227, x_fim=255, x_fim_tinta=int(ts.max()))
    o2, m2, ox2 = P.aplicar(o1, Wi, 244, x_ini=321, x_ini_tinta=int(ti.min()))
    texto = m1 | m2
    r, ncores = CAM.paleta_final(o2, jp, ~texto); rr = r.astype(int)
    p = P.SAI / f"{N}_pt_manual.png"; Image.fromarray(r, "RGBA").save(p)
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{N}.gim"})[f"{N}.gim"]
    gim, aviso = encode_to_gim(p.read_bytes(), fmt)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    def gaps(W):
        col = (W > 0.15).any(0); xs = np.where(col)[0]; return [int(xs[i] - xs[i - 1] - 1) for i in range(1, len(xs)) if xs[i] - xs[i - 1] > 1]
    pos = lambda partes, ox: [(c, int(x + ox)) for _, _, c, x in partes]
    info = dict(superior=dict(texto="Mudança de perspectiva", x=[int(ox1 + ts.min()), int(ox1 + ts.max())], letras=pos(ps, ox1), vaos_visuais=gaps(Ws)),
                inferior=dict(texto="Visão do Kyousuke", x=[int(ox2 + ti.min()), int(ox2 + ti.max())], letras=pos(pi, ox2), vaos_visuais=gaps(Wi)),
                glifos={c: g["fonte"] for c, g in G.items()}, cores=ncores, fora_do_texto_igual_ao_fundo=bool(((rr != bg).any(-1) & ~texto).sum() == 0),
                quantizacao_texto_max=int(np.abs(rr - o2).max(-1)[texto].max()), ciclo_gim_px=int((dd != rr).any(-1).sum()), aviso_gim=bool(aviso),
                alfa_igual_JP=bool((rr[..., 3] == jp[..., 3]).all()), md5_png=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_pt_manual.json", "w"), indent=1, ensure_ascii=False)
    np.savez(C.TST / f"{N}_pt_manual_glifos.npz", **{f"c{ord(c)}": g["w"] for c, g in G.items()})
    print(json.dumps({k: v for k, v in info.items() if k != "glifos"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
