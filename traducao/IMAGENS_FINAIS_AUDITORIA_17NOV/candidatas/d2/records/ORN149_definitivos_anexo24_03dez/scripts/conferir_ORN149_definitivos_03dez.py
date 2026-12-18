#!/usr/bin/env python3
"""ORN149 — última conferência técnica dos 3 definitivos (03/12). SÓ LEITURA: não altera nenhum PNG.
Pasta: candidatas/d2/records/ORN149_definitivos_03dez/ → grava conferencia_tecnica.json nela.
  build/venv/bin/python conferir_ORN149_definitivos_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402

pm, ld = DF.pm, DF.ld; REC = DF.REC; D = REC / "ORN149_definitivos_03dez"
APROVADOS = {"ORN149_ornament.png": REC / "podre_R_retoque_02dez/ORN149_ornament_R_retoque.png",
             "ORN149_main.png": REC / "podre_pequeno_refino_02dez/ORN149_main_refino.png",
             "CUT_ORN149.png": REC / "podre_pegou_limpo_02dez/CUT_ORN149.png"}
CHAVE = {"ORN149_ornament.png": "image_ornament/ORN149.gim", "ORN149_main.png": "image_main/ORN149.gim", "CUT_ORN149.png": "image_cutin/CUT_ORN149.gim"}
DIM = {"ORN149_ornament.png": (128, 128), "ORN149_main.png": (64, 48), "CUT_ORN149.png": (128, 128)}
# transparente canônico de cada formato = o dos arquivos já APROVADOS/formalizados do mesmo formato (ORN102 do 22NOV_an) e do original
REF_FORMATO = {"ORN149_ornament.png": [REC / "aluna_en/orn102_distribuicao_02dez/leve/ORN102_ornament_dist_leve.png", DF.B / "en/image_ornament__ORN149.gim.png"],
               "ORN149_main.png": [REC / "aluna_en/orn102_distribuicao_02dez/leve/ORN102_main_dist_leve.png", DF.B / "en/image_main__ORN149.gim.png"],
               "CUT_ORN149.png": [REC / "aluna_en/records_102_103_final_02dez/CUT_ORN102.png", DF.LOTE / "lote_final_c_30nov/D2/CUT_ORN149.png"]}


def transp(p):
    a = np.array(Image.open(p).convert("RGBA")); return np.unique(a[a[..., 3] == 0], axis=0).tolist()


def main():
    res = {}
    for nome, ap in APROVADOS.items():
        p = D / nome; b = p.read_bytes(); im = Image.open(p); a = np.array(im.convert("RGBA"))
        res[nome] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b),
                         identico_ao_aprovado=b == ap.read_bytes(), aprovado=str(ap.relative_to(REC)),
                         dimensoes=list(im.size), dimensoes_ok=tuple(im.size) == DIM[nome], modo_png=im.mode,
                         cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), transparentes=int((a[..., 3] == 0).sum()),
                         cor_transparente=transp(p), transparente_unico=len(transp(p)) == 1,
                         transparente_dos_aprovados_do_formato={str(r.relative_to(DF.M.ROOT)): transp(r) for r in REF_FORMATO[nome]},
                         ciclo_gim=DF.ciclo_gim(p, CHAVE[nome]))
        res[nome]["paleta_ate_256"] = res[nome]["cores"] <= 256
    pq = np.array(Image.open(D / "ORN149_main.png").convert("RGBA")); res["ORN149_main.png"]["colunas_48_63_transparentes"] = bool((pq[:, 48:, 3] == 0).all())
    res["ORN149_ornament.png"]["matriz_PODRE_preservada"] = res["ORN149_ornament.png"]["identico_ao_aprovado"]
    # ---- cut-in: resíduos, camada do Pegou, recorte da sombra
    ic = ld(D / "ORN149_ornament.png"); nc = ld(D / "CUT_ORN149.png"); old = ld(DF.ANTIGO); cut = ld(DF.CUT_APROVADO)
    cam = np.load(REC / "podre_pegou_limpo_02dez/camada_pegou.npz"); L, op = cam["L"], cam["op"]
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
    lf = ld(REC / "podre_pegou_limpo_02dez/pegou_isolado.png")
    res["CUT_ORN149.png"].update(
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
    ok = all(v["identico_ao_aprovado"] and v["dimensoes_ok"] and v["paleta_ate_256"] and v["transparente_unico"] and v["ciclo_gim"]["identico"]
             for k, v in res.items() if k in APROVADOS)
    res["resumo_ok"] = bool(ok and res["CUT_ORN149.png"]["residuo_fundo_antigo"]["vermelho_antigo_fora_da_forma"] == 0
                            and res["CUT_ORN149.png"]["camada_pegou"]["px_soltos_fora_do_componente_principal"] == 0)
    out = D / "conferencia_tecnica.json"
    if out.exists():
        out.chmod(0o644)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); out.chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
