#!/usr/bin/env python3
"""PODRE (ORN149) — CANDIDATA v3 (01/12, pedido do Mike): borda vermelha das letras proporcionalmente mais grossa que a do EN (ROTTEN) →
AUMENTAR O PREENCHIMENTO BRANCO das letras (não diminuir a borda externa) sobre a arte aprovada editada pelo Mike.
Medida (letras, sem a caveira; brancura w = min(G, B) × α): o TRAÇO do PT já é o do EN (2 × mediana da distância no eixo = 4,0 px nos dois);
a diferença está na TRANSIÇÃO branco→vermelho, mais larga e rosada no PT: px com 0,15 < w < 0,85 por px de contorno = EN 0,89, PT 1,38.
Correção: curva de brancura w' = max(w, (w − T0)/(T1 − T0)) com T0 = 0,25, T1 = 0,65 — a metade interna da transição vira branco
(preenchimento cresce), w < T0 (vermelho, contra-formas P/O/D/R, vãos entre letras, textura "gasta") fica como está, e a borda externa não
encolhe; RGB clareado na mesma proporção, α nunca diminui. Região rígida: y < 72, x ≥ 50, sem a caveira [42:64, 58:86] (o O termina em y 41).
Rascunho v2 (_RASCUNHO_podre_preenchimento_v2_dilatacao_01dez.py; saída em _RASCUNHO_v2_dilatacao/): dilatação de 1,5 px — engrossava o traço
(4,0 → 6,3 px), unia as letras (5 → 1 componente) e tocava 78 px junto à caveira; 0,3/0,6 e 0,2/0,7 testadas (transição 0,84 e 0,98).
Derivados pelo método de 18/11 (podre_derivados_alfa_letras): pequeno 64×48 = redução 48×48 LANCZOS pré-mult. só nos px que mudaram;
cut-in = ornamento (requantizado) acima do "Pegou!": só nos px que mudaram e em que o cut-in corresponde ao ícone, nunca em y ≥ 76; paletas existentes + vagas por ganho. Aprovados intactos.
Saída: candidatas/d2/records/podre_preenchimento_01dez/{ORN149_ornament_v3, ORN149_main_v3, CUT_ORN149_v3}.png + medidas.json"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_alfa_letras as PD  # noqa: E402

IF = Path(__file__).resolve().parents[1]; R = IF / "candidatas/d2/records"; OUT = R / "podre_preenchimento_01dez"
CUT = IF.parents[1] / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2/CUT_ORN149.png"
T0, T1 = 0.25, 0.65


def regiao():
    reg = np.zeros((128, 128), bool); reg[0:72, 50:128] = True; reg[42:64, 58:86] = False
    return reg


def preencher(a0, t0=T0, t1=T1):
    Z = regiao(); w = np.clip(np.minimum(a0[..., 1], a0[..., 2]) / 255, 0, 1) * (a0[..., 3] / 255)
    wn = np.where(Z, np.maximum(w, np.clip((w - t0) / (t1 - t0), 0, 1)), w)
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
    res["ornament"] = dict(curva=[T0, T1], px_alterados=int(mud.sum()), erro_pre_mult_max=round(float(err.max()), 1), vagas=int(us), cores=len(np.unique(orn1.reshape(-1, 4), axis=0)))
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
    for nome, im in (("ORN149_ornament_v3", orn1), ("ORN149_main_v3", main1), ("CUT_ORN149_v3", cut1)):
        p = OUT / f"{nome}.png"; assert not p.exists(), p; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
