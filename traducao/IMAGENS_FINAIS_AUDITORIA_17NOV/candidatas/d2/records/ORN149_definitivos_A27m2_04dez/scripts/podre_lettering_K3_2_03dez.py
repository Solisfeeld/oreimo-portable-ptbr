#!/usr/bin/env python3
"""ORN149 PODRE — acabamento final da K3.1 (03/12, EXPERIMENTAL; nada formalizado). Pasta nova: candidatas/d2/records/podre_lettering_K3.2_03dez/
  K3.1.1 = K3.1 + correção LOCALIZADA dos canais entre letras (canais_podre_03dez: só os px classificados como 'descontinuidade' ou 'furo'
           pela régua do ROTTEN; fios do vórtice, bocas de canal e transições de contorno preservados). Letras idênticas às da K3.1.
  K3.2   = K3.1 com o D menor e mais leve (sem tocar P, O, R, E na especificação; R e E se reposicionam pelo mesmo layout_miolo, que mantém
           o espaçamento), render da J/K, tapa_furos (o mesmo da rodada K), depois a mesma correção de canais.
           Guardado também o estado antes da correção de canais (K3.2_antes_dos_canais).
Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (conferido que reproduzem byte a byte os derivados da J).
  build/venv/bin/python podre_lettering_K3_2_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
import podre_lettering_composicao_03dez as CP  # noqa: E402
import podre_lettering_desenho_03dez as DS  # noqa: E402
import podre_lettering_K_03dez as PK  # noqa: E402
import podre_lettering_K3_1_03dez as K31  # noqa: E402
import canais_podre_03dez as CN  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

K = 8; REC = PK.REC; OUT = REC / "podre_lettering_K3.2_03dez"
K31P = K31.OUT / "ORN149_ornament_K3.1.png"; SHA_K31 = "a024256e6bc0b0860a3cf6ea108c824f9eea15006716c7f8b7f25ccda280aa32"
SHA_K3 = K31.SHA_K3
D_K32 = dict(s=1.10, asp=1.25, th=8, base=47.0, peso=4.6, alvo_menor=2.1)      # K3: s 1,18, asp 1,25, th 8, base 48,5, peso 5,0 (alvo_menor 1,85)
SPEC_K32 = dict(PK.SPEC["K3"], D=D_K32)
ESCOLHA_D = ("D de 32,1 → 29,75 px (91 % do P; K3.1 98 %), traço 5,0 → 4,5 (P 4,78), mesma inclinação; base 48,5 → 47,0 e alvo de menor distância "
             "O–D 1,85 → 2,1 px: afasta o D da caveira (1,9 → 3,0 px; ROTTEN ~4) e equilibra os vãos do pequeno (pior vão 137,7, igual ao da K3.1.1) "
             "sem perder o miolo. Variantes testadas em medidas.json → busca_D e busca_alvo_O_D.")
BUSCA_ALVO = [(1.85, 1.85, 47.0), (2.0, 1.85, 47.0), (2.1, 1.85, 47.0), (2.0, 2.0, 47.0), (2.0, 1.85, 47.5)]   # (alvo_menor D, alvo_menor R, base D)
BUSCA_D = [(1.10, 1.25, 8, 48.5, 4.6), (1.12, 1.20, 8, 48.5, 4.6), (1.12, 1.20, 10, 48.5, 4.6), (1.12, 1.20, 8, 48.0, 4.6), (1.12, 1.20, 8, 49.0, 4.6),
           (1.14, 1.15, 8, 48.5, 4.6), (1.10, 1.25, 8, 48.0, 4.6), (1.10, 1.25, 8, 47.5, 4.6), (1.10, 1.25, 8, 47.0, 4.6), (1.10, 1.25, 10, 48.0, 4.6),
           (1.10, 1.25, 6, 48.0, 4.6), (1.08, 1.25, 8, 48.0, 4.6)]
ld, sha = K31.ld, K31.sha


def alfa_calculado(base, comps, reg):
    pmi = RF.A22.pmf; velho, novo = RF.RC.de_pm(comps["antes"]["x"]), RF.RC.de_pm(comps["novo"]["x"])
    pd = np.clip(pmi(base) + pmi(novo) - pmi(velho), 0, 255); return np.where(reg, pd[..., 3], base[..., 3].astype(float))


def alfa_pos(a, feitos):
    """alfa calculado para a verificação depois da correção: nos px corrigidos vale o alfa novo (senão a própria correção apareceria como 'quantização')"""
    a = a.copy()
    for f in feitos:
        a[f["y"], f["x"]] = f["depois"][3]
    return a


def mini(L, RS):
    g = {k: RF.geo(m) for k, m in L.items()}
    return dict(D_alt=g["D"]["alt"], D_larg=g["D"]["larg"], D_traco=g["D"]["peso_traco"], vaos={k: [v["menor"], v["vao_medio"]] for k, v in RF.kern(L).items()},
                miolo_px2=round(float(np.logical_or.reduce(list(L.values()))[42 * K:77 * K, 82 * K:114 * K].sum()) / K ** 2, 1),
                D_caveira=round(float(RS.dc[L["D"]].min()), 2), R_mao=round(float(RS.dp[L["R"]].min()), 2))


def main():
    assert sha(K31P) == SHA_K31 and sha(PK.JP_) == PK.SHA_J
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(PK.JP_); k31 = ld(K31P); k3 = ld(K31.K3P)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}; LF1 = dict(np.load(CP.D1 / "letras_8x.npz"))
    LO = dict(RF.redesenho({k: np.load(RF.L23)[f"antes_{k}"] for k in "PODRE"}),
              D=np.load(REC / "podre_lettering_rodada_final_03dez/letras_redesenho_8x.npz")["referencia_D"])
    L31 = dict(np.load(K31.OUT / "letras_8x.npz")); LJ = dict(np.load(PK.OUT / "J/letras_8x.npz"))
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    regJ = np.array(Image.open(REC / "podre_lettering_desenho_03dez/J/mascara_regiao.png").convert("L")) > 0
    regF1 = np.array(Image.open(CP.D1 / "mascara_regiao.png").convert("L")) > 0
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    OUT.mkdir(exist_ok=False); res = dict(descricao=__doc__.split("\n")[0], regra_dos_canais=CN.__doc__, K3_1_sha256=SHA_K31, J_sha256=PK.SHA_J)
    # ---- busca do D (registro)
    res["busca_D"] = []
    for s, asp, th, b, pe in BUSCA_D:
        sp = dict(PK.SPEC["K3"], D=dict(s=s, asp=asp, th=th, base=b, peso=pe))
        try:
            res["busca_D"].append(dict(s=s, asp=asp, th=th, base=b, peso=pe, **mini(PK.layout_miolo(sp, LO, LF1["P"], RS), RS)))
        except AssertionError as e:
            res["busca_D"].append(dict(s=s, asp=asp, th=th, base=b, peso=pe, erro=str(e)))
    res["busca_alvo_O_D"] = []
    for amD, amR, b in BUSCA_ALVO:
        sp = dict(PK.SPEC["K3"], D=dict(D_K32, alvo_menor=amD, base=b), R=dict(PK.SPEC["K3"]["R"], alvo_menor=amR)); Lb = PK.layout_miolo(sp, LO, LF1["P"], RS)
        ob, rb, _, _, _, _ = RF.render(LA, Lb, base, RS); ob, _ = DS.tapa_furos(ob, rb); _, _, sb, _, _, _ = DV.pequeno(ob)
        res["busca_alvo_O_D"].append(dict(alvo_menor_D=amD, alvo_menor_R=amR, base_D=b, **mini(Lb, RS),
                                          pequeno_antes_dos_canais={f"{a}–{c}": DV.vale_entre(Lb, a, c, sb)["brancura_no_vao"] for a, c in ("PO", "OD", "DR", "RE")}))
    res["escolha_D"] = dict(spec=D_K32, motivo=ESCOLHA_D, K3_1=mini(L31, RS), J=mini(LJ, RS))
    # ---- J: mesma classificação (só registro; a J não é tocada)
    oJ, regJr, cJ, _, _, _ = RF.render(LA, LJ, base, RS); oJ, _ = DS.tapa_furos(oJ, regJr); assert (oJ == Jm).all()
    res["J_canais_mesma_regra_so_registro"] = dict(resumo=CN.resumo(it := CN.classifica(Jm, LJ, cJ["novo"]["h"], cJ["novo"]["cl"], alfa_calculado(base, cJ, regJr))),
                                                   defeitos=[i for i in it if i["classe"] in CN.CORRIGE])
    # ---- K3.1 → K3.1.1
    o3, reg3, c3, _, _, _ = RF.render(LA, L31, base, RS); o3, _ = DS.tapa_furos(o3, reg3); assert (o3 == k3).all()
    a3 = alfa_calculado(base, c3, reg3)
    it31 = CN.classifica(k31, L31, c3["novo"]["h"], c3["novo"]["cl"], a3); o311, f311 = CN.corrige(k31, it31, a3, L31)
    pos311 = CN.classifica(o311, L31, c3["novo"]["h"], c3["novo"]["cl"], alfa_pos(a3, f311))
    # ---- K3.2
    L32 = PK.layout_miolo(SPEC_K32, LO, LF1["P"], RS); assert np.array_equal(L32["P"], L31["P"]) and np.array_equal(L32["O"], L31["O"])
    o32b, reg32, c32, _, _, pal32 = RF.render(LA, L32, base, RS); o32b, tap32 = DS.tapa_furos(o32b, reg32); a32 = alfa_calculado(base, c32, reg32)
    it32 = CN.classifica(o32b, L32, c32["novo"]["h"], c32["novo"]["cl"], a32); o32, f32 = CN.corrige(o32b, it32, a32, L32)
    pos32 = CN.classifica(o32, L32, c32["novo"]["h"], c32["novo"]["cl"], alfa_pos(a32, f32))
    pequenos, cuts = {}, {}
    _, _, spJ, _, _, _ = DV.pequeno(Jm); ctJ, _, _ = DV.cut_A(Lp, op, Jm)
    assert (spJ == ld(K31.JMAIN)).all() and (ctJ == ld(K31.JCUT)).all()
    for nome, o, L, reg, itens, feitos, pos, extra in (
            ("K3.1.1", o311, L31, reg3, it31, f311, pos311, dict(base_anterior="K3.1", base_sha256=SHA_K31)),
            ("K3.2", o32, L32, reg32, it32, f32, pos32, dict(spec=SPEC_K32, escolha_D=ESCOLHA_D, tapa_furos=tap32, paleta_render=pal32))):
        d = OUT / nome; d.mkdir(); p = d / f"ORN149_ornament_{nome}.png"; RF.salva(p, o)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        mr = np.zeros((128, 128, 4), np.uint8); mr[..., 3] = 255; mr[reg] = 255; RF.salva(d / "mascara_regiao.png", mr)
        for k, m in L.items():
            mi = np.zeros((1024, 1024, 4), np.uint8); mi[..., 3] = 255; mi[m] = 255; RF.salva(d / f"mascara_{k}_8x.png", mi)
        if nome == "K3.2":
            RF.salva(d / "ORN149_ornament_K3.2_antes_dos_canais.png", o32b)
        for ref, img in (("K3.1", k31), ("J", Jm)) + ((("K3.2_antes_dos_canais", o32b),) if nome == "K3.2" else ()):
            mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != img).any(-1)] = (255, 170, 0, 255); RF.salva(d / f"px_alterados_vs_{ref}.png", mp)
        _, _, sp, _, _, _ = DV.pequeno(o); ct, _, _ = DV.cut_A(Lp, op, o)
        pp, pc = d / f"SIMULACAO_pequeno_64x48_{nome}_nao_e_derivado.png", d / f"SIMULACAO_cutin_pegou_limpo_{nome}_nao_e_derivado.png"
        RF.salva(pp, sp); RF.salva(pc, ct); pequenos[nome], cuts[nome] = sp, ct
        fora = ~(reg | regJ | regF1 | reg3)
        g = CP.medidas_letras(L, RS); b = p.read_bytes(); pal = np.unique(o.reshape(-1, 4), axis=0)
        vao = {f"{a}–{b_}": DV.vale_entre(L, a, b_, sp)["brancura_no_vao"] for a, b_ in ("PO", "OD", "DR", "RE")}
        miolo_l = {k: round(float(ndi.map_coordinates(sp[..., 1].astype(float) * sp[..., 3] / 255, np.array(np.nonzero(
            np.array(Image.fromarray((L[k] * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 250)) * 48 / 128, order=1).mean()), 1) for k in "PODRE"}
        r = dict(extra, letras={k: {q: v[q] for q in ("alt", "larg", "inclinacao_graus", "traco_p50", "topo", "base", "esquerda", "raio", "angulo")} for k, v in g.items()},
                 hierarquia_P_D=dict(alt_D_sobre_P=round(g["D"]["alt"] / g["P"]["alt"], 3), traco_D_sobre_P=round(g["D"]["traco_p50"] / g["P"]["traco_p50"], 3),
                                     area_D_sobre_P=round(float(L["D"].sum() / L["P"].sum()), 3)),
                 vaos=RF.kern(L), contraformas_px2={k: round(float((ndi.binary_fill_holes(m) & ~m).sum()) / K ** 2, 1) for k, m in L.items()},
                 proximidade_px={k: dict(personagem=round(float(RS.dp[m].min()), 2), caveira=round(float(RS.dc[m].min()), 2)) for k, m in L.items()},
                 ocupacao_miolo=dict(massa_de_letra_px2=mini(L, RS)["miolo_px2"], px_brancos_no_icone=K31.miolo_branco(o), px_brancos_no_cutin=K31.miolo_branco(ct)),
                 canais=dict(resumo_antes=CN.resumo(itens), correcoes=feitos, resumo_depois=CN.resumo(pos), itens_antes=itens),
                 auditoria_estrita_rodada_anterior=K31.canais(o), anel_vermelho_1_5_a_3px=K31.anel(o, np.logical_or.reduce(list(L.values())), pers, cranH),
                 pequeno=dict(brancura_nos_vaos=vao, brancura_no_miolo_das_letras=miolo_l, cores=int(len(np.unique(sp.reshape(-1, 4), axis=0))),
                              cor_transparente=[list(map(int, c)) for c in np.unique(sp[sp[..., 3] == 0].reshape(-1, 4), axis=0)],
                              ciclo_gim=DV.DF.ciclo_gim(pp, "image_main/ORN149.gim"), sha256=sha(pp)),
                 cut_in=dict(pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(K31.JCUT)[op > 0]).all()), cores=int(len(np.unique(ct.reshape(-1, 4), axis=0))),
                             cor_transparente=[list(map(int, c)) for c in np.unique(ct[ct[..., 3] == 0].reshape(-1, 4), axis=0)],
                             ciclo_gim=DV.DF.ciclo_gim(pc, "image_cutin/CUT_ORN149.gim"), sha256=sha(pc)),
                 px_diferentes=dict(K3_1=int((o != k31).any(-1).sum()), J=int((o != Jm).any(-1).sum())),
                 fora_das_regioes_identico_a_J=bool((o[fora] == Jm[fora]).all()),
                 regioes_protegidas_identicas_a_J=dict(personagem=bool((o[pers] == Jm[pers]).all()), caveira=bool((o[cranH] == Jm[cranH]).all()),
                                                       copia_EN=bool((o[RS.Cc] == Jm[RS.Cc]).all()), juncao=bool((o[RS.J] == Jm[RS.J]).all()),
                                                       pe_do_P=bool((o[RS.regPe] == Jm[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == Jm[RS.regF22]).all())),
                 P_identico_a_J=bool(np.array_equal(L["P"], LJ["P"])),
                 paleta=dict(cores=int(len(pal)), ate_256=bool(len(pal) <= 256)), transparentes=int((o[..., 3] == 0).sum()),
                 cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
                 ciclo_gim=RF.EP.BE.ciclo_gim(p), defeitos=defeitos(o, reg | regJ | regF1 | reg3),
                 hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        res[nome] = {k: r[k] for k in ("hierarquia_P_D", "vaos", "proximidade_px", "ocupacao_miolo", "px_diferentes", "fora_das_regioes_identico_a_J",
                                        "regioes_protegidas_identicas_a_J", "paleta", "ciclo_gim", "defeitos", "hashes")}
        res[nome]["canais"] = {k: r["canais"][k] for k in ("resumo_antes", "correcoes", "resumo_depois")}
        res[nome]["pequeno"] = {k: r["pequeno"][k] for k in ("brancura_nos_vaos", "brancura_no_miolo_das_letras", "ciclo_gim")}
        res[nome]["cut_in"] = {k: r["cut_in"][k] for k in ("pegou_opaco_identico_ao_CUT_J", "ciclo_gim")}
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    for f in (Path(__file__), Path(CN.__file__)):
        shutil.copy2(f, OUT / (f.name + ".txt"))
    print(json.dumps({n: {k: res[n][k] for k in ("hierarquia_P_D", "vaos", "ocupacao_miolo", "px_diferentes", "fora_das_regioes_identico_a_J",
                                                  "regioes_protegidas_identicas_a_J", "paleta", "ciclo_gim", "defeitos", "hashes", "canais", "pequeno", "cut_in")}
                      for n in ("K3.1.1", "K3.2")}, ensure_ascii=False, default=float))
    print(json.dumps(res["J_canais_mesma_regra_so_registro"]["resumo"]))


if __name__ == "__main__":
    main()
