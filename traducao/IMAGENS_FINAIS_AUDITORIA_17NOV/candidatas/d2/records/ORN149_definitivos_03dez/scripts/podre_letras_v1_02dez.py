#!/usr/bin/env python3
"""ORN149 PODRE — candidata com o DESENHO das letras da primeira versão sobre a composição atual (02/12, pedido do Mike).
Base (composição, efeitos, fundo, acabamento) = candidatas/d2/records/podre_experimental_02dez/ORN149_ornament_E.png (variante E escolhida).
Fonte do desenho das letras = primeira versão do PODRE = candidatas/d2/records/ORN149_ornament.png (a do manifesto 22NOV_an; tem o escorrido
no P). Dela só sai o BRANCO das letras: cobertura = min(G, B)/255 · alfa (o vermelho e o escuro têm G, B ≈ 0), cada letra separada pelo
componente mais próximo; borda vermelha, fumaça e fundo antigos não entram.
  1. Cada letra antiga → 8× (isolinha 0,5 da bicúbica, como as atuais).
  2. P: o escorrido sob o bojo (filete de ~1,5 px em x 61–65, y 26–34) sai por abertura morfológica (disco r 1,1 px) SÓ nessa janela;
     a borda de baixo do bojo é refeita pela própria abertura + suavização local (σ 0,6 px), sem entalhe.
  3. Cada letra antiga é encaixada na letra ATUAL (mesmo tamanho, altura, largura, posição, inclinação; sem cisalhamento) por escala
     x/y + rotação + translação que maximizam a sobreposição (IoU em 8×, Nelder–Mead a partir dos momentos). Uma única reamostragem
     (campo bicúbico → warpAffine linear → isolinha 0,5); depois limpeza de fragmentos e o mesmo alisamento sub-px das atuais.
     P: escala vertical final para o topo e a base coincidirem com os do P atual (o pé antigo descia 1,25 px).
     R: a perna abaixo de y 51,5 volta a ser a perna curta aprovada (podre_R_perna_02dez.nova_perna) — a da 1ª versão desce 1,5 px.
  4. Composição = o MESMO cálculo da E (podre_experimental_02dez: contraformas, cabinhos R/T/T/N, fumaça ×1,5, pontas do vórtice D,
     bordas, letras atrás da cabeça); fora da região que muda a saída COPIA a E; dentro, paleta da E + as vagas até 256 (paleta_gulosa).
Saída: candidatas/d2/records/podre_letras_v1_02dez/
  build/venv/bin/python podre_letras_v1_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_experimental_02dez as X  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

PRN, FDR, MA, RF, PP = X.PRN, X.FDR, X.MA, X.RF, X.PP; LC, M, RC, FD, BE = X.LC, X.M, X.RC, X.FD, X.BE
IF = M.IF; K = PP.K
OUT = M.C / "podre_letras_v1_02dez"
BASE_E = M.C / "podre_experimental_02dez/ORN149_ornament_E.png"
V1 = M.C / "ORN149_ornament.png"
ORDEM = "PODRE"
ESCORRIDO = dict(x0=60.5, x1=65.5, y0=25.5, y1=34.5, raio=1.1)


def letras_v1():
    a = np.array(Image.open(V1).convert("RGBA")).astype(float)
    cw = np.clip(np.minimum(a[..., 1], a[..., 2]) / 255 * a[..., 3] / 255, 0, 1)
    m = cw >= 0.5; m[70:] = False; m[:, :44] = False
    lab, n = ndi.label(m, structure=np.ones((3, 3))); sz = ndi.sum(m, lab, range(1, n + 1))
    comps = sorted([i + 1 for i in range(n) if sz[i] >= 60], key=lambda i: np.where(lab == i)[1].mean())
    ys = {i: np.where(lab == i)[0].mean() for i in comps}
    cav = [i for i in comps if ys[i] > 48 and np.where(lab == i)[1].mean() < 85]          # a caveira (abaixo do O)
    letras = [i for i in comps if i not in cav]; assert len(letras) == 5, letras
    letras = sorted(letras, key=lambda i: np.where(lab == i)[1].mean())
    _, ind = ndi.distance_transform_edt(lab == 0, return_indices=True); dono = lab[ind[0], ind[1]]
    perto = ndi.binary_dilation(m, iterations=2)
    return {k: np.where((dono == i) & perto, cw, 0).astype(np.float32) for k, i in zip(ORDEM, letras)}, cw


def sobe_campo(c):
    return cv2.resize(c.astype(np.float32), (128 * K, 128 * K), interpolation=cv2.INTER_CUBIC)


def coord8():
    g = (np.arange(128 * K) + 0.5) / K - 0.5; return np.meshgrid(g, g, indexing="ij")


def sem_escorrido(f8):
    """f8: campo 8× do P antigo; tira o filete sob o bojo só na janela do escorrido"""
    Y, Xx = coord8(); e = ESCORRIDO
    jan = (Xx >= e["x0"]) & (Xx <= e["x1"]) & (Y >= e["y0"]) & (Y <= e["y1"])
    b = f8 >= 0.5; r = int(round(e["raio"] * K)); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; disco = yy ** 2 + xx ** 2 <= r * r
    ab = ndi.binary_opening(b, structure=disco)
    novo = np.where(jan, ab, b)
    jan2 = ndi.binary_dilation(jan, iterations=K)                                    # suavização local (janela + 1 px)
    sua = ndi.gaussian_filter(novo.astype(np.float32), 0.6 * K) >= 0.5
    final = np.where(jan2, sua, novo)
    return final, b & ~final


def afim(p, cx, cy):
    sx, sy, th, tx, ty = p; c, s = np.cos(th), np.sin(th)
    A = np.array([[c * sx, -s * sy], [s * sx, c * sy]])
    t = np.array([cx + tx, cy + ty]) - A @ np.array([cx, cy])
    return np.hstack([A, t[:, None]])


def encaixa(f8, alvo8, altura=False):
    """f8 (campo 8× da letra antiga) → posição/tamanho/inclinação da letra atual (alvo8, binário 8×)"""
    b = f8 >= 0.5; ys, xs = np.where(b); yt, xt = np.where(alvo8)
    cx, cy = xs.mean(), ys.mean()
    tx0, ty0 = xt.mean() - cx, yt.mean() - cy
    sx0 = xt.std() / xs.std(); sy0 = yt.std() / ys.std()
    # recorte de trabalho em 2× (velocidade); o warp final é em 8×
    def iou(p, esc=4):
        Mm = afim(p, cx, cy); Ms = Mm.copy(); Ms[:, 2] /= esc
        w = cv2.warpAffine(cv2.resize(f8, (f8.shape[1] // esc, f8.shape[0] // esc), interpolation=cv2.INTER_AREA), Ms, (f8.shape[1] // esc, f8.shape[0] // esc), flags=cv2.INTER_LINEAR) >= 0.5
        al = cv2.resize(alvo8.astype(np.float32), (f8.shape[1] // esc, f8.shape[0] // esc), interpolation=cv2.INTER_AREA) >= 0.5
        return -(w & al).sum() / max((w | al).sum(), 1)
    melhor = None
    for th0 in (-0.12, -0.06, 0.0, 0.06, 0.12):
        r = minimize(iou, [sx0, sy0, th0, tx0, ty0], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5, maxiter=600, initial_simplex=None))
        if melhor is None or r.fun < melhor.fun:
            melhor = r
    r = minimize(lambda p: iou(p, 1), melhor.x, method="Nelder-Mead", options=dict(xatol=5e-4, fatol=1e-6, maxiter=300))
    Mm = afim(r.x, cx, cy)
    w = cv2.warpAffine(f8, Mm, (f8.shape[1], f8.shape[0]), flags=cv2.INTER_LINEAR) >= 0.5
    if altura:                                                     # topo e base iguais aos da letra atual (mesma altura)
        yw = np.where(w.any(1))[0]; ya = np.where(alvo8.any(1))[0]
        sy = (ya[-1] - ya[0]) / max(yw[-1] - yw[0], 1); C = np.array([[1, 0, 0], [0, sy, ya[0] - sy * yw[0]], [0, 0, 1.0]])
        Mm = (C @ np.vstack([Mm, [0, 0, 1]]))[:2]
        w = cv2.warpAffine(f8, Mm, (f8.shape[1], f8.shape[0]), flags=cv2.INTER_LINEAR) >= 0.5   # ainda UMA reamostragem (afins compostas)
    return w, dict(escala_x=round(float(r.x[0]), 3), escala_y=round(float(r.x[1]), 3), rotacao_graus=round(float(np.degrees(r.x[2])), 2),
                   translacao_px=[round(float(r.x[3]) / K, 2), round(float(r.x[4]) / K, 2)], iou_com_letra_atual=round(float(-r.fun), 3))


def geom(m8):
    ys, xs = np.where(m8); yy = (ys + 0.5) / K - 0.5; xx = (xs + 0.5) / K - 0.5
    cov = np.cov(np.vstack([xx, yy])); ev, evec = np.linalg.eigh(cov); ang = np.degrees(np.arctan2(evec[1, 1], evec[0, 1]))
    return dict(centro=[round(float(yy.mean()), 2), round(float(xx.mean()), 2)], caixa=[round(float(yy.min()), 2), round(float(yy.max()), 2), round(float(xx.min()), 2), round(float(xx.max()), 2)],
                area_px=round(float(m8.sum()) / K / K, 1), eixo_principal_graus=round(float(ang % 180), 1))


def main():
    baseE = np.array(Image.open(BASE_E).convert("RGBA")); pal = np.unique(baseE.reshape(-1, 4), axis=0)
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], RF.DESLOC_R8[0], 0), RF.DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(RF.alisa(m)) for k, m in m8.items()}
    m8["O"] = np.roll(np.roll(m8["O"], MA.DESLOC_O8[0], 0), MA.DESLOC_O8[1], 1); m8["R"] = PRN.nova_perna(m8["R"])     # = letras da E
    proibido = ndi.binary_dilation(pers | cranH, iterations=1)

    def compor(mx, bgx):
        pecas = {k: PP.desce(m) for k, m in mx.items()}
        bg2, _ = MA.suaviza_traços(bgx, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = PP.cabinhos_rampa(h_en, letras_en, pecas); cabT = FDR.cabinho_T(h_en, letras_en, pecas)
        cab = 1 - (1 - cab) ** X.GAMA_FUMACA; cabT = 1 - (1 - cabT) ** X.GAMA_FUMACA
        h, z, cab_l = FDR.h_composta(pecas, en, info, cab, cabT)
        x, h1, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        return x, h1, cl, bg2, pecas

    letras_pt = np.maximum.reduce([PP.desce(m) for m in m8.values()]) >= 0.5
    bgD = X.pontas(bg, X.razao_en(en, vis_en, info, bg, letras_pt, pers | cranH))       # fundo da E (mesmo cálculo)
    xE, hE, clE, _, _ = compor(m8, bgD)
    dE = np.abs(RC.de_pm(xE).astype(int) - baseE.astype(int)).max(-1)

    v1, cw_v1 = letras_v1(); OUT.mkdir(exist_ok=False)
    novo8, ajuste, retirado = {}, {}, None
    for k in ORDEM:
        f8 = sobe_campo(v1[k])
        if k == "P":
            b, retirado = sem_escorrido(f8)
            f8 = np.where(b, np.maximum(f8, 0.5), np.minimum(f8, 0.499)).astype(np.float32)       # campo coerente com a forma sem escorrido
        w, ajuste[k] = encaixa(f8, m8[k], altura=(k == "P"))
        novo8[k] = PP.limpa(RF.alisa(w))
        if k == "R":                                              # perna curta aprovada (anexo 18), não a perna longa da 1ª versão
            novo8[k] = PRN.nova_perna(novo8[k])
    x1, h1, cl1, bg2, pecas = compor(novo8, bgD)
    novo = RC.de_pm(x1); velho = RC.de_pm(xE)
    # só os px que de fato mudam (rascunho _anel_personagem: o anel de 1 px da dilatação requantizava px iguais, inclusive da personagem);
    # personagem e caveira protegidas
    regiao = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
    # paleta da E fixa + as vagas até 256 por ganho (rascunho _so_paleta_E: 1 px com erro 52 e 5 acima de 20 só com as cores da E)
    qn, err, vagas = PD.paleta_gulosa(pal, novo[regiao], 256 - len(pal))
    o = baseE.copy(); o[regiao] = qn; alt = (o != baseE).any(-1)
    hv = h1 * (1 - cl1)
    mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
    v1_iso = np.zeros((128, 128, 4), np.uint8); v1_iso[..., :3] = 255; v1_iso[..., 3] = np.clip(np.maximum.reduce(list(v1.values())) * 255, 0, 255).astype(np.uint8)
    camadas = {"ORN149_ornament_letras_v1.png": o, "fundo_letras_v1.png": RC.de_pm(LC.pmf(bg2)),
               "lettering_letras_v1.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl1[..., None], cl1[..., None] * 255], -1)),
               "lettering_E.png": RC.de_pm(np.concatenate([np.full(3, 255.) * clE[..., None], clE[..., None] * 255], -1)),
               "lettering_primeira_versao.png": v1_iso,
               "contorno_fumaca_letras_v1.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
               "px_alterados_letras_v1.png": mapa}
    for arq, im in camadas.items():
        p = OUT / arq; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    P8 = (novo8["P"] * 255).astype(np.uint8); rt8 = retirado
    p = OUT / "P_8x_escorrido_retirado.png"; Image.fromarray(np.dstack([np.where(rt8, 255, P8), np.where(rt8, 60, P8), np.where(rt8, 60, P8)]).astype(np.uint8)).save(p); p.chmod(0o444)
    Y, Xg = np.mgrid[0:128, 0:128]; r = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    ys, xs = np.where(alt); fora = ~regiao
    res = dict(base=str(BASE_E.relative_to(IF)), fonte_das_letras=str(V1.relative_to(IF)),
               regressao_E=dict(px_iguais=int((dE == 0).sum()), px_dif_maior_12=int((dE > 12).sum())),
               ajuste_por_letra=ajuste,
               geometria={k: dict(atual=geom(m8[k]), nova=geom(novo8[k])) for k in ORDEM},
               escorrido_P_px8_retirados=int(retirado.sum()),
               dimensoes=list(o.shape[:2]), px_alterados=int(alt.sum()),
               caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
               fora_da_regiao_identico=bool((o[fora] == baseE[fora]).all()),
               erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1), cores_novas=int(vagas)),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), E=int((baseE[..., 3] == 0).sum())),
               personagem_intacta=bool((o[pers] == baseE[pers]).all()), caveira_intacta=bool((o[cranH] == baseE[cranH]).all()),
               brilho=dict(px_vermelho_forte_r_menor_36=[int((verm(baseE) & (r < 36)).sum()), int((verm(o) & (r < 36)).sum())],
                           px_vermelho_forte_total=[int(verm(baseE).sum()), int(verm(o).sum())]),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_letras_v1.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
