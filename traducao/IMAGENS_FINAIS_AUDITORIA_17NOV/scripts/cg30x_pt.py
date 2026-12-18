#!/usr/bin/env python3
"""CG30x — TEXTO PT-BR com os glifos do próprio jogo (20/11). TESTE VISUAL: nada é integrado nem promovido.
Base = fundos limpos (candidatas/_fundos_limpos_CG30x; nos CG303A/304A/306A/308A/309A/311A o fundo sob o texto superior é MODELADO,
provisório). Texto = máscaras brancas w extraídas (cg30x_glifos.py) recompostas com o modelo medido do jogo:
  sombra s = 0,465·w(x−1, y−1);  C = B·(1−s)(1−w) + 255·w.
Glifos: composição JP original ("Changing Perspective", "Another Story if route", "an intermission" — o mesmo texto/fonte do EN) e, só
para K, k, M, V, os nomes do EN (camada branca separada da sombra do EN). Montados (não existem nas fontes): d = p girado 180°;
l = haste do h; H = haste do P duas vezes + barra do P (linhas 8–10); acento agudo, til e cedilha desenhados com os tons do pingo do i
e encaixados SEM mudar o corpo da letra (ó ú á = o u a + agudo; ã = a + til; ç = c + cedilha).
Espaçamento: cada glifo leva as próprias margens (corte no meio do vão entre letras no texto de origem) → o vão entre letras é o do
original; espaço entre palavras = o do original ("Changing|Perspective").
Posições: faixa superior alinhada à DIREITA no mesmo fim do "Changing Perspective" (x 255) e mesma linha de base (y 227); inferior
alinhada à esquerda no mesmo início do texto original (x 321), linha de base y 244.
Paleta: pixels fora do texto = arte JP/fundo limpo EXATOS (fixos); só os pixels do texto escolhem as cores restantes (≤ 256, P8).
Saídas: candidatas/_pt_CG30x/CGxxxA_pt.png, candidatas/_testes_CG30x/pt.json
  build/venv/bin/python cg30x_pt.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import et_bg_camadas as CAM  # noqa: E402

K = 0.465; ALT = 20                                       # altura das máscaras (linhas)
SAI = C.OUT / "candidatas/_pt_CG30x"
TXT = {"CG302A": "História alternativa", "CG303A": "Visão do Kyousuke", "CG304A": "Visão da Kirino", "CG305A": "Visão da Kuroneko",
       "CG306A": "Visão da Saori", "CG307A": "um interlúdio", "CG308A": "Visão da Manami", "CG309A": "Visão da Ayase",
       "CG310A": "Visão da Kanako", "CG311A": "Visão da Sena"}
SUPERIOR = "Mudança de perspectiva"
MODELADOS = {"CG303A", "CG304A", "CG306A", "CG308A", "CG309A", "CG311A"}
BASE_MASC = {"CP": 13, "AS": 14, "AI": 14, "KI": 14, "KU": 14, "MA": 14}     # linha de base dentro de cada máscara


def runs(col):
    out = []; i = 0
    while i < len(col):
        if col[i]:
            s = i
            while i < len(col) and col[i]:
                i += 1
            out.append([s, i - 1])
        else:
            i += 1
    return out


def segmentar(w, texto):
    """trechos de tinta (w > 0,5) pareados com os caracteres; trecho com 2+ letras é dividido no vale mais fundo (essas letras ficam
    marcadas como 'coladas'); cada glifo vai de meio vão a meio vão; isolamento = menor vão de tinta até as vizinhas"""
    chars = [c for c in texto if c != " "]
    r = [[a, b, False] for a, b in runs((w > 0.5).any(0))]; cm = w.max(0)
    while len(r) < len(chars):
        k = max(range(len(r)), key=lambda i: r[i][1] - r[i][0]); a, b, _ = r[k]
        v = a + 2 + int(np.argmin(cm[a + 2:b - 1])); r[k:k + 1] = [[a, v - 1, True], [v + 1, b, True]]
    assert len(r) == len(chars), (texto, len(r), len(chars))
    cortes = [max(0, r[0][0] - 2)] + [(r[i][1] + r[i + 1][0] + 1) // 2 for i in range(len(r) - 1)] + [min(w.shape[1], r[-1][1] + 3)]
    out = []
    for i, c in enumerate(chars):
        ge = r[i][0] - r[i - 1][1] - 1 if i else 9; gd = r[i + 1][0] - r[i][1] - 1 if i + 1 < len(r) else 9
        out.append((c, cortes[i], cortes[i + 1], r[i][:2], -1 if r[i][2] else min(ge, gd)))
    return out


def atlas():
    M = np.load(C.TST / "mascaras.npz"); info = json.load(open(C.TST / "mascaras.json")); cand = {}; esp = None
    preferencia = ["CP", "AS", "AI", "KI", "KU", "MA"]
    for pi, k in enumerate(preferencia):
        w = M[k]; b = BASE_MASC[k]; segs = segmentar(w, info[k]["texto"])
        off = 15 - b; wn = np.zeros((ALT + 2, w.shape[1]))
        for rr in range(w.shape[0]):
            if 0 <= rr + off < ALT + 2:
                wn[rr + off] = w[rr]
        for c, a, z, nuc, iso in segs:
            gw = wn[:, a:z].copy(); n0, n1 = nuc[0] - a, nuc[1] - a
            gw[:, :max(0, n0 - 1)] = 0; gw[:, n1 + 2:] = 0          # só o núcleo ±1 coluna
            cand.setdefault(c, []).append((min(iso, 3), -pi, dict(w=gw, fonte=f"{k} ({info[k]['texto']}) col {a}–{z - 1}", nucleo=[n0, n1])))
        if k == "CP":
            ig = [i for i, s_ in enumerate(segs) if s_[0] == "g"][1]; vg = segs[ig + 1][3][0] - segs[ig][3][1] - 1
            vl = np.median([segs[i + 1][3][0] - segs[i][3][1] - 1 for i in range(len(segs) - 1) if i != ig and not (segs[i][4] < 0 or segs[i + 1][4] < 0)])
            esp = (int(vg), int(round(vl)))
    # melhor exemplar: mais isolado (vão ≥ 3 conta igual), depois a ordem de preferência (composição JP antes do EN)
    G = {c: max(L, key=lambda t: (t[0], t[1]))[2] for c, L in cand.items()}
    return G, esp


def montar(G):
    N = {}
    p = G["p"]["w"]; N["d"] = dict(w=np.zeros_like(p), fonte="p girado 180°")
    # p: corpo nas linhas 8–15 (base 15), descendente 16–17 → girado: corpo 8–15, ascendente 6–7
    rot = p[::-1, ::-1]; sh = (8 + 15) - (ALT + 1)          # alinha o corpo girado nas linhas 8–15
    N["d"]["w"] = np.roll(rot, sh, axis=0); N["d"]["w"][:max(0, sh)] = 0
    h = G["h"]["w"]; st = np.where(h[6] > 0.3)[0]; c1 = int(st.max()) + 1      # haste do h = colunas com tinta na ascendente (linha 6)
    lw = h[:, :c1 + 1].copy()
    for rr in range(8, 12):                                   # onde o arco do h encosta, a coluna de antisserrilhado vem da haste pura
        lw[rr, c1] = h[13, c1]
    N["l"] = dict(w=lw, fonte="haste do h")
    # H: haste do P = coluna cheia (col. da haste) + coluna de antisserrilhado medida onde só existe haste (linhas 13–15);
    # barra = perfil vertical da barra do meio do P (linhas 10–12) numa coluna interna da barra
    P = G["P"]["w"]; hc = int(np.argmax(P[13:16].mean(0)))                # coluna cheia da haste do P
    cheia = P[:, hc].copy(); aa = np.full(ALT + 2, float(P[13:16, hc + 1].mean())) * (cheia > 0.5)
    aa[5] = P[5, hc] * 0.5                                                   # topo: o mesmo antisserrilhado da linha 5
    perfil = P[10:13, hc + 3]
    Hm = np.zeros((ALT + 2, 12)); Hm[:, 2] = cheia; Hm[:, 3] = aa; Hm[:, 9] = cheia; Hm[:, 8] = aa
    for cc in range(3, 9):
        Hm[10:13, cc] = np.maximum(Hm[10:13, cc], perfil)
    N["H"] = dict(w=Hm, fonte="haste do P (cheia + antisserrilhado) ×2 + barra do meio do P")
    forte, fraco = float(G["i"]["w"].max()), 0.4
    topo = 5                                                                 # sinais nas linhas 5–6 (as do pingo do i); linha 7 vazia; corpo a partir da 8
    def com(base, pts, nome):
        w = G[base]["w"].copy()
        for r, c, v in pts:
            if 0 <= c < w.shape[1]:
                w[r, c] = max(w[r, c], v)
        return dict(w=w, fonte=nome)
    def centro(cx):
        nuc = G[cx]["nucleo"]; return (nuc[0] + nuc[1]) // 2
    for b, nome in (("o", "ó"), ("u", "ú"), ("a", "á")):
        m = centro(b); N[nome] = com(b, [(topo, m + 1, forte), (topo, m + 2, fraco), (topo + 1, m, forte), (topo + 1, m + 1, fraco)], f"{b} + agudo")
    m = centro("a"); N["ã"] = com("a", [(topo, m - 2, 0.7), (topo, m - 1, forte), (topo, m, fraco), (topo, m + 2, 0.8),
                                       (topo + 1, m - 3, 0.8), (topo + 1, m - 2, 0.3), (topo + 1, m, 0.5), (topo + 1, m + 1, forte), (topo + 1, m + 2, 0.6)], "a + til")
    m = centro("c"); N["ç"] = com("c", [(16, m, forte), (16, m + 1, 0.3), (17, m - 1, 0.5), (17, m, forte)], "c + cedilha")
    return N


def compor(G, texto, esp):
    """máscara do texto: entre núcleos (w > 0,5) de letras vizinhas fica o vão medido no original (mediana do "Changing Perspective");
    entre palavras, o vão "g|P" do original. Devolve a máscara e as colunas do 1º e último pixel de tinta forte"""
    vp, vl = esp; partes = []; fim = None; espaco = False
    for c in texto:
        if c == " ":
            espaco = True; continue
        g = G[c]["w"]; cols = np.where((g > 0.5).any(0))[0]; n0, n1 = int(cols.min()), int(cols.max())
        x = 10 if fim is None else fim + 1 + (vp if espaco else vl)          # coluna do 1º pixel de núcleo
        partes.append((x - n0, g)); fim = x + (n1 - n0); espaco = False
    W = np.zeros((ALT + 2, fim + 20))
    for x0, g in partes:
        W[:, x0:x0 + g.shape[1]] = 1 - (1 - W[:, x0:x0 + g.shape[1]]) * (1 - g)
    tinta = np.where((W > 0.5).any(0))[0]
    return W, int(tinta.min()), int(tinta.max())


def aplicar(bg, W, y_base, x_ini=None, x_fim=None, x_ini_tinta=0, x_fim_tinta=0):
    ox = x_ini - x_ini_tinta if x_ini is not None else x_fim - x_fim_tinta
    oy = y_base - 15
    w = np.zeros(bg.shape[:2]); w[oy:oy + W.shape[0], ox:ox + W.shape[1]] = W[:, :]
    s = np.zeros_like(w); s[1:, 1:] = K * w[:-1, :-1]
    B = bg[..., :3].astype(float); out = bg.astype(float).copy()
    out[..., :3] = B * ((1 - s) * (1 - w))[..., None] + 255 * w[..., None]
    return np.round(out).astype(int), (w > 0.002) | (s > 0.002), ox


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    G, esp = atlas(); G.update(montar(G))
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{n}.gim" for n in TXT})
    Wsup, sa, sb = compor(G, SUPERIOR, esp)
    ref_fim_sup = 100 + 155                                 # fim da tinta do "Changing Perspective" (máscara CP col 155)
    rel = {}
    for n, t in TXT.items():
        jp = C.jp(n); bg = np.array(Image.open(C.SAI / f"{n}_fundo_limpo.png").convert("RGBA")).astype(int)
        o1, m1, ox1 = aplicar(bg, Wsup, 227, x_fim=ref_fim_sup, x_fim_tinta=sb)
        Winf, ia, ib = compor(G, t, esp)
        o2, m2, ox2 = aplicar(o1, Winf, 244, x_ini=321, x_ini_tinta=ia)
        texto = m1 | m2
        r, ncores = CAM.paleta_final(o2, jp, ~texto)
        p = SAI / f"{n}_pt.png"; Image.fromarray(r, "RGBA").save(p)
        rr = r.astype(int)
        gim, aviso = encode_to_gim(p.read_bytes(), fmt[f"{n}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA")).astype(int)
        dq = np.abs(rr - o2).max(-1)[texto]
        rel[n] = dict(superior=SUPERIOR, inferior=t, sup_x=[ox1 + sa, ox1 + sb], inf_x=[ox2 + ia, ox2 + ib], cores=ncores,
                      fora_do_texto_dif_do_fundo=int(((rr != bg).any(-1) & ~texto).sum()), quantizacao_texto_dif_max=int(dq.max()),
                      quantizacao_texto_dif_media=round(float(dq.mean()), 2), ciclo_gim_px=int((dd != rr).any(-1).sum()), aviso_gim=bool(aviso),
                      alfa_igual_JP=bool((rr[..., 3] == jp[..., 3]).all()), fundo_superior="MODELADO (provisório)" if n in MODELADOS else "exato",
                      md5_png=hashlib.md5(p.read_bytes()).hexdigest())
        print(n, json.dumps(rel[n], ensure_ascii=False))
    json.dump(dict(espaco=esp, glifos={c: g["fonte"] for c, g in G.items()}, arquivos=rel), open(C.TST / "pt.json", "w"), indent=1, ensure_ascii=False)
    np.savez(C.TST / "glifos_pt.npz", **{f"c{ord(c)}": g["w"] for c, g in G.items()})


if __name__ == "__main__":
    main()
