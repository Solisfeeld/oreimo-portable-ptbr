#!/usr/bin/env python3
"""PODRE (ORN149) — CANDIDATA (01/12, pedido do Mike): borda vermelha das letras proporcionalmente mais grossa que a do EN (ROTTEN) →
AUMENTAR O PREENCHIMENTO BRANCO das letras (não diminuir a borda externa) sobre a arte aprovada editada pelo Mike.
Medida (região das letras, sem a caveira): vermelho por distância à borda do branco — EN 0,66 / 0,71 / 0,47 / 0,32; PT 0,61 / 0,93 / 0,86 / 0,61
(≈ 2 px a mais de vermelho forte). Correção: dilatação SUAVE da brancura (min(G, B) × α) em 4× de resolução com disco de raio δ = 1,5 px,
reduzida de volta (preserva antisserrilhado e a textura "gasta"); vãos estreitos (meia-largura ≤ δ + 1: furos da textura, contra-formas
P/O/D/R, espaço entre letras) protegidos; caveira e figura fora da região. δ = 2 unia letras (descartado); δ = 1 ficava aquém.
Derivados pelo método de 18/11 (podre_derivados_alfa_letras): pequeno 64×48 = redução 48×48 LANCZOS pré-mult. só nos px que mudaram;
cut-in = ornamento (requantizado) acima do "Pegou!": só nos px que mudaram e em que o cut-in corresponde ao ícone, nunca em y ≥ 76; paletas existentes + vagas por ganho. Aprovados intactos.
Saída: candidatas/d2/records/podre_preenchimento_01dez/{ORN149_ornament_v2, ORN149_main_v2, CUT_ORN149_v2}.png + medidas.json"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_alfa_letras as PD  # noqa: E402

IF = Path(__file__).resolve().parents[1]; R = IF / "candidatas/d2/records"; OUT = R / "podre_preenchimento_01dez"
CUT = IF.parents[1] / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2/CUT_ORN149.png"
DELTA = 1.5


def regiao():
    reg = np.zeros((128, 128), bool); reg[0:72, 52:128] = True; sk = np.zeros_like(reg); sk[36:64, 52:82] = True
    return reg & ~sk


def preencher(a0, d=DELTA, S=4):
    Z = regiao(); Zs = ndi.gaussian_filter(Z.astype(float), 1.0)
    w = np.clip(np.minimum(a0[..., 1], a0[..., 2]) / 255, 0, 1) * (a0[..., 3] / 255)
    W0 = w >= 0.5; dnw = ndi.distance_transform_edt(~W0); meia = ndi.grey_dilation(np.where(~W0, dnw, 0), footprint=np.ones((5, 5)))
    ws = np.array(Image.fromarray((w * 255).astype(np.uint8)).resize((128 * S, 128 * S), Image.BICUBIC)).astype(float) / 255
    r = int(round(d * S)); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    wd = ndi.grey_dilation(ws, footprint=(xx ** 2 + yy ** 2) <= r * r)
    wd = np.array(Image.fromarray((wd * 255).clip(0, 255).astype(np.uint8)).resize((128, 128), Image.BOX)).astype(float) / 255
    prot = np.clip((d + 1.0 - meia) / 1.0, 0, 1) * (~W0)
    wn = np.maximum(w, w + (wd - w) * Zs * (1 - prot))
    k = np.where(w < 1, (wn - w) / np.maximum(1 - w, 1e-3), 0)[..., None]
    a = a0.copy(); a[..., :3] = a0[..., :3] + (255 - a0[..., :3]) * k; a[..., 3] = np.maximum(a0[..., 3], wn * 255)
    return a.round().clip(0, 255).astype(np.uint8)


def p8_parcial(novo, velho):
    """Quantiza só os px que mudaram na paleta dos que não mudaram + vagas por ganho (como 18/11)."""
    mud = (novo.astype(int) != velho.astype(int)).any(-1)
    fixas = np.unique(velho[~mud].reshape(-1, 4), axis=0)
    q, err, usadas = PD.paleta_gulosa(fixas, novo[mud], 256 - len(fixas))
    out = velho.copy(); out[mud] = q; out[out[..., 3] == 0] = (221, 0, 0, 0)
    return out, mud, err, usadas


def main():
    OUT.mkdir(exist_ok=True); res = {}
    orn0 = PD.rgba(R / "ORN149_ornament.png"); main0 = PD.rgba(R / "ORN149_main.png"); cut0 = PD.rgba(CUT)
    orn_bruto = preencher(orn0.astype(float))
    orn1, mud, err, us = p8_parcial(orn_bruto, orn0)
    res["ornament"] = dict(delta_px=DELTA, px_alterados=int(mud.sum()), erro_pre_mult_max=round(float(err.max()), 1), vagas=int(us), cores=len(np.unique(orn1.reshape(-1, 4), axis=0)))
    # pequeno
    pa = np.array(Image.fromarray(orn0).convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    pn_im = Image.fromarray(orn1).convert("RGBa").resize((48, 48), Image.LANCZOS)
    pn = np.array(pn_im).astype(float); can = Image.new("RGBa", (64, 48), (0, 0, 0, 0)); can.paste(pn_im, (0, 0)); an = np.array(can.convert("RGBA"))
    pa64 = np.zeros((48, 64, 4)); pa64[:, :48] = pa; pn64 = np.zeros((48, 64, 4)); pn64[:, :48] = pn
    m2 = np.abs(pn64 - pa64).max(-1) > 1
    fixas = np.unique(main0[~m2].reshape(-1, 4), axis=0); q, err2, us2 = PD.paleta_gulosa(fixas, an[m2], 256 - len(fixas))
    main1 = main0.copy(); main1[m2] = q; main1[main1[..., 3] == 0] = (221, 0, 0, 0)
    res["main"] = dict(px_alterados=int(m2.sum()), erro_pre_mult_max=round(float(err2.max()), 1), cores=len(np.unique(main1.reshape(-1, 4), axis=0)))
    # cut-in (ornamento 1:1 acima do Pegou!)
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
    m3 = (vis(orn1) != vis(orn0)).any(-1)
    corresp = np.abs(PD.pre(cut0) - PD.pre(orn0)).max(-1) <= 24          # o cut-in ali é o ícone (requantizado), não o "Pegou!"
    m3 &= corresp; m3[76:] = False                                        # "Pegou!" e seu contorno (y ≥ 76) intocados
    fixas = np.unique(cut0[~m3].reshape(-1, 4), axis=0); q, err3, us3 = PD.paleta_gulosa(fixas, orn1[m3], 256 - len(fixas))
    cut1 = cut0.copy(); cut1[m3] = q; cut1[cut1[..., 3] == 0] = (221, 0, 0, 0)
    res["cutin"] = dict(px_alterados=int(m3.sum()), erro_pre_mult_max=round(float(err3.max()), 1), cores=len(np.unique(cut1.reshape(-1, 4), axis=0)),
                        pegou_intacto=bool((cut1[76:] == cut0[76:]).all()))
    for nome, im in (("ORN149_ornament_v2", orn1), ("ORN149_main_v2", main1), ("CUT_ORN149_v2", cut1)):
        p = OUT / f"{nome}.png"; assert not p.exists(), p; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
