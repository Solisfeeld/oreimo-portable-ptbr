#!/usr/bin/env python3
"""ORN149 PODRE — A27m4: A27m3 com o px (39,98) do canal D–R corrigido (04/12, autorizado pelo Mike). Correção técnica; nada formalizado.

Origem: matriz A27m3 (sha256 84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90) = A27m2 aprovada artisticamente + 5 px de
canal corrigidos. SÓ 1 px muda: (39,98), canal D–R, alfa 112. Pela régua do ROTTEN ele é "transição de contorno" (canal de 3,13 px, mínimo
104), não defeito; ficou isolado (único alfa < 200 cercado de alfa ≥ 200) depois de os dois px de cima serem fechados na A27m3. A correção
foi pedida pelo Mike para dar continuidade ao contorno, sem impor 255.

Valor = o MESMO critério dos 5 px da A27m3 (canais_podre_03dez.corrige, código sem alteração; o px entra na lista explícita por
autorização do Mike, não pela classe): média ponderada por alfa dos vizinhos 8-conexos de contorno vermelho puro (R ≥ 200, G e B ≤ 16,
α ≥ 128) fora das letras; levada à cor JÁ EXISTENTE na imagem mais próxima (sem cor nova, sem requantização). O script também grava, como
evidência da escolha, as alternativas (alfa 228 da J; 255) e a distribuição de alfa do ROTTEN original (EN) nos canais da mesma largura.
Travas: A27m4 × A27m3 = exatamente 1 px; A27m4 × A27m2 = exatamente os 6 px (5 da A27m3 + este); nenhuma cor nova; 0 defeitos de canal;
as demais ocorrências de canal byte a byte.
Medidas e simulações de pequeno e cut-in pelas mesmas funções da A27m2/A27m3 (RFN.medidas).
Saída: candidatas/d2/records/podre_lettering_J_A27m4_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_A27m4_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_A27m_04dez as AM  # noqa: E402
import canais_podre_03dez as CN  # noqa: E402
import podre_lettering_J_A27m3_04dez as M3  # noqa: E402   (cena, isolados, vizinhos_usados reusados sem alteração)
A, RFN, RF, DV = AM.A, AM.RFN, AM.RF, AM.DV; JD = AM.JD; JP_ = AM.JP_; ld = AM.ld; move = AM.move; V = AM.V
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_A27m4_04dez"))
DM = RFN.REC / "podre_lettering_J_A27m_04dez/A27m"
A27M3 = RFN.REC / "podre_lettering_J_A27m3_04dez/A27m3/ORN149_ornament_J_A27m3.png"; SHA_A27M3 = "84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90"
A27M2 = RFN.REC / "podre_lettering_J_A27m2_04dez/A27m2/ORN149_ornament_J_A27m2.png"; SHA_A27M2 = "cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca"
PX = (39, 98); ONDE = "canal D–R"; ALFA_ESPERADO = 112
CINCO = {(38, 98), (37, 98), (25, 72), (28, 69), (32, 84)}


def rotten_canais(lo=3.0, hi=3.5):
    """Distribuição de alfa do ROTTEN original (EN) nos canais entre letras de largura [lo, hi) — mesma geometria da régua."""
    en = ld(DV.DF.B / "en/image_ornament__ORN149.gim.png").astype(int); L = RF.Restricoes().EN; d1, d2 = CN.larguras(L); w = d1 + d2
    let = np.logical_or.reduce([CN.cov(m) >= 0.5 for m in L.values()])
    m = (~let) & (d2 <= 4) & (d1 > 0.3) & (w >= lo) & (w < hi); v = en[..., 3][m]
    return dict(largura=f"{lo}–{hi} px", px=int(m.sum()), alfa_percentis={str(p): float(np.percentile(v, p)) for p in (0, 10, 25, 50, 75)},
                opacos_255=int((v == 255).sum()), alfas_abaixo_de_255=sorted(int(t) for t in v[v < 255]))


def main():
    assert RFN.sha(A27M3) == SHA_A27M3 and RFN.sha(A27M2) == SHA_A27M2
    RS = RF.Restricoes(); Jm = ld(JP_); o3 = np.array(ld(A27M3)).astype(np.uint8); o2 = np.array(ld(A27M2)).astype(np.uint8)
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    L = dict(np.load(DM / "letras_8x.npz")); h, cl = M3.cena(L, pers, RS)
    it = CN.classifica(o3, L, h, cl, o3[..., 3].astype(float)); por = {(i["y"], i["x"]): i for i in it}
    assert not [i for i in it if i["classe"] in CN.CORRIGE]                         # a A27m3 tem 0 defeitos pela régua
    assert int(o3[PX][3]) == ALFA_ESPERADO and por[PX]["classe"] == "transicao_contorno"
    iso3 = M3.isolados(o3, it); assert any(tuple(q["px"]) == PX for q in iso3), iso3
    item = dict(por[PX], classe="descontinuidade")                                   # entra na correção por autorização do Mike (não pela classe)
    o4, feitos = CN.corrige(o3, [item], o3[..., 3].astype(float), L)
    dif = (o4 != o3).any(-1); assert {tuple(p) for p in np.argwhere(dif).tolist()} == {PX}, np.argwhere(dif).tolist()
    dif2 = (o4 != o2).any(-1); assert {tuple(p) for p in np.argwhere(dif2).tolist()} == CINCO | {PX}, np.argwhere(dif2).tolist()
    pal3 = {tuple(c) for c in np.unique(o3.reshape(-1, 4), axis=0).tolist()}; assert tuple(o4[PX].tolist()) in pal3   # nenhuma cor nova
    it4 = CN.classifica(o4, L, h, cl, o4[..., 3].astype(float))
    d4 = [i for i in it4 if i["classe"] in CN.CORRIGE]; assert not d4, d4
    Jt = move(Jm, V[0], V[1]); f = feitos[0]; y, x = PX
    dmask = np.zeros((128, 128), bool); viz = M3.vizinhos_usados(o3, y, x, L, dmask)
    alvo = np.array(f["alvo"]); pal = np.array(sorted(pal3), float)
    alt = {nome: dict(rgba=list(c), dif_alfa_para_a_media_dos_vizinhos=round(abs(c[3] - alvo[3]), 1), cor_existente=tuple(c) in pal3)
           for nome, c in (("escolhido (média dos vizinhos → cor existente)", f["depois"]), ("alfa da J transladada", Jt[PX].astype(int).tolist()),
                           ("opaco (239,0,0,255)", [239, 0, 0, 255]))}
    px = dict(px=list(PX), onde=ONDE, classe_pela_regua=por[PX]["classe"], largura_canal_px=por[PX]["largura_px"],
              alfa_minimo_ROTTEN=por[PX]["minimo_rotten_para_a_largura"], A27m3=f["antes"], A27m4=f["depois"], alvo_media_vizinhos=f["alvo"],
              erro_paleta=round(float(np.abs(np.array(f["depois"], float) - alvo).max()), 1), vizinhos_de_contorno_vermelho_usados=viz,
              J_transladada=Jt[PX].astype(int).tolist(), A27m2=o2[PX].astype(int).tolist(),
              vizinhanca_3x3_A27m3=o3[y - 1:y + 2, x - 1:x + 2].astype(int).tolist(), vizinhanca_3x3_A27m4=o4[y - 1:y + 2, x - 1:x + 2].astype(int).tolist(),
              coluna_x98_alfa_y35_43_A27m4=o4[35:44, 98, 3].astype(int).tolist(), linha_y39_alfa_x95_101_A27m4=o4[39, 95:102, 3].astype(int).tolist(),
              alternativas=alt, ROTTEN_canais_mesma_largura=rotten_canais(),
              motivo="isolado na A27m3 (único alfa < 200 cercado de alfa ≥ 200 na região) depois do fechamento de (38,98) e (37,98); correção pedida pelo Mike",
              classe_depois=next((j["classe"] for j in it4 if (j["y"], j["x"]) == PX), "fora dos canais (α ≥ 191)"))
    # medidas e simulações (as mesmas da A27m/A27m2/A27m3)
    import podre_lettering_J_A27m2_04dez as M2  # noqa: F401  (mesma geração de L, reg e cr)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); zr = np.load(AM.DR / "O_P_8x_posicao_J.npz"); base = RF.ld(RF.BASE)
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    LJm = dict(LJ, O=zr["O_novo"], P=zr["P_A27_peP"]); RSp = copy.copy(RS); RSp.regPe = np.zeros_like(RS.regPe)
    Lv = {k: move(m, V[0], V[1]) for k, m in LJm.items()}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, Lv))
    velho = RF.RC.de_pm(comps["antes"]["x"]); zpe = ndi.binary_dilation(RS.regPe, iterations=2) & ~pers & ~RS.Cc & ~RS.J; bp = base.copy(); bp[zpe] = velho[zpe]
    _, Lg, reg, cr, _ = RFN.gera(V, LA, LJm, bp, RSp, cranH, pers, Jm)
    assert all((Lg[k] == L[k]).all() for k in "PODRE")
    OUT.mkdir(parents=True, exist_ok=False); dd = OUT / "A27m4"; dd.mkdir()
    p = dd / "ORN149_ornament_J_A27m4.png"; RF.salva(p, o4)
    m, sp, ct = RFN.medidas(o4, L, V, RS, pers, cranH, cr, Jm, reg, Lp, op)
    pq, cu = dd / "SIMULACAO_pequeno_64x48_J_A27m4_nao_e_derivado.png", dd / "SIMULACAO_cutin_pegou_limpo_J_A27m4_nao_e_derivado.png"
    RF.salva(pq, sp); RF.salva(cu, ct)
    mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[dif] = (255, 170, 0, 255); RF.salva(dd / "px_alterado_vs_A27m3.png", mp)
    mp2 = np.zeros((128, 128, 4), np.uint8); mp2[..., 3] = 255; mp2[dif2] = (0, 200, 255, 255); mp2[dif] = (255, 170, 0, 255); RF.salva(dd / "px_alterados_vs_A27m2.png", mp2)
    b = p.read_bytes()
    m.update(descricao="A27m4: A27m3 com o px (39,98) do canal D–R corrigido pelo mesmo critério (média dos vizinhos de contorno vermelho, cor existente)",
             correcao_canais=[px],
             vs_A27m3=dict(px_diferentes=int(dif.sum()), onde=np.argwhere(dif).tolist(), so_o_px_autorizado=True),
             vs_A27m2=dict(px_diferentes=int(dif2.sum()), onde=np.argwhere(dif2).tolist(), so_os_6_autorizados=True),
             canais=dict(resumo_A27m3=CN.resumo(it), resumo_A27m4=CN.resumo(it4), defeitos_A27m4=d4,
                         px_isolados_alfa_lt_200_A27m3=iso3, px_isolados_alfa_lt_200_A27m4=M3.isolados(o4, it4),
                         ocorrencias_preservadas_identicas=bool(all((o4[i["y"], i["x"]] == o3[i["y"], i["x"]]).all() for i in it if (i["y"], i["x"]) != PX))),
             caveira_identica_a_J_transladada=bool((o4[cr] == move(Jm, V[2], V[3])[cr]).all()),
             ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
             cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
             cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)),
             origem=dict(arquivo=str(A27M3.relative_to(RFN.REC)), sha256=SHA_A27M3))
    (dd / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (dd / "medidas.json").chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(dict(descricao=__doc__.split("\n")[0], A27m3_sha256=SHA_A27M3, variante=m), ensure_ascii=False, indent=1, default=float),
                                      encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(px["px"], px["classe_pela_regua"], px["A27m3"], "->", px["A27m4"], "alvo", px["alvo_media_vizinhos"], "viz", len(viz), "depois", px["classe_depois"])
    print("alternativas", json.dumps(alt, ensure_ascii=False)); print("ROTTEN", px["ROTTEN_canais_mesma_largura"]["alfa_percentis"])
    print("A27m4", m["hashes"], "dif m3", int(dif.sum()), "dif m2", int(dif2.sum()), "canais", m["canais"]["resumo_A27m4"], "isol", m["canais"]["px_isolados_alfa_lt_200_A27m4"],
          "pal", m["paleta"], m["cor_transparente"], "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"},
          "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], m["cutin_pegou_opaco_identico_ao_CUT_J"], flush=True)


if __name__ == "__main__":
    main()
