#!/usr/bin/env python3
"""et_bg D1 / et_bg D2 / et_bg2 D2 — REFINAMENTO FINAL: antisserrilhado à direita das pontas dos traços (30/11, autorizado pelo Mike).

Base: candidatas `*_acabamentoEN_halo_sombra_30nov.png` (glifos, núcleo, sombra, halo restante e fundo ficam como estão).

Posições corrigidas (e só elas): pixel logo À DIREITA de um pixel do traço, (+1,0), que NÃO é sombra (+1,+1) de outro pixel do traço,
NÃO fica logo abaixo de outro pixel do traço (0,+1) e NÃO é núcleo = a "ponta" lateral dos traços. Ficam de fora os vãos de 1 px entre
duas letras (pixel com traço dos dois lados), para não grudar as letras.

Medida no EN (placa rosa do et_bg do D2, mesma referência e mesmo fundo por linha usados na sombra): nessas posições o EN não tem
creme — é meio-tom misto (~35 % escuro, ~35 % creme, resto neutro); mediana da cobertura de tinta = valor usado (a tinta é a do
acabamento halo). A candidata halo_sombra tinha ali creme claro (+10), herdado da média por classe do halo.
Novo pixel = fundo da placa (o próprio pixel da versão anterior à V3) misturado à tinta do EN com essa cobertura.
Paleta: cores fora das posições exatas; sem requantização global.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etbg_acabamento_halo_30nov as H  # noqa: E402
import etbg_sombra_en_30nov as S  # noqa: E402

C = H.C; D = H.desloca
SAIDA = {"D1 et_bg": C / "d1/et_bg_acabamentoEN_halo_sombra_aa_30nov.png", "D2 et_bg": C / "d2/et_bg_acabamentoEN_halo_sombra_aa_30nov.png",
         "D2 et_bg2": C / "d2/et_bg2_acabamentoEN_halo_sombra_aa_30nov.png"}
TINTA = np.array([88.0, 86.0, 90.0])                                     # tinta do EN usada no acabamento halo


def posicoes(nuc):
    p = D(nuc, 1, 0) & ~nuc & ~D(nuc, 1, 1) & ~D(nuc, 0, 1)
    vao = p & D(nuc, -1, 0)                                              # traço também à direita → vão de 1 px entre letras
    return p & ~vao, int((p & vao).sum())


def medir_en():
    en = np.array(Image.open(H.V4.EN_D2_ETBG).convert("RGB")).astype(float); L = H.lum(en)
    bg = np.zeros_like(en)
    for y in range(160, 176):
        u, c = np.unique(en[y, 386:404].astype(int), axis=0, return_counts=True); bg[y, :] = u[c.argmax()]
    ok = np.zeros(L.shape, bool); ok[163:175, 79:386] = True; Lb = H.lum(bg); dl = np.where(ok, L - Lb, 0)
    tinta = ok & (dl < -45); p, _ = posicoes(tinta); p &= ok
    a = np.clip(-dl[p] / np.maximum(Lb[p] - H.lum(TINTA[None])[0], 1), -1, 1)
    est = {"n": int(p.sum()), "dl_mediana": round(float(np.median(dl[p])), 1), "dl_p25_75": np.percentile(dl[p], [25, 75]).round().tolist(),
           "fracao_creme(>+8)": round(float(((dl > 8) & p).sum() / p.sum()), 2), "fracao_escuro(<-12)": round(float(((dl < -12) & p).sum() / p.sum()), 2),
           "cobertura_tinta_mediana": round(float(np.median(a)), 3)}
    return max(float(np.median(a)), 0.0), est


def main():
    a, est = medir_en(); tudo = {"EN_D2_et_bg_direita_das_pontas": est}
    for nome, (pre_p, _, fbase) in H.BASES.items():
        cand = np.array(Image.open(S.SAIDA[nome]).convert("RGBA")).astype(float)
        pre = np.array(Image.open(pre_p).convert("RGBA")).astype(float)
        _, fb, nuc, pos, _ = fbase(); nuc = nuc.astype(bool)
        p, n_vao = posicoes(nuc)
        assert not (p & (D(nuc, 1, 1) & ~nuc)).any()                     # nenhuma posição de sombra
        novo = cand.copy()
        novo[p, :3] = pre[p, :3] + a * (TINTA - pre[p, :3])
        out, vagas, err = H.paleta(cand, novo, p)
        mud = (out != cand).any(-1); assert int((mud & ~p).sum()) == 0
        reg = nuc | (H.grau(nuc) > 0); fora_pre = int(((out != pre).any(-1) & ~reg).sum()); assert fora_pre == 0
        assert (out[..., 3] == pre[..., 3]).all() and len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
        Lc = H.lum(cand[p][:, :3]) - H.lum(pre[p][:, :3]); Lo = H.lum(out[p][:, :3]) - H.lum(pre[p][:, :3])
        med = {"posicoes": int(p.sum()), "vaos_entre_letras_preservados": n_vao, "px_mudados_vs_halo_sombra": int(mud.sum()),
               "px_mudados_fora_das_posicoes": 0, "px_mudados_fora_de_letra+anel_vs_anterior_V3": fora_pre, "vagas_livres": vagas,
               "dL_antes_mediana": round(float(np.median(Lc)), 1), "dL_depois_mediana": round(float(np.median(Lo)), 1),
               "erro_paleta_rgb_medio_p95_max": [round(float(err.mean()), 1), round(float(np.percentile(err, 95)), 1), round(float(err.max()), 1)]}
        s = SAIDA[nome]; assert not s.exists(), s
        Image.fromarray(out.astype(np.uint8), "RGBA").save(s); s.chmod(0o444)
        tudo[nome] = med; print(nome, s.name, json.dumps(med, ensure_ascii=False))
    j = C / "medidas_etbg_acabamentoEN_halo_sombra_aa_30nov.json"; assert not j.exists()
    j.write_text(json.dumps(tudo, ensure_ascii=False, indent=1), encoding="utf-8"); j.chmod(0o444)
    print("cobertura usada", round(a, 3), json.dumps(est, ensure_ascii=False))


if __name__ == "__main__":
    main()
