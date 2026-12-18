#!/usr/bin/env python3
"""ORN149 — auditoria técnica dos 3 formatos da consolidação da MATRIZ A27m4 (04/12). SÓ LEITURA: não altera nenhum PNG.
Pasta: candidatas/d2/records/ORN149_definitivos_A27m4_04dez/ → grava conferencia_tecnica.json nela (arquivo novo).
Ícone = A27m4 = A27m3 (A27m2 aprovada artisticamente pelo Mike em 04/12 + 5 px de canal corrigidos) com o px (39,98) do canal D–R corrigido
(autorizado pelo Mike em 04/12). A27m4, pequeno e cut-in = CANDIDATOS — esta auditoria NÃO registra aprovação. Nada é corrigido aqui.
As MESMAS 20 verificações das auditorias da A27m2/A27m3 (conferir_ORN149_definitivos_A27m3_04dez.py), aplicadas à A27m4, mais as 9
verificações da correção ("verificacoes_da_correcao"), adaptadas: A27m4 × A27m3 = exatamente o px (39,98), com o valor registrado;
A27m4 × A27m2 = exatamente os 6 px autorizados; ocorrências naturais de canal byte a byte iguais à A27m3; derivados × derivados da A27m3
só no (39,98) (pequeno: só perto dele); px isolados.
  build/venv/bin/python conferir_ORN149_definitivos_A27m4_04dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402
import conferir_ORN149_definitivos_K3_2_03dez as CK  # noqa: E402

pm, ld = DF.pm, DF.ld; REC = DF.REC; B = DF.B
D = REC / "ORN149_definitivos_A27m4_04dez"; DER = REC / "podre_derivados_A27m4_04dez"
DM4 = REC / "podre_lettering_J_A27m4_04dez/A27m4"; DM3 = REC / "podre_lettering_J_A27m3_04dez/A27m3"; M3C = REC / "ORN149_definitivos_A27m3_04dez"; A2C = REC / "ORN149_definitivos_A27m2_04dez"; DER2 = REC / "podre_derivados_A27m2_04dez"
DM2 = REC / "podre_lettering_J_A27m2_04dez/A27m2"; DM = REC / "podre_lettering_J_A27m_04dez/A27m"; DR = REC / "podre_lettering_J_A27r_04dez/A27r"
DP = REC / "podre_lettering_J_A27_peP_04dez/A27_peP"; JD = REC / "ORN149_definitivos_J_03dez"; K32 = REC / "ORN149_definitivos_K3.2_03dez"
SHA_M, MD5_M = "4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6", "cf1c4e668e03bc4a5ce8369c4915a6d1"
CINCO = {(38, 98), (37, 98), (25, 72), (28, 69), (32, 84)}; NOVO = (39, 98); SEIS_CORR = CINCO | {NOVO}
APROVADOS = {"ORN149_ornament.png": DM4 / "ORN149_ornament_J_A27m4.png", "ORN149_main.png": DER / "ORN149_main.png",
             "CUT_ORN149.png": DER / "A/CUT_ORN149.png", "alternativa_B/CUT_ORN149.png": DER / "B/CUT_ORN149.png"}
ESTADO = {"ORN149_ornament.png": "matriz A27m4 CANDIDATA (A27m3 + px (39,98) do canal D–R corrigido) — cópia byte a byte; aguarda a aprovação final do Mike",
          "ORN149_main.png": "derivado CANDIDATO — aguarda aprovação do Mike",
          "CUT_ORN149.png": "derivado CANDIDATO (A, camada limpa sem alteração; candidata principal) — aguarda aprovação do Mike",
          "alternativa_B/CUT_ORN149.png": "derivado CANDIDATO (B, 6 px de sombra no alfa experimental) — só alternativa experimental documentada"}
CHAVE, DIM, CANON = CK.CHAVE, CK.DIM, CK.CANON
V = (3, 1, 1, -1); K = 8


def move(m, dy, dx):
    o = np.zeros_like(m); H, W = m.shape[:2]
    o[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = m[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]; return o


def um(m):
    return m.reshape(128, K, 128, K).any((1, 3))


def cadeia(ic, pers, cranH, RS):
    m2 = json.loads((DM2 / "medidas.json").read_text(encoding="utf-8")); mm = json.loads((DM / "medidas.json").read_text(encoding="utf-8"))
    oM, oP, oR, Jm = ld(DM / "ORN149_ornament_J_A27m.png"), ld(DP / "ORN149_ornament_J_A27_peP.png"), ld(DR / "ORN149_ornament_J_A27r.png"), ld(JD / "ORN149_ornament.png")
    r = {}
    o2 = ld(DM2 / "ORN149_ornament_J_A27m2.png"); m3 = json.loads((DM3 / "medidas.json").read_text(encoding="utf-8"))
    m4 = json.loads((DM4 / "medidas.json").read_text(encoding="utf-8")); o3 = ld(DM3 / "ORN149_ornament_J_A27m3.png")
    # px (39,98) (A27m4 × A27m3)
    d1 = (ic != o3).any(-1); q1 = {tuple(p["px"]): p for p in m4["correcao_canais"]}
    r["correcao_px_39_98"] = dict(px_diferentes_da_A27m3=sorted(map(list, np.argwhere(d1).tolist())), so_o_px_39_98=bool({tuple(p) for p in np.argwhere(d1).tolist()} == {NOVO} == set(q1)),
                                  valores=[dict(px=list(k), onde=v["onde"], A27m3=v["A27m3"], registrado=v["A27m4"], icone=ic[k].astype(int).tolist(),
                                                igual=bool((ic[k] == v["A27m4"]).all())) for k, v in q1.items()])
    r["correcao_px_39_98"]["ok"] = bool(r["correcao_px_39_98"]["so_o_px_39_98"] and all(v["igual"] for v in r["correcao_px_39_98"]["valores"]))
    # 5 px da correção de canais da A27m3 (preservados) + o (39,98): A27m4 × A27m2 = 6 px
    d5 = (ic != o2).any(-1); q5 = {tuple(p["px"]): p for p in m3["correcao_canais"]}
    r["correcao_canais_6px"] = dict(px_diferentes_da_A27m2=sorted(map(list, np.argwhere(d5).tolist())), so_os_6_px=bool({tuple(p) for p in np.argwhere(d5).tolist()} == SEIS_CORR == set(q5) | set(q1)),
                                    valores=[dict(px=list(k), onde=v["onde"], A27m2=v["A27m2"], registrado=v["A27m3"], icone=ic[k].astype(int).tolist(),
                                                  igual=bool((ic[k] == v["A27m3"]).all())) for k, v in q5.items()]
                                            + [dict(px=list(k), onde=v["onde"], A27m2=v["A27m2"], registrado=v["A27m4"], icone=ic[k].astype(int).tolist(),
                                                    igual=bool((ic[k] == v["A27m4"]).all())) for k, v in q1.items()])
    r["correcao_canais_6px"]["cinco_px_da_A27m3_preservados"] = bool(all((ic[k] == o3[k]).all() for k in CINCO))
    r["correcao_canais_6px"]["ok"] = bool(r["correcao_canais_6px"]["so_os_6_px"] and all(v["igual"] for v in r["correcao_canais_6px"]["valores"])
                                          and r["correcao_canais_6px"]["cinco_px_da_A27m3_preservados"])
    # 4 px do último retoque do Mike (A27m2 × A27m) — preservados na A27m4
    d4 = (o2 != oM).any(-1); q4 = {tuple(p["px"]): p for p in m2["retoque_Mike"]}
    r["ultimo_retoque_4px"] = dict(px_A27m2_x_A27m=sorted(map(list, np.argwhere(d4).tolist())), so_os_4_px=bool({tuple(p) for p in np.argwhere(d4).tolist()} == set(q4)),
                                  valores=[dict(px=list(k), onde=v["onde"], registrado=v["A27m2"], icone=ic[k].astype(int).tolist(), igual=bool((ic[k] == v["A27m2"]).all()))
                                           for k, v in q4.items()])
    r["ultimo_retoque_4px"]["ok"] = bool(r["ultimo_retoque_4px"]["so_os_4_px"] and all(v["igual"] for v in r["ultimo_retoque_4px"]["valores"]) and not (d4 & d5).any())
    # A27m4 × A27_peP só nas áreas de correção da A27m (+ os 4 px + os 6 px de canal)
    areas = np.array(Image.open(DM / "areas_de_correcao.png").convert("RGB")).max(-1) > 0
    dP = (ic != oP).any(-1); fora = dP & ~areas & ~d4 & ~d5
    r["vs_A27_peP"] = dict(px_diferentes=int(dP.sum()), fora_das_areas_de_correcao_da_A27m_dos_4px_e_dos_6px=int(fora.sum()), ok=bool(fora.sum() == 0))
    # 19 px do Mike (A27m): haste branco-claro e topo do P
    q19 = mm["correcoes"]["retoque_Mike"]["px"]
    haste = [p for p in q19 if p[1] == 54]
    r["acabamento_branco_haste_P"] = dict(px=q19, iguais_aos_da_A27m=bool(all((ic[tuple(p)] == oM[tuple(p)]).all() for p in q19)),
                                         haste_x54=[dict(y=p[0], rgba=ic[tuple(p)].astype(int).tolist()) for p in sorted(haste)],
                                         haste_continua_clara=bool(all(130 <= ic[tuple(p)][1] <= 230 and ic[tuple(p)][3] >= 250 for p in haste)),
                                         criterio="coluna x 54, linhas 29–41: rosa-claro/branco contínuo (G entre 130 e 230, opaco) — o antisserrilhado claro do lado da haste")
    r["acabamento_branco_haste_P"]["ok"] = bool(r["acabamento_branco_haste_P"]["iguais_aos_da_A27m"] and r["acabamento_branco_haste_P"]["haste_continua_clara"])
    # pé do P (A27_peP) e O (A27r)
    zr = np.load(DR / "O_P_8x_posicao_J.npz")
    zpe = move(ndi.binary_dilation(um(zr["P_A27_peP"] ^ zr["P_J"]), iterations=3), V[0], V[1]) | ndi.binary_dilation(RS.regPe, iterations=3)
    dpe = zpe & (ic != oP).any(-1)
    r["pe_do_P"] = dict(area_px=int(zpe.sum()), px_diferentes_da_A27_peP=sorted(map(list, np.argwhere(dpe).tolist())),
                        px_diferentes_dentro_do_pe_branco=int((dpe & (oP[..., :3].min(-1) > 200)).sum()))
    zO = move(ndi.binary_dilation(um(zr["O_novo"] ^ zr["O_J"]), iterations=3), V[0], V[1]); dO = zO & (ic != oR).any(-1)
    r["pe_do_P"]["ok"] = r["pe_do_P"]["px_diferentes_dentro_do_pe_branco"] == 0
    r["O_da_A27r"] = dict(area_px=int(zO.sum()), px_diferentes_da_A27r=sorted(map(list, np.argwhere(dO).tolist())),
                          so_os_3_px_da_base_e_px_de_canal=bool({tuple(p) for p in np.argwhere(dO).tolist()} <= {(43, 72), (43, 73), (43, 76)} | SEIS_CORR))
    r["O_da_A27r"]["ok"] = r["O_da_A27r"]["so_os_3_px_da_base_e_px_de_canal"]
    # caveira
    cr = move(cranH, V[2], V[3]); Jc = move(Jm, V[2], V[3])
    r["caveira"] = dict(identica_a_J_transladada_1_menos1=bool((ic[cr] == Jc[cr]).all()), posicao=m2["caveira"], px=int(cr.sum()),
                        anel_1px_identico_a_J_transladada=bool((ic[ndi.binary_dilation(cr) & ~cr & ~pers] == Jc[ndi.binary_dilation(cr) & ~cr & ~pers]).all()))
    r["caveira"]["ok"] = r["caveira"]["identica_a_J_transladada_1_menos1"]
    # personagem
    dpers = pers & (ic != Jm).any(-1)
    r["personagem"] = dict(px_diferentes_da_J=sorted(map(list, np.argwhere(dpers).tolist())), esperado="só (30–32, 51): borda da cabeça com o brilho do EN (A27m, item 5)",
                           ok=bool({tuple(p) for p in np.argwhere(dpers).tolist()} <= {(30, 51), (31, 51), (32, 51)}))
    return r, cr, oP


def juncao(ic, cA, oP, pers, L):
    P1 = L["P"].reshape(128, K, 128, K).mean((1, 3)); dP = ndi.distance_transform_edt(L["P"] == 0).reshape(128, K, 128, K).mean((1, 3)) / K
    xl = np.array([np.nonzero(P1[y] > 0.5)[0].min() if (P1[y] > 0.5).any() else -1 for y in range(128)])
    yy, xx = np.mgrid[:128, :128]
    z = (yy >= 12) & (yy <= 44) & (xx <= xl[:, None]) & (dP > 0.3) & (dP <= 1.5) & ~pers & (P1 < 0.5)
    esc = lambda a: z & (pm(a)[..., 0] < 150)
    return dict(criterio="px fora do P e da personagem, à esquerda do P, linhas 12–44, a ≤ 1,5 px do P: vermelho pré-multiplicado < 150 = escuro encostando no P",
                px_na_zona=int(z.sum()), escuros_A27m4=sorted(map(list, np.argwhere(esc(ic)).tolist())), escuros_cut_A=sorted(map(list, np.argwhere(esc(cA)).tolist())),
                escuros_A27_peP_antes=int(esc(oP).sum()), ok=bool(not esc(ic).any() and not esc(cA).any()))


def acima_do_P(ic, oP, Jm, pers, RS, L, bg):
    P1 = L["P"].reshape(128, K, 128, K).mean((1, 3)); dP = ndi.distance_transform_edt(L["P"] == 0).reshape(128, K, 128, K).mean((1, 3)) / K
    topo = int(np.nonzero(P1.max(1) > 0.5)[0].min()); yy = np.arange(128)[:, None]
    outras = ndi.binary_dilation(np.logical_or.reduce([um(L[k]) for k in "ODRE"]), iterations=1)
    faixa = (dP > 0.3) & (dP <= 3) & (yy <= topo + 2) & ~pers & ~RS.Cc & ~RS.J & ~outras
    Jt = move(Jm, V[0], V[1])
    est = lambda a: dict(alfa_min=int(a[faixa, 3].min()), alfa_medio=round(float(a[faixa, 3].mean()), 1), px_alfa_lt_128=int((a[faixa, 3] < 128).sum()),
                         px_alfa_0=int((a[faixa, 3] == 0).sum()))
    # emenda da área refeita (fumaça do anexo 22 → fundo limpo): salto entre vizinhos que cruzam a borda da área × variação natural do vórtice.
    # Pares que tocam letra (máscara 8× reduzida, dilatada 1 px) ficam fora: ali o salto branco × vermelho é o contorno da letra, não emenda.
    F = move(RS.regF22, V[0], V[1]); zF = ndi.binary_dilation(F) & ~pers & ~RS.Cc & ~RS.J
    let = ndi.binary_dilation(np.logical_or.reduce([um(L[k]) for k in "PODRE"]), iterations=1)
    q = pm(ic); qb = pm(bg); difs_borda, difs_bg, difs_nat, piores = [], [], [], []
    vort = np.zeros((128, 128), bool); vort[0:30, 44:110] = True; vort &= ~ndi.binary_dilation(np.logical_or.reduce([um(L[k]) for k in "PODRE"]), iterations=2) & ~zF
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        val = move(np.ones((128, 128), bool), -dy, -dx)
        cruza = (zF != move(zF, -dy, -dx)) & val & ~let & ~move(let, -dy, -dx)
        dd = np.abs(q - move(q, -dy, -dx)).max(-1); db = np.abs(qb - move(qb, -dy, -dx)).max(-1)
        difs_borda += dd[cruza].tolist(); difs_bg += db[cruza].tolist(); difs_nat += dd[vort & move(vort, -dy, -dx) & val].tolist()
        piores += [(round(float(dd[y, x]), 1), [int(y), int(x)], [int(y + dy), int(x + dx)], round(float(db[y, x]), 1)) for y, x in np.argwhere(cruza)]
    p99 = float(np.percentile(difs_nat, 99)); piores.sort(reverse=True)
    return dict(topo_do_P=topo, faixa_px=int(faixa.sum()), criterio="faixa a ≤ 3 px acima do topo do P (fora da personagem, cópia EN, junção e outras letras)",
                A27m4=est(ic), J_transladada=est(Jt), A27_peP_antes=est(oP),
                emenda_area_refeita=dict(px_area=int(zF.sum()), pares_na_borda=len(difs_borda), salto_max_na_borda=round(float(max(difs_borda)), 1),
                                        salto_p95_na_borda=round(float(np.percentile(difs_borda, 95)), 1), vortice_natural_p99=round(p99, 1),
                                        fundo_limpo_mesmos_pares_max=round(float(max(difs_bg)), 1), cinco_maiores=[dict(salto=a, px=b, vizinho=c, salto_no_fundo_limpo=d) for a, b, c, d in piores[:5]],
                                        criterio="salto máx. (RGBA pré-multiplicado) entre vizinhos 8-conexos que cruzam a borda da área refeita, sem tocar letra; ok se ≤ p99 da variação natural do vórtice acima das letras",
                                        ok=bool(max(difs_borda) <= p99)),
                ok=bool(est(ic)["px_alfa_0"] == 0 and max(difs_borda) <= p99))


def canais(RF, RFN, ic, L, RS, pers):
    ld_ = ld
    import canais_podre_03dez as CN
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        c2, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, L))
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); LK = dict(np.load(K32 / "camadas/K3.2_letras_8x.npz"))
    cJ, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, LJ)); cK, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, LK))
    r = {}
    for nome, img, LL, c in (("A27m4", ic, L, c2), ("A27m3", ld(DM3 / "ORN149_ornament_J_A27m3.png").astype(np.uint8), L, c2), ("A27m2", ld(DM2 / "ORN149_ornament_J_A27m2.png").astype(np.uint8), L, c2), ("J", ld(JD / "ORN149_ornament.png").astype(np.uint8), LJ, cJ), ("K3.2", ld(K32 / "ORN149_ornament.png").astype(np.uint8), LK, cK)):
        it = CN.classifica(img.astype(np.uint8), LL, c["novo"]["h"], c["novo"]["cl"], img[..., 3].astype(float))
        r[nome] = dict(resumo=CN.resumo(it), defeitos=[i for i in it if i["classe"] in ("descontinuidade", "furo")],
                       canais_estreitos_w_lt_3_alfa_min=min([i["rgba"][3] for i in it if i["largura_px"] < 3] or [255]))
    # origem de cada px sinalizado e dos 4 px com alfa < 128 da auditoria estrita (medidas da matriz)
    ant = {"J_transladada_(3,1)": move(ld(JD / "ORN149_ornament.png"), V[0], V[1]), "A27": ld(REC / "podre_lettering_J_anexo27_04dez/A27/ORN149_ornament_J_A27.png"),
           "A27_peP": ld(DP / "ORN149_ornament_J_A27_peP.png"), "A27m": ld(DM / "ORN149_ornament_J_A27m.png"), "A27m2": ld(DM2 / "ORN149_ornament_J_A27m2.png"),
           "A27m3": ld(DM3 / "ORN149_ornament_J_A27m3.png"), "A27m4": ic.astype(float)}
    o2 = ld(DM2 / "ORN149_ornament_J_A27m2.png").astype(np.uint8)
    itA = {(i["y"], i["x"]): i for i in CN.classifica(o2, L, c2["novo"]["h"], c2["novo"]["cl"], o2[..., 3].astype(float))}
    alvo = sorted(SEIS_CORR | {(31, 84)})
    ordem = list(ant)

    def origem(y, x):
        it = itA.get((y, x)); lim = it["minimo_rotten_para_a_largura"] if it and it["classe"] in ("descontinuidade", "furo") else None
        if lim is None:
            return None, "não é defeito pela régua (classe natural)"
        for k in ordem[:-1]:
            if int(ant[k][y, x, 3]) < lim:
                return lim, "já na J (herdado)" if k == ordem[0] else f"surgiu na {k}"
        return lim, "—"
    r["origem_dos_px_sinalizados"] = [dict(px=[y, x], classe_A27m2=(itA[(y, x)]["classe"] if (y, x) in itA else "fora dos canais"),
                                           largura_canal_px=(itA[(y, x)]["largura_px"] if (y, x) in itA else None), alfa_minimo_ROTTEN=origem(y, x)[0],
                                           alfa={k: int(v[y, x, 3]) for k, v in ant.items()}, origem=origem(y, x)[1]) for y, x in alvo]
    r["regra"] = ("canais_podre_03dez.classifica (régua do ROTTEN: w<3 → α≥191; 3≤w<4 → α≥104; w≥4 fios naturais; MARGEM 24; 8-conexo), com o alfa "
                  "da própria imagem como 'calculado' (a classe 'quantização' não se aplica a matrizes com retoques aprovados); h e cl do compositor de cada matriz")
    it4 = CN.classifica(ic.astype(np.uint8), L, c2["novo"]["h"], c2["novo"]["cl"], ic[..., 3].astype(float))
    o3 = ld(DM3 / "ORN149_ornament_J_A27m3.png").astype(np.uint8)
    it3 = CN.classifica(o3, L, c2["novo"]["h"], c2["novo"]["cl"], o3[..., 3].astype(float))
    nat = [i for i in itA.values() if (i["y"], i["x"]) not in SEIS_CORR]
    r["ocorrencias_naturais_da_A27m2"] = dict(n=len(nat), classes=CN.resumo(nat), identicas_na_A27m4=bool(all((ic[i["y"], i["x"]] == o2[i["y"], i["x"]]).all() for i in nat)))
    nat3 = [i for i in it3 if (i["y"], i["x"]) != NOVO]
    r["ocorrencias_naturais_da_A27m3"] = dict(n=len(nat3), classes=CN.resumo(nat3), identicas_na_A27m4=bool(all((ic[i["y"], i["x"]] == o3[i["y"], i["x"]]).all() for i in nat3)),
                                              px_39_98_na_A27m3=next((dict(classe=i["classe"], largura_px=i["largura_px"], alfa=i["rgba"][3]) for i in it3 if (i["y"], i["x"]) == NOVO), None),
                                              classes_A27m4=CN.resumo(it4))
    iso = lambda a, its: [dict(px=[i["y"], i["x"]], alfa=int(a[i["y"], i["x"], 3]), classe=i["classe"]) for i in its
                          if a[i["y"], i["x"], 3] < 200 and min(a[i["y"] + dy, i["x"] + dx, 3] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx) >= 200]
    r["px_isolados_alfa_lt_200"] = dict(A27m2=iso(o2, itA.values()), A27m3=iso(o3, it3), A27m4=iso(ic, it4),
                                        nota="px de canal com alfa < 200 cercado de alfa ≥ 200. Na A27m3, (39,98) α 112 ficou isolado depois do fechamento dos 2 px acima; "
                                             "corrigido na A27m4 (autorização do Mike). (52,108) e (59,105) vêm da J (196 e 162) e não foram alterados.")
    r["px_isolados_alfa_lt_200"]["A27m4_so_os_herdados_da_J"] = bool({tuple(q["px"]) for q in r["px_isolados_alfa_lt_200"]["A27m4"]} <= {(52, 108), (59, 105)})
    r["ok"] = not r["A27m4"]["defeitos"]
    return r


def main():
    import podre_lettering_rodada_final_03dez as RF
    import podre_lettering_J_refino_04dez as RFN
    from auditoria_podre_C_03dez import defeitos
    res = {}
    for nome, ap in APROVADOS.items():
        p = D / nome; b = p.read_bytes(); im = Image.open(p); a = np.array(im.convert("RGBA"))
        res[nome] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b),
                         estado=ESTADO[nome], identico_a_origem=b == ap.read_bytes(), origem=str(ap.relative_to(REC)),
                         dimensoes=list(im.size), dimensoes_ok=tuple(im.size) == DIM[nome], modo_png=im.mode,
                         cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), transparentes=int((a[..., 3] == 0).sum()),
                         cor_transparente=CK.transp(p), transparente_unico=len(CK.transp(p)) == 1,
                         transparente_canonico=CK.transp(p) == CK.transp(CANON[nome]), transparente_canonico_de=str(CANON[nome].relative_to(REC)),
                         alfa_min_max=[int(a[..., 3].min()), int(a[..., 3].max())], ciclo_gim=DF.ciclo_gim(p, CHAVE[nome]))
        res[nome]["paleta_ate_256"] = res[nome]["cores"] <= 256
    o = res["ORN149_ornament.png"]
    o["matriz_A27m4_byte_a_byte"] = bool(o["identico_a_origem"] and o["sha256"] == SHA_M and o["md5"] == MD5_M)
    o["sha256_esperado"], o["md5_esperado"] = SHA_M, MD5_M
    RS = RF.Restricoes(); jp, en_, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    ic = ld(D / "ORN149_ornament.png"); icu = ic.astype(np.uint8); cA = ld(D / "CUT_ORN149.png"); Jm = ld(JD / "ORN149_ornament.png")
    L = dict(np.load(DM / "letras_8x.npz"))
    res["cadeia"], cr, oP = cadeia(ic, pers, cranH, RS)
    res["juncao_P_cabeca"] = juncao(ic, cA, oP, pers, L)
    # borda vermelha contínua cabeça–P (mesmo critério da K3.2, com as letras da A27m2 = A27m3 = A27m4)
    P1 = np.array(Image.fromarray((L["P"] * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 128
    dpers = ndi.distance_transform_edt(~pers); verm = lambda a: (a[..., 0] - np.maximum(a[..., 1], a[..., 2]) > 120) & (a[..., 3] >= 200)
    lin, fal = [], {"icone": [], "cut_A": []}
    for y in range(128):
        xs_p = np.nonzero(P1[y])[0]
        if not len(xs_p) or dpers[y, xs_p].min() > 4:
            continue
        x_p = int(xs_p[np.argmin(dpers[y, xs_p])]); xs_c = np.nonzero(pers[y])[0]
        if not len(xs_c):
            continue
        x_c = int(xs_c[np.argmin(np.abs(xs_c - x_p))]); a_, b_ = sorted((x_c, x_p)); seg = slice(a_ + 1, b_)
        okI, okC = bool(verm(ic[y, seg]).any()), bool(verm(cA[y, seg]).any()); lin.append(dict(y=y, px_entre=b_ - a_ - 1, icone=okI, cut_A=okC))
        if not okI:
            fal["icone"].append(y)
        if not okC:
            fal["cut_A"].append(y)
    res["borda_vermelha_cabeca_P"] = dict(linhas_verificadas=len(lin), falhas=fal, linhas=lin, ok=not fal["icone"] and not fal["cut_A"],
                                          criterio="R − max(G,B) > 120 e alfa ≥ 200 em ao menos 1 px entre a personagem e o P, nas linhas em que o P fica a ≤ 4 px da personagem")
    res["fundo_acima_do_P"] = acima_do_P(ic, oP, Jm, pers, RS, L, bg)
    # espaçamentos ópticos
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); LK = dict(np.load(K32 / "camadas/K3.2_letras_8x.npz"))
    kA, kJ, kK = RF.kern(L), RF.kern(LJ), RF.kern(LK)
    kEN = RF.kern(RS.EN, pares=(("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))) if hasattr(RS, "EN") else None
    med = json.loads((DM4 / "medidas.json").read_text(encoding="utf-8")); med2 = json.loads((DM2 / "medidas.json").read_text(encoding="utf-8"))
    med3 = json.loads((DM3 / "medidas.json").read_text(encoding="utf-8"))
    res["espacamentos"] = dict(A27m4=kA, J=kJ, K3_2=kK, ROTTEN=kEN, A27m4_igual_as_medidas_da_matriz=kA == med["vaos"], A27m4_igual_a_A27m2=kA == med2["vaos"],
                               A27m4_igual_a_A27m3=kA == med3["vaos"], A27m4_igual_a_J=kA == kJ, leitura="menor = menor distância entre as máscaras 8× (px); vao_medio = média por linha (limitada a 5 px); "
                               "alvo do vão médio = 3,55 (média do ROTTEN). As letras da A27m4 (= A27m3 = A27m2) são as da J transladadas (3, 1), com o O da A27r.")
    res["espacamentos"]["ok"] = bool(res["espacamentos"]["A27m4_igual_as_medidas_da_matriz"] and res["espacamentos"]["A27m4_igual_a_A27m2"] and res["espacamentos"]["A27m4_igual_a_A27m3"])
    # canais (rodada K)
    res["canais_vermelhos"] = canais(RF, RFN, icu, L, RS, pers)
    # transparências naturais e defeitos
    caixa = np.zeros((128, 128), bool); caixa[0:80, 44:128] = True
    reg = ndi.binary_dilation(np.logical_or.reduce([um(L[k]) for k in "PODRE"]), iterations=4) | (np.array(Image.open(DM / "areas_de_correcao.png").convert("RGB")).max(-1) > 0)
    dfA, dfJ, dfP = defeitos(icu, reg), defeitos(Jm.astype(np.uint8), np.ones((128, 128), bool) & caixa), defeitos(oP.astype(np.uint8), reg)
    tr = lambda a: dict(transparentes=int((a[..., 3] == 0).sum()), parciais=int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum()), opacos=int((a[..., 3] == 255).sum()))
    res["transparencias_e_defeitos"] = dict(A27m4=dict(**tr(ic), defeitos=dfA), A27m3=tr(ld(DM3 / "ORN149_ornament_J_A27m3.png")), A27m2=tr(ld(DM2 / "ORN149_ornament_J_A27m2.png")), J=dict(**tr(Jm), defeitos=dfJ), A27_peP=dict(**tr(oP), defeitos=dfP),
                                            K3_2=tr(ld(K32 / "ORN149_ornament.png")),
                                            nota="defeitos = auditoria_podre_C_03dez.defeitos; picos e 'alfa parcial cercado de opacos' só na região das letras e das correções "
                                                 "(dilatada 4 px). O pico (61, 69) e os alfa-parciais ≥ 242 (antisserrilhado branco das letras) existem desde a A27/J.")
    res["transparencias_e_defeitos"]["ok"] = bool(dfA["brancos_soltos"] == 0 and dfA["buracos_1px"] == 0 and not dfA["componentes_brancos_menores_que_6px"]
                                                  and not dfA["alfa_parcial_cercado_de_opacos"]["outros"] and set(map(tuple, dfA["picos_luminancia"])) <= {(61, 69)})
    # pequeno
    pq = np.array(Image.open(D / "ORN149_main.png").convert("RGBA")); en = np.array(Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA"))
    vis = pq[..., 3] > 0; vis8 = pq[..., 3] > 8; lab, nl = ndi.label(vis8, np.ones((3, 3)))
    lab0, _ = ndi.label(vis, np.ones((3, 3))); sol0 = np.argwhere(vis & (lab0 != np.bincount(lab0.ravel())[1:].argmax() + 1))
    res["ORN149_main.png"].update(px_alfa_baixo_soltos=[dict(yx=[int(y), int(x)], rgba=pq[y, x].tolist(), EN=en[y, x].tolist()) for y, x in sol0],
                                  px_alfa_baixo_soltos_alfa_le_8=bool(all(pq[y, x, 3] <= 8 for y, x in sol0)),
                                  colunas_48_63_transparentes=bool((pq[:, 48:, 3] == 0).all()),
                                  alfa_ok=bool(set(np.unique(pq[..., 3]).tolist()) <= set(np.unique(en[..., 3]).tolist())),
                                  paleta_subconjunto_da_EN=bool(set(map(tuple, np.unique(pq[vis].reshape(-1, 4), axis=0))) <= set(map(tuple, np.unique(en.reshape(-1, 4), axis=0)))),
                                  componentes_visiveis=int(nl), px_visiveis_fora_do_componente_principal=int(vis8.sum() - np.bincount(lab.ravel())[1:].max()))
    pqf, enf = pq.astype(float), en.astype(float)
    vA = {f"{a}–{b}": DV.vale_entre(L, a, b, pqf)["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    vJ = {f"{a}–{b}": DV.vale_entre(LJ, a, b, ld(JD / "ORN149_main.png"))["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    vK = {f"{a}–{b}": DV.vale_entre(LK, a, b, ld(K32 / "ORN149_main.png"))["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    vEN = {f"{a}–{b}": DV.vale_entre(RS.EN, a, b, enf)["brancura_no_vao"] for a, b in (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))}
    mi = lambda Lk, img: round(float(ndi.map_coordinates(img[..., 1] * img[..., 3] / 255, np.array(np.nonzero(np.array(Image.fromarray((Lk * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 250)) * 48 / 128, order=1).mean()), 1)
    vA2 = {f"{a}–{b}": DV.vale_entre(L, a, b, ld(A2C / "ORN149_main.png"))["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    vA3 = {f"{a}–{b}": DV.vale_entre(L, a, b, ld(M3C / "ORN149_main.png"))["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    res["ORN149_main.png"]["legibilidade"] = dict(A27m4_brancura_nos_vaos=vA, A27m3_brancura_nos_vaos=vA3, A27m2_brancura_nos_vaos=vA2, J_brancura_nos_vaos=vJ, K3_2_brancura_nos_vaos=vK, EN_ROTTEN_brancura_nos_vaos=vEN,
                                                  A27m4_miolo_das_letras={k: mi(L[k], pqf) for k in "PODRE"}, A27m4_pior_vao=max(vA.values()), A27m3_pior_vao=max(vA3.values()), A27m2_pior_vao=max(vA2.values()), J_pior_vao=max(vJ.values()),
                                                  K3_2_pior_vao=max(vK.values()), EN_pior_vao=max(vEN.values()),
                                                  leitura="G·α/255 no ponto médio do menor segmento entre letras vizinhas; MAIOR = MAIS FECHADO. O vão só fecha quando se aproxima do miolo das letras (≈ 185–211).",
                                                  iguais_a_simulacao_da_matriz=vA == med["pequeno_brancura_nos_vaos"])
    res["ORN149_main.png"]["legibilidade"]["ok"] = bool(max(vA.values()) < min(res["ORN149_main.png"]["legibilidade"]["A27m4_miolo_das_letras"].values()) - 30)
    res["identidade_com_simulacoes_da_A27m4"] = {k: bool((D / k).read_bytes() == (DM4 / s).read_bytes()) for k, s in
                                                 (("ORN149_main.png", "SIMULACAO_pequeno_64x48_J_A27m4_nao_e_derivado.png"), ("CUT_ORN149.png", "SIMULACAO_cutin_pegou_limpo_J_A27m4_nao_e_derivado.png"))}
    # cut-in A e B (mesmas verificações da K3.2)
    for nomec in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png"):
        nc = ld(D / nomec); old = ld(DF.ANTIGO); cut = ld(DF.CUT_APROVADO)
        cam = np.load(DV.CAMADA); Lc, op = cam["L"], cam["op"]
        if nomec != "CUT_ORN149.png":
            Lc = Lc.copy()
            for (y_, x_), _, a_exp in SEIS:
                Lc[y_, x_, :3] *= a_exp / Lc[y_, x_, 3]; Lc[y_, x_, 3] = a_exp
        z = np.load(DF.CAMADAS); fo, le = z["forma"], z["letra"]; zona = ndi.binary_dilation((fo > 0.002) | (le > 0.002), iterations=5)
        rec = Lc + (1 - Lc[..., 3:] / 255) * pm(ic)
        vm = lambda x: (lambda q: q[..., 0] - q[..., 1:3].mean(-1))(pm(x))
        rv = (fo < 0.05) & (vm(nc) - vm(ic) > 30) & (vm(old) - vm(ic) > 60)
        fora = ~zona; d_ic = np.abs(pm(nc) - pm(ic)).max(-1); d_old = np.abs(pm(nc) - pm(old)).max(-1)
        a = Lc[..., 3]; vis = a > 2; lab, nl = ndi.label(vis, np.ones((3, 3)))
        rgb = np.where(a[..., None] > 0, Lc[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0); parc = (~op) & vis
        e = np.abs(pm(nc) - rec).max(-1)
        lf = ld(DER / ("camadas/pegou_isolado_A.png" if nomec == "CUT_ORN149.png" else "camadas/pegou_isolado_B.png"))
        res[nomec].update(pegou_opaco_identico_ao_cut_aprovado=bool((nc[op] == cut[op]).all()),
                          residuo_fundo_antigo=dict(vermelho_antigo_fora_da_forma=int(rv.sum()), fora_da_zona_mais_perto_do_icone_antigo=int((fora & (d_old + 2 < d_ic)).sum()),
                                                    fora_da_zona_dif_a_matriz_max=round(float(d_ic[fora].max()), 1)),
                          erro_quantizacao_vs_composicao=dict(medio=round(float(e[~op].mean()), 2), max=round(float(e.max()), 1)),
                          camada_pegou=dict(componentes_visiveis=int(nl), px_soltos_fora_do_componente_principal=int(vis.sum() - np.bincount(lab.ravel())[1:].max()),
                                            rosados_ou_vermelhos=int((parc & (rgb[..., 0] - rgb[..., 1] > 8)).sum()),
                                            tom_R_menos_GB_max=round(float((rgb[..., 0] - rgb[..., 1:3].mean(-1))[parc].max()), 2),
                                            png_isolado_igual_a_camada=bool(np.abs(lf[..., 3] - np.clip(np.round(a), 0, 255)).max() == 0)))
    cB = ld(D / "alternativa_B/CUT_ORN149.png"); dB = (cA != cB).any(-1)
    res["alternativa_B/CUT_ORN149.png"]["px_diferentes_de_A"] = sorted(map(list, np.argwhere(dB).tolist()))
    res["alternativa_B/CUT_ORN149.png"]["so_px_dos_seis"] = bool({tuple(p) for p in np.argwhere(dB).tolist()} <= {tuple(s[0]) for s in SEIS})
    seis = json.loads((DER / "medidas.json").read_text(encoding="utf-8"))["comparacao_AB_seis_px"]
    seisK = json.loads((K32 / "parametros/medidas_derivados_K3.2.json").read_text(encoding="utf-8"))["comparacao_AB_seis_px"]
    seis2 = json.loads((A2C / "parametros/medidas_derivados_A27m2.json").read_text(encoding="utf-8"))["comparacao_AB_seis_px"]
    seis3 = json.loads((M3C / "parametros/medidas_derivados_A27m3.json").read_text(encoding="utf-8"))["comparacao_AB_seis_px"]
    res["seis_px_A_x_B"] = dict(soma_dif_abs_alfa=seis["soma_dif_abs_alfa"], igual_a_K3_2_e_J=seis["soma_dif_abs_alfa"] == seisK["soma_dif_abs_alfa"],
                                igual_a_A27m2=seis["soma_dif_abs_alfa"] == seis2["soma_dif_abs_alfa"] and seis["linhas"] == seis2["linhas"],
                                igual_a_A27m3=seis["soma_dif_abs_alfa"] == seis3["soma_dif_abs_alfa"] and seis["linhas"] == seis3["linhas"],
                                linhas=[{k: r[k] for k in ("yx", "camada_limpa", "mediana_cutins_fundo_vazio", "cut_aprovado_ORN149", "A", "B", "experimental")} for r in seis["linhas"]],
                                A_mais_fiel_nas_tres_reguas=bool(all(seis["soma_dif_abs_alfa"][c]["A"] < seis["soma_dif_abs_alfa"][c]["B"] for c in seis["soma_dif_abs_alfa"])))
    # resumo
    ok_arq = all(v["identico_a_origem"] and v["dimensoes_ok"] and v["paleta_ate_256"] and v["transparente_unico"] and v["transparente_canonico"]
                 and v["ciclo_gim"]["identico"] and v["ciclo_gim"]["formato"] == "5" for k, v in res.items() if k in APROVADOS)
    m = res["ORN149_main.png"]; cad = res["cadeia"]
    checks = {"arquivos (dimensões, paleta, transparente canônico, ciclo GIM 5)": ok_arq, "matriz byte a byte": o["matriz_A27m4_byte_a_byte"],
              "4 px do último retoque": cad["ultimo_retoque_4px"]["ok"], "A27m4 × A27_peP só nas áreas de correção (+ 4 px + 6 px de canal)": cad["vs_A27_peP"]["ok"],
              "acabamento branco-claro da haste do P": cad["acabamento_branco_haste_P"]["ok"], "pé do P (A27_peP)": cad["pe_do_P"]["ok"],
              "O da A27r (+ 3 px da base; px de canal)": cad["O_da_A27r"]["ok"], "caveira (J transladada)": cad["caveira"]["ok"], "personagem": cad["personagem"]["ok"],
              "junção P–cabeça sem escuro encostando": res["juncao_P_cabeca"]["ok"], "borda vermelha cabeça–P contínua": res["borda_vermelha_cabeca_P"]["ok"],
              "fundo acima do P (sem furo, emenda ≤ variação natural)": res["fundo_acima_do_P"]["ok"], "espaçamentos = medidas da matriz": res["espacamentos"]["ok"],
              "canais vermelhos (régua do ROTTEN)": res["canais_vermelhos"]["ok"], "transparências e defeitos": res["transparencias_e_defeitos"]["ok"],
              "pequeno (colunas, alfa, paleta EN, px soltos)": bool(m["colunas_48_63_transparentes"] and m["alfa_ok"] and m["paleta_subconjunto_da_EN"] and m["px_visiveis_fora_do_componente_principal"] == 0),
              "pequeno legível (pior vão ≥ 30 abaixo do miolo)": m["legibilidade"]["ok"], "derivados = simulações": all(res["identidade_com_simulacoes_da_A27m4"].values()),
              "cut-in (Pegou opaco, resíduo, camada limpa)": all(res[k]["residuo_fundo_antigo"]["vermelho_antigo_fora_da_forma"] == 0 and res[k]["pegou_opaco_identico_ao_cut_aprovado"]
                                                                 and res[k]["camada_pegou"]["px_soltos_fora_do_componente_principal"] == 0 and res[k]["camada_pegou"]["rosados_ou_vermelhos"] == 0
                                                                 and res[k]["camada_pegou"]["png_isolado_igual_a_camada"] for k in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png")),
              "B só nos 6 px; A mais fiel": bool(res["alternativa_B/CUT_ORN149.png"]["so_px_dos_seis"] and res["seis_px_A_x_B"]["A_mais_fiel_nas_tres_reguas"])}
    # verificações da correção: derivados × derivados da A27m3 (só o (39,98)) e × derivados da A27m2 (só os 6 px)
    def compara(C, alvo):
        yy_ = np.array([p[0] for p in sorted(alvo)], float); xx_ = np.array([p[1] for p in sorted(alvo)], float); dv = {}
        for nome in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png", "ORN149_ornament.png"):
            dd_ = np.argwhere((ld(D / nome) != ld(C / nome)).any(-1)).tolist(); dv[nome] = dict(px=dd_, so_os_px_corrigidos={tuple(p) for p in dd_} <= alvo)
        dq = np.argwhere((ld(D / "ORN149_main.png") != ld(C / "ORN149_main.png")).any(-1)).tolist()
        dist = [float(np.min(np.hypot((y + 0.5) * 128 / 48 - (yy_ + 0.5), (x + 0.5) * 128 / 48 - (xx_ + 0.5)))) for y, x in dq]
        dv["ORN149_main.png"] = dict(px=dq, distancia_max_ao_px_corrigido_mais_proximo_em_px_do_icone=round(max(dist), 2) if dist else 0,
                                     todos_a_ate_6px_do_icone=bool(all(d_ <= 6 for d_ in dist)), nota="redução 128 → 48 + refino no miolo: cada px do pequeno cobre ~2,7 px do ícone")
        return dv
    dv3, dv2 = compara(M3C, {NOVO}), compara(A2C, SEIS_CORR)
    can = res["canais_vermelhos"]
    corr = {"A27m4 × A27m3 = exatamente 1 px, o (39,98), com o valor registrado": cad["correcao_px_39_98"]["ok"],
            "A27m4 × A27m2 = exatamente os 6 px autorizados (5 da A27m3 + (39,98)), com os valores registrados": cad["correcao_canais_6px"]["ok"],
            "retoques do Mike íntegros (19 px da A27m e 4 px da A27m2) e os 5 px da A27m3 preservados": bool(cad["acabamento_branco_haste_P"]["iguais_aos_da_A27m"] and cad["ultimo_retoque_4px"]["ok"]
                                                                                                          and cad["correcao_canais_6px"]["cinco_px_da_A27m3_preservados"]),
            "canais contínuos: 0 descontinuidade/furo/quantização; nenhum isolado além dos 2 herdados da J": bool(not can["A27m4"]["defeitos"] and can["px_isolados_alfa_lt_200"]["A27m4_so_os_herdados_da_J"]),
            "ocorrências naturais (fios do vórtice) idênticas à A27m3": bool(can["ocorrencias_naturais_da_A27m3"]["identicas_na_A27m4"] and can["ocorrencias_naturais_da_A27m2"]["identicas_na_A27m4"]),
            "nenhum defeito novo (canais, brancos soltos, furos, picos)": bool(not can["A27m4"]["defeitos"] and res["transparencias_e_defeitos"]["ok"]),
            "nenhuma cor nova (paleta da A27m3)": bool({tuple(c) for c in np.unique(ic.reshape(-1, 4), axis=0).astype(int).tolist()}
                                                      <= {tuple(c) for c in np.unique(ld(DM3 / "ORN149_ornament_J_A27m3.png").reshape(-1, 4), axis=0).astype(int).tolist()}),
            "cut-in A e B × A27m3 só no (39,98); pequeno só perto dele": bool(dv3["CUT_ORN149.png"]["so_os_px_corrigidos"] and dv3["alternativa_B/CUT_ORN149.png"]["so_os_px_corrigidos"]
                                                                          and dv3["ORN149_ornament.png"]["so_os_px_corrigidos"] and dv3["ORN149_main.png"]["todos_a_ate_6px_do_icone"]),
            "6 px A × B iguais aos da A27m3 (e da A27m2)": bool(res["seis_px_A_x_B"]["igual_a_A27m3"] and res["seis_px_A_x_B"]["igual_a_A27m2"])}
    res["derivados_x_A27m3"] = dv3
    res["derivados_x_A27m2"] = dv2; res["verificacoes_da_correcao"] = corr
    res["verificacoes"] = checks; res["defeitos_concretos"] = [k for k, v in {**checks, **corr}.items() if not v]; res["resumo_ok"] = not res["defeitos_concretos"]
    res["aviso"] = "Auditoria técnica. Não registra aprovação: A27m4, pequeno e cut-in aguardam a aprovação final do Mike. Nada formalizado."
    out = D / "conferencia_tecnica.json"
    assert not out.exists(), out
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); out.chmod(0o444)
    print(json.dumps(checks, ensure_ascii=False, indent=1)); print(json.dumps(corr, ensure_ascii=False, indent=1)); print("defeitos_concretos:", res["defeitos_concretos"])
    print("derivados_x_A27m3", json.dumps(dv3, ensure_ascii=False)[:900]); print("derivados_x_A27m2", json.dumps(dv2, ensure_ascii=False)[:900])
    for k in ("cadeia", "juncao_P_cabeca", "fundo_acima_do_P", "espacamentos", "canais_vermelhos", "transparencias_e_defeitos", "seis_px_A_x_B"):
        print(k, json.dumps(res[k], ensure_ascii=False, default=float)[:1500])
    print("legib", json.dumps(m["legibilidade"], ensure_ascii=False)[:800])


if __name__ == "__main__":
    main()
