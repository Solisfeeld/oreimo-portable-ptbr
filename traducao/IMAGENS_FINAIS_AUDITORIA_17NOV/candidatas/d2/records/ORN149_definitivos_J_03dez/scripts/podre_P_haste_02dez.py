#!/usr/bin/env python3
"""ORN149 PODRE — correção LOCALIZADA da haste inferior do P na candidata com as letras da 1ª versão (02/12, pedido do Mike).
Base = candidatas/d2/records/podre_letras_v1_02dez/ORN149_ornament_letras_v1.png (O, D, R, E e a parte de cima do P intocados).
P corrigido (8×): acima de y 28 = P da candidata letras_v1 (bojo, topo irregular, contraforma); abaixo de y 32 = haste inferior do P da
variante E (encorpada, sem bulbo nem estreitamento); entre 28 e 32 a forma é a interpolação das distâncias com sinal das duas (transição
orgânica, sem degrau), com suavização sub-px só nessa faixa. Altura, largura máxima (bojo), posição e inclinação = as do P atual.
Composição = o mesmo cálculo da E/letras_v1; fora dos px que mudam a saída COPIA a base; dentro, paleta da base + vagas.

Também confere, camada por camada, as diferenças E → letras_v1 (fundo, brilho central, contorno vermelho, fumaça) e se cada uma vem só
da troca das letras (medidas.json → "efeitos").
Saída: candidatas/d2/records/podre_P_haste_02dez/
  build/venv/bin/python podre_P_haste_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_letras_v1_02dez as V  # noqa: E402

X, PD = V.X, V.PD; PRN, FDR, MA, RF, PP = X.PRN, X.FDR, X.MA, X.RF, X.PP; LC, M, RC, FD, BE = X.LC, X.M, X.RC, X.FD, X.BE
IF = M.IF; K = PP.K
OUT = M.C / "podre_P_haste_02dez"
BASE_V1 = M.C / "podre_letras_v1_02dez/ORN149_ornament_letras_v1.png"
BASE_E = V.BASE_E
Y0, Y1, XMAX = 28.0, 32.0, 61.0          # faixa de transição (coord. de centro de px) e limite à direita (só a haste)


def sdf(m):
    return ndi.distance_transform_edt(m) - ndi.distance_transform_edt(~m)


def P_corrigido(Pv1, PE):
    Y, Xx = V.coord8()
    t = np.clip((Y - Y0) / (Y1 - Y0), 0, 1)
    mistura = ((1 - t) * sdf(Pv1) + t * sdf(PE)) > 0
    zona = (Y >= Y0 - 0.5) & (Xx <= XMAX)
    novo = np.where(zona, mistura, Pv1)
    faixa = (Y >= Y0 - 1) & (Y <= Y1 + 1) & (Xx <= XMAX)
    sua = ndi.gaussian_filter(novo.astype(np.float32), 0.5 * K) >= 0.5                   # só na faixa de transição
    return PP.limpa(np.where(faixa, sua, novo))


def main():
    baseV1 = np.array(Image.open(BASE_V1).convert("RGBA")); baseE = np.array(Image.open(BASE_E).convert("RGBA"))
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
    # letras da candidata letras_v1 (mesmo processo, determinístico)
    v1, _ = V.letras_v1(); novo8 = {}
    for k in V.ORDEM:
        f8 = V.sobe_campo(v1[k])
        if k == "P":
            b, _ = V.sem_escorrido(f8); f8 = np.where(b, np.maximum(f8, 0.5), np.minimum(f8, 0.499)).astype(np.float32)
        w, _ = V.encaixa(f8, m8[k], altura=(k == "P")); novo8[k] = PP.limpa(RF.alisa(w))
        if k == "R":
            novo8[k] = PRN.nova_perna(novo8[k])
    cE, cV = compor(m8, bgD), compor(novo8, bgD)
    reg_v1 = np.abs(RC.de_pm(cV["x"]).astype(int) - RC.de_pm(cE["x"]).astype(int)).max(-1) > 0
    reg_v1 &= ~(pers | cranH)
    # regressão: a candidata letras_v1 = E fora de reg_v1 e mesmos px alterados
    alt_v1 = (baseV1 != baseE).any(-1)
    regressao = dict(px_alterados_arquivo=int(alt_v1.sum()), contidos_na_regiao_recalculada=bool((alt_v1 <= reg_v1).all()))

    nP = dict(novo8); nP["P"] = P_corrigido(novo8["P"], m8["P"])
    cP = compor(nP, bgD)
    novo = RC.de_pm(cP["x"]); velho = RC.de_pm(cV["x"])
    regiao = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
    pal = np.unique(baseV1.reshape(-1, 4), axis=0)
    qn, err, vagas = PD.paleta_gulosa(pal, novo[regiao], 256 - len(pal))
    o = baseV1.copy(); o[regiao] = qn; alt = (o != baseV1).any(-1)
    OUT.mkdir(exist_ok=False)
    mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
    hv = cP["h"] * (1 - cP["cl"])
    camadas = {"ORN149_ornament_P_haste.png": o,
               "lettering_P_haste.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cP["cl"][..., None], cP["cl"][..., None] * 255], -1)),
               "contorno_fumaca_P_haste.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "px_alterados_P_haste.png": mapa}
    # camadas da E e da letras_v1 para a conferência dos efeitos
    for tag, c in (("E", cE), ("letras_v1", cV)):
        camadas[f"conf_fundo_{tag}.png"] = RC.de_pm(LC.pmf(c["bg2"]))
        hv_ = c["h"] * (1 - c["cl"]); camadas[f"conf_contorno_fumaca_{tag}.png"] = RC.de_pm(np.concatenate([FD.VERM * hv_[..., None], hv_[..., None] * 255], -1))
    for arq, im in camadas.items():
        p = OUT / arq; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    P8 = np.dstack([nP["P"] * 255] * 3).astype(np.uint8); P8[(novo8["P"] != nP["P"])] = (255, 90, 0)
    p = OUT / "P_8x_haste.png"; Image.fromarray(P8).save(p); p.chmod(0o444)

    # ---------- conferência dos efeitos E → letras_v1 ----------
    Y, Xg = np.mgrid[0:128, 0:128]; r = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    letE = np.maximum.reduce(list(cE["pecas"].values())); letV = np.maximum.reduce(list(cV["pecas"].values()))
    mud_letra = np.abs(letE - letV) > 0.01
    perto = lambda n: ndi.binary_dilation(mud_letra, iterations=n)
    dfun = np.abs(RC.de_pm(LC.pmf(cE["bg2"])).astype(int) - RC.de_pm(LC.pmf(cV["bg2"])).astype(int)).max(-1) > 0
    confE, confV = (cE["w"] > 0), (cV["w"] > 0)
    dh = np.abs(cE["h"] - cV["h"]) > 1e-3
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    vE, vV = verm(baseE), verm(baseV1); dv = vE != vV
    cobE = (baseE[..., 1].astype(int) > 150) & (baseE[..., 3] > 200); cobV = (baseV1[..., 1].astype(int) > 150) & (baseV1[..., 3] > 200)
    tE, tV = baseE[..., 3] == 0, baseV1[..., 3] == 0
    topo = lambda m: np.where((m >= 0.5).any(0), np.argmax(m >= 0.5, 0), 999)
    tPe, tPv = topo(cE["pecas"]["P"]), topo(cV["pecas"]["P"]); colsP = [x for x in range(50, 76) if tPe[x] < 999 or tPv[x] < 999]
    cabE, cabV = cE["cab"], cV["cab"]
    def perfil(cab, tp, cols):                                       # fumaça × distância ao topo da letra (mesma lei = mesma fumaça)
        acc = {}
        for x in cols:
            if tp[x] >= 999:
                continue
            for y in range(0, tp[x]):
                if cab[y, x] > 0:
                    acc.setdefault(int(tp[x] - y), []).append(float(cab[y, x]))
        return {d: round(float(np.mean(v)), 3) for d, v in sorted(acc.items()) if d <= 14}
    efeitos = dict(
        fundo_vortice_e_brilho_antes_das_letras="idêntico (o mesmo fundo bgD da E entra nas duas composições)",
        fundo_apos_contraste_das_contraformas=dict(px_diferentes=int(dfun.sum()), todos_em_contraformas_ou_frestas=bool((dfun <= (confE | confV | perto(1))).all()),
                                                    px_diferentes_r_menor_36=int((dfun & (r < 36)).sum())),
        brilho_vermelho_forte=dict(E=int(vE.sum()), letras_v1=int(vV.sum()), px_que_mudaram=int(dv.sum()),
                                   todos_onde_o_branco_das_letras_ou_a_borda_mudou=bool((dv <= perto(3)).all()),
                                   E_vermelho_virou_branco=int((vE & ~vV & cobV).sum()), branco_virou_vermelho=int((~vE & vV & cobE).sum()),
                                   fundo_r_menor_36_dif=int((dfun & (r < 36) & ~(confE | confV)).sum())),
        contorno_e_fumaca=dict(px_diferentes=int(dh.sum()), todos_a_ate_6px_de_letra_alterada=bool((dh <= perto(6)).all()),
                               fora_da_faixa_de_6px=int((dh & ~perto(6)).sum())),
        fumaca_P=dict(massa=[round(float(cabE[:, 48:80].sum()), 2), round(float(cabV[:, 48:80].sum()), 2)],
                      max=[round(float(cabE[:, 48:80].max()), 3), round(float(cabV[:, 48:80].max()), 3)],
                      lei_por_distancia_ao_topo_E=perfil(cabE, tPe, colsP), lei_por_distancia_ao_topo_letras_v1=perfil(cabV, tPv, colsP),
                      topo_do_P_por_coluna_E=[int(tPe[x]) if tPe[x] < 999 else None for x in colsP],
                      topo_do_P_por_coluna_letras_v1=[int(tPv[x]) if tPv[x] < 999 else None for x in colsP], colunas=colsP,
                      linha0_alfa_max=[int(baseE[0, 48:84, 3].max()), int(baseV1[0, 48:84, 3].max())]),
        transparencia=dict(E=int(tE.sum()), letras_v1=int(tV.sum()), deixaram_de_ser_transparentes=[[int(y), int(x)] for y, x in np.argwhere(tE & ~tV)],
                           passaram_a_transparentes=[[int(y), int(x)] for y, x in np.argwhere(~tE & tV)]))
    ys, xs = np.where(alt)
    dfP = np.abs(RC.de_pm(LC.pmf(cV["bg2"])).astype(int) - RC.de_pm(LC.pmf(cP["bg2"])).astype(int)).max(-1) > 0
    gP = lambda m: V.geom(m)
    res = dict(base=str(BASE_V1.relative_to(IF)), regressao_letras_v1=regressao,
               P=dict(letras_v1=gP(novo8["P"]), corrigido=gP(nP["P"]), E=gP(m8["P"]),
                      haste_largura_y_34_38=dict(E=[round(float(m8["P"][int((y + 0.5) * K), :int(61 * K)].sum()) / K, 2) for y in (34, 36, 38)],
                                                 letras_v1=[round(float(novo8["P"][int((y + 0.5) * K), :int(61 * K)].sum()) / K, 2) for y in (34, 36, 38)],
                                                 corrigido=[round(float(nP["P"][int((y + 0.5) * K), :int(61 * K)].sum()) / K, 2) for y in (34, 36, 38)]),
                      acima_de_y27_identico=bool(np.array_equal(nP["P"][:int((Y0 - 1) * K)], novo8["P"][:int((Y0 - 1) * K)]))),
               outras_letras_identicas=bool(all(np.array_equal(nP[k], novo8[k]) for k in "ODRE")),
               dimensoes=list(o.shape[:2]), px_alterados=int(alt.sum()),
               caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
               fora_da_regiao_identico=bool((o[~regiao] == baseV1[~regiao]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1), cores_novas=int(vagas)) if regiao.any() else None,
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), letras_v1=int((baseV1[..., 3] == 0).sum()), E=int((baseE[..., 3] == 0).sum())),
               personagem_intacta=bool((o[pers] == baseV1[pers]).all()), caveira_intacta=bool((o[cranH] == baseV1[cranH]).all()),
               fundo_P_haste=dict(px_diferentes_do_fundo_letras_v1=int(dfP.sum()), todos_em_contraformas_ou_frestas=bool((dfP <= ((cV["w"] > 0) | (cP["w"] > 0))).all())),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_P_haste.png"),
               efeitos=efeitos)
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
