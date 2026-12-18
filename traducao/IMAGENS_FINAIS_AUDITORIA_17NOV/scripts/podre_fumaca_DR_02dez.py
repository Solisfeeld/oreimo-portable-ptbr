#!/usr/bin/env python3
"""ORN149 PODRE — limpeza da fumaça acima do D e do R (02/12, pedido do Mike). Microacabamento local.
Bases: as duas candidatas do microacabamento (candidatas/d2/records/podre_microacabamento_02dez/):
  A = ORN149_ornament_micro.png      → ORN149_ornament_micro_fumaca.png
  B = ORN149_ornament_micro_PO.png   → ORN149_ornament_micro_PO_fumaca.png
Fora da zona acima do D e do R a saída COPIA a base; dentro, só cores da paleta da base.

Diagnóstico (camadas):
  1. Ponto vermelho no vão O–D (x 81–82, y 28–33): o cabinho do D caía numa coluna onde o topo da letra afunda (canto esquerdo do D).
  2. Pontos no vão D–R (x 95–96, y 34–39): o cabinho do R caía fora da letra, ao lado da perna do D.
  3. Fragmentos soltos acima do D e do R (ex.: x 97, y 27): vinham da fumaça procedural da borda (parte "acima" de camada_vermelha),
     não do ROTTEN.
Correção, SÓ na zona acima do D e do R (px que pertencem ao D ou ao R e ficam acima de um deles, cone de 56°, até 15 px):
  * borda colada à letra (até 1,5 px) = exatamente a mesma camada vermelha da base;
  * acima disso: só o cabinho do T do ROTTEN (anexo do Mike: pluma principal acima da barra do T1, x 91–99, y 8–13, sem o lóbulo
    do canto e sem os pontinhos do topo) colado no D e no R, sem px nos vãos entre letras e sem fragmentos que não toquem a borda;
  * fragmentos de fumaça que não tocam a borda de nenhuma letra (faixa x 80–110, y 8–38) saem;
  * o pouco de halo da borda (2–3 px, tabela "resto" do ROTTEN) mantém a ligação cabinho ↔ borda; transição de 1 px com o resto.
Nada fora dessa zona muda (letras, borda das outras letras, cabinhos do P e do E, fundo, vórtice, brilho, personagem, caveira).
Saída: candidatas/d2/records/podre_fumaca_DR_02dez/
  build/venv/bin/python podre_fumaca_DR_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_microacabamento_02dez as MA  # noqa: E402

RF, PP = MA.RF, MA.PP; LC, M, RC, FD, BE = PP.LC, PP.M, PP.RC, PP.FD, PP.BE
RV = LC.RV
IF = M.IF; OUT = M.C / "podre_fumaca_DR_02dez"; BASES = M.C / "podre_microacabamento_02dez"
ALVO = ("D", "R"); ALCANCE = 15.0; RIM = 1.5


def zona(pecas):
    """px fora das letras cuja letra mais próxima é D ou R e que ficam ACIMA dela (até 45°), até 12 px"""
    ks = list(pecas); mk = [pecas[k] >= 0.5 for k in ks]; todas = np.logical_or.reduce(mk)
    dist = np.stack([ndi.distance_transform_edt(~m) for m in mk]); prox = dist.argmin(0); d1 = dist.min(0)
    YY, XX = np.mgrid[0:128, 0:128]; z = np.zeros((128, 128), bool)
    do_alvo = np.isin(prox, [ks.index(k) for k in ALVO])            # px que pertencem ao D ou ao R (não a P, O, E)
    for k in ALVO:                                                    # acima do D OU do R (a fumaça do R sobe até o lado do D)
        i = ks.index(k); dk, ind = ndi.distance_transform_edt(~mk[i], return_indices=True)
        vy = YY - ind[0]; vx = XX - ind[1]; acima = (vy < 0) & (np.abs(vx) <= 1.5 * np.abs(vy) + 0.5)
        z |= do_alvo & acima & (dk <= ALCANCE)
    return z & ~todas, d1


def cabinho_limpo(cab, pecas):
    mk = {k: c >= 0.5 for k, c in pecas.items()}; todas = np.logical_or.reduce(list(mk.values()))
    dk = np.sort(np.stack([ndi.distance_transform_edt(~m) for m in mk.values()]), 0)
    vao = (dk[1] <= 3.0) & ~todas                                          # entre duas letras: não é topo de letra
    c = np.where(vao, 0, cab)
    borda = ndi.binary_dilation(todas, iterations=2)
    lab, n = ndi.label(c > 0.04, np.ones((3, 3)))
    toca = set(np.unique(lab[borda & (lab > 0)]))
    return np.where(np.isin(lab, list(toca - {0})), c, 0)


def pluma_T(h_en, letras_en):
    """cabinho do T do ROTTEN (anexo do Mike): só a pluma principal acima da barra do T1 (x 91–99, y 8–13) — componente ligado à borda,
    com a franja fraca encostada nele; sem o lóbulo do canto esquerdo (x 88–90) e sem os pontinhos soltos do topo"""
    ks, (y0, y1, x0, x1) = "T1", (6, 15, 91, 100); ys, _, _ = LC.topo(letras_en[ks])
    outras = np.logical_or.reduce(list(letras_en.values())); dist = ndi.distance_transform_edt(~outras); YY, XX = np.mgrid[0:128, 0:128]
    dy = ys[None, :] - YY
    p = np.where((YY >= y0) & (YY < y1) & (XX >= x0) & (XX < x1), h_en, 0) * np.clip(dist - 0.5, 0, 1) * np.clip(dy - 0.5, 0, 1)
    lab, n = ndi.label(p > 0.06, np.ones((3, 3))); massa = ndi.sum(p, lab, range(1, n + 1)); princ = lab == (int(np.argmax(massa)) + 1)
    p = np.where(princ | (ndi.binary_dilation(princ) & (p <= 0.06)), p, 0)
    return p, ys, ks, (y0, y1, x0, x1)


def cabinho_T(h_en, letras_en, pecas):
    """pluma do T colada no topo do D e do R (mesma posição relativa na largura da letra, coluna a coluna, rampa a partir de 0,5 px)"""
    p, ys, ks, (y0, y1, x0, x1) = pluma_T(h_en, letras_en); _, s0, s1 = LC.topo(letras_en[ks])
    todas = np.logical_or.reduce([c >= 0.5 for c in pecas.values()]); out = np.zeros((128, 128))
    w = p.sum(0); cx = float((w * np.arange(128)).sum() / w.sum())
    for kt in ALVO:
        yt, t0, t1 = LC.topo(pecas[kt] >= 0.5); dx = t0 + (cx - s0) / (s1 - s0) * (t1 - t0) - cx
        for x in range(max(0, int(x0 + dx) - 2), min(128, int(x1 + dx) + 3)):
            xs = x - dx; ytop = np.interp(xs, np.arange(128), ys)
            for y in range(max(0, int(yt[x]) - 20), int(np.ceil(yt[x]))):
                d = yt[x] - y
                if d < 0.5 or todas[y, x]:
                    continue
                out[y, x] = max(out[y, x], ndi.map_coordinates(p, [[ytop - d], [xs]], order=1)[0])
    return np.where(out < 0.04, 0, out)


def h_composta(pecas, en, info, cab, cabT):
    D, qs, tab, _ = FD.quantis_en(en, info)
    h_full = np.maximum(FD.camada_vermelha(pecas, D, qs, tab, concavidades=False), cab)          # = base
    h_borda = FD.camada_vermelha(pecas, D, qs, {"acima": tab["resto"], "resto": tab["resto"]}, concavidades=False)
    z, d1 = zona(pecas)
    cab_l = cabinho_limpo(cabT, pecas)                                    # D e R: pluma limpa do T
    novo = np.where(d1 <= RIM, h_full, np.maximum(h_borda, cab_l))
    w = np.clip(ndi.gaussian_filter(z.astype(np.float32), 0.5) * 1.4, 0, 1) * ndi.binary_dilation(z)
    h = h_full * (1 - w) + novo * w
    h = sem_fragmentos(h, pecas, d1)
    return h, z, cab_l


def sem_fragmentos(h, pecas, d1):
    """faixa acima do D e do R (x 80–110, y 8–38): fragmentos de fumaça (>0,08) que não tocam a borda de nenhuma letra saem"""
    caixa = np.zeros((128, 128), bool); caixa[8:39, 80:111] = True
    lab, n = ndi.label((h > 0.08) & (d1 > 0), np.ones((3, 3)))
    toca = set(np.unique(lab[(d1 <= RIM) & (lab > 0)]))
    solto = (lab > 0) & ~np.isin(lab, list(toca)) & caixa
    solto = ndi.binary_dilation(solto, iterations=1) & (h <= 0.3) | solto          # leva junto a franja fraca do fragmento
    return np.where(solto & caixa, 0, h)


def compoe2(bg, pers, cranH, pecas, h):
    h = RV.espacos_confinados(h, pecas)
    livre = ~(pers | ndi.binary_dilation(cranH, iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + LC.pmf(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    return x, h, cl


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
        base = np.array(Image.open(BASES / f"ORN149_ornament_{tag}.png").convert("RGBA"))
        pecas = {k: PP.desce(m) for k, m in mm.items()}
        bg2, _ = MA.suaviza_traços(bg, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = PP.cabinhos_rampa(h_en, letras_en, pecas)
        x0, _, _ = LC.compoe(bg2, pers, cranH, pecas, en, info, extra=cab)                     # = base
        h, z, cab_l = h_composta(pecas, en, info, cab, cabinho_T(h_en, letras_en, pecas))
        x1, h1, cl1 = compoe2(bg2, pers, cranH, pecas, h)
        novo = RC.de_pm(x1); velho = RC.de_pm(x0)
        regiao = ndi.binary_dilation(np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0, iterations=1)
        pal = np.unique(base.reshape(-1, 4), axis=0); qn, err = LC.para_paleta(novo[regiao], pal)
        o = base.copy(); o[regiao] = qn; alt = (o != base).any(-1)
        hv = h1 * (1 - cl1)
        mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[z] = (60, 60, 60, 255); mapa[alt] = (255, 170, 0, 255)
        camadas = {f"ORN149_ornament_{tag}_fumaca.png": o,
                   f"contorno_fumaca_{tag}_fumaca.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
                   f"cabinhos_{tag}_fumaca.png": RC.de_pm(np.concatenate([FD.VERM * (cab_l * (1 - cl1))[..., None], (cab_l * (1 - cl1))[..., None] * 255], -1)),
                   f"px_alterados_{tag}_fumaca.png": mapa}
        for nome, im in camadas.items():
            p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
        ys, xs = np.where(alt); fora = ~regiao
        res[tag] = dict(base=f"podre_microacabamento_02dez/ORN149_ornament_{tag}.png", dimensoes=list(o.shape[:2]), px_alterados=int(alt.sum()),
                        caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
                        alterados_fora_da_zona=int((alt & ~ndi.binary_dilation(z, iterations=2)).sum()),
                        fora_da_regiao_identico=bool((o[fora] == base[fora]).all()),
                        erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)) if len(err) else None,
                        transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum())),
                        personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
                        cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / f"ORN149_ornament_{tag}_fumaca.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
