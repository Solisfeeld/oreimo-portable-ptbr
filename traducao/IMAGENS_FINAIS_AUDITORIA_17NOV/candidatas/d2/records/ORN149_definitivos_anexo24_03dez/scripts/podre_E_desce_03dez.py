#!/usr/bin/env python3
"""ORN149 PODRE — E mais baixo: variantes A (intacta), B (+0,5 px), C (+1,0 px), D (+1,5 px) (03/12). Só o ícone principal; nada formalizado.
Base = podre_pe_P_R_rotten_03dez/ORN149_ornament_pe_P_R.png (sha256 cc4b2865…), a candidata mais recente.
Deslocamentos relativos à base (o E já estava em +1,50 / −0,75 px desde o anexo 20 → passa a +2,00 / +2,50 / +3,00; x inalterado).

Translação inteira na grade 8× das letras (+4 / +8 / +12 linhas): a máscara do E é DESLOCADA, não reamostrada nem redesenhada
(desenho, tamanho, peso e inclinação idênticos). Contorno vermelho, cabinho de fumaça do E (pluma do N do EN, ancorada no topo da letra),
suavização do vórtice e fumaça genérica recalculados pelo MESMO compositor da base (podre_pe_P_R_rotten_03dez.composicoes: variante B da
fumaça do P, pé novo do P, vermelho 239), com os mesmos parâmetros. O cabinho do E não é recalculado (o compositor o ancora no topo em px
inteiros): é a pluma atual TRANSLADADA pelo mesmo deslocamento do E (cúbica subpixel), mesma massa e dissipação.
Região aplicada = px em que a saída do compositor muda entre o E atual e o E deslocado, fora da personagem e da caveira; fora dela a
base é COPIADA. Dentro dela: base + (novo − atual) do compositor, em pré-multiplicado. Dentro dela, paleta só dos px alterados, nas cores
da base fora deles (paleta_refinada); se a quantização baixar o alfa de um px opaco, troca pela cor mais próxima com alfa suficiente.
Saída: candidatas/d2/records/podre_E_desce_03dez/{A,B,C,D}/
  build/venv/bin/python podre_E_desce_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_pe_P_R_rotten_03dez as PR  # noqa: E402

A22, LE, DD = PR.A22, PR.LE, PR.DD
EP = LE.EP; LC, PP, FDR, X, MA, RC, FD = EP.LC, EP.PP, EP.FDR, EP.X, EP.MA, EP.RC, EP.FD
REC, IF, K = PR.REC, PR.IF, PR.K
BASE = REC / "podre_pe_P_R_rotten_03dez/ORN149_ornament_pe_P_R.png"
SHA_BASE = "cc4b286588e9b5316a419807751f163a076001c2c7c1530162a6e2ea0426751d"
OUT = REC / "podre_E_desce_03dez"
VARIANTES = {"B": 4, "C": 8, "D": 12}          # linhas a mais na grade 8× (0,5 / 1,0 / 1,5 px)
TC = PR.TC


def composicoes():
    """= PR.composicoes, mas com o E em DESLOC8 + d linhas (d = 0, 4, 8, 12)"""
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    nR, compor, bgD, _, _ = EP.letras_e_compor()
    nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], EP.DESLOC8[0], 0), EP.DESLOC8[1], 1)
    P_ant, _ = A22.pe_novo(nE["P"]); P_pe, _ = PR.pe_R(P_ant); nE["P"] = P_pe
    assert not nE["E"][-12:].any()                                   # nada atravessa a borda de baixo no roll
    proibido = ndi.binary_dilation(pers | cranH, iterations=1); g = lambda c: 1 - (1 - c) ** X.GAMA_FUMACA
    res = {}; cab0 = dict(LC.CABINHOS)

    def rampa(pecas, quais):
        try:
            LC.CABINHOS.clear(); LC.CABINHOS.update({k: v for k, v in cab0.items() if k in quais}); return PP.cabinhos_rampa(h_en, letras_en, pecas)
        finally:
            LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
    pecasA = {k: PP.desce(m) for k, m in nE.items()}
    cabE_A = rampa(pecasA, "E")          # cabinho do E na posição atual; nas variantes é TRANSLADADO junto com o E (subpixel, cúbica)
    for nome, d in (("A", 0), *VARIANTES.items()):
        mx = dict(nE); mx["E"] = np.roll(nE["E"], d, 0); pecas = {k: PP.desce(m) for k, m in mx.items()}
        bg2, w = MA.suaviza_traços(bgD, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        todas = np.logical_or.reduce([c >= 0.5 for c in pecas.values()])
        cabE = cabE_A if d == 0 else np.clip(ndi.shift(cabE_A, (d / K, 0), order=3, mode="constant"), 0, 1)
        cabE = np.where(todas | (cabE < 0.04), 0, cabE)
        cab = g(np.maximum(rampa(pecas, "PDR"), cabE)); cabT = g(FDR.cabinho_T(h_en, letras_en, pecas))
        alvo0 = FDR.ALVO
        try:
            FDR.ALVO = ("D", "R", "P")
            LC.CABINHOS.clear(); LC.CABINHOS.update({"P": "R"}); plumaR = g(PP.cabinhos_rampa(h_en, letras_en, pecas))
            LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
            h, _, _ = FDR.h_composta(pecas, en, info, cab, np.maximum(cabT, plumaR))
        finally:
            FDR.ALVO = alvo0; LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
        x, hv, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        res[nome] = dict(x=x, h=hv, cl=cl, w=w, bg2=bg2, cabE=g(cabE), letras=mx, d=d)
    return res, pers, cranH


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def deslocamento_vertical(a, b, y0=None):
    """deslocamento vertical (px) de b em relação a a por correlação de perfis (soma em x), subpixel por parábola"""
    pa, pb = a.sum(1), b.sum(1)
    if pa.sum() == 0 or pb.sum() == 0:
        return None
    best = []
    for s in range(-24, 25):
        best.append(float((np.roll(pa, s) * pb).sum()))
    i = int(np.argmax(best)); s = i - 24
    if 0 < i < len(best) - 1:
        c0, c1, c2 = best[i - 1], best[i], best[i + 1]; den = c0 - 2 * c1 + c2
        s += 0.5 * (c0 - c2) / den if den else 0
    return round(float(s), 3)


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = ld(BASE); mL = np.load(A22.MASC); Cc, J = mL["C"], mL["juncao"]
    mA22 = np.load(REC / "podre_fumaca_pe_P_anexo22_03dez/mascaras.npz"); regF22 = mA22["regiao_fumaca"]
    regPe = np.load(REC / "podre_pe_P_R_rotten_03dez/mascaras.npz")["regiao_pe"]
    comps, pers, cranH = LE.com_vermelho(composicoes)
    A = comps["A"]; velho = RC.de_pm(A["x"])
    Y, Xg = np.mgrid[:128, :128]; r = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    OUT.mkdir(exist_ok=False); (OUT / "A").mkdir()
    pA = OUT / "A/ORN149_ornament_A.png"; shutil.copy2(BASE, pA); pA.chmod(0o444)
    hA = A["h"] * (1 - A["cl"])
    comum = {"A/lettering_A.png": RC.de_pm(np.concatenate([np.full(3, 255.) * A["cl"][..., None], A["cl"][..., None] * 255], -1)),
             "A/contorno_fumaca_A.png": RC.de_pm(np.concatenate([FD.VERM * hA[..., None], hA[..., None] * 255], -1))}
    for arq, im in comum.items():
        q_ = OUT / arq; Image.fromarray(im, "RGBA").save(q_); q_.chmod(0o444)
    pmi = A22.pmf
    reg_base = np.abs(pmi(velho) - pmi(base)).max(-1)
    medidas = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, deslocamentos_px={"A": 0.0, **{k: v / K for k, v in VARIANTES.items()}},
                   E_atual_desde_anexo20=dict(dy_px=EP.DESLOC8[0] / K, dx_px=EP.DESLOC8[1] / K),
                   espaco_R_E={"A": EP.espaco_RE(A["letras"]["R"], A["letras"]["E"])},
                   E_geom={"A": EP.V.geom(A["letras"]["E"])},
                   E_ate_borda_px={"A": dict(baixo=round(128 - (np.nonzero(A["letras"]["E"].any(1))[0].max() + 1) / K, 3),
                                             direita=round(128 - (np.nonzero(A["letras"]["E"].any(0))[0].max() + 1) / K, 3))},
                   regressao_compositor_A_vs_base=dict(px_iguais=int((reg_base == 0).sum()), px_dif_maior_20=int((reg_base > 20).sum())))
    for nome, d in VARIANTES.items():
        N = comps[nome]; novo = RC.de_pm(N["x"])
        reg = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
        # delta pré-multiplicado (novo − atual do compositor) somado à base: onde a base = compositor, dá o novo; preserva os ajustes da base
        pd = np.clip(pmi(base) + pmi(novo) - pmi(velho), 0, 255); pd[..., :3] = np.minimum(pd[..., :3], pd[..., 3:])
        alvo_d = np.dstack([np.where(pd[..., 3:] > 0, pd[..., :3] * 255 / np.maximum(pd[..., 3:], 1e-6), 255), pd[..., 3]]).round().clip(0, 255).astype(np.uint8)
        alvo = base.copy(); alvo[reg] = alvo_d[reg]
        fixas = np.unique(base[~reg].reshape(-1, 4), axis=0)
        q, err, vagas = DD.paleta_refinada(fixas, alvo[reg], 256 - len(fixas))
        o = base.copy(); o[reg] = q
        pal0 = np.unique(o.reshape(-1, 4), axis=0); ppm = pmi(pal0); trocas = 0
        for yy, xx in zip(*np.nonzero(reg & (alvo[..., 3] == 255) & (o[..., 3] < 255))):
            ok = pal0[:, 3] == 255; dd = np.abs(ppm - pmi(alvo[yy, xx][None])[0]).max(-1); dd[~ok] = 1e9
            o[yy, xx] = pal0[int(np.argmin(dd))]; trocas += 1
        o[o[..., 3] == 0] = TC
        D = OUT / nome; D.mkdir()
        p = D / f"ORN149_ornament_{nome}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        alt = (o != base).any(-1)
        mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
        mreg = np.zeros((128, 128, 4), np.uint8); mreg[..., 3] = 255; mreg[reg] = (255, 255, 255, 255)
        hv = N["h"] * (1 - N["cl"])
        camadas = {f"lettering_{nome}.png": RC.de_pm(np.concatenate([np.full(3, 255.) * N["cl"][..., None], N["cl"][..., None] * 255], -1)),
                   f"contorno_fumaca_{nome}.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
                   f"px_alterados_{nome}.png": mapa, f"mascara_regiao_{nome}.png": mreg}
        for arq, im in camadas.items():
            q_ = D / arq; Image.fromarray(im, "RGBA").save(q_); q_.chmod(0o444)
        E0, E1 = A["letras"]["E"], N["letras"]["E"]
        mudE = np.abs(A22.LE.EP.PP.desce(E0) - PP.desce(E1)) > 0.01; perto = lambda n: ndi.binary_dilation(mudE, iterations=n)
        dfun = np.abs(RC.de_pm(LC.pmf(A["bg2"])).astype(int) - RC.de_pm(LC.pmf(N["bg2"])).astype(int)).max(-1) > 0
        dh = np.abs(A["h"] - N["h"]) > 1e-3
        verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
        ys, xs = np.nonzero(alt); pal = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
        outras = np.logical_or.reduce([PP.desce(A["letras"][k]) > 0 for k in "PODR"])
        medidas["espaco_R_E"][nome] = EP.espaco_RE(N["letras"]["R"], E1)
        medidas["E_geom"][nome] = EP.V.geom(E1)
        medidas["E_ate_borda_px"][nome] = dict(baixo=round(128 - (np.nonzero(E1.any(1))[0].max() + 1) / K, 3),
                                               direita=round(128 - (np.nonzero(E1.any(0))[0].max() + 1) / K, 3))
        medidas[nome] = dict(
            mascara_E_identica_deslocada=bool(np.array_equal(np.roll(E0, d, 0), E1)), area_E_8x=[int(E0.sum()), int(E1.sum())],
            letras_P_O_D_R_identicas_8x=all(np.array_equal(A["letras"][k], N["letras"][k]) for k in "PODR"),
            cabinho_E=dict(massa=[round(float(A["cabE"].sum()), 2), round(float(N["cabE"].sum()), 2)],
                           deslocamento_vertical_medido_px=deslocamento_vertical(A["cabE"], N["cabE"])),
            contorno_fumaca_total=dict(massa=[round(float(hA.sum()), 2), round(float(hv.sum()), 2)]),
            px_regiao=int(reg.sum()), px_alterados=int(alt.sum()), caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())],
            fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
            branco_P_O_D_R_intacto=bool((o[outras & ~reg] == base[outras & ~reg]).all()) and not bool((reg & (A["cl"] > 0.02) & ~ndi.binary_dilation(PP.desce(E0) > 0, iterations=3)).any()),
            regioes_anteriores_intactas=dict(fumaca_P_anexo22=bool((o[regF22] == base[regF22]).all()), pe_do_P=bool((o[regPe] == base[regPe]).all()),
                                             copia_EN=bool((o[Cc] == base[Cc]).all()), juncao=bool((o[J] == base[J]).all()),
                                             personagem=bool((o[pers] == base[pers]).all()), caveira=bool((o[cranH] == base[cranH]).all())),
            efeitos=dict(fundo_vortice_px_diferentes=int(dfun.sum()), fundo_todos_em_contraformas_ou_frestas=bool((dfun <= ((A["w"] > 0) | (N["w"] > 0))).all()),
                         contorno_fumaca_px_diferentes=int(dh.sum()), contorno_fumaca_fora_de_4px_do_E=int((dh & ~perto(4)).sum()),
                         fora_de_4px_do_E_todos_no_cabinho=bool(((dh & ~perto(4)) <= ((A["cabE"] > 1e-3) | (N["cabE"] > 1e-3))).all()),
                         brilho_vermelho_forte_r36=[int((verm(base) & (r < 36)).sum()), int((verm(o) & (r < 36)).sum())],
                         alteracoes_fora_de_4px_do_E=int((alt & ~perto(4)).sum())),
            paleta=dict(cores_fixas=int(len(fixas)), vagas_usadas=int(vagas), cores=int(len(pal)), ate_256=bool(len(pal) <= 256),
                        erro_medio=round(float(err.mean()), 2), erro_max=round(float(err.max()), 1), trocas_por_alfa=trocas),
            dimensoes=list(o.shape[:2]), transparentes=int((o[..., 3] == 0).sum()),
            cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
            ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    np.savez_compressed(OUT / "letras_E_8x.npz", R=A["letras"]["R"], **{f"E_{n}": comps[n]["letras"]["E"] for n in comps}); (OUT / "letras_E_8x.npz").chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(medidas, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps(medidas, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
