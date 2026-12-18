#!/usr/bin/env python3
"""ORN149 PODRE — F1: conferência final da F (escolha artística do Mike, 03/12) e a única correção encontrada. Nada formalizado.

DEFEITO DA F: a P redesenhada (podre_lettering_revisao_total_03dez) foi fundida respeitando a fumaça do anexo 22, o pé, a cópia EN e a
junção, mas NÃO a silhueta da personagem. Em y 33–38 a haste entrou 3,1 px² na máscara da personagem (protegida, desenhada por cima):
a P ficava "atrás da cabeça" e o branco encostava direto no escuro, sem a borda vermelha que a C tinha (folga 0,88 px).
CORREÇÃO (F1): a mesma fusão, com a personagem incluída nas zonas de continuidade (P antiga a < 1,6 px, transição até 3,0 px).
Junto da cabeça, a haste volta ao contorno antigo (reto, folga 0,88); no resto, a P nova da F, sem mudança. O, D, R, E, disposição,
efeitos e paleta são os da F. A G tem a mesma P e o mesmo defeito (registrado; a G não foi escolhida e não foi refeita).
Saída: candidatas/d2/records/podre_lettering_F1_03dez/   (não sobrescreve nada)
  build/venv/bin/python podre_lettering_F1_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_lettering_revisao_total_03dez as RT  # noqa: E402

K, REC = RF.K, RF.REC
DR = REC / "podre_lettering_revisao_total_03dez"; OUT = REC / "podre_lettering_F1_03dez"
SHA_F = "40ff51e68d95dea96ddacdcb450567b2232d417b813e6c3502a8272c19e9c9a8"


def p_com_folga(P0, R16P, RS, pers):
    prot = np.kron(RS.regF22 | RS.regPe | RS.J | RS.Cc | pers, np.ones((K, K), bool)); d = ndi.distance_transform_edt(~prot) / K
    cy, cx = ndi.center_of_mass(P0); a = RT.P_AJUSTE
    Rp = RF.adapta(R16P, a["altura"], a["italico"], a["rotacao"], a["traco"], (cy / K, cx / K))
    Rp = ndi.gaussian_filter(np.roll(np.roll(Rp, a["dy_8x"], 0), a["dx_8x"], 1).astype(np.float32), 1.0) >= 0.5
    w = np.clip((d - RT.FIXO) / RT.RAMPA, 0, 1)
    Pn = ((1 - w) * RT.sdf(P0) + w * RT.sdf(Rp)) > 0
    assert not (Pn != P0)[d < RT.FIXO].any()
    return Pn


def main():
    oF = RF.ld(DR / "F/ORN149_ornament_F.png"); assert hashlib.sha256((DR / "F/ORN149_ornament_F.png").read_bytes()).hexdigest() == SHA_F
    oC = RF.ld(DR / "C/ORN149_ornament_C.png"); base = RF.ld(RF.BASE)
    EN = RF.ld(Path("/home/mike/Documentos/Oreimo/build/imagens/disco2/en/image_ornament__ORN149.gim.png"))
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LCc = dict(np.load(DR / "C/letras_8x.npz")); LF = dict(np.load(DR / "F/letras_8x.npz"))
    RS = RF.Restricoes(); jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    Pn = p_com_folga(LCc["P"], RF.letras_referencia()["P"], RS, pers)
    L = dict(LF, P=Pn)
    o, reg, comps, pers_, cranH_, pal = RF.render(LA, L, base, RS)
    pe8 = np.kron(pers, np.ones((K, K), bool)); dp = ndi.distance_transform_edt(~pe8) / K
    # a colocação de O, D, R, E não depende do lado esquerdo da P: confirma que são as mesmas da F
    Dref = np.load(REC / "podre_lettering_rodada_final_03dez/letras_redesenho_8x.npz")["referencia_D"]
    Lchk, _ = RF.compoe(RF.SPEC["C"], dict(RF.redesenho({k: np.load(RF.L23)[f"antes_{k}"] for k in "PODRE"}), D=Dref), Pn, RS)
    mesmas = {k: bool(np.array_equal(Lchk[k], LF[k])) for k in "ODRE"}; assert all(mesmas.values())
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_F1.png"; RF.salva(p, o)
    Cn = comps["novo"]; hv = Cn["h"] * (1 - Cn["cl"])
    RF.salva(OUT / "lettering_letras_brancas.png", RF.RC.de_pm(np.concatenate([np.full(3, 255.) * Cn["cl"][..., None], Cn["cl"][..., None] * 255], -1)))
    RF.salva(OUT / "contorno_fumaca.png", RF.RC.de_pm(np.concatenate([RF.FD.VERM * hv[..., None], hv[..., None] * 255], -1)))
    for nome, ref in (("C", oC), ("F", oF)):
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != ref).any(-1)] = (255, 170, 0, 255); RF.salva(OUT / f"px_alterados_vs_{nome}.png", mp)
    mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[reg] = 255; RF.salva(OUT / "mascara_regiao.png", mp)
    oc = np.zeros((128, 128, 4), np.uint8); oc[..., 3] = 255; oc[pers] = (0, 160, 160, 255); oc[RS.Cc | RS.J] = (0, 90, 200, 255)
    oc[RS.regF22] = (200, 0, 200, 255); oc[RS.regPe] = (200, 200, 0, 255); RF.salva(OUT / "mascara_oclusao_regioes_protegidas.png", oc)
    _, _, pq, _, _, _ = RF.DA.pequeno(o); RF.salva(OUT / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", pq)
    np.savez_compressed(OUT / "letras_8x.npz", **L); (OUT / "letras_8x.npz").chmod(0o444)
    np.savez_compressed(OUT / "P_8x.npz", cc4b=LCc["P"], F=LF["P"], F1=Pn, personagem_8x=pe8); (OUT / "P_8x.npz").chmod(0o444)
    Y, Xg = np.mgrid[0:128, 0:128]; Yr = np.hypot(Y - RF.X.CENTRO[0], Xg - RF.X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    dpm = lambda a, b: np.abs(RF.A22.pmf(a) - RF.A22.pmf(b)).max(-1)
    ring = ndi.binary_dilation(RS.regF22, iterations=2) & ~RS.regF22; dFC = dpm(oF, oC); d1C = dpm(o, oC)
    letras = np.logical_or.reduce([RF.PP.desce(m) > 0 for m in list(LA.values()) + list(L.values())]); dist = ndi.distance_transform_edt(~letras)
    paleta = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes(); altA = (o != base).any(-1)
    res = dict(base_F_sha256=SHA_F, correcao="P com folga da personagem (zona de continuidade incluída na fusão)",
               P=dict(F=dict(sobreposicao_personagem_px2=round(float((LF["P"] & pe8).sum()) / K ** 2, 2), folga_personagem_px=round(float(dp[LF["P"]].min()), 2),
                             linhas_sobrepostas_y=[float(np.nonzero((LF["P"] & pe8).any(1))[0].min() / K), float(np.nonzero((LF["P"] & pe8).any(1))[0].max() / K)]),
                      F1=dict(sobreposicao_personagem_px2=round(float((Pn & pe8).sum()) / K ** 2, 2), folga_personagem_px=round(float(dp[Pn].min()), 2)),
                      C=dict(sobreposicao_personagem_px2=round(float((LCc["P"] & pe8).sum()) / K ** 2, 2), folga_personagem_px=round(float(dp[LCc["P"]].min()), 2)),
                      px8_F1_diferentes_de_F=int((Pn != LF["P"]).sum()), anatomia_F1=RF.anatomia(Pn), geo_F1=RF.geo(Pn)),
               O_D_R_E_iguais_a_F=mesmas, px_F1_diferentes_de_F=int((o != oF).any(-1).sum()), px_F1_diferentes_de_C=int((o != oC).any(-1).sum()),
               anel_fumaca_anexo22=dict(px_anel=int(ring.sum()), F_vs_C_mudados=int((dFC[ring] > 0).sum()), F1_vs_C_mudados=int((d1C[ring] > 0).sum()),
                                        acima_de_20=[dict(yx=[int(y), int(x)], C=oC[y, x].tolist(), F1=o[y, x].tolist(),
                                                          vizinhos_alfa_F1=o[max(y - 1, 0):y + 2, x - 1:x + 2, 3].tolist()) for y, x in np.argwhere(ring & (d1C > 20))]),
               letras={k: dict(RF.geo(L[k]), **RF.anatomia(L[k])) for k in "PODRE"}, vaos=RF.kern(L),
               borda_dir_E=round(128 - (np.nonzero(L["E"].any(0))[0].max() + 1) / K, 2),
               alterados_a_mais_de_6px_das_letras=int((altA & (dist > 6)).sum()), fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
               regioes_protegidas_intactas=dict(personagem=bool((o[pers] == base[pers]).all()), caveira=bool((o[cranH] == base[cranH]).all()),
                                                copia_EN=bool((o[RS.Cc] == base[RS.Cc]).all()), juncao=bool((o[RS.J] == base[RS.J]).all()),
                                                pe_do_P=bool((o[RS.regPe] == base[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == base[RS.regF22]).all())),
               personagem_px_iguais_ao_EN_original=[int((o[pers] == EN[pers]).all(-1).sum()), int(pers.sum())],
               personagem_px_iguais_a_C=[int((o[pers] == oC[pers]).all(-1).sum()), int(pers.sum())],
               brilho_vermelho_forte_r36=dict(matriz=int((verm(base) & (Yr < 36)).sum()), C=int((verm(oC) & (Yr < 36)).sum()), F1=int((verm(o) & (Yr < 36)).sum())),
               vermelho_239=dict(matriz=int((base[..., :3] == (239, 0, 0)).all(-1).sum()), C=int((oC[..., :3] == (239, 0, 0)).all(-1).sum()), F1=int((o[..., :3] == (239, 0, 0)).all(-1).sum())),
               paleta=dict(pal, cores=int(len(paleta)), ate_256=bool(len(paleta) <= 256)), dimensoes=list(o.shape[:2]),
               transparentes=int((o[..., 3] == 0).sum()), cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
               ciclo_gim=RF.EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({k: res[k] for k in ("P", "O_D_R_E_iguais_a_F", "px_F1_diferentes_de_F", "anel_fumaca_anexo22", "vaos", "borda_dir_E",
                                           "regioes_protegidas_intactas", "personagem_px_iguais_ao_EN_original", "personagem_px_iguais_a_C", "brilho_vermelho_forte_r36", "ciclo_gim", "hashes")},
                     ensure_ascii=False, default=str)[:3000])


if __name__ == "__main__":
    main()
