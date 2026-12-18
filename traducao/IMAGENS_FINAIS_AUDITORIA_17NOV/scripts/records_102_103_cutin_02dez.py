#!/usr/bin/env python3
"""ORN102 / ORN103 — cut-ins com o "Pegou!" DEFINITIVO sobre as versões escolhidas (02/12, pedido do Mike; nenhum ajuste cromático ou
tipográfico novo): ORN102 = orn102_final_leve_02dez; ORN103 = orn103_distribuicao_02dez/moderada (−25%).
Cut-in aprovado (lote_final_c_30nov) = "Pegou!" composto ("sobre") ao ícone aprovado (records/ORN10x_ornament.png) — conferido: fora da zona do
"Pegou!" (letra + contorno das camadas polidas do lote, dilatadas 5 px) o cut-in é o ícone (diferenças só da paleta do cut-in).
Como o fundo do ícone mudou também SOB o "Pegou!" (e o 103 mudou de cor), a zona não pode ficar como está (sobraria o fundo antigo do EN nos
miolos e bordas das letras). Recomposição exata pelo operador "sobre", pixel a pixel, onde o ícone é translúcido:
  alfa do Pegou ap = (A_cut − A_ícone_antigo)/(1 − A_ícone_antigo) (em [0, 1]); Pegou pré-mult. Pp = cut_pm − (1 − ap)·ícone_antigo_pm;
  novo = Pp + (1 − ap)·ícone_novo_pm. Onde o ícone é opaco (A ≥ 0,98: texto branco, idêntico nas versões) ou o Pegou é opaco (ap ≥ 0,999) →
  pixel do cut-in aprovado, byte a byte (desenho, contorno, degradê e sombra do "Pegou!" intocados). Fora da zona, ou ap < 0,02 → ícone novo
  (rascunho _RASCUNHO_..._residuo: nos px sem Pegou o resíduo da paleta do cut-in aprovado entrava na recomposição).
Paleta: cores dos px mantidos fixas + vagas por ganho (podre_derivados_alfa_letras.paleta_gulosa). Ícones e pequenos = os das versões
escolhidas (não regenerados). Saída: candidatas/d2/records/aluna_en/records_102_103_conferencia_02dez/CUT_ORN10x.png + medidas.json
  build/venv/bin/python records_102_103_cutin_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; REC = M.OUT / "candidatas/d2/records"; OUT = N / "records_102_103_conferencia_02dez"
LOTE = M.ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
ESCOLHIDOS = {102: N / "orn102_final_leve_02dez/ORN102_ornament_final_leve.png", 103: N / "orn103_distribuicao_02dez/moderada/ORN103_ornament_dist_moderada.png"}


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def main():
    OUT.mkdir(exist_ok=False); res = {}
    for k, novo_p in ESCOLHIDOS.items():
        cut = np.array(Image.open(LOTE / f"lote_final_c_30nov/D2/CUT_ORN{k}.png").convert("RGBA")).astype(float)
        old = np.array(Image.open(REC / f"ORN{k}_ornament.png").convert("RGBA")).astype(float)
        new = np.array(Image.open(novo_p).convert("RGBA")).astype(float)
        z = np.load(LOTE / f"lote_final_30nov/camadas_d2/camadas_polidas_{k}.npz")
        zona = ndi.binary_dilation((z["letra"] > 0.002) | (z["forma"] > 0.002), iterations=5)
        A = old[..., 3] / 255; Ac = cut[..., 3] / 255; transl = A < 0.98
        ap = np.clip(np.where(transl, (Ac - A) / np.maximum(1 - A, 1e-3), 1.0), 0, 1)
        Pp = np.clip(pm(cut) - (1 - ap[..., None]) * pm(old), 0, None); Pp[..., :3] = np.minimum(Pp[..., :3], Pp[..., 3:] * 1.0)
        rec_pm = Pp + (1 - ap[..., None]) * pm(new)
        rgb = np.where(rec_pm[..., 3:] > 0, rec_pm[..., :3] * 255 / np.maximum(rec_pm[..., 3:], 1e-6), 255)
        rec = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(rec_pm[..., 3]), 0, 255)]).astype(np.uint8)
        sem_pegou = zona & transl & (ap < 0.02)                                       # sem "Pegou!" no pixel → ícone novo puro (o resíduo era só paleta)
        alvo = np.where((zona & ~sem_pegou)[..., None], rec, new.astype(np.uint8))
        icone_mudou = (new != old).any(-1)
        manter = zona & ((ap >= 0.999) | ~transl | ~icone_mudou)                     # Pegou opaco, ícone opaco ou ícone igual → cut aprovado
        alvo[manter] = cut[manter].astype(np.uint8)
        troca = (alvo != cut.astype(np.uint8)).any(-1)
        fixas = np.unique(cut[~troca].astype(np.uint8).reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, alvo[troca], 256 - len(fixas))
        nc = cut.astype(np.uint8).copy(); nc[troca] = q; nc[nc[..., 3] == 0] = (255, 255, 255, 0)
        p = OUT / f"CUT_ORN{k}.png"; Image.fromarray(nc, "RGBA").save(p); p.chmod(0o444)
        # conferências
        ident = np.clip(Pp + (1 - ap[..., None]) * pm(old), 0, 255)                   # reconstrução do cut aprovado pelo mesmo modelo
        err_ident = np.abs(ident - pm(cut)).max(-1)[zona & transl & (ap >= 0.02)]
        borda = zona ^ ndi.binary_erosion(zona, iterations=1)                          # costura: borda da zona × ícone novo vizinho
        fora = ~zona
        d_fora = np.abs(pm(nc.astype(float)) - pm(new)).max(-1)[fora]
        res[str(k)] = dict(icone=str(novo_p.relative_to(M.OUT)), zona_pegou_px=int(zona.sum()),
                           pegou_opaco_identico=bool((nc[zona & (ap >= 0.999)] == cut[zona & (ap >= 0.999)]).all()),
                           px_mantidos_do_cut_aprovado=int((~troca).sum()), px_trocados=int(troca.sum()),
                           alfa_pegou_fora_de_0_1_antes_do_corte=int((((Ac - A) / np.maximum(1 - A, 1e-3) < -0.02) | ((Ac - A) / np.maximum(1 - A, 1e-3) > 1.02))[zona & transl].sum()),
                           modelo_reconstroi_cut_aprovado=dict(p99=round(float(np.percentile(err_ident, 99)), 2), max=round(float(err_ident.max()), 2)), px_sem_pegou_na_zona=int(sem_pegou.sum()),
                           fora_da_zona_vs_icone_novo=dict(p99=round(float(np.percentile(d_fora, 99)), 1), max=round(float(d_fora.max()), 1)),
                           costura_borda_da_zona_max_salto=round(float(np.abs(np.diff(pm(nc.astype(float))[..., 3], axis=0))[borda[:-1]].max()), 1),
                           erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                           cores=int(len(np.unique(nc.reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
