#!/usr/bin/env python3
"""ORN149 PODRE — ACABAMENTO FINAL: R mais alto + polimento do contorno das letras (02/12, pedido do Mike).
Base OBRIGATÓRIA: candidatas/d2/records/podre_P_polimento_02dez/ORN149_ornament_polimento.png (fundo, vórtice, brilho, personagem, cabelo,
caveira intocados; fora da região editada a saída COPIA a base; dentro dela, só cores da paleta da base).
  1. R (anexo 17, referencias_mike/ORN149_ref_R_subir_anexo17_02dez.png, registrado pelo personagem: escala 5,985, origem (10,5; 8,0), erro
     0,5): o R do anexo está (−1,83; +1,08) px em relação às demais letras (viés comum de −0,5/+0,17 descontado). Aplicado em 1/8 px
     sobre a forma em 8× (deslocamento exato da máscara binária, sem reamostrar): (−1,875; +1,125). Desenho e rabinho intactos.
     Folgas mínimas (8×): D–R 1,74 → 2,18; R–E 3,37 → 2,82 (O–D = 2,34); P, O, D, E não se movem.
  2. Polimento: contorno de cada letra alisado em 8× (gaussiana σ = 1,5 sub-px ≈ 0,19 px, isolinha 0,5) — tira os microdegraus da
     isolinha bicúbica sem apagar irregularidades ≥ 0,5 px; depois UMA redução por área para 128.
  3. Borda vermelha e cabinhos: mesmo cálculo da versão aprovada (borda do ROTTEN; cabinhos R/T/T/N em rampa), sobre as letras finais.
Saída: candidatas/d2/records/podre_R_final_02dez/
  build/venv/bin/python podre_R_final_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_P_polimento_02dez as PP  # noqa: E402

LC, M, RC, FD, BE = PP.LC, PP.M, PP.RC, PP.FD, PP.BE
IF = M.IF; OUT = M.C / "podre_R_final_02dez"; BASE = M.C / "podre_P_polimento_02dez/ORN149_ornament_polimento.png"
K = PP.K; DESLOC_R8 = (-15, 9)                        # em sub-px 8× = (−1,875; +1,125) px
SIGMA8 = 1.5


def alisa(m8):
    return ndi.gaussian_filter(m8.astype(np.float32), SIGMA8) >= 0.5


def main():
    base = np.array(Image.open(BASE).convert("RGBA"))
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, _ = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    pecas_a = {k: PP.desce(m) for k, m in m8a.items()}                                # = versão aprovada (polimento)
    x_a, _, _ = LC.compoe(bg, pers, cranH, pecas_a, en, info, extra=PP.cabinhos_rampa(h_en, letras_en, pecas_a))
    OUT.mkdir(exist_ok=False)
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], DESLOC_R8[0], 0), DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(alisa(m)) for k, m in m8.items()}
    pecas = {k: PP.desce(m) for k, m in m8.items()}
    cab = PP.cabinhos_rampa(h_en, letras_en, pecas)
    x1, h1, cl1 = LC.compoe(bg, pers, cranH, pecas, en, info, extra=cab)
    novo = RC.de_pm(x1); velho = RC.de_pm(x_a)
    regiao = ndi.binary_dilation(np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0, iterations=1)
    pal = np.unique(base.reshape(-1, 4), axis=0); qn, err = LC.para_paleta(novo[regiao], pal)
    o = base.copy(); o[regiao] = qn
    hv = h1 * (1 - cl1); pmf = LC.pmf
    camadas = {"ORN149_ornament_final.png": o,
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl1[..., None], cl1[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "cabinhos_isolados.png": RC.de_pm(np.concatenate([FD.VERM * (cab * (1 - cl1))[..., None], (cab * (1 - cl1))[..., None] * 255], -1)),
               "regiao_editada.png": (np.dstack([regiao] * 3 + [np.ones_like(regiao)]) * 255).astype(np.uint8)}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    gap8 = lambda a_, b_: round(float(ndi.distance_transform_edt(~m8[a_])[m8[b_]].min()) / K, 2)
    fora = ~regiao
    res = dict(base=str(BASE.relative_to(IF)), desloc_R_px=[DESLOC_R8[0] / K, DESLOC_R8[1] / K], sigma_px=round(SIGMA8 / K, 3),
               folgas_8x=dict(P_O=gap8("P", "O"), O_D=gap8("O", "D"), D_R=gap8("D", "R"), R_E=gap8("R", "E")),
               area_letras={k: [round(float(pecas_a[k].sum()), 1), round(float(pecas[k].sum()), 1)] for k in pecas},
               cobertura_max_mudanca_sem_R={k: round(float(np.abs(pecas[k] - pecas_a[k]).max()), 3) for k in "PODE"},
               px_editados=int(regiao.sum()), fora_da_regiao_identico=bool((o[fora] == base[fora]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum()), EN=int((en[..., 3] == 0).sum())),
               personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_final.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
