#!/usr/bin/env python3
"""ORN149 PODRE — perna direita do R mais curta (02/12, pedido do Mike; anexo 18).
Bases (as duas candidatas da limpeza da fumaça, candidatas/d2/records/podre_fumaca_DR_02dez/):
  ORN149_ornament_micro_fumaca.png     → ORN149_ornament_micro_fumaca_perna.png
  ORN149_ornament_micro_PO_fumaca.png  → ORN149_ornament_micro_PO_fumaca_perna.png
Fora da região editada a saída COPIA a base; dentro, só cores da paleta da base.

Anexo 18 (referencias_mike/ORN149_ref_R_perna_anexo18_02dez.png), registrado pelo D e pelo topo do R/E: escala 5,99, origem (18,25; 80,75),
erro 0,2. Medido no anexo (coordenadas de centro de px do ícone):
  borda esquerda da perna 97,9 (y 51) → 96,25 (y 56,5); borda direita 100,95 (y 51) → 99,8 (y 56,5);
  fundo em "V": ponta em (98,6; 57,95) — antes (98,2; 58,6): ~0,65 px mais curta, base um pouco mais larga (96,3–99,8 × 96,7–99,2).
Reconstrução: só abaixo de y 51,5 e à direita de x 95,8 (a perna), polígono suave em 8× com essas medidas (bordas em reta, sem os degraus
do Paint), ponta preservada; o resto do R e as demais letras ficam idênticos. Borda vermelha, cabinhos e fundo pelo mesmo cálculo das
bases; onde a perna antiga sai aparece o próprio fundo (traços do vórtice), sem resíduo.
Saída: candidatas/d2/records/podre_R_perna_02dez/
  build/venv/bin/python podre_R_perna_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fumaca_DR_02dez as FDR  # noqa: E402

MA, RF, PP = FDR.MA, FDR.RF, FDR.PP; LC, M, RC, FD, BE = PP.LC, PP.M, PP.RC, PP.FD, PP.BE
IF = M.IF; OUT = M.C / "podre_R_perna_02dez"; BASES = M.C / "podre_fumaca_DR_02dez"; K = PP.K
CORTE_Y, CORTE_X = 51.5, 95.8
PERNA = [(97.69, 51.5), (97.3, 52.5), (96.95, 53.5), (96.65, 54.5), (96.45, 55.5), (96.27, 56.4),   # borda esquerda (desce)
         (97.2, 57.3), (98.0, 57.8), (98.6, 57.95),                                                    # ponta
         (99.2, 57.55), (99.65, 57.0), (99.8, 56.5),                                                   # sobe pela direita
         (100.0, 55.5), (100.2, 54.5), (100.4, 53.5), (100.6, 52.5), (100.75, 51.5)]


def nova_perna(R8):
    Y8, X8 = np.mgrid[0:128 * K, 0:128 * K]; cy = (Y8 + 0.5) / K - 0.5; cx = (X8 + 0.5) / K - 0.5
    zona = (cy >= CORTE_Y) & (cx >= CORTE_X) & (cx <= 102.0) & (cy <= 60.0)
    pts = np.array([[(x + 0.5) * K - 0.5, (y + 0.5) * K - 0.5] for x, y in PERNA], np.float32)
    pol = np.zeros(R8.shape, np.uint8); cv2.fillPoly(pol, [np.round(pts * 16).astype(np.int32)], 1, lineType=cv2.LINE_8, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), 1.0) >= 0.5                       # cantos do polígono sem quina de 8×
    m = np.where(zona, pol, R8)
    emenda = (np.abs(cy - CORTE_Y) <= 1.0) & (cx >= CORTE_X) & (cx <= 102.0)            # emenda com a perna de cima sem degrau
    fech = ndi.binary_closing(np.pad(m, 4), structure=np.ones((3, 3)), iterations=2)[4:-4, 4:-4]
    return np.where(emenda, fech, m)


def main():
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, _ = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], RF.DESLOC_R8[0], 0), RF.DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(RF.alisa(m)) for k, m in m8.items()}
    m8B = dict(m8); m8B["O"] = np.roll(np.roll(m8["O"], MA.DESLOC_O8[0], 0), MA.DESLOC_O8[1], 1)
    OUT.mkdir(exist_ok=False); res = {}
    proibido = ndi.binary_dilation(pers | cranH, iterations=1)
    for tag, mm in (("micro", m8), ("micro_PO", m8B)):
        base = np.array(Image.open(BASES / f"ORN149_ornament_{tag}_fumaca.png").convert("RGBA"))
        def compor(mx):
            pecas = {k: PP.desce(m) for k, m in mx.items()}
            bg2, _ = MA.suaviza_traços(bg, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
            cab = PP.cabinhos_rampa(h_en, letras_en, pecas)
            h, z, cab_l = FDR.h_composta(pecas, en, info, cab, FDR.cabinho_T(h_en, letras_en, pecas))
            return FDR.compoe2(bg2, pers, cranH, pecas, h), pecas
        (x0, _, _), _ = compor(mm)                                                                     # = base
        mn = dict(mm); mn["R"] = nova_perna(mm["R"])
        (x1, h1, cl1), pecas = compor(mn)
        novo = RC.de_pm(x1); velho = RC.de_pm(x0)
        regiao = ndi.binary_dilation(np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0, iterations=1)
        pal = np.unique(base.reshape(-1, 4), axis=0); qn, err = LC.para_paleta(novo[regiao], pal)
        o = base.copy(); o[regiao] = qn; alt = (o != base).any(-1)
        hv = h1 * (1 - cl1)
        mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
        camadas = {f"ORN149_ornament_{tag}_fumaca_perna.png": o,
                   f"lettering_{tag}_perna.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl1[..., None], cl1[..., None] * 255], -1)),
                   f"contorno_fumaca_{tag}_perna.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
                   f"px_alterados_{tag}_perna.png": mapa}
        for nome, im in camadas.items():
            p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
        p = OUT / f"R_8x_{tag}.png"; Image.fromarray((mn["R"] * 255).astype(np.uint8)).save(p); p.chmod(0o444)
        ys, xs = np.where(alt); fora = ~regiao
        outras_iguais = all(np.array_equal(mn[k], mm[k]) for k in mm if k != "R")
        R_acima_igual = bool(np.array_equal(mn["R"][: int(CORTE_Y * K) - 8], mm["R"][: int(CORTE_Y * K) - 8]))
        res[tag] = dict(base=f"podre_fumaca_DR_02dez/ORN149_ornament_{tag}_fumaca.png", dimensoes=list(o.shape[:2]),
                        px_alterados=int(alt.sum()), caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
                        outras_letras_identicas=bool(outras_iguais), R_acima_da_perna_identico=R_acima_igual,
                        area_R=[round(float(PP.desce(mm["R"]).sum()), 1), round(float(pecas["R"].sum()), 1)],
                        fora_da_regiao_identico=bool((o[fora] == base[fora]).all()),
                        erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                        transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum())),
                        personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
                        cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / f"ORN149_ornament_{tag}_fumaca_perna.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
