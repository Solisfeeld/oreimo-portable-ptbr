#!/usr/bin/env python3
"""ORN149 PODRE — A27m: refino localizado sobre a A27_peP com o O da A27r e o retoque pintado pelo Mike (04/12). EXPERIMENTAL; nada formalizado.

Pedido (intervenção mínima): base = A27_peP (lettering, tamanho, ângulo, peso, espaçamento, caveira, personagem, mão, vórtice e o pé do P
como estão); O = o da A27r; lado da haste do P junto da cabeça com o efeito branco-claro da referência pintada; fundo acima e em volta do P
e cabeça da personagem nessa região limpos (sem buracos, manchas, halo quebrado, textura remendada), integrados como no EN.

Referência: referencias_mike/ORN149_ref_A27peP_branco_P_04dez.png (sha256 369899468a19…). Registro: captura a 6× exatos da A27_peP,
origem (−22, −8) px da captura (erro mínimo por busca de escala 5,3–6,4 e posição); cada px do ícone = média do miolo 4×4 do bloco 6×6.
Diferenças > 8 níveis: exatamente 19 px, todo o resto idêntico à A27_peP:
  haste do P junto da cabeça: coluna x = 54, linhas 29–41 → rosa-claro/branco contínuo (o "branco claro"; a haste fica reta, sem a mordida);
  topo do P: (10, 60–61) escurecidos e (11, 63–67) preenchidos → borda superior reta.

O que se faz, nesta ordem (tudo a partir da A27_peP, px a px):
  1. O: px da A27r na área do O dela (até 3 px dos px cujo desenho do O mudou; disjunta da área do pé do P) — o O da A27r byte a byte.
  2. Acima do P: o retoque de fumaça do anexo 22 (regF22), que desceu junto com as letras, ficou desencontrado do vórtice da nova posição
     (mancha / textura remendada). Ele e 1 px em volta (½ peso) passam a ser o composto do compositor sobre o FUNDO LIMPO (vórtice sem
     letras, LC.fundo_e_mascaras) com as letras desta versão — halo do P e vórtice contínuos.
  3. Os 19 px pintados pelo Mike, literalmente (cor mais próxima da paleta).
  4. Junção cabeça × P: entre o contorno da cabeça e o lado esquerdo do P (linhas 12–44, até 2,5 px do P, fora da personagem) os riscos
     escuros do vórtice encostavam no P e quebravam o contorno vermelho. Piso de vermelho por distância ao P (vermelho pré-multiplicado
     240 / 226 / 178 / 136 a 0,5 / 1 / 2 / 3 px — o contorno das letras na J), composto POR CIMA só onde está mais escuro; como no EN.
  5. Borda da cabeça junto da haste (linhas 26–44, x 49–53, px da borda da personagem): onde o EN tem a borda mais vermelha, o px do EN.
Todas as cores novas vão para a mais próxima da paleta (≤ 256). Fora dessas áreas: A27_peP byte a byte.
Saída: candidatas/d2/records/podre_lettering_J_A27m_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_A27m_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_A27r_04dez as AR  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref  # noqa: E402
A, PP, RFN = AR.A, AR.PP, AR.RFN; RF, DV = AR.RF, AR.DV; K = AR.K; JD = AR.JD; JP_ = AR.JP_; ld = AR.ld; move = AR.move; V = AR.V
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_A27m_04dez"))
PEP, SHA_PEP = AR.PEP, AR.SHA_PEP
DR = RFN.REC / "podre_lettering_J_A27r_04dez/A27r"; A27R = DR / "ORN149_ornament_J_A27r.png"
SHA_A27R = "f00effbb419e12d1dc5e3d350be520ca48e106bb878faa5edcf9c85efc427c90"
REF = RF.IF / "referencias_mike/ORN149_ref_A27peP_branco_P_04dez.png"
SHA_REF = "369899468a191817912806eb44fe4c03b985236fbfc8df06306647a890f97d08"
ESC, OX, OY = 6, -22, -8                                     # registro da referência (ícone → captura: X = 6x − 22, Y = 6y − 8)
PISO = ((0.5, 1, 2, 3), (240, 226, 178, 136))               # vermelho pré-multiplicado mínimo por distância ao P (px)


def pm(a):
    a = a.astype(float); return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def snap(t_pm, P):
    """cor da paleta P mais próxima (pré-multiplicada; alfa pesa 1,5)"""
    pp = pm(P); t = t_pm.reshape(-1, 1, 4)
    return P[np.argmin((np.abs(pp[None] - t) * (1, 1, 1, 1.5)).sum(-1), 1)].reshape(t_pm.shape[:-1] + (4,))


def referencia():
    """referência do Mike reduzida à grade do ícone (RGB sobre preto) e os px em que difere da A27_peP"""
    from PIL import Image
    R = np.array(Image.open(REF).convert("RGB")).astype(float); r = np.full((128, 128, 3), np.nan)
    for y in range(128):
        for x in range(128):
            Y, X = ESC * y + OY, ESC * x + OX
            if Y >= 0 and X >= 0 and Y + ESC <= R.shape[0] and X + ESC <= R.shape[1]:
                r[y, x] = R[Y + 1:Y + 5, X + 1:X + 5].reshape(-1, 3).mean(0)
    pe = pm(ld(PEP))[..., :3]; d = np.nan_to_num(np.abs(r - pe).max(-1))
    return r, d


def main():
    assert RFN.sha(JP_) == A.SHA_J and RFN.sha(PEP) == SHA_PEP and RFN.sha(A27R) == SHA_A27R and RFN.sha(REF) == SHA_REF
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_); oP = ld(PEP); oR = ld(A27R); en = ld(Path(str(ref("en", "o"))))
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); zr = np.load(DR / "O_P_8x_posicao_J.npz")
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    r1, dref = referencia(); MK = [tuple(p) for p in np.argwhere(dref > 8).tolist()]
    assert len(MK) == 19, MK
    # letras desta versão (posição da J): O da A27r, P da A27_peP
    LJm = dict(LJ, O=zr["O_novo"], P=zr["P_A27_peP"]); assert (zr["P_A27_peP"] == PP.pe_do_R(LJ["P"], RS.EN["R"])[0]).all()
    RSp = copy.copy(RS); RSp.regPe = np.zeros_like(RS.regPe)
    Lv = {k: move(m, V[0], V[1]) for k, m in LJm.items()}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, Lv))
    velho, limpo = RF.RC.de_pm(comps["antes"]["x"]), RF.RC.de_pm(comps["novo"]["x"])
    zpe = ndi.binary_dilation(RS.regPe, iterations=2) & ~pers & ~RS.Cc & ~RS.J; bp = base.copy(); bp[zpe] = velho[zpe]
    _, L, reg, cr, info_g = RFN.gera(V, LA, LJm, bp, RSp, cranH, pers, Jm)          # só para L, reg e cr das medidas (o render não é usado)
    um = lambda m: m.reshape(128, K, 128, K).any((1, 3))
    zO = move(ndi.binary_dilation(um(zr["O_novo"] ^ zr["O_J"]), iterations=3), V[0], V[1])
    zP = move(ndi.binary_dilation(um(zr["P_novo"] ^ zr["P_J"]) | um(zr["P_A27_peP"] ^ zr["P_J"]), iterations=3), V[0], V[1]) | ndi.binary_dilation(RS.regPe, iterations=3)
    assert not (zO & zP).any()
    o = oP.copy(); info = {}
    # 1. O da A27r
    o[zO] = oR[zO]; o, aj = RFN.JD_.cabe_na_paleta(o, zO); info["O"] = dict(area_px=int(zO.sum()), px_mudados=int((o != oP).any(-1).sum()), ajuste_paleta=aj,
                                                                           identico_a_A27r_na_area=bool((o[zO] == oR[zO]).all()))
    P0 = np.unique(o.reshape(-1, 4), axis=0)
    # 2. acima do P: fumaça do anexo 22 transladada → composto sobre o fundo limpo
    F = move(RS.regF22, V[0], V[1]); F1 = ndi.binary_dilation(F) & ~F & ~pers & ~RS.Cc & ~RS.J & ~zO
    w = np.where(F, 1.0, np.where(F1, 0.5, 0))[..., None]; zF = F | F1; o0 = o.copy()
    o[zF] = snap((pm(limpo) * w + pm(o) * (1 - w))[zF], P0)
    info["acima_do_P"] = dict(area_px=int(zF.sum()), nucleo_regF22_px=int(F.sum()), px_mudados=int((o != o0).any(-1).sum()))
    # 3. os 19 px do Mike
    o0 = o.copy()
    for y, x in MK:
        assert oP[y, x, 3] >= 250                     # opacos na A27_peP (a captura é sobre preto)
        o[y, x] = snap(np.array([*r1[y, x], 255.0]), P0)
    info["retoque_Mike"] = dict(px=[list(p) for p in MK], px_mudados=int((o != o0).any(-1).sum()),
                                erro_max_paleta=int(np.abs(pm(o)[tuple(np.array(MK).T)][:, :3] - r1[tuple(np.array(MK).T)]).max()))
    # 4. contorno vermelho contínuo entre a cabeça e o P
    cP = LJm["P"]; cP = move(cP.reshape(128, K, 128, K).mean((1, 3)), V[0], V[1])
    dP = move(ndi.distance_transform_edt(LJm["P"] == 0).reshape(128, K, 128, K).mean((1, 3)) / K, V[0], V[1])
    xl = np.array([np.nonzero(cP[y] > 0.5)[0].min() if (cP[y] > 0.5).any() else -1 for y in range(128)])
    yy, xx = np.mgrid[:128, :128]; mk = np.zeros((128, 128), bool); mk[tuple(np.array(MK).T)] = True
    zC = (yy >= 12) & (yy <= 44) & (xx <= xl[:, None]) & (dP > 0.3) & (dP <= 2.5) & ~pers & (cP < 0.5) & ~mk & ~zF
    alvo = np.interp(dP, *PISO); Rp = pm(o)[..., 0]; toca = zC & (Rp < alvo - 6)
    ac = np.where(toca, (alvo - Rp) / np.maximum(239 - Rp, 1), 0).clip(0, 1)[..., None]; o0 = o.copy()
    o[toca] = snap((np.array([239.0, 0, 0, 255]) * ac + pm(o) * (1 - ac))[toca], P0)
    info["contorno_cabeca_P"] = dict(area_px=int(zC.sum()), px_mudados=int((o != o0).any(-1).sum()), piso=dict(zip(map(str, PISO[0]), PISO[1])))
    # 5. borda da cabeça junto da haste: brilho do EN
    borda = pers & ndi.binary_dilation(~pers) & (yy >= 26) & (yy <= 44) & (xx >= 49) & (xx <= 53)
    cab = borda & (en[..., 0].astype(int) > o[..., 0].astype(int) + 8) & (en[..., 3] == 255); o0 = o.copy()
    o[cab] = snap(pm(en)[cab], P0)
    info["borda_cabeca"] = dict(px=np.argwhere(cab).tolist(), px_mudados=int((o != o0).any(-1).sum()))
    assert len(np.unique(o.reshape(-1, 4), axis=0)) <= 256
    zona = zO | zF | mk | zC | cab; dif = (o != oP).any(-1)
    OUT.mkdir(parents=True, exist_ok=False); d = OUT / "A27m"; d.mkdir()
    p = d / "ORN149_ornament_J_A27m.png"; RF.salva(p, o)
    m, sp, ct = RFN.medidas(o, L, V, RS, pers, cranH, cr, Jm, reg, Lp, op)
    pq, cu = d / "SIMULACAO_pequeno_64x48_J_A27m_nao_e_derivado.png", d / "SIMULACAO_cutin_pegou_limpo_J_A27m_nao_e_derivado.png"
    RF.salva(pq, sp); RF.salva(cu, ct)
    np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
    np.save(d / "referencia_Mike_1x_rgb_sobre_preto.npy", r1); (d / "referencia_Mike_1x_rgb_sobre_preto.npy").chmod(0o444)
    for nome, ref_ in (("A27_peP", oP), ("A27r", oR)):
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != ref_).any(-1)] = (255, 170, 0, 255); RF.salva(d / f"px_alterados_vs_{nome}.png", mp)
    zonas = np.zeros((128, 128, 4), np.uint8); zonas[..., 3] = 255
    for zz, c in ((zO, (0, 140, 255)), (zF, (255, 200, 0)), (zC, (255, 0, 0)), (cab, (0, 255, 0)), (mk, (255, 255, 255))):
        zonas[zz] = (*c, 255)
    RF.salva(d / "areas_de_correcao.png", zonas)
    b = p.read_bytes(); cav = (o[cr] == move(Jm, V[2], V[3])[cr]).all()
    m.update(descricao="A27m: A27_peP + O da A27r + retoque do Mike na haste/topo do P + fundo acima do P pelo fundo limpo + junção cabeça × P",
             correcoes=info, vs_A27_peP=dict(px_diferentes=int(dif.sum()), fora_das_areas_de_correcao=int((dif & ~zona).sum()),
                                             personagem_px_mudados=int((dif & pers).sum()), caveira_px_mudados=int((dif & cr).sum())),
             caveira_identica_a_J_transladada=bool(cav), referencia=dict(arquivo=str(REF.relative_to(RF.IF)), sha256=SHA_REF, escala=ESC, origem=[OX, OY]),
             ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
             cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
             cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (d / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(dict(descricao=__doc__.split("\n")[0], A27_peP_sha256=SHA_PEP, A27r_sha256=SHA_A27R, variante=m),
                                                  ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print("A27m", m["hashes"]["sha256"][:16], "vs peP", m["vs_A27_peP"], {k: {a: b for a, b in v.items() if a not in ("px", "ajuste_paleta")} for k, v in info.items()},
          "ajO", info["O"]["ajuste_paleta"], "P", m["P"], "cav", m["caveira"]["distancia_letras"], "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"},
          "pal", m["paleta"], m["cor_transparente"], "pers/Cc/J", m["personagem_identica_a_J"], m["copia_EN_identica_a_J"], m["juncao_identica_a_J"], "cav=J", cav,
          "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], flush=True)


if __name__ == "__main__":
    main()
