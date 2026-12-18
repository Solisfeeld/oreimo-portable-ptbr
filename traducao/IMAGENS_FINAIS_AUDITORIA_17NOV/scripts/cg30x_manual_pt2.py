#!/usr/bin/env python3
"""CG30x — composição manual PT-BR, CG308A em diante (20/11). Mesmo método aprovado (cg30x_manual_pt.py, protegido e intocado), com a
SOMBRA DE CADA FAIXA medida no original JP do próprio arquivo (nunca mais o 0,465 fixo): s = K_faixa · w(x−1, y−1).
Glifos = os aprovados (cg303a_pt.glifos(): composição JP + K/k/V/M/H/d/l montados com o traçado JP + sinais fora do corpo) e, para
letras que faltarem, exemplar ISOLADO da composição JP. Faixa superior = composição aprovada de "Mudança de perspectiva".
  build/venv/bin/python cg30x_manual_pt2.py CG308A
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

# arquivo: (texto inferior, vãos por par, x inicial, sombra superior, sombra inferior) — sombras medidas no JP (…_sombra.json)
TEXTOS = {
    # Manami: EN 2 em todos (glifos EN mais estreitos); com os glifos JP: M-a 1, a-n 1 (JP "an"), n-a 1, a-m 2 (haste|haste),
    # m-i 1 (JP "intermission")
    "CG308A": ("Visão da Manami", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Ma": 1, "an": 1, "na": 1, "am": 2, "mi": 1}, 321, 0.495, 0.501),
    # Ayase (v2, 20/11 — a v1 com A-y −2 foi REVOGADA pelo Mike: "y" grudado no "A"; cópia em _HISTORICO_CG30x). Escolha visual entre 5
    # variantes (cg309a_ayase_variantes.py), referência = folga linha a linha do EN "Ayase" (≥ 2 px em A-y, ≥ 1 em y-a, núcleo 2 em s-e):
    # Escolha VISUAL FINAL do Mike (21/11): variante V3 — A-y 0, y-a 2, a-s 1, s-e 2 (restaurada byte a byte do histórico
    # CG309A_pt_manual_v2_V3_nao_escolhida.png, md5 f2bebd85…). A V4 (A-y −1) ficou como NÃO escolhida (…_v3_V4_nao_escolhida.png;
    # cg309a_v4_candidata.py só serve para reproduzi-la). Sombra: 0,497 (sup) / "View" do JP (inf) — inalteradas
    "CG309A": ("Visão da Ayase", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Ay": 0, "ya": 2, "as": 1, "se": 2}, 321, 0.497, None),
    # Kanako: EN 1 em todos (glifos EN mais estreitos); com os glifos JP: K-a 1 (folga 1 na linha de base, como o "Ku" aprovado),
    # a-n 1 (JP "an"), n-a 1, a-k 1 (o "a" não é haste de borda: no JP "an" = 1; com 2 lia-se "Kana ko"), k-o 1 (como o "ko" aprovado do CG305A).
    # Sombra superior 0,496 = núcleo da sombra do JP (os 51 valores < 0,44 são antisserrilhado da letra, não sombra); inferior = "View" do JP
    "CG310A": ("Visão da Kanako", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Ka": 1, "an": 1, "na": 1, "ak": 1, "ko": 1}, 321, 0.496, None),
    # Sena (21/11): composição-base com os vãos-padrão (tabela JP: S-e 1, e-n 1, n-a 1); sombra superior 0,504 = núcleo da sombra do JP,
    # inferior = "View" do JP (0,503). Os ajustes padronizados (s-ã, u-d, d-e) e eventuais pares de "Sena" entram depois, como variantes
    "CG311A": ("Visão da Sena", {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1, "Se": 1, "en": 1, "na": 1}, 321, 0.504, None),
}

# correção pontual de um trecho: fora da zona corrigida (x < x_corte), os pixels ficam EXATAMENTE como na versão anterior (fixos na
# paleta), para o reajuste global da paleta P8 não alterar o que já estava certo (faixa superior e "Visão da")
PRESERVAR = {"CG309A": ("candidatas/_HISTORICO_CG30x/CG309A_pt_manual_v1_Ay-2_REVOGADA.png", 380)}


def main(N):
    texto, vaos, x_ini, k_sup, k_inf = TEXTOS[N]; G = R.glifos()
    if k_inf is None:                                  # sombra inferior medida no "View" inteiro do JP (…_sombra.json)
        k_inf = json.load(open(C.TST / f"{N}_sombra.json"))["inferior_JP_View_inteiro"]["mediana"]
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
    v2 = C.SAI / f"{N}_fundo_limpo_v2.png"; fundo = v2 if v2.exists() else C.SAI / f"{N}_fundo_limpo.png"
    bg = np.array(Image.open(fundo).convert("RGBA")).astype(int); jp = C.jp(N)
    Ws, ps = Q.compor(G, "Mudança de perspectiva")
    old = Q.vao; Q.vao = lambda a, b: vaos.get(a + b, old(a, b))
    try:
        Wi, pi = Q.compor(G, texto)
    finally:
        Q.vao = old
    ts = np.where((Ws > 0.5).any(0))[0]; ti = np.where((Wi > 0.5).any(0))[0]
    try:
        P.K = k_sup; o1, m1, ox1 = P.aplicar(bg, Ws, 227, x_fim=255, x_fim_tinta=int(ts.max()))
        P.K = k_inf; o2, m2, ox2 = P.aplicar(o1, Wi, 244, x_ini=x_ini, x_ini_tinta=int(ti.min()))
    finally:
        P.K = 0.465
    tx = m1 | m2; fixos = ~tx; preservados = 0
    if N in PRESERVAR:
        ant = np.array(Image.open(C.OUT / PRESERVAR[N][0]).convert("RGBA")).astype(int); zona = np.zeros(tx.shape, bool); zona[:, :PRESERVAR[N][1]] = True
        manter = zona & ((ant != bg).any(-1) | tx); o2 = o2.copy(); o2[manter] = ant[manter]; fixos = fixos | manter; preservados = int(manter.sum())
    r, ncores = CAM.paleta_final(o2, jp, fixos); rr = r.astype(int)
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
    info = dict(fundo=str(fundo.relative_to(C.OUT)), sombra=dict(superior=k_sup, inferior=k_inf),
                superior=dict(texto="Mudança de perspectiva", x=[int(ox1 + ts.min()), int(ox1 + ts.max())], letras=pos(ps, ox1), vaos_visuais=gaps(Ws)),
                inferior=dict(texto=texto, x=[int(ox2 + ti.min()), int(ox2 + ti.max())], letras=pos(pi, ox2), vaos_visuais=gaps(Wi), vaos_por_par=vaos),
                glifos={c: g["fonte"] for c, g in G.items()}, cores=ncores, fora_do_texto_igual_ao_fundo=bool(((rr != bg).any(-1) & ~tx).sum() == 0),
                quantizacao_texto_max=int(np.abs(rr - o2).max(-1)[tx].max()), px_preservados_da_versao_anterior=preservados, ciclo_gim_px=int((dd != rr).any(-1).sum()), aviso_gim=bool(aviso),
                alfa_igual_JP=bool((rr[..., 3] == jp[..., 3]).all()), md5_png=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_pt_manual.json", "w"), indent=1, ensure_ascii=False)
    np.savez(C.TST / f"{N}_pt_manual_glifos.npz", **{f"c{ord(c)}": g["w"] for c, g in G.items()})
    print(json.dumps({k: v for k, v in info.items() if k != "glifos"}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
