#!/usr/bin/env python3
"""et_bg D1 / et_bg D2 / et_bg2 D2 — AJUSTE FINAL DA SOMBRA (30/11, pedido do Mike depois de aprovar o acabamento por vizinhança).

Base: as candidatas `*_acabamentoEN_halo_30nov.png` (núcleo, antisserrilhado, glifos e fundo ficam como estão).
Só a SOMBRA PROJETADA muda.

Medida no EN (placa rosa do et_bg do D2 = referência única dos três recursos, pedido do Mike; fundo de cada linha = moda da placa sem
texto, x 386–403, para não contaminar com a tinta):
* direção/deslocamento: (+1,+1) de cada pixel de tinta; extensão 1 px (fora do anel de 1 px quase não há creme: 25 px na frase toda,
  sem padrão de deslocamento);
* opacidade: creme cheio (alfa ≈ 1) em 80 % das posições (+1,+1) livres; nas demais, o antisserrilhado da fonte inglesa cobre a sombra;
* cor por linha (mediana das posições (+1,+1) livres no EN): 166 (248,217,217), 167 (248,212,218), 168–170 (250,229,224),
  171 (250,237,227), 172 (250,229,224); linhas sem amostra → (250,229,224).
* a sombra fica ATRÁS da letra: posição (+1,+1) que cai sobre o núcleo não muda.

Na candidata halo, as posições (+1,+1) tinham recebido a média de creme/escuro da classe de vizinhança (creme fraco, e escurecimento na
linha logo abaixo das letras). Aqui essas posições — e só elas — recebem a cor da sombra do EN. Região alterada ⊂ anel de 1 px anterior;
nenhum pixel novo além dele. Paleta: cores fora da região exatas; vagas → tons da sombra; sem requantização global.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etbg_acabamento_halo_30nov as H  # noqa: E402

C = H.C
SAIDA = {"D1 et_bg": C / "d1/et_bg_acabamentoEN_halo_sombra_30nov.png", "D2 et_bg": C / "d2/et_bg_acabamentoEN_halo_sombra_30nov.png",
         "D2 et_bg2": C / "d2/et_bg2_acabamentoEN_halo_sombra_30nov.png"}
PADRAO = np.array([250.0, 229.0, 224.0])


def medir_sombra_en():
    en = np.array(Image.open(H.V4.EN_D2_ETBG).convert("RGB")).astype(float); L = H.lum(en)
    bg = np.zeros_like(en)
    for y in range(160, 176):
        u, c = np.unique(en[y, 386:404].astype(int), axis=0, return_counts=True); bg[y, :] = u[c.argmax()]
    ok = np.zeros(L.shape, bool); ok[163:174, 79:386] = True; dl = np.where(ok, L - H.lum(bg), 0)
    tinta = ok & (dl < -45)
    livre = H.desloca(tinta, 1, 1) & ~tinta & ok & (dl > -12)
    cor = {}
    for y in range(160, 180):
        m = livre.copy(); m[:y] = False; m[y + 1:] = False
        cor[y] = np.median(en[m], 0) if m.sum() >= 5 else PADRAO
    est = {"posicoes_(+1,+1)_livres": int(livre.sum()), "fracao_creme": round(float(((dl > 8) & livre).sum() / livre.sum()), 2),
           "dl_p25_50_75": np.percentile(dl[livre], [25, 50, 75]).round().tolist(),
           "cor_por_linha": {y: cor[y].round().astype(int).tolist() for y in range(164, 175)}}
    return cor, est


def main():
    cor, est = medir_sombra_en(); tudo = {"EN_D2_et_bg_sombra": est}
    for nome, (pre_p, _, fbase) in H.BASES.items():
        cand_p = H.SAIDA[nome]; cand = np.array(Image.open(cand_p).convert("RGBA")).astype(float)
        _, fb, nuc, pos, _ = fbase(); nuc = nuc.astype(bool)
        sombra = H.desloca(nuc, 1, 1) & ~nuc                                 # (+1,+1), atrás da letra
        anel = (H.grau(nuc) > 0) & ~nuc; assert not (sombra & ~anel).any()   # dentro do anel anterior
        novo = cand.copy()
        for y, x in np.argwhere(sombra): novo[y, x, :3] = cor[y]
        out, vagas, err = H.paleta(cand, novo, sombra)
        mud = (out != cand).any(-1); fora = int((mud & ~sombra).sum()); assert fora == 0
        assert len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
        pre = np.array(Image.open(pre_p).convert("RGBA")).astype(float)
        fora_pre = int(((out != pre).any(-1) & ~(nuc | anel)).sum()); assert fora_pre == 0
        med = {"px_sombra": int(sombra.sum()), "px_mudados_vs_halo": int(mud.sum()), "px_mudados_fora_da_sombra_vs_halo": fora,
               "px_mudados_fora_do_nucleo+anel_vs_anterior_V3": fora_pre, "vagas_livres": vagas,
               "cores_total": int(len(np.unique(out.reshape(-1, 4), axis=0))),
               "erro_paleta_rgb_medio_p95_max": [round(float(err.mean()), 1), round(float(np.percentile(err, 95)), 1), round(float(err.max()), 1)]}
        s = SAIDA[nome]; assert not s.exists(), s
        Image.fromarray(out.astype(np.uint8), "RGBA").save(s); s.chmod(0o444)
        tudo[nome] = med; print(nome, s.name, json.dumps(med, ensure_ascii=False))
    j = C / "medidas_etbg_acabamentoEN_halo_sombra_30nov.json"; assert not j.exists()
    j.write_text(json.dumps(tudo, ensure_ascii=False, indent=1, default=str), encoding="utf-8"); j.chmod(0o444)
    print(json.dumps(est, ensure_ascii=False))


if __name__ == "__main__":
    main()
