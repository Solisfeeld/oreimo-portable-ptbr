#!/usr/bin/env python3
"""ORN149 PODRE — vórtice e fumaça pelo ROTTEN (02/12, pedido do Mike), base = podre_vortice_acabamento_02dez (mesmas letras, personagem,
cabelo, caveira, brilho até a linha azul e saída dos braços em V).
  1. Vórtice: a arte definitiva desenha a MESMA espiral do jogo (36 braços, k = 1,192 por px do ícone); a espiral geométrica passa a ter o
     centro e a fase medidos nos traços visíveis do EN (ícone (63,67; 63,43), fase −0,032). Os braços afinam e esmaecem juntos pela envoltória
     dos próprios traços do EN (onde o EN mostra o vórtice) ou da arte (onde não mostra): largura do braço ∝ √E e intensidade ∝ E^0,6 —
     dissipação progressiva, sem terminação abrupta. Onde o EN mostra o vórtice limpo (longe das letras dele, da personagem e da saída dos
     braços), os px são os DO PRÓPRIO EN (mesma fase, transição de ~2 px). Vermelho do vórtice = o do EN (244, 0, 1).
  2. Fumaça das letras: transplantada do EN — as plumas acima do R, dos T e do N (camada vermelha do EN acima do topo de cada letra,
     1,5–9 px) copiadas para o topo das letras do PODRE coluna a coluna (posição proporcional na borda superior, mesma altura): P←R, D←T,
     O←T, R←N, E←N (o T menor não serve de origem: acima dele fica a base do T maior). A borda colada às letras continua o perfil do ROTTEN (sem a fumaça sintética por ruído).
Saída: candidatas/d2/records/podre_vortice_en_02dez/ (ORN149_ornament_en.png, fundo_limpo.png, vortice_isolado.png, vortice_arte.png,
       lettering_isolado.png, contorno_fumaca_visivel.png, fumaca_en_origem.png, medidas.json)
  build/venv/bin/python podre_vortice_en_02dez.py"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fundo_reconstruido_02dez as RB  # noqa: E402
import podre_vortice_acabamento_02dez as AC  # noqa: E402
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_P_O_cabelo_02dez as PO  # noqa: E402
import podre_refino_vortice_02dez as RV  # noqa: E402
import podre_fumaca_P_02dez as FP  # noqa: E402
import podre_composicao_02dez as PC  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_vortice_en_02dez")); ATUAL = M.C / "podre_vortice_acabamento_02dez/ORN149_ornament_acabamento.png"
x0_, y0_, s_ = FD.REG
ESP_EN = dict(cx=x0_ + s_ * (63.67 + 0.5) - 0.5, cy=y0_ + s_ * (63.43 + 0.5) - 0.5, N=36, k=1.192 / s_, fase=-0.032)
COR_EN = np.array([244., 0., 1.])
MAPA_FUMACA = {"P": "R", "D": "T1", "O": "T1", "R": "N", "E": "N"}
YY, XX = np.mgrid[0:128, 0:128]


def en_info(en, ff, info):
    rt = PC.Rotten(en, ff.astype(np.float32)); W = rt.cw >= 0.5
    lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min())
    letras = {k: lab == i for k, i in zip(["R", "O", "T1", "T2", "E", "N"], ids)}
    a = en[..., 3] / 255; red = (en[..., 0] - np.maximum(en[..., 1], en[..., 2])) > 120
    wl = (np.minimum(en[..., 1], en[..., 2]) > 150) & (en[..., 3] > 150)
    vis = ~ndi.binary_dilation(wl, iterations=6) & ~ndi.binary_dilation(info["personagem"], iterations=4) & ~ndi.binary_dilation(info["caveira"], iterations=3) & (red | (a < 0.3))
    return rt, letras, vis


def envoltoria_en(en, vis):
    a = en[..., 3] / 255; red = (en[..., 0] - np.maximum(en[..., 1], en[..., 2])) > 120
    E = ndi.gaussian_filter(ndi.maximum_filter(np.where(vis & red, a, 0), size=5), 0.8)
    w = np.clip(ndi.gaussian_filter(ndi.binary_erosion(vis, iterations=1).astype(float), 1.5) * 1.4, 0, 1)
    return np.clip(E, 0, 1), w


def para_arte(m1):
    """mapa 128 (float) → grade da arte (bilinear)"""
    yy, xx = np.mgrid[0:972, 0:972].astype(np.float64)
    i = (yy + 0.5 - y0_) / s_ - 0.5; j = (xx + 0.5 - x0_) / s_ - 0.5
    return ndi.map_coordinates(m1.astype(np.float64), [i, j], order=1, mode="nearest")


def vortice(A, pers_a, cran_a, E_en_a, w_en_a):
    H_, W_ = A.shape[:2]; yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float64); E_ = ESP_EN
    a = np.clip(1 - A.min(-1) / 255, 0, 1); verm = (A[..., 0] - np.maximum(A[..., 1], A[..., 2])) > 60
    r = np.hypot(xx - E_["cx"], yy - E_["cy"]); th = np.arctan2(yy - E_["cy"], xx - E_["cx"])
    psi = E_["N"] * th + E_["k"] * r - E_["fase"]; u = np.mod(psi, 2 * np.pi) / (2 * np.pi)
    fase_px = np.hypot(E_["k"], E_["N"] / np.maximum(r, 1)) / (2 * np.pi)
    s = np.mod(u - AC.GAP_C + 0.5, 1.0) - 0.5; gid = np.mod(np.floor(psi / (2 * np.pi) - AC.GAP_C + 0.5), E_["N"])
    rc = np.hypot(xx - AC.GLOW_C[0], yy - AC.GLOW_C[1])
    r_fim = AC.R_GLOW + 28 * (AC.hash01(gid, 1) - 0.5); L = 55 + 45 * AC.hash01(gid, 2)
    tau = np.clip((rc - r_fim) / L, 0, 1); dc = ndi.distance_transform_edt(~cran_a); tau = np.where(dc < 40, 0.0, tau)
    # envoltória: EN onde ele mostra o vórtice; arte onde não mostra; plena junto ao brilho
    fora_pers = ~ndi.binary_dilation(pers_a | cran_a, iterations=4); longe_aura = ndi.distance_transform_edt(~pers_a) > 45
    Ea = ndi.gaussian_filter(ndi.maximum_filter(np.where(fora_pers & longe_aura & verm, a, 0), size=21), 3); Ea = np.clip((Ea - 0.08) / 0.92, 0, 1)
    t = np.clip((r - RB.R_DENTRO) / (RB.R_FORA - RB.R_DENTRO), 0, 1); t = t * t * (3 - 2 * t); Ea = np.clip(Ea * t + (1 - t), 0, 1)
    E = w_en_a * E_en_a + (1 - w_en_a) * Ea
    E = np.where(rc < AC.R_GLOW + 60, np.maximum(E, np.clip((AC.R_GLOW + 60 - rc) / 40, 0, 1)), E)
    hw = AC.GAP_HW * tau
    hw = hw + (0.5 - hw) * 0.75 * (1 - np.sqrt(np.clip(E, 0, 1)))                                   # o braço afina com a dissipação
    vao = np.clip((hw - np.abs(s)) / (2.0 * fase_px) + 0.5, 0, 1) * np.clip((hw / fase_px - 4.0) / 6.0, 0, 1)   # bico termina limpo: vão < ~1 px do ícone some
    some = np.clip(((0.5 - hw) / (2.0 * fase_px)), 0, 1); some = np.where(E >= 0.999, 1.0, some)      # braço fino demais some sem degrau (fora do brilho)
    braco = (1 - vao) * some
    s_est = np.where(hw > 1e-4, s * AC.GAP_HW / np.maximum(hw, 1e-4), 9.0)
    sec = AC.SEC_H * np.clip(1 - np.abs(s_est - AC.SEC_S) / AC.SEC_W, 0, 1) * (np.abs(s) < hw) * tau
    v = np.maximum(braco, sec) * np.clip(E, 0, 1) ** 0.6
    d = ndi.distance_transform_edt(~pers_a); larg = 20 + 40 * np.clip((r - 300) / 60.0, 0, 1)
    aura = np.where(verm, a, 0) * np.clip((larg - d) / (0.7 * larg), 0, 1)
    return np.maximum(v, aura), v


def bordas_topo(m):
    """y do topo de cada coluna da letra (nan fora)"""
    ys = np.where(m.any(0), np.argmax(m, 0).astype(float), np.nan); xs = np.where(m.any(0))[0]
    return ys, xs.min(), xs.max()


def fumaca_transplantada(h_en, letras_en, pecas):
    """para cada px acima de uma letra do PODRE: altura exata acima da borda superior (por coluna) e posição proporcional na largura da
    letra → lê a pluma do EN na mesma altura acima da letra-origem (bilinear). Sem ruído, sem amostragem em degraus."""
    out = np.zeros((128, 128)); todas = np.logical_or.reduce([c >= 0.5 for c in pecas.values()])
    dist_en = ndi.distance_transform_edt(~np.logical_or.reduce(list(letras_en.values())))
    for kt, ks in MAPA_FUMACA.items():
        mt = pecas[kt] >= 0.5; ms = letras_en[ks]
        yt, xt0, xt1 = bordas_topo(mt); ys_, xs0, xs1 = bordas_topo(ms)
        ys_i = np.interp(np.arange(128), np.where(~np.isnan(ys_))[0], ys_[~np.isnan(ys_)])          # topo da origem sem buracos
        ys_i = ndi.minimum_filter1d(ys_i, 5)        # topo robusto: ignora entalhes (ex.: vão do N), que levavam a amostra para a borda da própria letra
        for x in range(xt0, xt1 + 1):
            if np.isnan(yt[x]):
                continue
            tt = (x - xt0) / max(xt1 - xt0, 1); xsf = xs0 + tt * (xs1 - xs0)
            ytop_s = np.interp(xsf, np.arange(128), ys_i)
            for y in range(max(0, int(yt[x]) - 10), int(yt[x])):
                dy = yt[x] - y
                if dy < 1.5 or todas[y, x]:
                    continue
                yS = ytop_s - dy
                if yS < 0:
                    continue
                guarda = np.clip(ndi.map_coordinates(dist_en, [[yS], [xsf]], order=1)[0] - 0.5, 0, 1)   # nada colado nas letras do EN
                out[y, x] = max(out[y, x], guarda * ndi.map_coordinates(h_en, [[yS], [xsf]], order=1)[0])
    return np.where(out < 0.06, 0, out), None


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); ff, info = RC.fundo_limpo(jp, en)
    rt, letras_en, vis_en = en_info(en, ff, info)
    A = RB.arte(); pers_a, cran_a = RB.mascaras_arte(A, jp, en, info)
    Eicon, wicon = envoltoria_en(en, vis_en)
    alfa, v = vortice(A, pers_a, cran_a, para_arte(Eicon), para_arte(wicon))
    pm = np.concatenate([COR_EN[None, None, :] * alfa[..., None], alfa[..., None] * 255], -1)
    opaco = pers_a | cran_a
    pm = np.where(opaco[..., None], np.concatenate([A, np.full(A.shape[:2] + (1,), 255.0)], -1), pm)
    q = RB.reduz(pm); bg = RC.de_pm(q).astype(np.float64); bg[bg[..., 3] == 0] = (255, 255, 255, 0)
    # px do próprio EN onde ele mostra o vórtice limpo (fora da saída dos braços / brilho)
    gx, gy = (AC.GLOW_C[0] + 0.5 - x0_) / s_ - 0.5, (AC.GLOW_C[1] + 0.5 - y0_) / s_ - 0.5
    rci = np.hypot(XX - gx, YY - gy); usa = ndi.binary_erosion(vis_en, iterations=1) & (rci > AC.R_GLOW / s_ + 15)
    w = np.clip(ndi.gaussian_filter(usa.astype(float), 1.0) * 1.5, 0, 1) * usa
    pmf = lambda a_: np.concatenate([a_[..., :3] * a_[..., 3:] / 255, a_[..., 3:]], -1)
    enp = en.astype(float).copy(); enp[..., :3] = np.where(((en[..., 0] - np.maximum(en[..., 1], en[..., 2])) > 120)[..., None], COR_EN, en[..., :3])
    bgpm = w[..., None] * pmf(enp) + (1 - w[..., None]) * pmf(bg); bg = RC.de_pm(bgpm).astype(np.float64); bg[bg[..., 3] == 0] = (255, 255, 255, 0)
    bg, ponta, faixa, cab_orig = PO.cabelo(bg, jp, en)
    persH = RB.reduz(np.dstack([pers_a.astype(np.float32)] * 4))[..., 3] >= 0.5; cranH = RB.reduz(np.dstack([cran_a.astype(np.float32)] * 4))[..., 3] >= 0.5
    pers = (persH & ~ponta & ~faixa) | (faixa & cab_orig)
    pecas, _ = FD.letras_hibrida(info)
    pecas["R"] = FD.perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], FD.DESLOC_E[0], 0), FD.DESLOC_E[1], 1)
    pecas["P"] = RV.topo_P(PO.haste_P(pecas["P"])); pecas["O"] = PO.desloca(pecas["O"], *PO.DESLOC_O); pecas["P"], _ = FP.acrescimo_P(pecas["P"])
    D, qs, tab, _ = FD.quantis_en(en, info)
    h_borda = FD.camada_vermelha(pecas, D, qs, {"acima": tab["resto"], "resto": tab["resto"]}, concavidades=False)   # só a borda do ROTTEN
    h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    fum, _ = fumaca_transplantada(h_en, letras_en, pecas)
    h = 1 - (1 - h_borda) * (1 - fum); h = RV.espacos_confinados(h, pecas)
    livre = ~(pers | ndi.binary_dilation(cranH, iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + pmf(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    bruto = RC.de_pm(x); vis = bruto[..., 3] > 0
    qq, err = PR.refina(np.array([[255, 255, 255, 0]], np.uint8), bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = qq
    hv = h * (1 - cl)
    vortice_isolado = RC.de_pm(np.where((~pers & ~cranH)[..., None], pmf(bg), 0))
    camadas = {"ORN149_ornament_en.png": o, "fundo_limpo.png": RC.de_pm(pmf(bg)), "vortice_isolado.png": vortice_isolado,
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "fumaca_en_origem.png": RC.de_pm(np.concatenate([FD.VERM * h_en[..., None], h_en[..., None] * 255], -1) * (1 - rt.cw[..., None]) + np.concatenate([np.full(3, 255.) * rt.cw[..., None], rt.cw[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    vis_arte = (255 - alfa[..., None] * (255 - COR_EN[None, None, :])).clip(0, 255).astype(np.uint8)
    vis_arte = np.where(opaco[..., None], A.astype(np.uint8), vis_arte); p = OUT / "vortice_arte.png"; Image.fromarray(vis_arte).save(p); p.chmod(0o444)
    at = np.array(Image.open(ATUAL).convert("RGBA")).astype(float)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a_, b_: round(float(ndi.distance_transform_edt(~mk[a_])[mk[b_]].min()), 2)
    ref = np.array(Image.open(M.C / "podre_fumaca_P_02dez/lettering_isolado.png").convert("RGBA"))[..., 3].astype(int)
    res = dict(base=str(ATUAL.relative_to(IF)), espiral_en_arte={k: round(float(v_), 4) for k, v_ in ESP_EN.items()}, mapa_fumaca=MAPA_FUMACA,
               px_do_en_no_vortice=int((w > 0.5).sum()), fumaca_transplantada_px=int((fum > 0.06).sum()), letras=len(ids),
               folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               letras_identicas_a_atual=bool(np.abs(camadas["lettering_isolado.png"][..., 3].astype(int) - ref).max() <= 3),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), atual=int((at[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum()), EN=int((en[..., 3] == 0).sum())),
               personagem_sem_tinta=bool((h[pers] == 0).all() and (cl[pers] == 0).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_en.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
