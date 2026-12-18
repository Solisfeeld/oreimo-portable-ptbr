#!/usr/bin/env python3
"""ORN149 PODRE — ACABAMENTO do vórtice (02/12, pedido do Mike), base = podre_fundo_reconstruido_02dez (mesma espiral medida na arte,
mesmas letras, personagem, caveira, aura e cabelo). Muda só a ligação entre o brilho central e os braços:
  1. Brilho maior, até a linha azul do anexo 13 (referencias_mike/ORN149_ref_brilho_linha_anexo13_02dez.png; no ícone a linha vai de (59, 35)
     a (82, 41), a ~29 px do centro do círculo — antes 26): raio 206 px na arte.
  2. Os braços SAEM do brilho como na arte original: os vãos entre eles afunilam em ponta ("V"), cada um terminando num raio e com um
     comprimento de afunilamento próprios (pseudoaleatórios, fixos por vão: término ±14 px, afunilamento 55–100 px na arte) — nada termina
     numa linha reta comum ("L"). Geometria pura, sem desfoque: largura do vão = largura medida × fator de afunilamento; o braço fino
     interno estreita junto; dentro das pontas os braços se fundem em vermelho cheio (o próprio brilho). Bordas com antisserrilhado de 2 px
     da arte (como o traço original). Fora do brilho, envoltória (dissipação) da própria arte, como antes.
Tudo na resolução da arte; uma redução para 128 e uma quantização.
Saída: candidatas/d2/records/podre_vortice_acabamento_02dez/ (ORN149_ornament_acabamento.png, fundo_limpo.png, vortice_arte.png,
       lettering_isolado.png, contorno_fumaca_visivel.png, medidas.json)
  build/venv/bin/python podre_vortice_acabamento_02dez.py"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fundo_reconstruido_02dez as RB  # noqa: E402
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_P_O_cabelo_02dez as PO  # noqa: E402
import podre_refino_vortice_02dez as RV  # noqa: E402
import podre_fumaca_P_02dez as FP  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_vortice_acabamento_02dez")); ATUAL = M.C / "podre_fundo_reconstruido_02dez/ORN149_ornament_reconstruido.png"
GLOW_C = (482.5, 505.8); R_GLOW = 206.6                       # centro do círculo azul; raio até a linha do anexo 13 (≈ 29 px do ícone)
GAP_C, GAP_HW = 0.51, 0.265                                   # centro e meia-largura do vão no perfil medido (fase)
SEC_S, SEC_W, SEC_H = -0.045, 0.035, 0.22                     # braço fino interno (posição no vão, meia-largura, intensidade)


def hash01(m, sal):
    return np.mod(np.sin(m * 12.9898 + sal * 78.233) * 43758.5453, 1.0)


def vortice(A, pers_a, cran_a):
    H_, W_ = A.shape[:2]; yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float64); E_ = RB.ESP
    a = np.clip(1 - A.min(-1) / 255, 0, 1); verm = (A[..., 0] - np.maximum(A[..., 1], A[..., 2])) > 60
    r = np.hypot(xx - E_["cx"], yy - E_["cy"]); th = np.arctan2(yy - E_["cy"], xx - E_["cx"])
    psi = E_["N"] * th + E_["k"] * r - E_["fase"]; u = np.mod(psi, 2 * np.pi) / (2 * np.pi)
    grad = np.hypot(E_["k"], E_["N"] / np.maximum(r, 1)); fase_px = grad / (2 * np.pi)                # fase por px da arte
    s = np.mod(u - GAP_C + 0.5, 1.0) - 0.5                                                             # posição no período, 0 = centro do vão
    gid = np.mod(np.floor(psi / (2 * np.pi) - GAP_C + 0.5), E_["N"])                                   # índice do vão (fixo ao longo dele)
    rc = np.hypot(xx - GLOW_C[0], yy - GLOW_C[1])
    r_fim = R_GLOW + 28 * (hash01(gid, 1) - 0.5); L = 55 + 45 * hash01(gid, 2)
    tau = np.clip((rc - r_fim) / L, 0, 1)                                                              # 0 = vão fechado (ponta), 1 = vão pleno
    dc = ndi.distance_transform_edt(~cran_a); tau = np.where(dc < 40, 0.0, tau)                        # a caveira sempre no vermelho cheio
    hw = GAP_HW * tau
    vao = np.clip((hw - np.abs(s)) / (2.0 * fase_px) + 0.5, 0, 1) * np.clip(hw / (2.0 * fase_px), 0, 1)   # vão (1) com 2 px de antisserrilhado; some na ponta
    borda = 1 - vao
    s_est = np.where(hw > 1e-4, s * GAP_HW / np.maximum(hw, 1e-4), 9.0)                               # posição no vão "esticado"
    sec = SEC_H * np.clip(1 - np.abs(s_est - SEC_S) / SEC_W, 0, 1) * (np.abs(s) < hw)
    geo = np.maximum(borda, sec)
    fora_pers = ~ndi.binary_dilation(pers_a | cran_a, iterations=4); longe_aura = ndi.distance_transform_edt(~pers_a) > 45
    E = ndi.gaussian_filter(ndi.maximum_filter(np.where(fora_pers & longe_aura & verm, a, 0), size=21), 3); E = np.clip((E - 0.08) / 0.92, 0, 1)
    t = np.clip((r - RB.R_DENTRO) / (RB.R_FORA - RB.R_DENTRO), 0, 1); t = t * t * (3 - 2 * t); E = np.clip(E * t + (1 - t), 0, 1)
    E = np.where(rc < R_GLOW + 60, np.maximum(E, np.clip((R_GLOW + 60 - rc) / 40, 0, 1)), E)           # junto ao brilho os braços são plenos
    v = geo * E
    d = ndi.distance_transform_edt(~pers_a); larg = 20 + 40 * np.clip((r - 300) / 60.0, 0, 1)
    aura = np.where(verm, a, 0) * np.clip((larg - d) / (0.7 * larg), 0, 1)
    alfa = np.maximum(v, aura)
    cor = np.median(A[verm & (a > 0.97) & (rc < R_GLOW - 60)], axis=0)
    return alfa, cor, dict(tau=tau)


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); _, info = RC.fundo_limpo(jp, en)
    A = RB.arte(); pers_a, cran_a = RB.mascaras_arte(A, jp, en, info)
    alfa, cor, dbg = vortice(A, pers_a, cran_a)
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
    camadas = {"ORN149_ornament_acabamento.png": o, "fundo_limpo.png": RC.de_pm(pmf(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    vis_arte = (255 - alfa[..., None] * (255 - cor[None, None, :])).clip(0, 255).astype(np.uint8)
    vis_arte = np.where(opaco[..., None], A.astype(np.uint8), vis_arte); p = OUT / "vortice_arte.png"; Image.fromarray(vis_arte).save(p); p.chmod(0o444)
    at = np.array(Image.open(ATUAL).convert("RGBA")).astype(float)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a_, b_: round(float(ndi.distance_transform_edt(~mk[a_])[mk[b_]].min()), 2)
    ref = np.array(Image.open(M.C / "podre_fumaca_P_02dez/lettering_isolado.png").convert("RGBA"))[..., 3].astype(int)
    res = dict(base=str(ATUAL.relative_to(IF)), brilho_centro_arte=GLOW_C, brilho_raio_arte=R_GLOW, brilho_raio_icone=round(R_GLOW / FD.REG[2], 1),
               letras=len(ids), folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               letras_identicas_a_atual=bool(np.abs(camadas["lettering_isolado.png"][..., 3].astype(int) - ref).max() <= 3),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), atual=int((at[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum())),
               personagem_sem_tinta=bool((h[pers] == 0).all() and (cl[pers] == 0).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_acabamento.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
