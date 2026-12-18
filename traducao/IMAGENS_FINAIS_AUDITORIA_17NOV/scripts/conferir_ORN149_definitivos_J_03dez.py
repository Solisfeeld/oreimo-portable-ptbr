#!/usr/bin/env python3
"""ORN149 — conferência técnica dos 3 formatos da consolidação da MATRIZ FINAL J (03/12). SÓ LEITURA: não altera nenhum PNG.
Pasta: candidatas/d2/records/ORN149_definitivos_J_03dez/ → grava conferencia_tecnica.json nela.
Ícone = matriz final J (família condensada), aprovada definitivamente pelo Mike. Pequeno e cut-in (A na raiz; B em alternativa_B/) = derivados CANDIDATOS.
Mesmas verificações de conferir_ORN149_definitivos_F1_03dez.py, mais: auditoria do lettering da matriz (defeitos, regiões protegidas =
F1, P × personagem) e identidade do pequeno e do cut-in A com as simulações da rodada de desenho.
  build/venv/bin/python conferir_ORN149_definitivos_J_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402

pm, ld = DF.pm, DF.ld; REC = DF.REC; D = REC / "ORN149_definitivos_J_03dez"; DER = REC / "podre_derivados_J_03dez"
DJ = REC / "podre_lettering_desenho_03dez/J"
APROVADOS = {"ORN149_ornament.png": DJ / "ORN149_ornament_J.png",
             "ORN149_main.png": DER / "ORN149_main.png",
             "CUT_ORN149.png": DER / "A/CUT_ORN149.png",
             "alternativa_B/CUT_ORN149.png": DER / "B/CUT_ORN149.png"}
ESTADO = {"ORN149_ornament.png": "matriz final J APROVADA definitivamente pelo Mike em 03/12 — cópia byte a byte",
          "ORN149_main.png": "derivado CANDIDATO — aguarda aprovação do Mike",
          "CUT_ORN149.png": "derivado CANDIDATO (A, camada limpa sem alteração; recomendado) — aguarda aprovação do Mike",
          "alternativa_B/CUT_ORN149.png": "derivado CANDIDATO (B, 6 px de sombra no alfa experimental; não recomendado) — aguarda decisão do Mike"}
CHAVE = {"ORN149_ornament.png": "image_ornament/ORN149.gim", "ORN149_main.png": "image_main/ORN149.gim", "CUT_ORN149.png": "image_cutin/CUT_ORN149.gim",
         "alternativa_B/CUT_ORN149.png": "image_cutin/CUT_ORN149.gim"}
DIM = {"ORN149_ornament.png": (128, 128), "ORN149_main.png": (64, 48), "CUT_ORN149.png": (128, 128), "alternativa_B/CUT_ORN149.png": (128, 128)}
# transparente canônico de cada formato = o dos arquivos já APROVADOS/formalizados do mesmo formato (ORN102 do 22NOV_an) e do original
REF_FORMATO = {"ORN149_ornament.png": [REC / "aluna_en/orn102_distribuicao_02dez/leve/ORN102_ornament_dist_leve.png", DF.B / "en/image_ornament__ORN149.gim.png"],
               "ORN149_main.png": [REC / "aluna_en/orn102_distribuicao_02dez/leve/ORN102_main_dist_leve.png", DF.B / "en/image_main__ORN149.gim.png"],
               "CUT_ORN149.png": [REC / "aluna_en/records_102_103_final_02dez/CUT_ORN102.png", DF.LOTE / "lote_final_c_30nov/D2/CUT_ORN149.png"]}
REF_FORMATO["alternativa_B/CUT_ORN149.png"] = REF_FORMATO["CUT_ORN149.png"]
# convenção da consolidação aprovada de 03/12: ícone = ORN102 formalizado; pequeno = pequeno EN; cut-in = cut aprovado do lote_final_c
CANON = {"ORN149_ornament.png": 0, "ORN149_main.png": 1, "CUT_ORN149.png": 1, "alternativa_B/CUT_ORN149.png": 1}


def transp(p):
    a = np.array(Image.open(p).convert("RGBA")); return np.unique(a[a[..., 3] == 0], axis=0).tolist()


def lettering():
    """auditoria da matriz J: refaz as verificações da rodada de desenho a partir dos PNGs (só leitura)"""
    import podre_lettering_rodada_final_03dez as RF
    from auditoria_podre_C_03dez import defeitos
    o = np.array(Image.open(D / "ORN149_ornament.png").convert("RGBA")); F1 = np.array(Image.open(REC / "podre_lettering_F1_03dez/ORN149_ornament_F1.png").convert("RGBA"))
    RS = RF.Restricoes(); jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    reg = (np.array(Image.open(DJ / "mascara_regiao.png").convert("L")) > 0) | (np.array(Image.open(REC / "podre_lettering_F1_03dez/mascara_regiao.png").convert("L")) > 0)
    L = np.load(DJ / "letras_8x.npz"); K = RF.K; pe8 = np.kron(pers, np.ones((K, K), bool)); dp = ndi.distance_transform_edt(~pe8) / K
    prot = dict(personagem=bool((o[pers] == F1[pers]).all()), caveira=bool((o[cranH] == F1[cranH]).all()), copia_EN=bool((o[RS.Cc] == F1[RS.Cc]).all()),
                juncao=bool((o[RS.J] == F1[RS.J]).all()), pe_do_P=bool((o[RS.regPe] == F1[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == F1[RS.regF22]).all()))
    df = defeitos(o, reg); P = dict(sobreposicao_px2=round(float((L["P"] & pe8).sum()) / K ** 2, 2), folga_px=round(float(dp[L["P"]].min()), 2))
    r = dict(regioes_protegidas_identicas_a_F1=prot, fora_das_regioes_identico_a_F1=bool((o[~reg] == F1[~reg]).all()), P_igual_a_F1=bool(np.array_equal(L["P"], np.load(REC / "podre_lettering_F1_03dez/letras_8x.npz")["P"])),
             P_personagem=P, vermelho_239_presente=bool(((o[..., :3] == (239, 0, 0)).all(-1) & (o[..., 3] == 255)).any()), vaos=RF.kern({k: L[k] for k in "PODRE"}), defeitos=df)
    r["ok"] = bool(all(prot.values()) and r["fora_das_regioes_identico_a_F1"] and r["P_igual_a_F1"] and P["sobreposicao_px2"] == 0 and P["folga_px"] >= 0.85
                   and df["brancos_soltos"] == 0 and df["buracos_1px"] == 0 and not df["picos_luminancia"] and not df["componentes_brancos_menores_que_6px"])
    return r


def main():
    res = {}
    for nome, ap in APROVADOS.items():
        p = D / nome; b = p.read_bytes(); im = Image.open(p); a = np.array(im.convert("RGBA"))
        res[nome] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b),
                         estado=ESTADO[nome], identico_a_origem=b == ap.read_bytes(), origem=str(ap.relative_to(REC)),
                         dimensoes=list(im.size), dimensoes_ok=tuple(im.size) == DIM[nome], modo_png=im.mode,
                         cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), transparentes=int((a[..., 3] == 0).sum()),
                         cor_transparente=transp(p), transparente_unico=len(transp(p)) == 1,
                         transparente_dos_aprovados_do_formato={str(r.relative_to(DF.M.ROOT)): transp(r) for r in REF_FORMATO[nome]},
                         transparente_canonico=transp(p) == transp(REF_FORMATO[nome][CANON[nome]]), transparente_canonico_de=str(REF_FORMATO[nome][CANON[nome]].relative_to(DF.M.ROOT)),
                         ciclo_gim=DF.ciclo_gim(p, CHAVE[nome]))
        res[nome]["paleta_ate_256"] = res[nome]["cores"] <= 256
    pq = np.array(Image.open(D / "ORN149_main.png").convert("RGBA")); res["ORN149_main.png"]["colunas_48_63_transparentes"] = bool((pq[:, 48:, 3] == 0).all())
    res["ORN149_main.png"]["alfa_ok"] = bool(set(np.unique(pq[..., 3]).tolist()) <= set(np.unique(np.array(Image.open(DF.B / "en/image_main__ORN149.gim.png").convert("RGBA"))[..., 3]).tolist()))
    res["ORN149_ornament.png"]["matriz_J_preservada_byte_a_byte"] = (res["ORN149_ornament.png"]["identico_a_origem"] and res["ORN149_ornament.png"]["sha256"] == "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40"
                                                                  and res["ORN149_ornament.png"]["md5"] == "8582ff1100e9c6888ec4dfb19e163815")
    res["ORN149_ornament.png"]["lettering"] = lettering()
    res["identidade_com_simulacoes_da_rodada_de_desenho"] = {k: bool((ld(D / k) == ld(DJ / s)).all()) for k, s in (("ORN149_main.png", "SIMULACAO_pequeno_64x48_nao_e_derivado.png"), ("CUT_ORN149.png", "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png"))}
    # ---- cut-in: A (raiz) e B (alternativa_B)
    for nomec in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png"):
        # ---- cut-in: resíduos, camada do Pegou, recorte da sombra
        ic = ld(D / "ORN149_ornament.png"); nc = ld(D / nomec); old = ld(DF.ANTIGO); cut = ld(DF.CUT_APROVADO)
        cam = np.load(REC / "podre_pegou_limpo_02dez/camada_pegou.npz"); L, op = cam["L"], cam["op"]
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
        # recorte da sombra nas bordas: camada limpa × lettering aprovado (mínimo pré-mult. dos 56 cut-ins do D2 = o Pegou sobre fundo vazio)
        A = np.stack([ld(p) for p in sorted((DF.LOTE / "lote_final_c_30nov/D2").glob("CUT_*.png"))]); Ap = pm(A)
        sel = A[..., 3] <= A[..., 3].min(0)[None] + 3; ref = (Ap * sel[..., None]).sum(0) / sel.sum(0)[..., None]
        bordas = {}
        for nomeb, msk in (("inferior (y 124–127)", np.s_[124:128, :]), ("direita (x 124–127)", np.s_[:, 124:128])):
            la, ra = L[msk][..., 3], ref[msk][..., 3]; ca = cut[msk][..., 3]; oa = old[msk][..., 3]
            exato = oa == 0      # onde o ícone sob o cut aprovado era vazio, o cut aprovado É o Pegou
            bordas[nomeb] = dict(px_com_sombra_camada_limpa=int((la > 2).sum()), px_com_sombra_lettering_aprovado=int((ra > 2).sum()),
                                 mesma_area=int(((la > 2) == (ra > 2)).sum()), total=int(la.size),
                                 dif_alfa_ao_lettering_aprovado=dict(media=round(float(np.abs(la - ra).mean()), 2), max=round(float(np.abs(la - ra).max()), 1)),
                                 contra_cut_aprovado_onde_o_fundo_era_vazio=dict(px=int(exato.sum()), dif_alfa_max=round(float(np.abs(la - ca)[exato].max()), 1) if exato.any() else None))
        lf = ld(DER / ("camadas/pegou_isolado_A.png" if nomec == "CUT_ORN149.png" else "camadas/pegou_isolado_B.png"))
        res[nomec].update(
            pegou_opaco_identico_ao_cut_aprovado=bool((nc[op] == cut[op]).all()),
            residuo_fundo_antigo=dict(vermelho_antigo_fora_da_forma=int(rv.sum()),
                                      fora_da_zona_mais_perto_do_icone_antigo=int((fora & (d_old + 2 < d_ic)).sum()),
                                      fora_da_zona_dif_a_matriz_max=round(float(d_ic[fora].max()), 1)),
            erro_quantizacao_vs_composicao=dict(medio=round(float(np.abs(pm(nc) - rec).max(-1)[~op].mean()), 2), max=round(float(np.abs(pm(nc) - rec).max(-1).max()), 1)),
            camada_pegou=dict(componentes_visiveis=int(nl), px_soltos_fora_do_componente_principal=int(vis.sum() - np.bincount(lab.ravel())[1:].max()),
                              rosados_ou_vermelhos=int((parc & (rgb[..., 0] - rgb[..., 1] > 8)).sum()),
                              tom_R_menos_GB_max=round(float((rgb[..., 0] - rgb[..., 1:3].mean(-1))[parc].max()), 2),
                              png_isolado_igual_a_camada=bool(np.abs(lf[..., 3] - np.clip(np.round(a), 0, 255)).max() == 0)),
            recorte_da_sombra_nas_bordas=bordas)
    ok = all(v["identico_a_origem"] and v["dimensoes_ok"] and v["paleta_ate_256"] and v["transparente_unico"] and v["transparente_canonico"]
             and v["ciclo_gim"]["identico"] and v["ciclo_gim"]["formato"] == "5" for k, v in res.items() if k in APROVADOS)
    res["resumo_ok"] = bool(ok and res["ORN149_ornament.png"]["matriz_J_preservada_byte_a_byte"] and all(res["identidade_com_simulacoes_da_rodada_de_desenho"].values())
                            and res["ORN149_ornament.png"]["lettering"]["ok"] and res["ORN149_main.png"]["colunas_48_63_transparentes"]
                            and res["ORN149_main.png"]["alfa_ok"]
                            and all(res[k]["residuo_fundo_antigo"]["vermelho_antigo_fora_da_forma"] == 0 and res[k]["pegou_opaco_identico_ao_cut_aprovado"]
                                    and res[k]["camada_pegou"]["px_soltos_fora_do_componente_principal"] == 0 and res[k]["camada_pegou"]["rosados_ou_vermelhos"] == 0
                                    and res[k]["camada_pegou"]["png_isolado_igual_a_camada"] for k in ("CUT_ORN149.png", "alternativa_B/CUT_ORN149.png")))
    res["aviso"] = "Conferência técnica. Não registra aprovação dos derivados: pequeno e cut-in aguardam o Mike."
    out = D / "conferencia_tecnica.json"
    if out.exists():
        out.chmod(0o644)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); out.chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
