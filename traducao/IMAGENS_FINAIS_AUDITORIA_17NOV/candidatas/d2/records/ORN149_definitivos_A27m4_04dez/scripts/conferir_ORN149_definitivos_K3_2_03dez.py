#!/usr/bin/env python3
"""ORN149 — auditoria técnica dos 3 formatos da consolidação da MATRIZ K3.2 (03/12). SÓ LEITURA: não altera nenhum PNG.
Pasta: candidatas/d2/records/ORN149_definitivos_K3.2_03dez/ → grava conferencia_tecnica.json nela (arquivo novo).
Ícone = matriz K3.2, aprovada definitivamente pelo Mike em 03/12 (substitui a J). Pequeno e cut-in (A na raiz; B em alternativa_B/) =
derivados CANDIDATOS — esta auditoria NÃO registra aprovação deles.
Verificações (as de conferir_ORN149_definitivos_J_03dez.py e conferencia_final_ORN149_J_03dez.py, adaptadas à K3.2, mais):
  - identidade byte a byte da matriz (sha256 e md5 completos), dimensões, paleta ≤ 256, transparência canônica, alfa, ciclo GIM formato 5;
  - lettering: regiões protegidas (personagem, caveira, cópia EN, junção, pé do P, fumaça do anexo 22) e tudo fora das regiões do
    lettering idênticos à J; P idêntico à J; defeitos (brancos soltos, buracos de 1 px, picos, componentes < 6 px);
  - os 5 px de canal corrigidos: valor no ícone = o registrado; as outras 79 ocorrências classificadas (boca do canal, fio largo,
    transição) iguais ao estado antes da correção (transparências naturais preservadas); ícone × "antes dos canais" difere SÓ nesses 5 px;
    no cut-in A os 5 px continuam contorno vermelho e as 79 ficam dentro do erro de quantização;
  - continuidade da borda vermelha cabeça–P (ícone e cut-in A);
  - cut-in: resíduo do fundo antigo, Pegou opaco = cut aprovado, camada do Pegou limpa, recorte da sombra;
  - pequeno: colunas 48–63 transparentes, alfa e paleta ⊂ pequeno EN, brancura nos vãos × ROTTEN, px soltos;
  - identidade do pequeno e do cut-in A com as simulações da rodada K3.2.
  build/venv/bin/python conferir_ORN149_definitivos_K3_2_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402

pm, ld = DF.pm, DF.ld; REC = DF.REC; B = DF.B
D = REC / "ORN149_definitivos_K3.2_03dez"; DER = REC / "podre_derivados_K3.2_03dez"; DK = REC / "podre_lettering_K3.2_03dez/K3.2"
JD = REC / "ORN149_definitivos_J_03dez"
SHA_K32, MD5_K32 = "ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855", "176641e30ca0b90020081c66e1f058a6"
APROVADOS = {"ORN149_ornament.png": DK / "ORN149_ornament_K3.2.png",
             "ORN149_main.png": DER / "ORN149_main.png",
             "CUT_ORN149.png": DER / "A/CUT_ORN149.png",
             "alternativa_B/CUT_ORN149.png": DER / "B/CUT_ORN149.png"}
ESTADO = {"ORN149_ornament.png": "matriz K3.2 APROVADA definitivamente pelo Mike em 03/12 — cópia byte a byte",
          "ORN149_main.png": "derivado CANDIDATO — aguarda aprovação do Mike",
          "CUT_ORN149.png": "derivado CANDIDATO (A, camada limpa sem alteração; candidata principal) — aguarda aprovação do Mike",
          "alternativa_B/CUT_ORN149.png": "derivado CANDIDATO (B, 6 px de sombra no alfa experimental) — só alternativa experimental documentada"}
CHAVE = {"ORN149_ornament.png": "image_ornament/ORN149.gim", "ORN149_main.png": "image_main/ORN149.gim", "CUT_ORN149.png": "image_cutin/CUT_ORN149.gim",
         "alternativa_B/CUT_ORN149.png": "image_cutin/CUT_ORN149.gim"}
DIM = {"ORN149_ornament.png": (128, 128), "ORN149_main.png": (64, 48), "CUT_ORN149.png": (128, 128), "alternativa_B/CUT_ORN149.png": (128, 128)}
# transparente canônico de cada formato = o dos arquivos J já formalizados no 22NOV_ao
CANON = {"ORN149_ornament.png": JD / "ORN149_ornament.png", "ORN149_main.png": JD / "ORN149_main.png", "CUT_ORN149.png": JD / "CUT_ORN149.png",
         "alternativa_B/CUT_ORN149.png": JD / "CUT_ORN149.png"}


def transp(p):
    a = np.array(Image.open(p).convert("RGBA")); return np.unique(a[a[..., 3] == 0], axis=0).tolist()


def mascara(p):
    return np.array(Image.open(p).convert("L")) > 0


def lettering(RF, MK):
    from auditoria_podre_C_03dez import defeitos
    o = np.array(Image.open(D / "ORN149_ornament.png").convert("RGBA")); Jm = np.array(Image.open(JD / "ORN149_ornament.png").convert("RGBA"))
    RS = RF.Restricoes(); jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    regs = [DK / "mascara_regiao.png", REC / "podre_lettering_K3.2_03dez/K3.1.1/mascara_regiao.png", REC / "podre_lettering_desenho_03dez/J/mascara_regiao.png",
            REC / "podre_lettering_F1_03dez/mascara_regiao.png"]
    reg = np.logical_or.reduce([mascara(p) for p in regs])
    L = dict(np.load(DK / "letras_8x.npz")); LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); K = RF.K
    pe8 = np.kron(pers, np.ones((K, K), bool)); dp = ndi.distance_transform_edt(~pe8) / K
    prot = dict(personagem=bool((o[pers] == Jm[pers]).all()), caveira=bool((o[cranH] == Jm[cranH]).all()), copia_EN=bool((o[RS.Cc] == Jm[RS.Cc]).all()),
                juncao=bool((o[RS.J] == Jm[RS.J]).all()), pe_do_P=bool((o[RS.regPe] == Jm[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == Jm[RS.regF22]).all()))
    df = defeitos(o, reg); P = dict(sobreposicao_px2=round(float((L["P"] & pe8).sum()) / K ** 2, 2), folga_px=round(float(dp[L["P"]].min()), 2))
    r = dict(regioes_protegidas_identicas_a_J=prot, fora_das_regioes_identico_a_J=bool((o[~reg] == Jm[~reg]).all()),
             regioes_usadas=[str(p.relative_to(REC)) for p in regs], P_igual_a_J=bool(np.array_equal(L["P"], LJ["P"])),
             P_personagem=P, vermelho_239_presente=bool(((o[..., :3] == (239, 0, 0)).all(-1) & (o[..., 3] == 255)).any()),
             vaos=RF.kern(L), vaos_iguais_aos_da_rodada=RF.kern(L) == MK["vaos"], px_diferentes_da_J=int((o != Jm).any(-1).sum()), defeitos=df)
    r["ok"] = bool(all(prot.values()) and r["fora_das_regioes_identico_a_J"] and r["P_igual_a_J"] and P["sobreposicao_px2"] == 0
                   and df["brancos_soltos"] == 0 and df["buracos_1px"] == 0 and not df["picos_luminancia"] and not df["componentes_brancos_menores_que_6px"])
    return r, pers, cranH


def canais(MK, ic, cA):
    """integridade das 5 correções e das 79 ocorrências preservadas (transparências naturais)"""
    antes = ld(DK / "ORN149_ornament_K3.2_antes_dos_canais.png"); corr = MK["canais"]["correcoes"]; itens = MK["canais"]["itens_antes"]
    alt = (ic != antes).any(-1); pos = {(c["y"], c["x"]) for c in corr}
    preserv = [it for it in itens if (it["y"], it["x"]) not in pos]
    dA = np.abs(pm(cA) - pm(ic)).max(-1)
    cz = []
    for c in corr:
        y, x = c["y"], c["x"]
        cz.append(dict(yx=[y, x], classe=c["classe"], antes=c["antes"], registrado=c["depois"], icone=ic[y, x].astype(int).tolist(),
                       icone_igual_ao_registrado=bool((ic[y, x] == c["depois"]).all()), cut_A=cA[y, x].astype(int).tolist(),
                       cut_A_vermelho=bool(cA[y, x, 0] - max(cA[y, x, 1], cA[y, x, 2]) > 120 and cA[y, x, 3] >= 200),
                       cut_A_dif_premult_ao_icone=round(float(dA[y, x]), 1)))
    pr = dict(total=len(preserv), por_classe={}, todos_iguais_ao_antes=bool(all((ic[it["y"], it["x"]] == antes[it["y"], it["x"]]).all() for it in preserv)),
              cut_A_dif_premult_ao_icone_max=round(float(max(dA[it["y"], it["x"]] for it in preserv)), 1),
              alfa_icone_min_max=[int(min(ic[it["y"], it["x"], 3] for it in preserv)), int(max(ic[it["y"], it["x"], 3] for it in preserv))])
    for it in preserv:
        pr["por_classe"][it["classe"]] = pr["por_classe"].get(it["classe"], 0) + 1
    return dict(px_icone_diferentes_do_antes_dos_canais=int(alt.sum()), so_os_5_px=bool(set(map(tuple, np.argwhere(alt).tolist())) == pos),
                correcoes=cz, preservados=pr, resumo_depois_registrado=MK["canais"]["resumo_depois"],
                ok=bool(alt.sum() == len(corr) and set(map(tuple, np.argwhere(alt).tolist())) == pos and all(c["icone_igual_ao_registrado"] and c["cut_A_vermelho"] for c in cz)
                        and pr["todos_iguais_ao_antes"] and pr["cut_A_dif_premult_ao_icone_max"] <= 18.4))


def borda_cabeca_P(ic, cA, pers):
    L8 = np.load(DK / "letras_8x.npz"); P1 = np.array(Image.fromarray((L8["P"] * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 128
    dpers = ndi.distance_transform_edt(~pers); vermelho = lambda a: (a[..., 0] - np.maximum(a[..., 1], a[..., 2]) > 120) & (a[..., 3] >= 200)
    linhas = []; falhas = {"icone": [], "cut_A": []}
    for y in range(128):
        xs_p = np.nonzero(P1[y])[0]
        if not len(xs_p) or dpers[y, xs_p].min() > 4:
            continue
        x_p = int(xs_p[np.argmin(dpers[y, xs_p])]); xs_c = np.nonzero(pers[y])[0]
        if not len(xs_c):
            continue
        x_c = int(xs_c[np.argmin(np.abs(xs_c - x_p))]); a_, b_ = sorted((x_c, x_p)); seg = slice(a_ + 1, b_)
        okI, okC = bool(vermelho(ic[y, seg]).any()), bool(vermelho(cA[y, seg]).any())
        linhas.append(dict(y=y, x_personagem=x_c, x_P=x_p, px_entre=b_ - a_ - 1, vermelho_icone=okI, vermelho_cut_A=okC))
        if not okI:
            falhas["icone"].append(y)
        if not okC:
            falhas["cut_A"].append(y)
    return dict(linhas_verificadas=len(linhas), falhas=falhas, linhas=linhas,
                criterio="R − max(G,B) > 120 e alfa ≥ 200 em ao menos 1 px entre a personagem e o branco do P, nas linhas em que o P fica a ≤ 4 px da personagem")


def main():
    import podre_lettering_rodada_final_03dez as RF
    MK = json.loads((DK / "medidas.json").read_text(encoding="utf-8")); res = {}
    for nome, ap in APROVADOS.items():
        p = D / nome; b = p.read_bytes(); im = Image.open(p); a = np.array(im.convert("RGBA"))
        res[nome] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b),
                         estado=ESTADO[nome], identico_a_origem=b == ap.read_bytes(), origem=str(ap.relative_to(REC)),
                         dimensoes=list(im.size), dimensoes_ok=tuple(im.size) == DIM[nome], modo_png=im.mode,
                         cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), transparentes=int((a[..., 3] == 0).sum()),
                         cor_transparente=transp(p), transparente_unico=len(transp(p)) == 1,
                         transparente_canonico=transp(p) == transp(CANON[nome]), transparente_canonico_de=str(CANON[nome].relative_to(REC)),
                         alfa_min_max=[int(a[..., 3].min()), int(a[..., 3].max())], ciclo_gim=DF.ciclo_gim(p, CHAVE[nome]))
        res[nome]["paleta_ate_256"] = res[nome]["cores"] <= 256
    o = res["ORN149_ornament.png"]
    o["matriz_K3_2_preservada_byte_a_byte"] = bool(o["identico_a_origem"] and o["sha256"] == SHA_K32 and o["md5"] == MD5_K32)
    o["sha256_esperado"], o["md5_esperado"] = SHA_K32, MD5_K32
    o["lettering"], pers, cranH = lettering(RF, MK)
    # ---- pequeno
    pq = np.array(Image.open(D / "ORN149_main.png").convert("RGBA")); en = np.array(Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA"))
    vis = pq[..., 3] > 0; vis8 = pq[..., 3] > 8; lab, nl = ndi.label(vis8, np.ones((3, 3)))
    lab0, _ = ndi.label(vis, np.ones((3, 3))); sol0 = np.argwhere(vis & (lab0 != np.bincount(lab0.ravel())[1:].argmax() + 1))
    res["ORN149_main.png"].update(px_alfa_baixo_soltos_herdados_do_EN=[dict(yx=[int(y), int(x)], rgba=pq[y, x].tolist(), EN=en[y, x].tolist()) for y, x in sol0],
                                  px_alfa_baixo_soltos_iguais_ao_EN_ou_alfa_le_8=bool(all(pq[y, x, 3] <= 8 for y, x in sol0)),
                                  criterio_px_soltos="componentes 8-conexos de alfa > 8 (visível); px de alfa ≤ 8 soltos listados à parte (vêm da base EN do método dos Records)",colunas_48_63_transparentes=bool((pq[:, 48:, 3] == 0).all()),
                                  alfa_ok=bool(set(np.unique(pq[..., 3]).tolist()) <= set(np.unique(en[..., 3]).tolist())),
                                  paleta_subconjunto_da_EN=bool(set(map(tuple, np.unique(pq[vis].reshape(-1, 4), axis=0))) <= set(map(tuple, np.unique(en.reshape(-1, 4), axis=0)))),
                                  componentes_visiveis=int(nl), px_visiveis_fora_do_componente_principal=int(vis8.sum() - np.bincount(lab.ravel())[1:].max()))
    L8 = dict(np.load(DK / "letras_8x.npz")); RS = RF.Restricoes(); pqf, enf = pq.astype(float), en.astype(float)
    vK = {f"{a}–{b}": DV.vale_entre(L8, a, b, pqf)["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    vEN = {f"{a}–{b}": DV.vale_entre(RS.EN, a, b, enf)["brancura_no_vao"] for a, b in (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))}
    mi = lambda Lk, img: round(float(ndi.map_coordinates(img[..., 1] * img[..., 3] / 255, np.array(np.nonzero(np.array(Image.fromarray((Lk * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 250)) * 48 / 128, order=1).mean()), 1)
    res["ORN149_main.png"]["legibilidade"] = dict(K3_2_brancura_nos_vaos=vK, EN_ROTTEN_brancura_nos_vaos=vEN, K3_2_miolo_das_letras={k: mi(L8[k], pqf) for k in "PODRE"},
                                                  K3_2_pior_vao=max(vK.values()), EN_pior_vao=max(vEN.values()),
                                                  leitura="G·α/255 no ponto médio do menor segmento entre letras vizinhas; MAIOR = MAIS FECHADO. Vão só fecha quando se aproxima do miolo das letras (≈ 185–211).",
                                                  iguais_a_rodada=vK == MK["pequeno"]["brancura_nos_vaos"])
    res["identidade_com_simulacoes_da_rodada_K3_2"] = {k: bool((ld(D / k) == ld(DK / s)).all()) for k, s in (("ORN149_main.png", "SIMULACAO_pequeno_64x48_K3.2_nao_e_derivado.png"),
                                                                                                               ("CUT_ORN149.png", "SIMULACAO_cutin_pegou_limpo_K3.2_nao_e_derivado.png"))}
    ic = ld(D / "ORN149_ornament.png"); cA = ld(D / "CUT_ORN149.png")
    res["canais_vermelhos"] = canais(MK, ic, cA)
    res["borda_vermelha_cabeca_P"] = borda_cabeca_P(ic, cA, pers)
    res["personagem_caveira_identicas_a_J_no_icone"] = bool((ic[pers] == ld(JD / "ORN149_ornament.png")[pers]).all() and (ic[cranH] == ld(JD / "ORN149_ornament.png")[cranH]).all())
    # ---- cut-in A e B
    for nomec in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png"):
        nc = ld(D / nomec); old = ld(DF.ANTIGO); cut = ld(DF.CUT_APROVADO)
        cam = np.load(DV.CAMADA); L, op = cam["L"], cam["op"]
        if nomec != "CUT_ORN149.png":
            L = L.copy()
            for (y_, x_), _, a_exp in SEIS:
                L[y_, x_, :3] *= a_exp / L[y_, x_, 3]; L[y_, x_, 3] = a_exp
        z = np.load(DF.CAMADAS); fo, le = z["forma"], z["letra"]; zona = ndi.binary_dilation((fo > 0.002) | (le > 0.002), iterations=5)
        rec = L + (1 - L[..., 3:] / 255) * pm(ic)
        verm = lambda x: (lambda q: q[..., 0] - q[..., 1:3].mean(-1))(pm(x))
        rv = (fo < 0.05) & (verm(nc) - verm(ic) > 30) & (verm(old) - verm(ic) > 60)
        fora = ~zona; d_ic = np.abs(pm(nc) - pm(ic)).max(-1); d_old = np.abs(pm(nc) - pm(old)).max(-1)
        a = L[..., 3]; vis = a > 2; lab, nl = ndi.label(vis, np.ones((3, 3)))
        rgb = np.where(a[..., None] > 0, L[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0); parc = (~op) & vis
        e = np.abs(pm(nc) - rec).max(-1)
        reg3 = {"personagem": pers & ~op, "caveira": cranH & ~op, "zona do Pegou (parcial)": zona & ~op, "Pegou opaco": op,
                "resto (vórtice, letras, fundo)": ~(pers | cranH | zona | op) & (ic[..., 3] > 0)}
        lf = ld(DER / ("camadas/pegou_isolado_A.png" if nomec == "CUT_ORN149.png" else "camadas/pegou_isolado_B.png"))
        res[nomec].update(
            pegou_opaco_identico_ao_cut_aprovado=bool((nc[op] == cut[op]).all()),
            residuo_fundo_antigo=dict(vermelho_antigo_fora_da_forma=int(rv.sum()), fora_da_zona_mais_perto_do_icone_antigo=int((fora & (d_old + 2 < d_ic)).sum()),
                                      fora_da_zona_dif_a_matriz_max=round(float(d_ic[fora].max()), 1)),
            erro_quantizacao_vs_composicao=dict(medio=round(float(e[~op].mean()), 2), max=round(float(e.max()), 1)),
            erro_vs_composicao_por_regiao={k: dict(px=int(m.sum()), medio=round(float(e[m].mean()), 2), max=round(float(e[m].max()), 1)) for k, m in reg3.items()},
            camada_pegou=dict(componentes_visiveis=int(nl), px_soltos_fora_do_componente_principal=int(vis.sum() - np.bincount(lab.ravel())[1:].max()),
                              rosados_ou_vermelhos=int((parc & (rgb[..., 0] - rgb[..., 1] > 8)).sum()),
                              tom_R_menos_GB_max=round(float((rgb[..., 0] - rgb[..., 1:3].mean(-1))[parc].max()), 2),
                              png_isolado_igual_a_camada=bool(np.abs(lf[..., 3] - np.clip(np.round(a), 0, 255)).max() == 0)))
    cB = ld(D / "alternativa_B/CUT_ORN149.png"); dB = (cA != cB).any(-1)
    res["alternativa_B/CUT_ORN149.png"]["px_diferentes_de_A"] = sorted(map(list, np.argwhere(dB).tolist()))
    res["alternativa_B/CUT_ORN149.png"]["so_px_dos_seis"] = bool({tuple(p) for p in np.argwhere(dB).tolist()} <= {tuple(s[0]) for s in SEIS})
    seis = json.loads((DER / "medidas.json").read_text(encoding="utf-8"))["comparacao_AB_seis_px"]
    seisJ = json.loads((JD / "parametros/medidas_derivados_J.json").read_text(encoding="utf-8"))["comparacao_AB_seis_px"]
    res["seis_px_A_x_B"] = dict(soma_dif_abs_alfa=seis["soma_dif_abs_alfa"], igual_a_J=seis["soma_dif_abs_alfa"] == seisJ["soma_dif_abs_alfa"],
                                linhas=[{k: r[k] for k in ("yx", "camada_limpa", "mediana_cutins_fundo_vazio", "cut_aprovado_ORN149", "A", "B", "experimental")} for r in seis["linhas"]],
                                A_atual_cut_A=[int(cA[y, x, 3]) for (y, x), _, _ in SEIS], B_atual=[int(cB[y, x, 3]) for (y, x), _, _ in SEIS])
    ok = all(v["identico_a_origem"] and v["dimensoes_ok"] and v["paleta_ate_256"] and v["transparente_unico"] and v["transparente_canonico"]
             and v["ciclo_gim"]["identico"] and v["ciclo_gim"]["formato"] == "5" for k, v in res.items() if k in APROVADOS)
    m = res["ORN149_main.png"]
    res["resumo_ok"] = bool(ok and o["matriz_K3_2_preservada_byte_a_byte"] and o["lettering"]["ok"] and all(res["identidade_com_simulacoes_da_rodada_K3_2"].values())
                            and m["colunas_48_63_transparentes"] and m["alfa_ok"] and m["paleta_subconjunto_da_EN"] and m["px_visiveis_fora_do_componente_principal"] == 0
                            and res["canais_vermelhos"]["ok"] and not res["borda_vermelha_cabeca_P"]["falhas"]["icone"] and not res["borda_vermelha_cabeca_P"]["falhas"]["cut_A"]
                            and res["personagem_caveira_identicas_a_J_no_icone"] and res["alternativa_B/CUT_ORN149.png"]["so_px_dos_seis"]
                            and all(res[k]["residuo_fundo_antigo"]["vermelho_antigo_fora_da_forma"] == 0 and res[k]["pegou_opaco_identico_ao_cut_aprovado"]
                                    and res[k]["camada_pegou"]["px_soltos_fora_do_componente_principal"] == 0 and res[k]["camada_pegou"]["rosados_ou_vermelhos"] == 0
                                    and res[k]["camada_pegou"]["png_isolado_igual_a_camada"] for k in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png")))
    res["aviso"] = "Auditoria técnica. Não registra aprovação dos derivados: pequeno e cut-in aguardam o Mike. Nada formalizado."
    out = D / "conferencia_tecnica.json"
    assert not out.exists(), out
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); out.chmod(0o444)
    print(json.dumps({k: v for k, v in res.items() if k != "borda_vermelha_cabeca_P"}, ensure_ascii=False, indent=1, default=float)[:9000])
    print("borda:", res["borda_vermelha_cabeca_P"]["linhas_verificadas"], res["borda_vermelha_cabeca_P"]["falhas"], "resumo_ok", res["resumo_ok"])


if __name__ == "__main__":
    main()
