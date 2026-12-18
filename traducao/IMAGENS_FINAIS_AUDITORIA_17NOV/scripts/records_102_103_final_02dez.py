#!/usr/bin/env python3
"""Records ORN102 / ORN103 — derivados para a CONFERÊNCIA FINAL (02/12, pedido do Mike; nenhum ajuste novo de cor, luz, tipografia, marca,
espaçamento ou sombra).
  ORN102 = candidata LEVE (−6%) aprovada: orn102_distribuicao_02dez/leve (ícone + pequeno); cut-in REGENERADO aqui.
  ORN103 = candidata MODERADA (−25%) aprovada: orn103_distribuicao_02dez/moderada (ícone + pequeno); cut-in = records_102_103_conferencia_02dez/
           CUT_ORN103.png, PRESERVADO — recalculado em memória pelo mesmo método e conferido byte a byte (não regravado).
Cut-in: mesmo método da conferência (records_102_103_cutin_02dez): "Pegou!" do cut-in aprovado (lote_final_c_30nov) recomposto ("sobre")
sobre o ícone escolhido — ap = (A_cut − A_ícone_antigo)/(1 − A_ícone_antigo), Pp = cut_pm − (1 − ap)·ícone_antigo_pm, novo = Pp + (1 − ap)·ícone_novo_pm;
Pegou opaco (ap ≥ 0,999), ícone opaco ou ícone igual → px do cut-in aprovado byte a byte; ap < 0,02 ou fora da zona → ícone novo.
Conferências: Pegou opaco idêntico; resíduo do fundo anterior (contribuição do fundo nos px com Pegou translúcido = a do ícone NOVO);
emenda na borda da zona; halo no anel externo do contorno (1–5 px); antisserrilhado/transparência (erro nos px de alfa parcial, faixa de alfa
do Pegou igual à do aprovado); paleta (≤ 256 cores, transparente = 255/255/255/0, cores do Pegou opaco presentes).
Saída: candidatas/d2/records/aluna_en/records_102_103_final_02dez/ (CUT_ORN102.png + medidas.json)
  build/venv/bin/python records_102_103_final_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; REC = M.OUT / "candidatas/d2/records"; OUT = N / "records_102_103_final_02dez"
LOTE = M.ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
ICONE = {102: N / "orn102_distribuicao_02dez/leve/ORN102_ornament_dist_leve.png", 103: N / "orn103_distribuicao_02dez/moderada/ORN103_ornament_dist_moderada.png"}
CUT103_EXISTENTE = N / "records_102_103_conferencia_02dez/CUT_ORN103.png"


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def cutin(k, novo_p):
    cut = np.array(Image.open(LOTE / f"lote_final_c_30nov/D2/CUT_ORN{k}.png").convert("RGBA")).astype(float)
    old = np.array(Image.open(REC / f"ORN{k}_ornament.png").convert("RGBA")).astype(float)
    new = np.array(Image.open(novo_p).convert("RGBA")).astype(float)
    z = np.load(LOTE / f"lote_final_30nov/camadas_d2/camadas_polidas_{k}.npz")
    forma = (z["letra"] > 0.002) | (z["forma"] > 0.002); zona = ndi.binary_dilation(forma, iterations=5)
    A = old[..., 3] / 255; Ac = cut[..., 3] / 255; transl = A < 0.98
    ap = np.clip(np.where(transl, (Ac - A) / np.maximum(1 - A, 1e-3), 1.0), 0, 1)
    Pp = np.clip(pm(cut) - (1 - ap[..., None]) * pm(old), 0, None); Pp[..., :3] = np.minimum(Pp[..., :3], Pp[..., 3:] * 1.0)
    rec_pm = Pp + (1 - ap[..., None]) * pm(new)
    rgb = np.where(rec_pm[..., 3:] > 0, rec_pm[..., :3] * 255 / np.maximum(rec_pm[..., 3:], 1e-6), 255)
    rec = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(rec_pm[..., 3]), 0, 255)]).astype(np.uint8)
    sem_pegou = zona & transl & (ap < 0.02)
    alvo = np.where((zona & ~sem_pegou)[..., None], rec, new.astype(np.uint8))
    manter = zona & ((ap >= 0.999) | ~transl | ~(new != old).any(-1))
    alvo[manter] = cut[manter].astype(np.uint8)
    troca = (alvo != cut.astype(np.uint8)).any(-1)
    fixas = np.unique(cut[~troca].astype(np.uint8).reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, alvo[troca], 256 - len(fixas))
    nc = cut.astype(np.uint8).copy(); nc[troca] = q; nc[nc[..., 3] == 0] = (255, 255, 255, 0)
    # ---- conferências
    ncf = nc.astype(float); esperado = np.where((zona & ~sem_pegou & ~manter)[..., None], rec_pm, pm(ncf))
    pegou_trans = zona & transl & (ap >= 0.02) & (ap < 0.999) & (new != old).any(-1)
    contrib_fundo = pm(ncf) - Pp                                                     # o que sobra além do Pegou = fundo sob ele
    res_novo = np.abs(contrib_fundo - (1 - ap[..., None]) * pm(new)).max(-1)[pegou_trans]
    res_antigo = np.abs(contrib_fundo - (1 - ap[..., None]) * pm(old)).max(-1)[pegou_trans]
    borda_in = zona & ~ndi.binary_erosion(zona, iterations=2) & (ap < 0.02)
    anel = ndi.binary_dilation(forma, iterations=5) & ~ndi.binary_dilation(forma, iterations=1) & transl
    parcial = (nc[..., 3] > 0) & (nc[..., 3] < 255) & zona
    pal = np.unique(nc.reshape(-1, 4), axis=0); cores_op = np.unique(cut[zona & (ap >= 0.999)].astype(np.uint8).reshape(-1, 4), axis=0)
    med = dict(icone=str(novo_p.relative_to(M.OUT)), px_trocados=int(troca.sum()), px_mantidos_do_cut_aprovado=int((~troca).sum()),
               pegou_opaco_identico=bool((nc[zona & (ap >= 0.999)] == cut[zona & (ap >= 0.999)]).all()),
               residuo_fundo_anterior=dict(px_pegou_translucido=int(pegou_trans.sum()),
                                           dif_ao_fundo_NOVO_p99=round(float(np.percentile(res_novo, 99)), 2) if res_novo.size else 0,
                                           dif_ao_fundo_ANTIGO_p50=round(float(np.median(res_antigo)), 2) if res_antigo.size else 0),
               emenda_borda_zona=dict(p99=round(float(np.percentile(np.abs(pm(ncf) - pm(new)).max(-1)[borda_in], 99)), 1),
                                      max=round(float(np.abs(pm(ncf) - pm(new)).max(-1)[borda_in].max()), 1)),
               halo_anel_1_5px=dict(p99=round(float(np.percentile(np.abs(pm(ncf) - esperado).max(-1)[anel], 99)), 1),
                                    max=round(float(np.abs(pm(ncf) - esperado).max(-1)[anel].max()), 1)),
               antisserrilhado_alfa_parcial=dict(px=int(parcial.sum()), erro_p99=round(float(np.percentile(np.abs(pm(ncf) - esperado).max(-1)[parcial], 99)), 1)),
               transparencia=dict(alfa_min_max_zona=[int(nc[zona][:, 3].min()), int(nc[zona][:, 3].max())],
                                  alfa_min_max_zona_aprovado=[int(cut[zona][:, 3].min()), int(cut[zona][:, 3].max())],
                                  transparentes_canonicos=bool((nc[nc[..., 3] == 0] == (255, 255, 255, 0)).all())),
               paleta=dict(cores=int(len(pal)), cores_do_pegou_opaco_presentes=bool(all((pal == c).all(-1).any() for c in cores_op)),
                           erro_quant=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)) if troca.any() else None))
    return nc, med


def main():
    OUT.mkdir(exist_ok=False); res = {}
    nc102, res["102"] = cutin(102, ICONE[102])
    p = OUT / "CUT_ORN102.png"; Image.fromarray(nc102, "RGBA").save(p); p.chmod(0o444)
    nc103, m103 = cutin(103, ICONE[103]); ex = np.array(Image.open(CUT103_EXISTENTE).convert("RGBA"))
    m103["arquivo_existente_corresponde_byte_a_byte"] = bool((nc103 == ex).all()); m103["arquivo"] = str(CUT103_EXISTENTE.relative_to(M.OUT)); res["103"] = m103
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
