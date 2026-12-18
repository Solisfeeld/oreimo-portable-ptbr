#!/usr/bin/env python3
"""ORN149 — conferência técnica da candidata ORN149_sombra_borda_03dez (correção dos 6 px de sombra; 03/12). SÓ LEITURA dos PNGs.
Mesmas verificações de conferir_ORN149_definitivos_03dez.py (que fica intocado) + comparação com o definitivo consolidado
(só os 6 px podem mudar) + valores de consenso. Grava conferencia_tecnica.json na pasta da candidata.
  build/venv/bin/python conferir_ORN149_sombra_borda_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402

pm, ld = DF.pm, DF.ld; REC = DF.REC; D = REC / "ORN149_sombra_borda_03dez"; DEF = REC / "ORN149_definitivos_03dez"
CHAVE = {"ORN149_ornament.png": "image_ornament/ORN149.gim", "ORN149_main.png": "image_main/ORN149.gim", "CUT_ORN149.png": "image_cutin/CUT_ORN149.gim"}
DIM = {"ORN149_ornament.png": (128, 128), "ORN149_main.png": (64, 48), "CUT_ORN149.png": (128, 128)}
SHA_DEF = {"ORN149_ornament.png": "7bb141d7b10439ab521dc7452e10b001a69c1f45860500bba1c52f4ae037d85d",
           "ORN149_main.png": "6a9c939868b763f710d84b268442f0ed4fabb9cd378213a0a9567fb233010bbc",
           "CUT_ORN149.png": "43fcc70bcd183bd267f59ec0e4cd7d29bc0dd716aba97e3e49915bfe75de6035"}
SEIS = {(127, 57): 58, (119, 125): 110, (117, 126): 110, (127, 67): 58, (127, 68): 19, (87, 127): 19}


def transp(p):
    a = np.array(Image.open(p).convert("RGBA")); return np.unique(a[a[..., 3] == 0], axis=0).tolist()


def bordas_e_inconclusivos(L, ref, nref, cut, old):
    bordas = {}
    for nomeb, msk in (("inferior (y 124–127)", np.s_[124:128, :]), ("direita (x 124–127)", np.s_[:, 124:128])):
        la, ra = L[msk][..., 3], ref[msk][..., 3]; ca = cut[msk][..., 3]; exato = old[msk][..., 3] == 0
        bordas[nomeb] = dict(px_com_sombra_camada=int((la > 2).sum()), px_com_sombra_lettering_aprovado=int((ra > 2).sum()),
                             mesma_area=int(((la > 2) == (ra > 2)).sum()), total=int(la.size),
                             dif_alfa_ao_lettering_aprovado=dict(media=round(float(np.abs(la - ra).mean()), 2), max=round(float(np.abs(la - ra).max()), 1)),
                             contra_cut_aprovado_onde_o_fundo_era_vazio=dict(px=int(exato.sum()), dif_alfa_max=round(float(np.abs(la - ca)[exato].max()), 1)))
    faixa = np.zeros((128, 128), bool); faixa[116:, :] = True; faixa[:, 116:] = True
    d = L[..., 3] - ref[..., 3]; ys, xs = np.nonzero(faixa & (np.abs(d) > 10))
    lst = [dict(yx=[int(y), int(x)], camada=round(float(L[y, x, 3]), 1), consenso=round(float(ref[y, x, 3]), 1), cortes_de_referencia=int(nref[y, x]))
           for y, x in zip(ys, xs)]
    return bordas, lst


def main():
    res = {}
    for nome in CHAVE:
        p = D / nome; b = p.read_bytes(); im = Image.open(p); a = np.array(im.convert("RGBA"))
        res[nome] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b),
                         identico_ao_definitivo_consolidado=hashlib.sha256(b).hexdigest() == SHA_DEF[nome],
                         dimensoes=list(im.size), dimensoes_ok=tuple(im.size) == DIM[nome], modo_png=im.mode,
                         cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), transparentes=int((a[..., 3] == 0).sum()),
                         cor_transparente=transp(p), transparente_unico=len(transp(p)) == 1, ciclo_gim=DF.ciclo_gim(p, CHAVE[nome]))
        res[nome]["paleta_ate_256"] = res[nome]["cores"] <= 256
    ic = ld(D / "ORN149_ornament.png"); nc = ld(D / "CUT_ORN149.png"); c0 = ld(DEF / "CUT_ORN149.png"); old = ld(DF.ANTIGO); cut = ld(DF.CUT_APROVADO)
    cam = np.load(D / "camadas/camada_pegou.npz"); L, op = cam["L"], cam["op"]; L0 = np.load(DEF / "camadas/camada_pegou.npz")["L"]
    z = np.load(DF.CAMADAS); fo, le = z["forma"], z["letra"]; zona = ndi.binary_dilation((fo > 0.002) | (le > 0.002), iterations=5)
    rec = L + (1 - L[..., 3:] / 255) * pm(ic)
    verm = lambda x: (lambda q: q[..., 0] - q[..., 1:3].mean(-1))(pm(x))
    rv = (fo < 0.05) & (verm(nc) - verm(ic) > 30) & (verm(old) - verm(ic) > 60)
    fora = ~zona; d_ic = np.abs(pm(nc) - pm(ic)).max(-1); d_old = np.abs(pm(nc) - pm(old)).max(-1)
    a = L[..., 3]; vis = a > 2; lab, nl = ndi.label(vis, np.ones((3, 3)))
    rgb = np.where(a[..., None] > 0, L[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0); parc = (~op) & vis
    A = np.stack([ld(p) for p in sorted((DF.LOTE / "lote_final_c_30nov/D2").glob("CUT_*.png"))]); Ap = pm(A)
    sel = A[..., 3] <= A[..., 3].min(0)[None] + 3; ref = (Ap * sel[..., None]).sum(0) / sel.sum(0)[..., None]; nref = sel.sum(0)
    bordas, inconcl = bordas_e_inconclusivos(L, ref, nref, cut, old); bordas0, inconcl0 = bordas_e_inconclusivos(L0, ref, nref, cut, old)
    seis = {(y, x) for y, x in SEIS}
    mudou_cut = {tuple(map(int, v)) for v in np.argwhere((nc != c0).any(-1))}; mudou_cam = {tuple(map(int, v)) for v in np.argwhere(np.abs(L - L0).max(-1) > 0)}
    lf = ld(D / "camadas/pegou_isolado.png")
    res["CUT_ORN149.png"].update(
        comparacao_com_definitivo=dict(px_alterados_no_cut=sorted(map(list, mudou_cut)), so_entre_os_seis=mudou_cut <= seis,
                                       px_alterados_na_camada=sorted(map(list, mudou_cam)), camada_so_os_seis=mudou_cam == seis,
                                       alfa_alterado_fora_dos_seis=int(((nc[..., 3] != c0[..., 3]) & ~np.isin(np.arange(128 * 128).reshape(128, 128),
                                                                        [y * 128 + x for y, x in seis])).sum())),
        seis_px={f"{y},{x}": dict(consenso=v, camada_antes=round(float(L0[y, x, 3]), 1), camada_depois=round(float(L[y, x, 3]), 1),
                                  cut_antes=c0[y, x].astype(int).tolist(), cut_depois=nc[y, x].astype(int).tolist(),
                                  cinza_neutro=bool(np.allclose(rgb[y, x], [128.8, 126.6, 126.1], atol=0.06)),
                                  camada_igual_ao_consenso=bool(abs(L[y, x, 3] - v) < 1e-9)) for (y, x), v in SEIS.items()},
        pegou_opaco_identico_ao_cut_aprovado=bool((nc[op] == cut[op]).all()),
        residuo_fundo_antigo=dict(vermelho_antigo_fora_da_forma=int(rv.sum()),
                                  fora_da_zona_mais_perto_do_icone_antigo=int((fora & (d_old + 2 < d_ic)).sum()),
                                  fora_da_zona_dif_a_matriz_max=round(float(d_ic[fora].max()), 1)),
        erro_quantizacao_vs_composicao=dict(medio=round(float(np.abs(pm(nc) - rec).max(-1)[~op].mean()), 2), max=round(float(np.abs(pm(nc) - rec).max(-1).max()), 1)),
        camada_pegou=dict(componentes_visiveis=int(nl), px_soltos_fora_do_componente_principal=int(vis.sum() - np.bincount(lab.ravel())[1:].max()),
                          rosados_ou_vermelhos=int((parc & (rgb[..., 0] - rgb[..., 1] > 8)).sum()),
                          tom_R_menos_GB_max=round(float((rgb[..., 0] - rgb[..., 1:3].mean(-1))[parc].max()), 2),
                          png_isolado_igual_a_camada=bool(np.abs(lf[..., 3] - np.clip(np.round(a), 0, 255)).max() == 0)),
        recorte_da_sombra_nas_bordas=dict(depois=bordas, antes=bordas0),
        px_de_borda_com_dif_maior_que_10=dict(nota="faixa y ≥ 116 ou x ≥ 116; inconclusivos = poucos cortes de referência; não alterados",
                                              depois=inconcl, antes=inconcl0))
    ok = all(v["dimensoes_ok"] and v["paleta_ate_256"] and v["transparente_unico"] and v["ciclo_gim"]["identico"] for k, v in res.items() if k in CHAVE)
    c = res["CUT_ORN149.png"]
    res["resumo_ok"] = bool(ok and res["ORN149_ornament.png"]["identico_ao_definitivo_consolidado"] and res["ORN149_main.png"]["identico_ao_definitivo_consolidado"]
                            and c["comparacao_com_definitivo"]["so_entre_os_seis"] and c["comparacao_com_definitivo"]["camada_so_os_seis"]
                            and c["pegou_opaco_identico_ao_cut_aprovado"] and c["residuo_fundo_antigo"]["vermelho_antigo_fora_da_forma"] == 0
                            and c["camada_pegou"]["px_soltos_fora_do_componente_principal"] == 0 and c["camada_pegou"]["rosados_ou_vermelhos"] == 0
                            and all(s["cinza_neutro"] and s["camada_igual_ao_consenso"] for s in c["seis_px"].values())
                            and c["cor_transparente"] == [[221, 0, 0, 0]])
    out = D / "conferencia_tecnica.json"
    if out.exists():
        out.chmod(0o644)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); out.chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
