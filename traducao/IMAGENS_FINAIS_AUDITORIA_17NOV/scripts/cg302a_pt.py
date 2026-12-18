#!/usr/bin/env python3
"""CG302A — PT-BR COMPOSTO À MÃO (20/11): "Mudança de perspectiva" (faixa superior) e "História alternativa" (faixa inferior).
Base: fundo limpo APROVADO (candidatas/_fundos_limpos_CG30x/CG302A_fundo_limpo.png).
Glifos: SÓ os da composição original do jogo neste mesmo disco ("Changing Perspective" = CP, "Another Story if route" = AS,
"an intermission" = AI) — os nomes do EN foram renderizados com outro tamanho/peso (o, n, e 1 px mais estreitos, hastes mais finas,
M/V/i 1 linha mais altos) e NÃO são usados aqui. Cada glifo tem origem fixada abaixo (exemplar escolhido à mão) e é recortado no núcleo
(w > 0,5) ± 1 coluna. Montados: M (hastes = haste do P do CP; diagonais = as do M do EN nas mesmas linhas −9…0, sem a linha −10),
H (haste do P ×2 + barra do P), d (p girado 180°), l (haste do h), ç ó (cedilha/agudo nas linhas do pingo do i, corpo intacto).
Vãos entre núcleos POR PAR (medidos no CP/AS/AI; pares inexistentes = regra do traço: haste|haste 2, demais 1); espaço = 6 (g␣P do CP).
Recomposição com o modelo do jogo: s = 0,465·w(x−1,y−1); C = B·(1−s)(1−w) + 255·w.
Posições: superior termina onde termina "Changing Perspective" (x 255), base y 227; inferior começa onde começa "Another…" (x 321), base y 244.
Saída: candidatas/_pt_CG30x/CG302A_pt_manual.png (+ medidas em candidatas/_testes_CG30x/CG302A_pt_manual.json). Nada é integrado.
  build/venv/bin/python cg302a_pt.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402
import et_bg_camadas as CAM  # noqa: E402

K = P.K; ALT = P.ALT; N = "CG302A"
ORIGEM = {  # caractere: (texto de origem, ocorrência) — exemplares escolhidos à mão
    "a": ("AI", 0), "n": ("AS", 0), "e": ("AS", 0), "r": ("AS", 2), "s": ("CP", 0), "p": ("CP", 0), "c": ("CP", 0), "t": ("CP", 0),
    "i": ("CP", 1), "v": ("CP", 0), "o": ("AS", 0), "u": ("AS", 0), "h": ("AS", 0), "P": ("CP", 0),
}
HASTE_DIR = set("hilnmdHMPrKk")         # letras cujo lado ESQUERDO é haste reta
HASTE_ESQ = set("hilnmdHMuK")           # letras cujo lado DIREITO é haste reta


def glifos_jp():
    M = np.load(C.TST / "mascaras.npz"); info = json.load(open(C.TST / "mascaras.json")); G = {}
    seg = {k: P.segmentar(M[k], info[k]["texto"]) for k in ("CP", "AS", "AI", "MA")}
    def norm(k):
        w = M[k]; off = 15 - P.BASE_MASC[k]; wn = np.zeros((ALT + 2, w.shape[1]))
        for rr in range(w.shape[0]):
            if 0 <= rr + off < ALT + 2:
                wn[rr + off] = w[rr]
        return wn
    W = {k: norm(k) for k in seg}
    for c, (k, occ) in ORIGEM.items():
        s = [x for x in seg[k] if x[0] == c][occ]; n0, n1 = s[3]
        gw = W[k][:, n0 - 1:n1 + 2].copy()
        # colunas de borda: o antisserrilhado só fica onde o traço da própria letra encosta (≥ 0,9 na coluna vizinha) — tira o resto
        # da letra vizinha do texto de origem
        for borda, viz in ((0, 1), (gw.shape[1] - 1, gw.shape[1] - 2)):
            gw[:, borda] = np.where(gw[:, viz] >= 0.9, gw[:, borda], 0)
        G[c] = dict(w=gw, fonte=f"{k} '{info[k]['texto']}' col {n0}–{n1}")
    # M: hastes do P (perfil 9/4 com topo 2 na linha −10) + diagonais do M do EN (colunas internas, linhas −9…0)
    sM = [x for x in seg["MA"] if x[0] == "M"][0]; m0, m1 = sM[3]; me = W["MA"][:, m0 - 1:m1 + 2].copy()
    Pw = G["P"]["w"]; hc = 1                                   # col. cheia da haste do P no recorte (núcleo começa em 1)
    cheia, aa = Pw[:, hc].copy(), Pw[:, hc + 1].copy()
    aa[8:16] = np.median(Pw[13:16, hc + 1])                     # antisserrilhado da haste pura (sem as barras do P)
    Mw = me.copy(); Mw[:5] = 0                                  # nada acima da linha −10 do EN; a linha −10 (índice 5) do EN sai
    L = Mw.shape[1]
    Mw[:, 0] = 0; Mw[:, 1] = cheia; Mw[:, 2] = np.where(np.arange(ALT + 2) >= 6, np.maximum(aa, Mw[:, 2] * (np.arange(ALT + 2) <= 8)), aa)
    Mw[:, L - 2] = cheia; Mw[:, L - 3] = np.where(np.arange(ALT + 2) >= 6, np.maximum(aa, Mw[:, L - 3] * (np.arange(ALT + 2) <= 8)), aa); Mw[:, L - 1] = 0
    Mw[5, 2:L - 3] = 0; Mw[5, 1] = cheia[5]; Mw[5, L - 2] = cheia[5]
    G["M"] = dict(w=Mw, fonte="hastes do P (CP) + diagonais do M do EN (Manami), linhas −9…0")
    # H, d, l, ç, ó a partir dos glifos JP (mesma montagem do cg30x_pt, agora sobre os exemplares acima)
    Gm = P.montar({**G, "h": G["h"], "P": G["P"], "p": G["p"], "i": G["i"], "o": G["o"], "u": G["u"], "a": G["a"], "c": G["c"],
                   **{c: dict(w=G[c]["w"], nucleo=[1, G[c]["w"].shape[1] - 2]) for c in G}})
    for c in "Hlçó":
        G[c] = Gm[c]
    # d = barriga do o + haste do h à direita (cheia na col. direita da barriga, antisserrilhado depois; ascendente = a do h)
    o = G["o"]["w"]; h = G["h"]["w"]; d = np.zeros((ALT + 2, o.shape[1])); d[:, :o.shape[1]] = o
    hc = int(np.argmax(h[6:15].mean(1 if False else 0)))                    # coluna cheia da haste do h
    oc = int(np.argmax(o[10:13, :].mean(0)[o.shape[1] // 2:])) + o.shape[1] // 2    # coluna cheia do lado direito da barriga
    for rr in range(ALT + 2):
        if h[rr, hc] > 0.03:
            d[rr, oc] = max(d[rr, oc], h[rr, hc]); d[rr, oc + 1] = max(d[rr, oc + 1] if oc + 1 < d.shape[1] else 0, h[rr, hc - 1]) if oc + 1 < d.shape[1] else 0
    G["d"] = dict(w=d, fonte="barriga do o (AS) + haste do h (AS), espelhada")
    # sinais com força de traço (1,0 no núcleo, antisserrilhado 0,3–0,6), corpo da letra intacto
    def sinal(base, pts, nome):
        w = G[base]["w"].copy()
        for rr, cc, v in pts:
            w[rr, cc] = max(w[rr, cc], v)
        return dict(w=w, fonte=nome)
    mo = (G["o"]["w"].shape[1] - 1) // 2; mc = (G["c"]["w"].shape[1] - 1) // 2
    G["ó"] = sinal("o", [(5, mo + 1, 1.0), (5, mo + 2, 0.35), (6, mo, 1.0), (6, mo + 1, 0.35)], "o (AS) + agudo nas linhas −10/−9")
    G["ç"] = sinal("c", [(16, mc, 1.0), (16, mc + 1, 0.3), (17, mc - 1, 0.6), (17, mc, 0.9)], "c (CP) + cedilha nas linhas +1/+2")
    for c in G:                                                   # piso de ruído da extração
        G[c]["w"] = np.where(G[c]["w"] < 0.12, 0, G[c]["w"])
    return G


def vao(a, b):
    """vão entre núcleos: medido no original quando o par existe, senão regra do traço"""
    medido = {"Ch": 2, "ha": 1, "an": 1, "ng": 1, "in": 1, "er": 1, "rs": 1, "sp": 2, "pe": 1, "ec": 1, "ct": 1, "ti": 1, "iv": 1, "ve": 1,
              "no": 1, "ot": 1, "th": 1, "he": 2, "St": 1, "to": 1, "or": 2, "ro": 1, "ou": 1, "ut": 1, "te": 1, "nt": 1, "rm": 1, "mi": 1,
              "is": 1, "ss": 1, "si": 2, "io": 1, "on": 1, "Hi": 1}
    par = a + b
    for x, y in (("ó", "o"), ("ç", "c")):
        par = par.replace(x, y)
    if par in medido:
        return medido[par]
    return 2 if (a in HASTE_ESQ and b in HASTE_DIR) else 1


def compor(G, texto, ajustes=None):
    """letras: vão entre núcleos pela tabela de pares; palavras: o próximo glifo é empurrado até o vão VISUAL (tinta > 0,15) ser
    5 px, como "g␣P", "r␣S", "y␣i", "n␣i" no original"""
    ajustes = ajustes or {}; partes = []; fim = None; esp = False; prev = None; fim_leve = None
    for i, c in enumerate(texto):
        if c == " ":
            esp = True; continue
        g = G[c]["w"]; cols = np.where((g > 0.5).any(0))[0]; n0, n1 = int(cols.min()), int(cols.max())
        leve = np.where((g > 0.15).any(0))[0]; l0, l1 = int(leve.min()), int(leve.max())
        if fim is None:
            x = 10
        elif esp:
            x = fim_leve + 1 + 5 + (n0 - l0)                       # 1ª col. de tinta leve do glifo = fim leve anterior + 1 + 5
        else:
            x = fim + 1 + vao(prev, c)
        x += ajustes.get(i, 0)
        partes.append((x - n0, g, c, x)); fim = x + (n1 - n0); fim_leve = x - n0 + l1; esp = False; prev = c
    W = np.zeros((ALT + 2, fim + 20))
    for x0, g, _, _ in partes:
        W[:, x0:x0 + g.shape[1]] = 1 - (1 - W[:, x0:x0 + g.shape[1]]) * (1 - g)
    return W, partes


def main():
    G = glifos_jp()
    bg = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int); jp = C.jp(N)
    Ws, ps = compor(G, "Mudança de perspectiva"); Wi, pi = compor(G, "História alternativa")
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
    pos = lambda partes, ox: [(c, int(x + ox)) for _, _, c, x in partes]
    info = dict(superior=dict(texto="Mudança de perspectiva", x=[int(ox1 + ts.min()), int(ox1 + ts.max())], letras=pos(ps, ox1)),
                inferior=dict(texto="História alternativa", x=[int(ox2 + ti.min()), int(ox2 + ti.max())], letras=pos(pi, ox2)),
                glifos={c: g["fonte"] for c, g in G.items()}, cores=ncores, fora_do_texto_igual_ao_fundo=bool(((rr != bg).any(-1) & ~texto).sum() == 0),
                quantizacao_texto_max=int(np.abs(rr - o2).max(-1)[texto].max()), ciclo_gim_px=int((dd != rr).any(-1).sum()), aviso_gim=bool(aviso),
                alfa_igual_JP=bool((rr[..., 3] == jp[..., 3]).all()), md5_png=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_pt_manual.json", "w"), indent=1, ensure_ascii=False)
    np.savez(C.TST / f"{N}_pt_manual_glifos.npz", **{f"c{ord(c)}": g["w"] for c, g in G.items()})
    print(json.dumps({k: v for k, v in info.items() if k not in ("glifos",)}, ensure_ascii=False))
    return G


if __name__ == "__main__":
    main()
