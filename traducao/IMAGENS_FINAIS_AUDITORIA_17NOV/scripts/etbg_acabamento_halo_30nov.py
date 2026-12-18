#!/usr/bin/env python3
"""et_bg D1 / et_bg D2 / et_bg2 D2 — acabamento do lettering por VIZINHANÇA (tentativa única de 30/11, nova orientação do Mike).

Base obrigatória: as versões ANTERIORES à V3 (D1 aprovado de 20/11; D2 et_bg candidata de 29/11; D2 et_bg2 tipografia de 20/11).
Nada das séries V3/V4 é usado (só as funções de geometria/fundo limpo de etbg_acabamento_en_29nov, que reproduzem a base de 20/11).

Método (não copia a distribuição interna da fonte inglesa):
1. Mede no EN (mesmo recurso do D2; o D1 usa o EN do D2, pois o EN do D1 tem a faixa escura atrás do texto):
   * "esqueleto" do EN = pixels com cobertura de tinta >= 0,5 (fora do coração);
   * cor da tinta cheia (cobertura >= 0,95) e cor do creme forte (anel, +40 sobre o fundo);
   * cobertura mediana do núcleo por GRAU do pixel (nº de vizinhos de traço): pontas, traço corrido, cruzamentos;
   * anel de 1 px em volta dos traços: coberturas MÉDIAS de creme e de tinta por classe de vizinhança (traço em cima-esquerda / em cima /
     à esquerda + nº de traços nas outras direções) → creme à direita/abaixo-direita, antisserrilhado leve, nada onde o EN não tem nada.
2. Aplica nos glifos de 20/11 (máscara de núcleo idêntica) por MISTURA (não por soma de diferenças, que clareava a parte de baixo das
   letras no degradê e estourava o creme em branco — 1º teste, registrado): núcleo = tinta do EN × fundo com a cobertura do grau
   (mínimo 0,8 → haste contínua); anel = fundo + creme e tinta do EN nas coberturas médias da classe. Sem desfoque, sem opacidade uniforme.
3. Região alterável = núcleo + anel de 1 px (autorizado pelo Mike em 30/11). Fora dela: zero pixels alterados (verificado).
4. Paleta: as cores usadas fora da região ficam exatas; as vagas que sobram (cores usadas só dentro da região) recebem os tons novos
   mais necessários (k-médias); cada pixel da região vai para a cor mais próxima. Sem requantização global; <= 256 cores.

Uso: --teste  → só "ore no imouto" do et_bg do D2 (IF/candidatas/d2/et_bg_halo_TESTE_ore_no_imouto_30nov.png)
     (sem opção) → os três recursos (…_acabamentoEN_halo_30nov.png). Nada é sobrescrito (aborta se o arquivo existir).
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etbg_acabamento_en_29nov as V3  # noqa: E402  (só compor() e as bases limpas de 20/11)
import etbg_acabamento_en_v4_30nov as V4  # noqa: E402  (só caminhos, fundo_local e lum)
import d1_extras_lettering as D1  # noqa: E402

IF = Path(__file__).resolve().parents[1]; C = IF / "candidatas"
lum = V4.lum
BASES = {"D1 et_bg": (C / "d1/et_bg.gim.gz.png", V4.EN_D2_ETBG, V3.base_d1),
         "D2 et_bg": (C / "d2/et_bg_D2_padrao20nov_29nov.png", V4.EN_D2_ETBG, V3.base_d2_etbg),
         "D2 et_bg2": (C / "d2/et_bg2.gim.gz.png", V4.EN_D2_ETBG2, V3.base_d2_etbg2)}
SAIDA = {"D1 et_bg": C / "d1/et_bg_acabamentoEN_halo_30nov.png", "D2 et_bg": C / "d2/et_bg_acabamentoEN_halo_30nov.png",
         "D2 et_bg2": C / "d2/et_bg2_acabamentoEN_halo_30nov.png"}
TESTE = C / "d2/et_bg_halo_TESTE_ore_no_imouto_mistura_30nov.png"   # o 1º teste (modelo aditivo) fica como registro
VIZ = [(dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy]


def desloca(m, dx, dy):
    """m deslocada: resultado[y, x] = m[y - dy, x - dx] (sem dar a volta na borda)"""
    r = np.zeros_like(m); H, W = m.shape
    r[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = m[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]
    return r


def grau(sk): return sum(desloca(sk, dx, dy).astype(int) for dx, dy in VIZ)


def classe_anel(sk):
    """classe de cada pixel pela posição dos traços vizinhos: UL (traço em y-1,x-1), U (y-1), L (x-1), outros (0/1/2+)"""
    ul, u, l_ = desloca(sk, 1, 1), desloca(sk, 0, 1), desloca(sk, 1, 0)
    outros = desloca(sk, -1, -1).astype(int) + desloca(sk, 0, -1) + desloca(sk, -1, 0) + desloca(sk, -1, 1) + desloca(sk, 1, -1)
    return ul.astype(int) * 4 + u.astype(int) * 2 + l_.astype(int), np.minimum(outros, 2)


def medir_en(en_p):
    en = np.array(Image.open(en_p).convert("RGB")).astype(float); L = lum(en); Y0, Y1 = V4.Y0, V4.Y1
    cor = (en[..., 0] > 180) & (en[..., 1] < 120); cor[:Y0] = 0; cor[Y1:] = 0; cor[:, 120:] = 0
    xh = int(np.where(cor.any(0))[0].max()) + 2
    ok = np.zeros(L.shape, bool); ok[Y0 - 1:Y1 + 1, xh:440] = True
    bg = np.zeros_like(en)
    for y, x in np.argwhere(ok): bg[y, x] = V4.fundo_local(en, y, x)
    Lb = lum(bg); alfa = np.zeros(L.shape); alfa[ok] = np.clip((Lb[ok] - L[ok]) / (Lb[ok] - 88), -1, 1)
    sk = (alfa >= 0.5) & ok; g = grau(sk)
    tinta = np.median(en[sk & (alfa >= 0.95)], 0)                     # cor da tinta cheia do EN (cinza neutro escuro)
    anel = (~sk) & (g > 0) & ok; dl = L - Lb
    creme = np.median(en[anel & (dl > 40)], 0); Lc = lum(creme[None])[0]  # cor do creme forte do EN
    a_cr = np.where(anel, np.clip(dl / np.maximum(Lc - Lb, 1), 0, 1), 0)  # cobertura de creme de cada pixel do anel
    a_dk = np.where(anel, np.clip((Lb - L) / np.maximum(Lb - lum(tinta[None])[0], 1), 0, 1), 0)  # cobertura de tinta (antisserrilhado)
    cob = {k: float(np.median(alfa[sk & ((g == k) if k < 3 else (g >= 3))])) for k in (1, 2, 3)}
    nucleo = {k: max(cob[k], 0.8) for k in (1, 2, 3)}; nucleo[0] = nucleo[3]   # núcleo cheio: cobertura mediana do EN, nunca < 0,8
    cl, ou = classe_anel(sk); tab, grosso = {}, {}
    for c in range(8):
        m = anel & (cl == c)
        grosso[c] = (a_cr[m].mean() if m.sum() else 0.0, a_dk[m].mean() if m.sum() else 0.0)
        for o in range(3):
            mm = m & (ou == o); tab[(c, o)] = (a_cr[mm].mean(), a_dk[mm].mean()) if mm.sum() >= 8 else grosso[c]
    ponta = cob[1]
    est = {"coracao_ate_x": xh, "px_esqueleto": int(sk.sum()), "alfa_esqueleto_p10_50_90": np.percentile(alfa[sk], [10, 50, 90]).round(2).tolist(),
           "L_esqueleto_p10_50_90": np.percentile(L[sk], [10, 50, 90]).round().tolist(),
           "creme_px(dL>+6 no anel)": int((anel & (L - Lb > 6)).sum()), "escuro_px(dL<-15 no anel)": int((anel & (L - Lb < -15)).sum()),
           "px_anel": int(anel.sum()), "cor_tinta": tinta.round().tolist(), "cor_creme": creme.round().tolist(),
           "cobertura_mediana_por_grau": {k: round(v, 2) for k, v in cob.items()},
           "anel_por_classe(creme,tinta)": {f"UL{c >> 2}U{(c >> 1) & 1}L{c & 1}_outros{o}": [round(float(v[0]), 2), round(float(v[1]), 2)] for (c, o), v in tab.items()}}
    est["_tinta"] = tinta; est["_creme"] = creme
    return nucleo, ponta, tab, est


def paleta(base, novo, regiao):
    """cores fora da região exatas; vagas = 256 - nº dessas cores → k-médias dos tons novos; pixel da região → cor mais próxima"""
    fixas = np.unique(base[~regiao].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
    alvo = novo[regiao]; fx = fixas[:, :3].astype(float)
    err0 = np.sqrt(((alvo[:, None, :3] - fx[None]) ** 2).sum(-1)).min(1)
    extras = np.zeros((0, 4))
    if vagas > 0:
        pts = alvo[err0 > 4]
        if len(pts):
            k = min(vagas, len(np.unique(pts.round(), axis=0)))
            rng = np.random.default_rng(0); cen = pts[rng.choice(len(pts), k, replace=False)].copy()
            for _ in range(40):
                lab = np.sqrt(((pts[:, None, :3] - cen[None, :, :3]) ** 2).sum(-1)).argmin(1)
                for i in range(k):
                    if (lab == i).any(): cen[i] = pts[lab == i].mean(0)
            extras = np.round(cen); extras[:, 3] = 255
    pal = np.vstack([fixas.astype(float), extras]); pal = np.unique(pal, axis=0)
    dist = np.sqrt(((alvo[:, None, :3] - pal[None, :, :3]) ** 2).sum(-1) + ((alvo[:, None, 3] - pal[None, :, 3]) ** 2))
    esc = pal[dist.argmin(1)]; err = np.sqrt(((esc[:, :3] - alvo[:, :3]) ** 2).sum(-1))
    out = base.astype(float).copy(); out[regiao] = esc
    return out, vagas, err


def tratar(nome, x_max=None, saida=None):
    base_p, en_p, fbase = BASES[nome]
    base = np.array(Image.open(base_p).convert("RGBA")).astype(float)
    _, fb, nuc, pos, _ = fbase()
    nuc = nuc.astype(bool)
    assert (base[nuc][:, :3] == D1.NUCLEO).all(), f"{nome}: núcleo da base ≠ glifos de 20/11"
    s0 = desloca(nuc, 1, 1) & ~nuc; assert (base[s0][:, :3] == D1.SOMBRA).all(), f"{nome}: sombra da base ≠ 20/11"
    if x_max is not None: nuc = nuc & (np.arange(nuc.shape[1])[None, :] <= x_max)
    nucleo, ponta, tab, est = medir_en(en_p)
    som_antiga = desloca(nuc, 1, 1) & ~nuc                                       # sombra de 20/11 (+1,+1)
    anel = (grau(nuc) > 0) & ~nuc; regiao = nuc | anel
    # fundo de cada pixel da região: fundo limpo onde havia letra/sombra de 20/11, senão o próprio pixel da base (que já é fundo)
    fundo = base.copy(); troca = nuc | som_antiga; fundo[troca, :3] = fb[troca, :3]
    novo = base.copy(); g = grau(nuc)
    T, CR = est.pop("_tinta"), est.pop("_creme")
    for y, x in np.argwhere(nuc):                                              # núcleo: mistura tinta do EN × fundo, cobertura do grau
        a_ = nucleo[min(int(g[y, x]), 3)]
        novo[y, x, :3] = a_ * T + (1 - a_) * fundo[y, x, :3]
    cl, ou = classe_anel(nuc)
    for y, x in np.argwhere(anel):                                             # anel: creme e antisserrilhado médios do EN p/ a vizinhança
        acr, adk = tab[(int(cl[y, x]), int(ou[y, x]))]; f = fundo[y, x, :3]
        novo[y, x, :3] = np.clip(f + acr * (CR - f) + adk * (T - f), 0, 255)
    out, vagas, err = paleta(base, novo, regiao)
    fora = int((out[~regiao] != base[~regiao]).any(-1).sum()); assert fora == 0
    assert len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
    Ln = lum(out[nuc]); med = {"px_nucleo": int(nuc.sum()), "px_anel": int(anel.sum()), "px_regiao": int(regiao.sum()),
                              "px_mudados": int((out != base).any(-1).sum()), "px_mudados_fora_da_regiao": fora, "vagas_livres": vagas,
                              "cores_total": int(len(np.unique(out.reshape(-1, 4), axis=0))),
                              "L_nucleo_p5_50_95_max": np.percentile(Ln, [5, 50, 95]).round().tolist() + [round(float(Ln.max()))],
                              "erro_paleta_rgb_medio_p95_max": [round(float(err.mean()), 1), round(float(np.percentile(err, 95)), 1), round(float(err.max()), 1)],
                              "cobertura_nucleo_usada_por_grau": {k: round(v, 2) for k, v in nucleo.items()},
                              "EN": est}
    if saida is not None:
        assert not Path(saida).exists(), f"já existe: {saida}"
        Image.fromarray(out.astype(np.uint8), "RGBA").save(saida); Path(saida).chmod(0o444)
    return out, base, nuc, regiao, med


def main():
    if "--teste" in sys.argv:
        _, _, _, pos, _ = V3.base_d2_etbg()
        x_max = [b for ch, a, b in pos][10]                                     # fim do 'o' final de "imouto" (o r e | n o | i m o u t o = 11 letras)
        out, base, nuc, reg, med = tratar("D2 et_bg", x_max=x_max, saida=TESTE)
        med["trecho"] = f"ore no imouto (x <= {x_max})"; print(json.dumps(med, ensure_ascii=False, indent=1))
        Path(C / "medidas_etbg_halo_TESTE_mistura_30nov.json").write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")
        return
    tudo = {}
    for nome in BASES:
        out, base, nuc, reg, med = tratar(nome, saida=SAIDA[nome]); tudo[nome] = med; print(nome, json.dumps(med, ensure_ascii=False))
    Path(C / "medidas_etbg_acabamentoEN_halo_30nov.json").write_text(json.dumps(tudo, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
