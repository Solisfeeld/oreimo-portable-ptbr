#!/usr/bin/env python3
"""ORN149 PODRE — FUNDO RECONSTRUÍDO do zero a partir da arte limpa definitiva (02/12, pedido do Mike), em alta resolução (grade da arte,
972 px ≈ 7,13 px por px do ícone), com UMA redução final para 128 e UMA quantização. Camadas:
  1. Vórtice: espiral de Arquimedes de 36 braços medida na própria arte (centro (482, 480) na arte, fase = 36·θ + 0,167·r; resíduo de fase
     ≤ 0,25 rad de r 230 a 410). Todos os braços desenhados geometricamente com o perfil MEDIDO nos anéis limpos (r 300–380: braço principal
     largo + braço secundário fino, como na arte; sem o brilho que a média trazia entre eles) e com a dissipação da PRÓPRIA arte (envoltória
     local dos traços); por dentro (r ≤ 300), onde a arte é irregular e coberta pelo brilho, braços plenos; transição 300–340.
  2. Brilho vermelho central: contido no círculo azul do Mike (centro (482,5; 505,8), raio 185,4 px na arte = 26 px no ícone): pleno até
     25 px antes da borda e dissipação suave (cosseno) até a borda; a caveira (e 40 px em volta) sempre no brilho pleno; os braços atravessam
     a dissipação (combinação 1 − (1 − v)(1 − g)), sem aro.
  3. Aura da personagem: o vermelho da própria arte em volta da silhueta, como no JP: larga (até 60 px da arte ≈ 8 px do ícone) em volta
     do corpo e estreita (20 px) junto ao centro do vórtice (entre a cabeça e as letras), onde o brilho fica contido no círculo.
  4. Personagem e caveira: px da arte, opacos (personagem = silhueta opaca não vermelha do JP/EN fora do texto, refinada na resolução da arte;
     crânio = branco cercado de vermelho + o anel de brilho dele). Cabelo junto ao P: silhueta do JP/EN (podre_P_O_cabelo_02dez.cabelo).
  5–6. Letras brancas, contornos e fumaça: as MESMAS da PT atual (podre_fumaca_P_02dez: P com perna/topo/acréscimo, O, D, R, E; borda e
     fumaça pelo ROTTEN; miolos e frestas só com o filete, mostrando o fundo).
Saída: candidatas/d2/records/podre_fundo_reconstruido_02dez/ (ORN149_ornament_reconstruido.png, fundo_limpo.png, vortice_arte.png,
       lettering_isolado.png, contorno_fumaca_visivel.png, medidas.json)
  build/venv/bin/python podre_fundo_reconstruido_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_P_O_cabelo_02dez as PO  # noqa: E402
import podre_refino_vortice_02dez as RV  # noqa: E402
import podre_fumaca_P_02dez as FP  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_fundo_reconstruido_02dez")); ATUAL = M.C / "podre_fumaca_P_02dez/ORN149_ornament_fumaca_P.png"
REG = FD.REG                                                         # arte = x0 + s·(ícone + 0,5) − 0,5
ESP = dict(cx=482.0, cy=480.0, N=36, k=0.167, fase=0.346)            # espiral medida (ver docstring)
CIRC = (482.5, 505.8, 185.4)                                         # círculo azul na arte
R_DENTRO, R_FORA = 300.0, 340.0                                      # geométrico até 300; arte a partir de 340


def arte():
    A = FD.ler_rgb(FD.FUNDO); A[:30] = 255; A[942:] = 255; A[:, :29] = 255; A[:, 941:] = 255; return A


def icone_para_arte(m1):
    x0, y0, s = REG; yy, xx = np.mgrid[0:972, 0:972]
    i = np.clip(np.floor((yy + 0.5 - y0) / s).astype(int), 0, 127); j = np.clip(np.floor((xx + 0.5 - x0) / s).astype(int), 0, 127)
    return m1[i, j]


def perfil_medido(a, u, r):
    """perfil do braço (fase u ∈ [0,1)) nos anéis limpos, normalizado: vão principal → 0, centro do braço → 1"""
    con = ndi.maximum_filter(a, 9) - ndi.minimum_filter(a, 9); m = (r >= 300) & (r < 380) & (con > 0.3)
    b = np.clip((u * 40).astype(int), 0, 39); p = np.array([a[m & (b == i)].mean() for i in range(40)])
    p = (p - p.min()) / (p.max() - p.min()); return p


def vortice(A, pers_a, cran_a):
    H_, W_ = A.shape[:2]; yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float64)
    a = np.clip(1 - A.min(-1) / 255, 0, 1); verm = (A[..., 0] - np.maximum(A[..., 1], A[..., 2])) > 60
    r = np.hypot(xx - ESP["cx"], yy - ESP["cy"]); th = np.arctan2(yy - ESP["cy"], xx - ESP["cx"])
    u = np.mod(ESP["N"] * th + ESP["k"] * r - ESP["fase"], 2 * np.pi) / (2 * np.pi)
    p = perfil_medido(np.where(verm, a, 0), u, r)
    p2 = np.clip((p - 0.12) / 0.88, 0, 1)                                                           # sem o brilho que a média trazia entre os braços
    pp = np.concatenate([p2, p2[:1]]); geo = np.interp(u * 40, np.arange(41), pp)                    # braços geométricos (perfil periódico)
    # dissipação dos braços = a da própria arte (envoltória local dos traços, sem a personagem); por dentro (r < 300) plena
    fora_pers = ~ndi.binary_dilation(pers_a | cran_a, iterations=4)
    longe_aura = ndi.distance_transform_edt(~pers_a) > 45                                           # envoltória medida só nos traços, longe da aura
    E = ndi.gaussian_filter(ndi.maximum_filter(np.where(fora_pers & longe_aura & verm, a, 0), size=21), 3)
    E = np.clip((E - 0.08) / 0.92, 0, 1)                                                           # sem a cauda fraca (onde a arte já é branca)
    t = np.clip((r - R_DENTRO) / (R_FORA - R_DENTRO), 0, 1); t = t * t * (3 - 2 * t)
    E = np.clip(E * t + (1 - t), 0, 1)
    v = geo * E
    cx, cy, R = CIRC; rc = np.hypot(xx - cx, yy - cy)
    g = np.clip((R - rc) / 25.0, 0, 1); g = 0.5 - 0.5 * np.cos(np.pi * g)                            # brilho: pleno até 25 px antes da borda azul
    dc = ndi.distance_transform_edt(~cran_a)
    g = np.maximum(g, np.clip((40 - dc) / 20.0, 0, 1) * (rc < R))                                     # a caveira fica sempre no brilho pleno
    d = ndi.distance_transform_edt(~pers_a)
    larg = 20 + 40 * np.clip((r - 300) / 60.0, 0, 1)                                                 # aura da arte: larga em volta do corpo, estreita junto ao centro
    aura = np.where(verm, a, 0) * np.clip((larg - d) / (0.7 * larg), 0, 1)
    alfa = 1 - (1 - v) * (1 - g); alfa = np.maximum(alfa, aura)
    cor = np.median(A[verm & (a > 0.97) & (rc < R - 60)], axis=0) if (verm & (a > 0.97)).any() else np.array([240., 0, 0])
    return alfa, cor, dict(v=v, g=g, aura=aura, perfil=p2, E=E)


def mascaras_arte(A, jp, en, info):
    """personagem e crânio na resolução da arte"""
    _, fi = RV.fundo_rgba(FD.fundo_128(), jp, en, info)
    pers1 = fi["opaco"] & ~ndi.binary_dilation(fi["cranio"], iterations=2)
    P = icone_para_arte(pers1)
    naoverm = (A[..., 0] - np.maximum(A[..., 1], A[..., 2])) < 70; naobranco = A.min(-1) < 232
    pers = (ndi.binary_dilation(P, iterations=10) & naoverm & naobranco) | ndi.binary_erosion(P, iterations=6)
    pers = ndi.binary_opening(ndi.binary_fill_holes(pers), iterations=1)
    Wt = A.min(-1) > 170; lab, n = ndi.label(Wt); borda = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))); cr = np.zeros(Wt.shape, bool)
    for i in range(1, n + 1):
        if i in borda:
            continue
        k = lab == i; ys, xs = np.where(k)
        if k.sum() >= 300 and 420 <= xs.mean() <= 700 and 280 <= ys.mean() <= 530:
            cr |= k
    cr = ndi.binary_fill_holes(ndi.binary_closing(cr, iterations=3)); cr_anel = ndi.binary_dilation(cr, iterations=6)
    return pers & ~cr_anel, cr_anel


def reduz(rgba_pm):
    x0, y0, s = REG; K = 8
    Mi = np.float32([[s / K, 0, x0 + s / (2 * K) - 0.5], [0, s / K, y0 + s / (2 * K) - 0.5]])
    big = cv2.warpAffine(rgba_pm.astype(np.float32), Mi, (128 * K, 128 * K), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    return big.reshape(128, K, 128, K, 4).mean((1, 3))


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); _, info = RC.fundo_limpo(jp, en)
    A = arte(); pers_a, cran_a = mascaras_arte(A, jp, en, info)
    alfa, cor, dbg = vortice(A, pers_a, cran_a)
    # composição na resolução da arte (pré-multiplicada): vermelho  ←  personagem/crânio (opacos, px da arte)
    pm = np.concatenate([cor[None, None, :] * alfa[..., None], alfa[..., None] * 255], -1)
    opaco = pers_a | cran_a
    pm = np.where(opaco[..., None], np.concatenate([A, np.full(A.shape[:2] + (1,), 255.0)], -1), pm)
    q = reduz(pm); bg = RC.de_pm(q).astype(np.float64)
    bg[bg[..., 3] == 0] = (255, 255, 255, 0)
    bg, ponta, faixa, cab_orig = PO.cabelo(bg, jp, en)
    persH = reduz(np.dstack([pers_a.astype(np.float32)] * 4))[..., 3] >= 0.5; cranH = reduz(np.dstack([cran_a.astype(np.float32)] * 4))[..., 3] >= 0.5
    pers = (persH & ~ponta & ~faixa) | (faixa & cab_orig)
    # letras, contornos e fumaça: idênticos à PT atual
    pecas, _ = FD.letras_hibrida(info)
    pecas["R"] = FD.perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], FD.DESLOC_E[0], 0), FD.DESLOC_E[1], 1)
    pecas["P"] = RV.topo_P(PO.haste_P(pecas["P"])); pecas["O"] = PO.desloca(pecas["O"], *PO.DESLOC_O); pecas["P"], _ = FP.acrescimo_P(pecas["P"])
    D, qs, tab, rt = FD.quantis_en(en, info); h = FD.camada_vermelha(pecas, D, qs, tab, concavidades=False); h = RV.espacos_confinados(h, pecas)
    livre = ~(pers | ndi.binary_dilation(cranH, iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    pmf = lambda a_: np.concatenate([a_[..., :3] * a_[..., 3:] / 255, a_[..., 3:]], -1)
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + pmf(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    bruto = RC.de_pm(x); vis = bruto[..., 3] > 0
    qq, err = PR.refina(np.array([[255, 255, 255, 0]], np.uint8), bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = qq
    hv = h * (1 - cl)
    camadas = {"ORN149_ornament_reconstruido.png": o, "fundo_limpo.png": RC.de_pm(pmf(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    va = np.dstack([np.full(A.shape[:2], 255, np.uint8)] * 3 + [(255 * (1 - alfa) * 0).astype(np.uint8)])          # (placeholder não salvo)
    vis_arte = (255 - alfa[..., None] * (255 - cor[None, None, :])).clip(0, 255).astype(np.uint8)              # camada vermelha sobre branco, na arte
    vis_arte = np.where(opaco[..., None], A.astype(np.uint8), vis_arte); p = OUT / "vortice_arte.png"; Image.fromarray(vis_arte).save(p); p.chmod(0o444)
    at = np.array(Image.open(ATUAL).convert("RGBA")).astype(float)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a_, b_: round(float(ndi.distance_transform_edt(~mk[a_])[mk[b_]].min()), 2)
    res = dict(base_letras=str(ATUAL.relative_to(IF)), arte=str(FD.FUNDO.relative_to(IF)), espiral=ESP, circulo_arte=CIRC, faixa_geometrica_ate=R_DENTRO, arte_a_partir_de=R_FORA,
               perfil_braco=[round(float(v), 2) for v in dbg["perfil"]], cor_vermelho=[int(c) for c in cor], letras=len(ids),
               folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               letras_identicas_a_atual=bool(np.abs(camadas["lettering_isolado.png"][..., 3].astype(int) - np.array(Image.open(M.C / "podre_fumaca_P_02dez/lettering_isolado.png").convert("RGBA"))[..., 3].astype(int)).max() <= 3),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), atual=int((at[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum())),
               personagem_sem_tinta=bool((h[pers] == 0).all() and (cl[pers] == 0).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_reconstruido.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
