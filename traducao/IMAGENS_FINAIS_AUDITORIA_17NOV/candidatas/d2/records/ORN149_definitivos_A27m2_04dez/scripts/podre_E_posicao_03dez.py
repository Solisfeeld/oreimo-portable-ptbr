#!/usr/bin/env python3
"""ORN149 PODRE — reposicionamento do E pelo retoque do Mike no Paint (anexo 20, 03/12). Correção LOCALIZADA; só o ícone principal.
Base = ORN149_definitivos_03dez/ORN149_ornament.png (= podre_R_retoque_02dez, sha256 7bb141d7…; matriz aprovada). Nada formalizado.

Registro do anexo (referencias_mike/ORN149_ref_E_posicao_anexo20_03dez.png, 345×200): é um recorte de folha a 3× (NEAREST, xadrez de
6 px) da própria base, origem px (38, 7): px do anexo (u, v) ↔ ícone ((u + 38)/3, (v + 7)/3). Fora da região do E a mediana da diferença
para a base é 0 (o resto é a base recomprimida); a edição fica em y 35,7–66,3, x 101–124,7.
Medida do E no anexo (brancura min(G,B) > 235, R mascarado, perda robusta de Huber que trata as guias brancas do Paint como outliers;
transformação rígida em torno do centro do E):
  dx = −0,78 px, dy = +1,55 px, θ = −0,06° (escala livre 0,989 → o E não foi redimensionado; inclinação mantida).
  As guias (traço do topo, linha à esquerda e gancho à direita) NÃO entram na letra.
Aplicação: translação inteira na grade 8× das letras (−6/8 e +12/8 = −0,75 / +1,50 px; a 0,03 / 0,05 px da medida) — a máscara do E é
DESLOCADA, não reamostrada nem redesenhada. Contorno vermelho, cabinhos de fumaça e suavização do vórtice recalculados pelo mesmo
compositor da base (podre_R_retoque_02dez.compor), com os mesmos parâmetros; fora dos px que mudam a saída COPIA a base; dentro deles,
paleta gulosa com as cores da base fixas (mesmo método do retoque do R).
Saída: candidatas/d2/records/podre_E_posicao_03dez/
  build/venv/bin/python podre_E_posicao_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_R_retoque_02dez as RR  # noqa: E402

V, X, PH, PD = RR.V, RR.X, RR.PH, RR.PD; PRN, FDR, MA, RF, PP = X.PRN, X.FDR, X.MA, X.RF, X.PP; LC, M, RC, FD, BE = X.LC, X.M, X.RC, X.FD, X.BE
IF = M.IF; K = PP.K
OUT = M.C / "podre_E_posicao_03dez"
BASE = M.C / "ORN149_definitivos_03dez/ORN149_ornament.png"; SHA_BASE = "7bb141d7b10439ab521dc7452e10b001a69c1f45860500bba1c52f4ae037d85d"
ANEXO = IF / "referencias_mike/ORN149_ref_E_posicao_anexo20_03dez.png"; REG = dict(escala=3, ox=38, oy=7)
MEDIDA = dict(dx=-0.779, dy=1.548, theta_graus=-0.06, escala_livre=0.989)
DESLOC8 = (12, -6)                     # (linhas, colunas) na grade 8× = (+1,50 px, −0,75 px)


def letras_e_compor():
    """= podre_R_retoque_02dez.main até as letras da matriz (nR) e o compositor"""
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], RF.DESLOC_R8[0], 0), RF.DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(RF.alisa(m)) for k, m in m8.items()}
    m8["O"] = np.roll(np.roll(m8["O"], MA.DESLOC_O8[0], 0), MA.DESLOC_O8[1], 1); m8["R"] = PRN.nova_perna(m8["R"])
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
    novo8["P"] = PH.P_corrigido(novo8["P"], m8["P"])
    nR = dict(novo8); nR["R"] = RR.perna(novo8["R"], RR.PERNA19)          # = letras da matriz aprovada
    return nR, compor, bgD, pers, cranH


def espaco_RE(R8, E8):
    """separação R–E: menor distância entre as máscaras (px do ícone) e folga horizontal por linha onde as duas existem"""
    dist = ndi.distance_transform_edt(~R8) / K; dmin = float(dist[E8].min())
    folgas = []
    for y in range(R8.shape[0]):
        r = np.nonzero(R8[y])[0]; e = np.nonzero(E8[y])[0]
        if len(r) and len(e):
            folgas.append((e.min() - r.max() - 1) / K)
    f = np.array(folgas)
    return dict(menor_distancia_px=round(dmin, 3), folga_horizontal_px=dict(min=round(float(f.min()), 3), mediana=round(float(np.median(f)), 3),
                                                                              linhas_8x=int(len(f))) if len(f) else None)


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = np.array(Image.open(BASE).convert("RGBA"))
    nR, compor, bgD, pers, cranH = letras_e_compor()
    nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], DESLOC8[0], 0), DESLOC8[1], 1)
    assert not nR["E"][:DESLOC8[0]].any() and not nR["E"][:, DESLOC8[1]:].any()      # nada atravessa a borda no roll
    cB = compor(nR, bgD); cN = compor(nE, bgD)
    velho = RC.de_pm(cB["x"]); novo = RC.de_pm(cN["x"])
    regiao = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
    pmi = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    reg_base = np.abs(pmi(velho.astype(float)) - pmi(base.astype(float))).max(-1)      # pré-multiplicado
    fixas = np.unique(base[~regiao].reshape(-1, 4), axis=0)
    qn, err, vagas = PD.paleta_gulosa(fixas, novo[regiao], 256 - len(fixas))
    o = base.copy(); o[regiao] = qn; alt = (o != base).any(-1)
    o[o[..., 3] == 0] = (255, 255, 255, 0)
    OUT.mkdir(exist_ok=False)
    mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
    hv = cN["h"] * (1 - cN["cl"]); hb = cB["h"] * (1 - cB["cl"])
    camadas = {"ORN149_ornament_E_posicao.png": o, "anexo20_na_grade_128.png": RR_anexo_128(),
               "lettering_E_posicao.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cN["cl"][..., None], cN["cl"][..., None] * 255], -1)),
               "contorno_fumaca_E_posicao.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "contorno_fumaca_base.png": RC.de_pm(np.concatenate([FD.VERM * hb[..., None], hb[..., None] * 255], -1)),
               "px_alterados_E_posicao.png": mapa}
    for arq, im in camadas.items():
        p = OUT / arq; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    E8 = np.dstack([nE["E"] * 255] * 3).astype(np.uint8); E8[nR["E"] & ~nE["E"]] = (255, 60, 60); E8[nE["E"] & ~nR["E"]] = (60, 160, 255)
    E8[nR["R"]] = (150, 150, 150)
    p = OUT / "E_8x_posicao.png"; Image.fromarray(E8[30 * K:66 * K, 86 * K:128 * K]).save(p); p.chmod(0o444)
    np.savez_compressed(OUT / "letras_8x.npz", **{f"base_{k}": v for k, v in nR.items()}, E_novo=nE["E"])
    # ---- conferência
    Y, Xg = np.mgrid[0:128, 0:128]; r = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    mudE = np.abs(cB["pecas"]["E"] - cN["pecas"]["E"]) > 0.01; perto = lambda n: ndi.binary_dilation(mudE, iterations=n)
    dfun = np.abs(RC.de_pm(LC.pmf(cB["bg2"])).astype(int) - RC.de_pm(LC.pmf(cN["bg2"])).astype(int)).max(-1) > 0
    dh = np.abs(cB["h"] - cN["h"]) > 1e-3
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    ys, xs = np.where(alt)
    ge0, ge1 = V.geom(nR["E"]), V.geom(nE["E"])
    pal = np.unique(o.reshape(-1, 4), axis=0)
    res = dict(base=str(BASE.relative_to(IF)), base_sha256=SHA_BASE, anexo=str(ANEXO.relative_to(IF)), registro=REG, medida_no_anexo=MEDIDA,
               aplicado=dict(desloc_8x_linhas_colunas=list(DESLOC8), dx_px=DESLOC8[1] / K, dy_px=DESLOC8[0] / K, rotacao_graus=0.0,
                             nota="translação inteira na grade 8×: o E não é reamostrado; desenho, tamanho e peso idênticos"),
               E=dict(antes=ge0, depois=ge1, mascara_identica_deslocada=bool(np.array_equal(np.roll(np.roll(nR["E"], DESLOC8[0], 0), DESLOC8[1], 1), nE["E"])),
                      area_8x=[int(nR["E"].sum()), int(nE["E"].sum())]),
               espaco_R_E=dict(antes=espaco_RE(nR["R"], nR["E"]), depois=espaco_RE(nR["R"], nE["E"])),
               letras_P_O_D_R_identicas=all(np.array_equal(nR[k], nE[k]) for k in "PODR"),
               regressao_compositor_vs_base=dict(nota="pré-multiplicado; compositor com as letras da base × matriz aprovada", px_iguais=int((reg_base == 0).sum()), px_dif_maior_20=int((reg_base > 20).sum()),
                                                 na_regiao_alterada=dict(max=round(float(reg_base[regiao].max()), 1) if regiao.any() else 0,
                                                                                                                media=round(float(reg_base[regiao].mean()), 2) if regiao.any() else 0)),
               dimensoes=list(o.shape[:2]), px_alterados=int(alt.sum()),
               caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
               fora_da_regiao_identico=bool((o[~regiao] == base[~regiao]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1), vagas_usadas=int(vagas)),
               cores=int(len(pal)), transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum()),
                                                       cor=np.unique(o[o[..., 3] == 0], axis=0).tolist()),
               personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_E_posicao.png"),
               efeitos=dict(fundo=dict(px_diferentes=int(dfun.sum()), todos_em_contraformas_ou_frestas=bool((dfun <= ((cB["w"] > 0) | (cN["w"] > 0))).all()),
                                       r_menor_36_fora_das_contraformas=int((dfun & (r < 36) & ~((cB["w"] > 0) | (cN["w"] > 0))).sum())),
                            contorno_fumaca=dict(px_diferentes=int(dh.sum()), todos_a_ate_4px_do_E=bool((dh <= perto(4)).all()),
                                                 fumaca_massa=[round(float(np.maximum(cB["cab"], cB["cabT"]).sum()), 2), round(float(np.maximum(cN["cab"], cN["cabT"]).sum()), 2)],
                                                 contorno_massa=[round(float(hb.sum()), 2), round(float(hv.sum()), 2)],
                                                 fora_de_4px_do_E=int((dh & ~perto(4)).sum()),
                                                 fora_de_4px_do_E_todos_no_cabinho=bool(((dh & ~perto(4)) <= ((np.maximum(cB["cab"], cB["cabT"]) > 1e-3) | (np.maximum(cN["cab"], cN["cabT"]) > 1e-3))).all())),
                            brilho_vermelho_forte=dict(base=int(verm(base).sum()), nova=int(verm(o).sum()),
                                                       mudancas_fora_de_3px_do_E=int(((verm(base) != verm(o)) & ~perto(3)).sum()),
                                                       r_menor_36=[int((verm(base) & (r < 36)).sum()), int((verm(o) & (r < 36)).sum())]),
                            alteracoes_fora_de_4px_do_E=int((alt & ~perto(4)).sum())))
    b = (OUT / "ORN149_ornament_E_posicao.png").read_bytes()
    res["hashes"] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


def RR_anexo_128():
    """anexo na grade do ícone (média dos blocos 3×3) — só para a folha"""
    a = np.array(Image.open(ANEXO).convert("RGBA")).astype(float); e, ox, oy = REG["escala"], REG["ox"], REG["oy"]
    H, W = a.shape[:2]; out = np.zeros((128, 128, 4)); n = np.zeros((128, 128))
    iy = (np.arange(H) + oy) // e; ix = (np.arange(W) + ox) // e
    np.add.at(out, (iy[:, None].repeat(W, 1), ix[None, :].repeat(H, 0)), a); np.add.at(n, (iy[:, None].repeat(W, 1), ix[None, :].repeat(H, 0)), 1)
    cheio = n == e * e; o = np.zeros((128, 128, 4), np.uint8); o[cheio] = np.round(out[cheio] / n[cheio][:, None]).astype(np.uint8)
    return o


if __name__ == "__main__":
    main()
