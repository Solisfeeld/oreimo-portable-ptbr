#!/usr/bin/env python3
"""ORN149 PODRE — REFINAMENTO PONTUAL sobre a candidata do acabamento (02/12, pedido do Mike após rejeitar podre_vortice_en_02dez).
Base OBRIGATÓRIA: candidatas/d2/records/podre_vortice_acabamento_02dez/ORN149_ornament_acabamento.png (mesmo vórtice, mesmo brilho, mesmo
fundo; nada da rodada podre_vortice_en_02dez é usado).
  1. Fundo: recalculado pelo MESMO código do acabamento (regressão: sem mudanças reproduz o PNG base byte a byte). Na saída, todo pixel fora da
     região editada é COPIADO da base; dentro dela, a cor é quantizada para a própria paleta da base (256 cores) — paleta e fundo intactos.
  2. Letras: posições do anexo 15 (referencias_mike/ORN149_ref_letras_posicao_anexo15_02dez.png, edição do Mike no Paint sobre a 6×).
     Medido por casamento da aparência de cada letra (anexo registrado na grade 128 pelo personagem): O e D (+1,96 / −1,6), R (+3,58 / −3,18),
     E (−0,79 / −0,29), relativo ao P. Aplicado em px INTEIROS (letras idênticas, sem reamostrar): O, D (+2, −2), R (+4, −3), E (−1, 0).
  3. Cabinhos de fumaça: as plumas do ROTTEN acima do R, do T e do N, recortadas cada uma da camada vermelha do EN (só acima da borda
     superior da letra-origem) e coladas sem esticar acima de P (←R), D (←T), R (←T) e E (←N), seguindo a borda superior da letra-destino
     coluna a coluna. Camada própria, combinada com a borda por máximo.
Saída: candidatas/d2/records/podre_letras_cabinhos_02dez/
  build/venv/bin/python podre_letras_cabinhos_02dez.py [--regressao]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_vortice_acabamento_02dez as AC  # noqa: E402
import podre_vortice_en_02dez as VE  # noqa: E402  (só en_info: letras e camada vermelha do EN)
import podre_fundo_reconstruido_02dez as RB  # noqa: E402
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_P_O_cabelo_02dez as PO  # noqa: E402
import podre_refino_vortice_02dez as RV  # noqa: E402
import podre_fumaca_P_02dez as FP  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; OUT = M.C / "podre_letras_cabinhos_02dez"; BASE = M.C / "podre_vortice_acabamento_02dez/ORN149_ornament_acabamento.png"
DESLOC = {"O": (2, -2), "D": (2, -2), "R": (4, -3), "E": (-1, 0)}
# plumas do EN: letra-origem, caixa (y0, y1, x0, x1) no ícone EN
PLUMAS = {"R": ("R", (0, 9, 60, 75)), "T": ("T1", (6, 15, 89, 102)), "N": ("N", (22, 39, 111, 123))}
CABINHOS = {"P": "R", "D": "T", "R": "T", "E": "N"}
pmf = lambda a_: np.concatenate([a_[..., :3] * a_[..., 3:] / 255, a_[..., 3:]], -1)


def topo(m):
    """borda superior por coluna (interpolada, robusta a entalhes de 1–2 px)"""
    ys = np.where(m.any(0), np.argmax(m, 0).astype(float), np.nan); ok = ~np.isnan(ys); xs = np.where(ok)[0]
    yi = np.interp(np.arange(128), xs, ys[ok]); return ndi.minimum_filter1d(yi, 3), xs.min(), xs.max()


def recorta_pluma(h_en, letras_en, ks, caixa):
    """pluma do EN: só px da caixa acima da borda superior da letra-origem (≥1,5 px) e longe das demais letras"""
    y0, y1, x0, x1 = caixa; ms = letras_en[ks]; ys, _, _ = topo(ms)
    outras = np.logical_or.reduce([m for k, m in letras_en.items()]); dist = ndi.distance_transform_edt(~outras)
    YY, XX = np.mgrid[0:128, 0:128]; dy = ys[None, :] - YY
    p = np.where((YY >= y0) & (YY < y1) & (XX >= x0) & (XX < x1) & (dy >= 1.5), h_en, 0) * np.clip(dist - 0.5, 0, 1)
    w = p.sum(0); cx = float((w * np.arange(128)).sum() / w.sum())
    return p, ys, cx


def cabinhos(h_en, letras_en, pecas):
    out = np.zeros((128, 128)); todas = np.logical_or.reduce([c >= 0.5 for c in pecas.values()])
    for kt, kp in CABINHOS.items():
        ks, caixa = PLUMAS[kp]; p, ys, cx = recorta_pluma(h_en, letras_en, ks, caixa)
        _, s0, s1 = topo(letras_en[ks]); yt, t0, t1 = topo(pecas[kt] >= 0.5)
        txc = t0 + (cx - s0) / (s1 - s0) * (t1 - t0); dx = txc - cx                       # mesma posição relativa na largura da letra
        for x in range(max(0, int(caixa[2] + dx) - 2), min(128, int(caixa[3] + dx) + 3)):
            xs = x - dx; yS_topo = np.interp(xs, np.arange(128), ys)
            for y in range(max(0, int(yt[x]) - 20), int(np.ceil(yt[x]))):
                d = yt[x] - y
                if d < 1.5 or todas[y, x]:
                    continue
                out[y, x] = max(out[y, x], ndi.map_coordinates(p, [[yS_topo - d], [xs]], order=1)[0])
    return np.where(out < 0.04, 0, out)


def fundo_e_mascaras():
    """idêntico ao main() de podre_vortice_acabamento_02dez até o fundo, personagem e letras"""
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); ff, info = RC.fundo_limpo(jp, en)
    A = RB.arte(); pers_a, cran_a = RB.mascaras_arte(A, jp, en, info)
    alfa, cor, _ = AC.vortice(A, pers_a, cran_a)
    pm = np.concatenate([cor[None, None, :] * alfa[..., None], alfa[..., None] * 255], -1)
    opaco = pers_a | cran_a
    pm = np.where(opaco[..., None], np.concatenate([A, np.full(A.shape[:2] + (1,), 255.0)], -1), pm)
    q = RB.reduz(pm); bg = RC.de_pm(q).astype(np.float64); bg[bg[..., 3] == 0] = (255, 255, 255, 0)
    bg, ponta, faixa, cab_orig = PO.cabelo(bg, jp, en)
    persH = RB.reduz(np.dstack([pers_a.astype(np.float32)] * 4))[..., 3] >= 0.5; cranH = RB.reduz(np.dstack([cran_a.astype(np.float32)] * 4))[..., 3] >= 0.5
    pers = (persH & ~ponta & ~faixa) | (faixa & cab_orig)
    pecas, _ = FD.letras_hibrida(info)
    pecas["R"] = FD.perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], FD.DESLOC_E[0], 0), FD.DESLOC_E[1], 1)
    pecas["P"] = RV.topo_P(PO.haste_P(pecas["P"])); pecas["O"] = PO.desloca(pecas["O"], *PO.DESLOC_O); pecas["P"], _ = FP.acrescimo_P(pecas["P"])
    return jp, en, ff, info, bg, pers, cranH, pecas


def compoe(bg, pers, cranH, pecas, en, info, extra=None):
    D, qs, tab, _ = FD.quantis_en(en, info); h = FD.camada_vermelha(pecas, D, qs, tab, concavidades=False)
    if extra is not None:
        h = np.maximum(h, extra)
    h = RV.espacos_confinados(h, pecas)
    livre = ~(pers | ndi.binary_dilation(cranH, iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + pmf(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    return x, h, cl


def quantiza_livre(x):
    bruto = RC.de_pm(x); vis = bruto[..., 3] > 0
    qq, err = PR.refina(np.array([[255, 255, 255, 0]], np.uint8), bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = qq
    return o


def para_paleta(rgba, pal):
    """cor mais próxima da paleta da base (pré-multiplicada)"""
    a = rgba.reshape(-1, 4).astype(float); a = np.concatenate([a[:, :3] * a[:, 3:] / 255, a[:, 3:]], 1)
    p = pal.astype(float); p = np.concatenate([p[:, :3] * p[:, 3:] / 255, p[:, 3:]], 1)
    d = ((a[:, None, :] - p[None, :, :]) ** 2).sum(-1); i = d.argmin(1)
    return pal[i].reshape(rgba.shape), np.sqrt(d[np.arange(len(i)), i]).reshape(rgba.shape[:-1])


def main():
    regressao = "--regressao" in sys.argv
    base = np.array(Image.open(BASE).convert("RGBA"))
    jp, en, ff, info, bg, pers, cranH, pecas0 = fundo_e_mascaras()
    x0, h0, cl0 = compoe(bg, pers, cranH, pecas0, en, info)
    if regressao:
        o = quantiza_livre(x0); print("regressão: idêntico à base =", bool((o == base).all())); return
    OUT.mkdir(exist_ok=False)
    pecas = {k: (np.roll(np.roll(c, DESLOC[k][0], 0), DESLOC[k][1], 1) if k in DESLOC else c) for k, c in pecas0.items()}
    rt, letras_en, _ = VE.en_info(en, ff, info)
    h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    cab = cabinhos(h_en, letras_en, pecas)
    x1, h1, cl1 = compoe(bg, pers, cranH, pecas, en, info, extra=cab)
    novo = RC.de_pm(x1); velho = RC.de_pm(x0)
    muda = np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0
    regiao = ndi.binary_dilation(muda, iterations=1)
    pal = np.unique(base.reshape(-1, 4), axis=0)
    qn, err = para_paleta(novo[regiao], pal)
    o = base.copy(); o[regiao] = qn
    hv = h1 * (1 - cl1); hv0 = h0 * (1 - cl0)
    camadas = {"ORN149_ornament_cabinhos.png": o, "fundo_limpo.png": RC.de_pm(pmf(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl1[..., None], cl1[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "contorno_fumaca_base.png": RC.de_pm(np.concatenate([FD.VERM * hv0[..., None], hv0[..., None] * 255], -1)),
               "cabinhos_isolados.png": RC.de_pm(np.concatenate([FD.VERM * (cab * (1 - cl1))[..., None], (cab * (1 - cl1))[..., None] * 255], -1)),
               "plumas_en_origem.png": RC.de_pm(np.concatenate([FD.VERM * h_en[..., None], h_en[..., None] * 255], -1)),
               "regiao_editada.png": (np.dstack([regiao] * 3 + [np.ones_like(regiao)]) * 255).astype(np.uint8)}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    W = cl1 >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a_, b_: round(float(ndi.distance_transform_edt(~mk[a_])[mk[b_]].min()), 2)
    fora = ~regiao
    res = dict(base=str(BASE.relative_to(IF)), desloc_letras=DESLOC, cabinhos={k: PLUMAS[v][0] for k, v in CABINHOS.items()},
               letras=len(ids), folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               letras_iguais_a_base=bool(all((pecas[k] >= 0.5).sum() == (pecas0[k] >= 0.5).sum() for k in pecas0)),
               px_editados=int(regiao.sum()), fora_da_regiao_identico=bool((o[fora] == base[fora]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum()), EN=int((en[..., 3] == 0).sum())),
               personagem_sem_tinta=bool((h1[pers] == 0).all() and (cl1[pers] == 0).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), paleta_subconjunto_da_base=bool(np.isin(np.unique(o.reshape(-1, 4), axis=0).view([("", o.dtype)] * 4), pal.view([("", pal.dtype)] * 4)).all()),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_cabinhos.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
