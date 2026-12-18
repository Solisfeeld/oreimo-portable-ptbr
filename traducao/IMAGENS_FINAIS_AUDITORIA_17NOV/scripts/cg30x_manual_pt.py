#!/usr/bin/env python3
"""CG30x — composição manual PT-BR de UM arquivo (20/11), mesmo método aprovado no CG302A/CG303A (os scripts desses dois ficam intocados).
Glifos = os de cg303a_pt.glifos() (composição JP + K/k/V montados com o traçado JP + ã/ç/ó/d/l/H/M montados). Faixa superior = a
composição aprovada de "Mudança de perspectiva" (a camada original é a mesma nos 10 arquivos). Faixa inferior: vãos por par definidos
POR ARQUIVO (medidos no EN do próprio arquivo e conferidos no vão visual), início em x 321, base y 244.
  build/venv/bin/python cg30x_manual_pt.py CG304A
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
import cg303a_pt as R  # noqa: E402
import et_bg_camadas as CAM  # noqa: E402

TEXTOS = {"CG304A": ("Visão da Kirino", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Ki": 1, "ir": 2, "ri": 1, "in": 2, "no": 1}),
          # Kuroneko: EN K-u 1, u-r 1, r-o 1, o-n 2, n-e 2, e-k 2, k-o 1 (glifos EN mais estreitos); com os glifos JP: u|r haste|haste = 2
          # (como "in"), r-o 1 e o-n 1 (medidos no JP "route"/"on"), n-e 1, e-k 1, k-o 1 — conferidos pelo vão visual
          "CG305A": ("Visão da Kuroneko", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Ku": 1, "ur": 2, "ro": 1, "on": 1, "ne": 1, "ek": 1, "ko": 1}),
          # Saori: EN S-a 2, a-o 2, o-r 2, r-i 2 com glifos 1 px mais estreitos; com os glifos JP: o-r 2 (medido no JP "Story"),
          # S-a 1, a-o 1, r-i 1 — conferidos pelo vão visual
          "CG306A": ("Visão da Saori", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Sa": 1, "ao": 1, "or": 2, "ri": 1}),
          # um interlúdio: pares do próprio "an intermission" (i-n 2, n-t 1, t-e 1, e-r 1, i-o 1); novos pela regra do traço:
          # u-m, l-ú, d-i haste|haste 2; r-l, ú-d 1. Começa onde começa "an intermission" (x 322, 1ª letra minúscula)
          "CG307A": ("um interlúdio", {"um": 2, "in": 2, "nt": 1, "te": 1, "er": 1, "rl": 1, "lú": 2, "úd": 1, "di": 2, "io": 1}, 322)}


def main(N):
    texto, vaos = TEXTOS[N][:2]; x_ini = TEXTOS[N][2] if len(TEXTOS[N]) > 2 else 321; G = R.glifos()
    # letras do texto que ainda não estão no conjunto: exemplar ISOLADO da composição original JP (CP/AS/AI), bordas limpas
    M = np.load(C.TST / "mascaras.npz"); mi = json.load(open(C.TST / "mascaras.json"))
    for ch in set(texto) - set(G) - {" "}:
        for k in ("CP", "AS", "AI"):
            achou = [x for x in P.segmentar(M[k], mi[k]["texto"]) if x[0] == ch and x[4] >= 1]
            if achou:
                n0, n1 = achou[0][3]; w = M[k]; off = 15 - P.BASE_MASC[k]; wn = np.zeros((P.ALT + 2, n1 - n0 + 3))
                for rr in range(w.shape[0]):
                    if 0 <= rr + off < P.ALT + 2:
                        wn[rr + off] = w[rr, n0 - 1:n1 + 2]
                G[ch] = dict(w=R.limpa_bordas(wn), fonte=f"{k} '{mi[k]['texto']}' col {n0}–{n1} (composição JP)"); break
    if "ú" in texto:                                  # ú = u (JP) + agudo nas linhas −10/−9, mesmo desenho do agudo do ó aprovado
        u = G["u"]["w"].copy(); cols = np.where((u > 0.5).any(0))[0]; mu = int((cols.min() + cols.max()) // 2)
        for rr, cc, v in ((5, mu + 1, 1.0), (5, mu + 2, 0.35), (6, mu, 1.0), (6, mu + 1, 0.35)):
            u[rr, cc] = max(u[rr, cc], v)
        G["ú"] = dict(w=u, fonte="u (JP 'route') + agudo nas linhas −10/−9 (como o ó)")
    v2 = C.SAI / f"{N}_fundo_limpo_v2.png"; fundo = v2 if v2.exists() else C.SAI / f"{N}_fundo_limpo.png"
    bg = np.array(Image.open(fundo).convert("RGBA")).astype(int); jp = C.jp(N)
    Ws, ps = Q.compor(G, "Mudança de perspectiva")
    old = Q.vao; Q.vao = lambda a, b: vaos.get(a + b, old(a, b))
    try:
        Wi, pi = Q.compor(G, texto)
    finally:
        Q.vao = old
    ts = np.where((Ws > 0.5).any(0))[0]; ti = np.where((Wi > 0.5).any(0))[0]
    o1, m1, ox1 = P.aplicar(bg, Ws, 227, x_fim=255, x_fim_tinta=int(ts.max()))
    o2, m2, ox2 = P.aplicar(o1, Wi, 244, x_ini=x_ini, x_ini_tinta=int(ti.min()))
    tx = m1 | m2; r, ncores = CAM.paleta_final(o2, jp, ~tx); rr = r.astype(int)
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
    info = dict(fundo=str(fundo.relative_to(C.OUT)), superior=dict(texto="Mudança de perspectiva", x=[int(ox1 + ts.min()), int(ox1 + ts.max())], letras=pos(ps, ox1), vaos_visuais=gaps(Ws)),
                inferior=dict(texto=texto, x=[int(ox2 + ti.min()), int(ox2 + ti.max())], letras=pos(pi, ox2), vaos_visuais=gaps(Wi), vaos_por_par=vaos),
                glifos={c: g["fonte"] for c, g in G.items()}, cores=ncores, fora_do_texto_igual_ao_fundo=bool(((rr != bg).any(-1) & ~tx).sum() == 0),
                quantizacao_texto_max=int(np.abs(rr - o2).max(-1)[tx].max()), ciclo_gim_px=int((dd != rr).any(-1).sum()), aviso_gim=bool(aviso),
                alfa_igual_JP=bool((rr[..., 3] == jp[..., 3]).all()), md5_png=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_pt_manual.json", "w"), indent=1, ensure_ascii=False)
    np.savez(C.TST / f"{N}_pt_manual_glifos.npz", **{f"c{ord(c)}": g["w"] for c, g in G.items()})
    print(json.dumps({k: v for k, v in info.items() if k != "glifos"}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
