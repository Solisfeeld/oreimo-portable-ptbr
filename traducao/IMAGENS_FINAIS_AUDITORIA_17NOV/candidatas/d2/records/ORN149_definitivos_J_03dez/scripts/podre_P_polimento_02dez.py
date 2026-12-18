#!/usr/bin/env python3
"""ORN149 PODRE — POLIMENTO + P vertical (02/12, pedido do Mike; composição aprovada visualmente).
Base OBRIGATÓRIA: candidatas/d2/records/podre_letras_cabinhos_02dez/ORN149_ornament_cabinhos.png (fundo, vórtice, brilho, personagem,
caveira e cabelo intocados: o fundo é o mesmo array; fora da região editada a saída COPIA a base; dentro dela, cores da própria paleta da base).
  1. P (anexo 16, referencias_mike/ORN149_ref_P_vertical_anexo16_02dez.png, registrado na grade 128 pelo personagem: escala 3,5975,
     origem (8,75; 6,25), erro médio 1,0): haste vertical. Bojo, topo e borda esquerda da haste = P atual; borda direita da haste medida no
     anexo (58,8 px na linha 28 → 57,6 px na linha 38, ajuste linear para tirar os degraus da edição manual) e fecho inferior do anexo
     (linhas 38,5–39,5). Sem escorrido. O encaixe atrás da cabeça continua pela máscara da personagem.
  2. Letras em 8×: o contorno de cada letra é a isolinha 0,5 da cobertura atual (interpolação bicúbica da cobertura, não da imagem),
     limpa de fragmentos < 0,1 px²; depois UMA redução por área para 128. Mesmo desenho, peso, posição e inclinação; transição branco→borda
     de ~1 px como no ROTTEN, sem filtro de nitidez nem desfoque.
  3. Borda vermelha e cabinhos: mesmo cálculo da base sobre as letras refinadas (espessura igual); os cabinhos (R, T, T, N do ROTTEN) agora
     entram em rampa a partir de 0,5 px acima da borda (antes cortavam em 1,5 px), emendando na borda sem faixa escura.
Saída: candidatas/d2/records/podre_P_polimento_02dez/
  build/venv/bin/python podre_P_polimento_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_letras_cabinhos_02dez as LC  # noqa: E402

M, RC, FD, BE = LC.M, LC.RC, LC.FD, LC.BE
IF = M.IF; OUT = M.C / "podre_P_polimento_02dez"; BASE = M.C / "podre_letras_cabinhos_02dez/ORN149_ornament_cabinhos.png"
ANEXO = IF / "referencias_mike/ORN149_ref_P_vertical_anexo16_02dez.png"; REG16 = (3.5975, 8.75, 6.25)
K = 8                                                                              # resolução de trabalho das letras
HASTE = dict(y0=27.5, y1=38.0, xd0=58.8, xd1=57.6)                                 # borda direita da haste (anexo, ajuste linear)
FECHO = [(38.5, 57.1), (39.0, 56.55), (39.5, 55.35)]                               # fecho inferior do anexo (linha, borda direita)


def anexo_borda_direita():
    """confere a medição no anexo (para medidas.json)"""
    a = np.array(Image.open(ANEXO).convert("RGB")).astype(float); s, ox, oy = REG16; w = np.minimum(a[..., 1], a[..., 2]) / 255
    xs = np.arange(50, 62, 0.05); out = {}
    for y in (28.0, 30.0, 33.0, 36.0, 38.0):
        v = ndi.map_coordinates(w, [np.full_like(xs, oy + (y + 0.5) * s - 0.5), ox + (xs + 0.5) * s - 0.5], order=1); i = np.where(v >= 0.5)[0]
        out[str(y)] = round(float(xs[i[-1]]), 2)
    return out


def sobe(c):
    """cobertura 128 → forma binária 8× pela isolinha 0,5 da interpolação bicúbica (coordenadas de centro de px)"""
    up = cv2.resize(c.astype(np.float32), (128 * K, 128 * K), interpolation=cv2.INTER_CUBIC)
    return up >= 0.5


def coord8():
    g = (np.arange(128 * K) + 0.5) / K - 0.5; return np.meshgrid(g, g, indexing="ij")


def haste_P(P8):
    Y, X = coord8(); m = P8.copy()
    esq = np.full(128 * K, np.inf)                                                  # borda esquerda atual da haste, por linha 8×
    for i in range(128 * K):
        j = np.where(P8[i, : 60 * K])[0]
        if len(j):
            esq[i] = X[i, j[0]]
    t = np.clip((Y - HASTE["y0"]) / (HASTE["y1"] - HASTE["y0"]), 0, 1); xd = HASTE["xd0"] + t * (HASTE["xd1"] - HASTE["xd0"])
    yf = np.array([HASTE["y1"]] + [f[0] for f in FECHO]); xf = np.array([HASTE["xd1"]] + [f[1] for f in FECHO])
    xd = np.where(Y > HASTE["y1"], np.interp(Y, yf, xf), xd)
    faixa = (Y >= HASTE["y0"]) & (Y <= FECHO[-1][0] + 0.25) & (X >= esq[:, None]) & (X <= xd) & (X >= 52)
    m |= faixa
    m = ndi.binary_closing(np.pad(m, 4), structure=np.ones((3, 3)), iterations=2)[4:-4, 4:-4] | m   # emenda bojo/haste sem degrau
    return m


def limpa(m8):
    lab, n = ndi.label(m8); sz = ndi.sum(m8, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i in range(n) if sz[i] >= 0.1 * K * K]); return keep


def desce(m8):
    return m8.reshape(128, K, 128, K).mean((1, 3)).astype(np.float32)


def cabinhos_rampa(h_en, letras_en, pecas):
    out = np.zeros((128, 128)); todas = np.logical_or.reduce([c >= 0.5 for c in pecas.values()])
    outras = np.logical_or.reduce(list(letras_en.values())); dist = ndi.distance_transform_edt(~outras); YY, XX = np.mgrid[0:128, 0:128]
    for kt, kp in LC.CABINHOS.items():
        ks, (y0, y1, x0, x1) = LC.PLUMAS[kp]; ys, s0, s1 = LC.topo(letras_en[ks])
        dy = ys[None, :] - YY
        p = np.where((YY >= y0) & (YY < y1) & (XX >= x0) & (XX < x1), h_en, 0) * np.clip(dist - 0.5, 0, 1) * np.clip(dy - 0.5, 0, 1)
        w = np.where(dy >= 1.5, p, 0).sum(0); cx = float((w * np.arange(128)).sum() / w.sum())        # mesmo centro da base
        yt, t0, t1 = LC.topo(pecas[kt] >= 0.5); dx = t0 + (cx - s0) / (s1 - s0) * (t1 - t0) - cx
        for x in range(max(0, int(x0 + dx) - 2), min(128, int(x1 + dx) + 3)):
            xs = x - dx; ytop = np.interp(xs, np.arange(128), ys)
            for y in range(max(0, int(yt[x]) - 20), int(np.ceil(yt[x]))):
                d = yt[x] - y
                if d < 0.5 or todas[y, x]:
                    continue
                out[y, x] = max(out[y, x], ndi.map_coordinates(p, [[ytop - d], [xs]], order=1)[0])
    return np.where(out < 0.04, 0, out)


def main():
    base = np.array(Image.open(BASE).convert("RGBA"))
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, _ = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    x_b, _, _ = LC.compoe(bg, pers, cranH, pecas_b, en, info, extra=LC.cabinhos(h_en, letras_en, pecas_b))
    OUT.mkdir(exist_ok=False)
    m8 = {k: limpa(sobe(c)) for k, c in pecas_b.items()}; m8["P"] = limpa(haste_P(m8["P"]))
    pecas = {k: desce(m) for k, m in m8.items()}
    cab = cabinhos_rampa(h_en, letras_en, pecas)
    x1, h1, cl1 = LC.compoe(bg, pers, cranH, pecas, en, info, extra=cab)
    novo = RC.de_pm(x1); velho = RC.de_pm(x_b)
    regiao = ndi.binary_dilation(np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0, iterations=1)
    pal = np.unique(base.reshape(-1, 4), axis=0); qn, err = LC.para_paleta(novo[regiao], pal)
    o = base.copy(); o[regiao] = qn
    hv = h1 * (1 - cl1); pmf = LC.pmf
    camadas = {"ORN149_ornament_polimento.png": o, "fundo_limpo.png": RC.de_pm(pmf(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl1[..., None], cl1[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "cabinhos_isolados.png": RC.de_pm(np.concatenate([FD.VERM * (cab * (1 - cl1))[..., None], (cab * (1 - cl1))[..., None] * 255], -1)),
               "regiao_editada.png": (np.dstack([regiao] * 3 + [np.ones_like(regiao)]) * 255).astype(np.uint8)}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    p = OUT / "P_8x.png"; Image.fromarray((m8["P"] * 255).astype(np.uint8)).save(p); p.chmod(0o444)
    W = cl1 >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a_, b_: round(float(ndi.distance_transform_edt(~mk[a_])[mk[b_]].min()), 2)
    fora = ~regiao
    res = dict(base=str(BASE.relative_to(IF)), anexo_borda_direita_haste=anexo_borda_direita(), haste=HASTE, fecho=FECHO,
               letras=len(ids), folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               area_letras={k: [round(float(pecas_b[k].sum()), 1), round(float(pecas[k].sum()), 1)] for k in pecas},
               centro_letras_desvio_px={k: round(float(np.hypot(*np.subtract(ndi.center_of_mass(pecas_b[k]), ndi.center_of_mass(pecas[k])))), 3) for k in "ODRE"},
               px_editados=int(regiao.sum()), fora_da_regiao_identico=bool((o[fora] == base[fora]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum()), EN=int((en[..., 3] == 0).sum())),
               personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_polimento.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
