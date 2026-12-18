#!/usr/bin/env python3
"""ORN149 PODRE — perna direita do R pelo retoque do Mike no Paint (anexo 19, 02/12). Correção LOCALIZADA.
Base = candidatas/d2/records/podre_P_haste_02dez/ORN149_ornament_P_haste.png (P com a haste corrigida; O, D, E e o resto intocados).
Anexo 19 (referencias_mike/ORN149_ref_R_retoque_anexo19_02dez.png, 549×422) registrado na grade 128×128 pela própria base: escala 6
(NEAREST), origem x 36,0 / y 2,833 (px do anexo (u, v) ↔ ícone ((u + 216)/6, (v + 17)/6)); 85% dos px iguais à base a ±3 e as diferenças
grandes só em y 53–57, x 95–101 (a perna) — o resto do anexo é a base recomprimida.
Medido no anexo (cobertura branca min(G, B), suavização σ 1/3 px, isolinha 0,5, componente principal; os traços soltos do Paint em
y ≈ 57,5–58 ficam fora), coordenadas de centro de px:
  borda esquerda 97,33 (y 53,25) → 96,5 (54,1) → 96,17 (55,1–55,25) → 96,5 (55,75); base em diagonal até o bico: 97,33 (56,1), 97,67
  (56,25), 98,5 (56,75), 99,33 (56,92); borda direita reta em ≈ 100,5; ponta em y ≈ 57,0 (a perna anterior ia até ≈ 57,9 e afinava
  para 99,0 na direita).
Reconstrução: só abaixo de y 51,5 e à direita de x 95,8 (como a perna do anexo 18), polígono suave em 8× com vértices ajustados em
circuito fechado (o polígono renderizado na mesma escala do anexo e medido pelo mesmo método reproduz as bordas do retoque com erro
médio 0,16 px, máx. 0,33 px = 2 px do anexo); bordas retas no lugar dos degraus do Paint, bico preservado. Resto do R, demais letras,
borda vermelha, fumaça e fundo pelo mesmo cálculo da base; fora dos px que mudam a saída COPIA a base.
Saída: candidatas/d2/records/podre_R_retoque_02dez/
  build/venv/bin/python podre_R_retoque_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_P_haste_02dez as PH  # noqa: E402

V, X, PD = PH.V, PH.X, PH.PD; PRN, FDR, MA, RF, PP = X.PRN, X.FDR, X.MA, X.RF, X.PP; LC, M, RC, FD, BE = X.LC, X.M, X.RC, X.FD, X.BE
IF = M.IF; K = PP.K
OUT = M.C / "podre_R_retoque_02dez"
BASE = M.C / "podre_P_haste_02dez/ORN149_ornament_P_haste.png"
ANEXO = IF / "referencias_mike/ORN149_ref_R_retoque_anexo19_02dez.png"; REG = dict(escala=6, ox=216, oy=17)
PERNA19 = [(97.69, 51.5), (97.3, 52.5), (97.547, 53.4), (96.414, 54.4), (95.967, 55.2), (96.481, 55.75),     # borda esquerda (desce)
           (97.413, 56.1), (97.972, 56.45), (98.834, 56.8), (99.676, 57.026),                                 # base diagonal até o bico
           (100.25, 56.9), (100.611, 56.4), (100.611, 55.5), (100.611, 54.5), (100.6, 53.5), (100.65, 52.5), (100.75, 51.5)]


def perna(R8, pts_lista):
    """= podre_R_perna_02dez.nova_perna com outro polígono"""
    Y8, X8 = np.mgrid[0:128 * K, 0:128 * K]; cy = (Y8 + 0.5) / K - 0.5; cx = (X8 + 0.5) / K - 0.5
    zona = (cy >= PRN.CORTE_Y) & (cx >= PRN.CORTE_X) & (cx <= 102.0) & (cy <= 60.0)
    pts = np.array([[(x + 0.5) * K - 0.5, (y + 0.5) * K - 0.5] for x, y in pts_lista], np.float32)
    pol = np.zeros(R8.shape, np.uint8); cv2.fillPoly(pol, [np.round(pts * 16).astype(np.int32)], 1, lineType=cv2.LINE_8, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), 1.0) >= 0.5
    m = np.where(zona, pol, R8)
    emenda = (np.abs(cy - PRN.CORTE_Y) <= 1.0) & (cx >= PRN.CORTE_X) & (cx <= 102.0)
    fech = ndi.binary_closing(np.pad(m, 4), structure=np.ones((3, 3)), iterations=2)[4:-4, 4:-4]
    return np.where(emenda, fech, m)


def anexo_128():
    """anexo na grade do ícone (média dos blocos 6×6) — só para a folha"""
    a = np.array(Image.open(ANEXO).convert("RGBA")).astype(float); e, ox, oy = REG["escala"], REG["ox"], REG["oy"]
    H, W = a.shape[:2]; out = np.zeros((128, 128, 4)); n = np.zeros((128, 128))
    iy = (np.arange(H) + oy) // e; ix = (np.arange(W) + ox) // e
    np.add.at(out, (iy[:, None].repeat(W, 1), ix[None, :].repeat(H, 0)), a); np.add.at(n, (iy[:, None].repeat(W, 1), ix[None, :].repeat(H, 0)), 1)
    cheio = n == e * e; o = np.zeros((128, 128, 4), np.uint8); o[cheio] = np.round(out[cheio] / n[cheio][:, None]).astype(np.uint8)
    return o


def main():
    base = np.array(Image.open(BASE).convert("RGBA"))
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], RF.DESLOC_R8[0], 0), RF.DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(RF.alisa(m)) for k, m in m8.items()}
    m8["O"] = np.roll(np.roll(m8["O"], MA.DESLOC_O8[0], 0), MA.DESLOC_O8[1], 1); m8["R"] = PRN.nova_perna(m8["R"])     # letras da E
    proibido = ndi.binary_dilation(pers | cranH, iterations=1)

    def compor(mx, bgx):
        pecas = {k: PP.desce(m) for k, m in mx.items()}
        bg2, w = MA.suaviza_traços(bgx, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = PP.cabinhos_rampa(h_en, letras_en, pecas); cabT = FDR.cabinho_T(h_en, letras_en, pecas)
        cab = 1 - (1 - cab) ** X.GAMA_FUMACA; cabT = 1 - (1 - cabT) ** X.GAMA_FUMACA
        h, z, cab_l = FDR.h_composta(pecas, en, info, cab, cabT)
        x, h1, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        return dict(x=x, h=h1, cl=cl, bg2=bg2, w=w, cab=cab, cabT=cabT, pecas=pecas)

    letras_pt = np.maximum.reduce([PP.desce(m) for m in m8.values()]) >= 0.5
    bgD = X.pontas(bg, X.razao_en(en, vis_en, info, bg, letras_pt, pers | cranH))
    v1, _ = V.letras_v1(); novo8 = {}
    for k in V.ORDEM:
        f8 = V.sobe_campo(v1[k])
        if k == "P":
            b, _ = V.sem_escorrido(f8); f8 = np.where(b, np.maximum(f8, 0.5), np.minimum(f8, 0.499)).astype(np.float32)
        w, _ = V.encaixa(f8, m8[k], altura=(k == "P")); novo8[k] = PP.limpa(RF.alisa(w))
        if k == "R":
            novo8[k] = PRN.nova_perna(novo8[k])
    novo8["P"] = PH.P_corrigido(novo8["P"], m8["P"])                                   # = letras da base (P_haste)
    cB = compor(novo8, bgD)
    dB = np.abs(RC.de_pm(cB["x"]).astype(int) - base.astype(int)).max(-1)
    nR = dict(novo8); nR["R"] = perna(novo8["R"], PERNA19)
    cN = compor(nR, bgD)
    novo = RC.de_pm(cN["x"]); velho = RC.de_pm(cB["x"])
    regiao = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
    fixas = np.unique(base[~regiao].reshape(-1, 4), axis=0)
    qn, err, vagas = PD.paleta_gulosa(fixas, novo[regiao], 256 - len(fixas))
    o = base.copy(); o[regiao] = qn; alt = (o != base).any(-1)
    OUT.mkdir(exist_ok=False)
    mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
    hv = cN["h"] * (1 - cN["cl"]); hb = cB["h"] * (1 - cB["cl"])
    camadas = {"ORN149_ornament_R_retoque.png": o, "anexo19_na_grade_128.png": anexo_128(),
               "lettering_R_retoque.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cN["cl"][..., None], cN["cl"][..., None] * 255], -1)),
               "lettering_P_haste.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cB["cl"][..., None], cB["cl"][..., None] * 255], -1)),
               "contorno_fumaca_R_retoque.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "contorno_fumaca_P_haste.png": RC.de_pm(np.concatenate([FD.VERM * hb[..., None], hb[..., None] * 255], -1)),
               "px_alterados_R_retoque.png": mapa}
    for arq, im in camadas.items():
        p = OUT / arq; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    R8 = np.dstack([nR["R"] * 255] * 3).astype(np.uint8); R8[novo8["R"] & ~nR["R"]] = (255, 60, 60); R8[nR["R"] & ~novo8["R"]] = (60, 160, 255)
    p = OUT / "R_8x_retoque.png"; Image.fromarray(R8).save(p); p.chmod(0o444)
    # ---- conferência dos efeitos (base → nova)
    Y, Xg = np.mgrid[0:128, 0:128]; r = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    mud = np.abs(np.maximum.reduce(list(cB["pecas"].values())) - np.maximum.reduce(list(cN["pecas"].values()))) > 0.01
    perto = lambda n: ndi.binary_dilation(mud, iterations=n)
    dfun = np.abs(RC.de_pm(LC.pmf(cB["bg2"])).astype(int) - RC.de_pm(LC.pmf(cN["bg2"])).astype(int)).max(-1) > 0
    dh = np.abs(cB["h"] - cN["h"]) > 1e-3
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    ys, xs = np.where(alt)
    outras = all(np.array_equal(nR[k], novo8[k]) for k in "PODE")
    Rcima = bool(np.array_equal(nR["R"][: int(PRN.CORTE_Y * K) - 8], novo8["R"][: int(PRN.CORTE_Y * K) - 8]))
    res = dict(base=str(BASE.relative_to(IF)), anexo=str(ANEXO.relative_to(IF)), registro=REG,
               regressao_base=dict(px_iguais=int((dB == 0).sum()), px_dif_maior_12=int((dB > 12).sum())),
               letras_P_O_D_E_identicas=outras, R_acima_de_y51_identico=Rcima,
               R=dict(antes=V.geom(novo8["R"]), depois=V.geom(nR["R"])),
               dimensoes=list(o.shape[:2]), px_alterados=int(alt.sum()),
               caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
               fora_da_regiao_identico=bool((o[~regiao] == base[~regiao]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1), vagas_usadas=int(vagas)),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum())),
               personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_R_retoque.png"),
               efeitos=dict(fundo=dict(px_diferentes=int(dfun.sum()), todos_em_contraformas_ou_frestas=bool((dfun <= ((cB["w"] > 0) | (cN["w"] > 0))).all()),
                                       r_menor_36_fora_das_contraformas=int((dfun & (r < 36) & ~((cB["w"] > 0) | (cN["w"] > 0))).sum())),
                            contorno_fumaca=dict(px_diferentes=int(dh.sum()), todos_a_ate_4px_da_perna=bool((dh <= perto(4)).all()),
                                                 fumaca_massa=[round(float(np.maximum(cB["cab"], cB["cabT"]).sum()), 2), round(float(np.maximum(cN["cab"], cN["cabT"]).sum()), 2)]),
                            brilho_vermelho_forte=dict(base=int(verm(base).sum()), nova=int(verm(o).sum()),
                                                       mudancas_fora_de_3px_da_perna=int(((verm(base) != verm(o)) & ~perto(3)).sum()),
                                                       r_menor_36=[int((verm(base) & (r < 36)).sum()), int((verm(o) & (r < 36)).sum())])))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
