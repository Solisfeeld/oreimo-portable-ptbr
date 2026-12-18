#!/usr/bin/env python3
"""ORN149 PODRE — nova montagem sobre o FUNDO DEFINITIVO do Mike (02/12): referencias_mike/ORN149_fundo_definitivo_Mike_02dez.png
(arte sem letras, 972×972, opaca sobre branco, com moldura). Camadas independentes: fundo  ←  contorno + fumaça vermelhos  ←  letras brancas.
1. Fundo: interior da arte registrado no ícone pela personagem (escala 7,13 px/px, origem (25, 30); erro 17,7 contra o JP), reduzido por média de
   área (8×8). Transparência: vermelho sobre branco → alfa = 1 − mín(RGB)/255 (exato para camada vermelha sobre branco; conferido com o próprio JP),
   joelho de branco 0,035 (o branco da arte não é 255 puro); OPACOS: personagem e áreas opacas do JP (fora do kanji) e do EN (fora do ROTTEN),
   crânio novo (branco cercado de vermelho, sem ligação com o branco externo) e furos cercados por opaco — o branco do crânio, dos olhos e da camisa
   não vira transparência. Nada do fundo anterior é reaproveitado.
2. Letras (só o branco): extraídas da candidata híbrida mais recente (podre_hibrida_E_02dez) pela decomposição branco/vermelho: P (sem escorrido,
   atrás da cabeça), O e D intactos; R com a PERNA refeita pelo rabisco do Mike (referencias_mike/ORN149_ref_R_perna_E_anexo8_02dez.png: contorno
   suavizado na grade 3× do anexo e reduzido por média de área; transição de 2 px com o bojo); E deslocado 1 px para a esquerda (ajuste ECC do E
   do anexo: dx −0,99, dy 0,00; escala/rotação inalteradas) — deslocamento inteiro, sem reamostrar.
3. Contorno e fumaça (camada própria, cor (243, 0, 0) do ROTTEN): por letra, a 4× de resolução; para cada px, distância d à letra e direção
   (acima × lados/baixo); intensidade = quantil do EN medido na mesma distância e direção (EN, sobre o fundo escuro), escolhido por um ruído
   orgânico ancorado na borda da letra (cada pluma nasce num ponto da borda e sobe, inclinada 16° como no EN) + ruído 2D (plumas: σ 1,4 px na horizontal, 3,0 px na vertical, inclinação de 16° como no EN; nos lados e embaixo a
   borda acaba em 3 px — além disso a tabela do EN só tem faixa do vórtice) — reproduz a altura (até ~8 px),
   a dispersão e a irregularidade da fumaça do ROTTEN; letras combinadas como camadas (1 − Π(1 − h)); concavidades das letras (fechamento r 2 px) e fendas estreitas entre
   letras (r 1,5 px) recebem o núcleo da auréola (o brilho se acumula ali no ROTTEN). Nada pinta sobre a personagem nem o crânio.
P8: imagem inteira quantizada (256 cores; transparente canônico (255, 255, 255, 0)). Pequeno e cut-in NÃO gerados.
Saída: candidatas/d2/records/podre_fundo_definitivo_02dez/ (ORN149_ornament_nova.png, fundo_limpo.png, lettering_isolado.png,
       contorno_fumaca.png, EN_lettering.png, EN_contorno_fumaca.png, anterior_lettering.png, medidas.json)
  build/venv/bin/python podre_fundo_definitivo_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_composicao_02dez as PC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; REF = IF / "referencias_mike"; OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_fundo_definitivo_02dez"))
FUNDO = REF / "ORN149_fundo_definitivo_Mike_02dez.png"; RABISCO = REF / "ORN149_ref_R_perna_E_anexo8_02dez.png"
HIB = M.C / "podre_hibrida_E_02dez/ORN149_ornament_hibrida_E.png"
REG = (25.0, 30.0, 7.13)                  # origem x, y e escala do interior da arte → ícone (ajuste pela personagem)
T0 = 0.035; S = 4; VERM = np.array([243., 0, 0]); DESLOC_E = (0, -1); GANHO_FUMACA = float(os.environ.get("OREIMO_GANHO_FUMACA", "1.4")); YY, XX = np.mgrid[0:128, 0:128]


def ler_rgb(p):
    return np.array(Image.open(p).convert("RGB")).astype(np.float32)


def fundo_128():
    A = ler_rgb(FUNDO); x0, y0, s = REG; K = 8
    A[:30] = 255; A[942:] = 255; A[:, :29] = 255; A[:, 941:] = 255                       # moldura escura (com a transição) = fundo branco (transparente)
    Mi = np.float32([[s / K, 0, x0 + s / (2 * K) - 0.5], [0, s / K, y0 + s / (2 * K) - 0.5]])
    big = cv2.warpAffine(A, Mi, (128 * K, 128 * K), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return big.reshape(128, K, 128, K, 3).mean((1, 3))


def cranio(C):
    Wt = C.min(-1) > 170; lab, n = ndi.label(Wt); borda = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))); m = np.zeros((128, 128), bool)
    for i in range(1, n + 1):
        if i in borda:
            continue
        k = lab == i; ys, xs = np.where(k)
        if k.sum() >= 8 and 55 <= xs.mean() <= 95 and 35 <= ys.mean() <= 70:
            m |= k
    return ndi.binary_fill_holes(ndi.binary_closing(m, iterations=1))


def fundo_rgba(C, jp, en, info):
    cr = cranio(C); txtJ = ndi.binary_dilation(info["area_substituida"], iterations=1)
    regE = np.zeros((128, 128), bool); regE[0:70, 52:128] = True; regE[42:68, 58:90] = False
    txtE = ndi.binary_dilation((np.minimum(en[..., 1], en[..., 2]) > 150) & (en[..., 3] > 150) & regE, iterations=5)
    opaco = ((jp[..., 3] >= 250) & ~txtJ) | ((en[..., 3] >= 250) & ~txtE) | info["personagem"] | ndi.binary_dilation(cr, iterations=1)
    a = np.clip((np.clip(1 - C.min(-1) / 255, 0, 1) - T0) / (1 - T0), 0, 1)
    opaco |= ndi.binary_fill_holes(opaco | (a >= 0.97)) & ~(a >= 0.97)
    F = np.where(a[..., None] > 1e-3, (C - (1 - a[..., None]) * 255) / np.maximum(a[..., None], 1e-3), 255).clip(0, 255)
    bg = np.dstack([np.where(opaco[..., None], C, F), np.where(opaco, 1.0, a) * 255])
    lum = C @ np.array([.299, .587, .114]); pers = opaco & (lum < 120) & ~((C[..., 0] - C[..., 1]) > 120)    # personagem da arte nova (escura)
    return bg, dict(cranio=cr, opaco=opaco, personagem=ndi.binary_opening(pers, iterations=1) | (info["personagem"] & opaco), txtJ=txtJ)


def letras_hibrida(info):
    o = RC.ler(HIB); prot = info["personagem"] | ndi.binary_dilation(info["caveira"], iterations=1)
    c, Q = M.decompoe(o, prot); lab, ids, cel = M.letras(c); pecas = {}
    for k in "PODRE":
        d = ndi.distance_transform_edt(~(lab == ids[k])); pecas[k] = np.where((cel == ids[k]) & (d <= 2.0) & (c > 0.02), c, 0).astype(np.float32)
    return pecas, c


def perna_R(cR):
    r = ler_rgb(RABISCO); w3 = np.clip((r.min(-1) - 90) / (255 - 90), 0, 1)          # anexo: px do ícone i ↔ bloco [3i+3, 3i+6) em x, [3i+4, 3i+7) em y
    xa, xb, ya, yb = 97, 105, 46, 59; W3 = w3[3 * ya + 4:3 * yb + 4, 3 * xa + 3:3 * xb + 3]
    b = ndi.gaussian_filter(W3, 0.9) > 0.5; lb, nb = ndi.label(b)
    if nb > 1:
        b = lb == (np.argmax(ndi.sum(b, lb, range(1, nb + 1))) + 1)
    perna = ndi.gaussian_filter(b.astype(float), 0.6).reshape(yb - ya, 3, xb - xa, 3).mean((1, 3))
    pw = np.zeros((128, 128)); pw[ya:yb, xa:xb] = perna
    area = (YY >= ya) & (YY < yb) & (XX >= 98) & (XX < xb); t = np.clip((YY - 45.5) / 2.0, 0, 1)
    return np.where(area, t * pw + (1 - t) * cR, cR).astype(np.float32)


def quantis_en(en, info):
    """quantis do contorno/fumaça do ROTTEN por distância (0,5 px) e direção (acima × resto), sobre o fundo escuro"""
    f, _ = RC.fundo_limpo(RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"), en); rt = PC.Rotten(en, f.astype(np.float32))
    W = rt.cw >= 0.5; d, ind = ndi.distance_transform_edt(~W, return_indices=True); vy = YY - ind[0]; vx = XX - ind[1]
    up = (vy < 0) & (np.abs(vx) <= np.abs(vy)); ok = rt.vis & ~W & (YY < 68) & (XX >= 52) & ~ndi.binary_dilation(info["caveira"], iterations=2) & (f[..., 3] / 255 < 0.35)
    qs = np.linspace(0, 1, 41); D = np.arange(1, 11); tab = {}
    for nome, sel in (("acima", up), ("resto", ~up)):
        t = []
        for k in D:
            m = ok & sel & (d > k - .5) & (d <= k + .5)
            t.append(np.quantile(rt.h[m], qs) if m.sum() > 8 else np.zeros_like(qs))
        t = np.array(t); t[0] = np.maximum(t[0], t[1])
        t = np.minimum.accumulate(t, axis=0)                                             # não cresce com a distância
        if nome == "acima":
            t[2:] = np.clip(t[2:] * GANHO_FUMACA, 0, 1)                                     # cauda da fumaça: média 4–5 px = a do EN
        if nome == "resto":
            t[3:] = 0; t[2] *= 0.5                                                       # lados/baixo: além de 3 px é faixa do vórtice, não fumaça
        tab[nome] = t
    return D, qs, tab, rt


def camada_vermelha(pecas, D, qs, tab, semente=11, concavidades=True):
    rng = np.random.default_rng(semente); n = rng.standard_normal((128 * S, 128 * S)).astype(np.float32)
    ang = np.radians(16); k = 25; yy, xx = np.mgrid[-k:k + 1, -k:k + 1] / S
    u_ = xx * np.cos(ang) + yy * np.sin(ang); v_ = -xx * np.sin(ang) + yy * np.cos(ang)                 # fios inclinados 16° como no EN
    ker = np.exp(-0.5 * ((v_ / 1.4) ** 2 + (u_ / 3.0) ** 2)); ker /= np.sqrt((ker ** 2).sum())        # plumas macias (~2–3 px de largura)
    n = cv2.filter2D(n, -1, ker.astype(np.float32)); n = (n - n.mean()) / n.std()
    from scipy.special import erf
    n1 = ndi.gaussian_filter1d(rng.standard_normal(128 * S), 1.2 * S); n1 = (n1 - n1.mean()) / n1.std()   # plumas: valor ancorado na base (borda)
    h = np.zeros((128 * S, 128 * S), np.float32); Y4, X4 = np.mgrid[0:128 * S, 0:128 * S]
    for kk, cc in pecas.items():
        Uc = np.kron(cc, np.ones((S, S), np.float32)) >= 0.5
        if not Uc.any():
            continue
        d, ind = ndi.distance_transform_edt(~Uc, return_indices=True); d = d / S + 0.25; vy = Y4 - ind[0]; vx = X4 - ind[1]   # +0,25: mesma régua do EN (calibrado pelos anéis)
        wup = np.clip((-vy / np.maximum(np.hypot(vx, vy), 1e-6) - 0.3) / 0.4, 0, 1)                     # 1 = acima da letra (até 45°)
        base = np.clip(ind[1] + np.round(-vy * np.tan(np.radians(16))).astype(int), 0, 128 * S - 1)        # ponto de origem da pluma (inclinação do EN)
        nn = 0.8 * n1[base] + 0.6 * n; nn = nn / np.sqrt(0.8 ** 2 + 0.6 ** 2)
        U = 0.5 * (1 + erf(nn / np.sqrt(2)))                                                          # posto uniforme
        def amostra(t):
            di = np.clip(d, D[0], D[-1]); i0 = np.clip(np.floor(di).astype(int) - 1, 0, len(D) - 2); fr = di - (i0 + 1)
            qi = np.clip(U * (len(qs) - 1), 0, len(qs) - 1.001); j0 = qi.astype(int); fq = qi - j0
            v = lambda i: t[i, j0] * (1 - fq) + t[i, j0 + 1] * fq
            r = v(i0) * (1 - fr) + v(i0 + 1) * fr
            return np.where(d < D[0], np.maximum(r, np.clip(1.5 - d, 0, 1)), r) * (d <= D[-1])         # colado à letra: pleno
        hk = np.where(Uc, 1.0, wup * amostra(tab["acima"]) + (1 - wup) * amostra(tab["resto"]))
        h = 1 - (1 - h) * (1 - hk)
    h = h[S // 2::S, S // 2::S].clip(0, 1)                                      # amostra no centro do px (a média 4×4 engrossava o perfil)
    if not concavidades:
        return h
    # concavidades (vãos do E, bolsões entre letras): o brilho se acumula como no ROTTEN — sem virar bloco
    disco = lambda r: (lambda yy, xx: (xx ** 2 + yy ** 2) <= r * r)(*np.mgrid[-int(np.ceil(r)):int(np.ceil(r)) + 1, -int(np.ceil(r)):int(np.ceil(r)) + 1])
    mk = {k: c >= 0.5 for k, c in pecas.items()}; todas = np.logical_or.reduce(list(mk.values())); conc = np.zeros((128, 128), bool)
    for m in mk.values():
        conc |= ndi.binary_closing(np.pad(m, 4), structure=disco(2.0))[4:-4, 4:-4] & ~m
    conc |= ndi.binary_closing(np.pad(todas, 4), structure=disco(1.5))[4:-4, 4:-4] & ~todas
    conc &= ~todas
    return np.maximum(h, 0.9 * np.clip(ndi.gaussian_filter(conc.astype(np.float32), 0.6) * 1.6, 0, 1))


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); _, info = RC.fundo_limpo(jp, en)
    C = fundo_128(); bg, fi = fundo_rgba(C, jp, en, info)
    pecas, c_hib = letras_hibrida(info)
    pecas["R"] = perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], DESLOC_E[0], 0), DESLOC_E[1], 1)
    D, qs, tab, rt = quantis_en(en, info)
    h = camada_vermelha(pecas, D, qs, tab)
    livre = ~(fi["personagem"] | ndi.binary_dilation(fi["cranio"], iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    x = np.concatenate([VERM * h[..., None], h[..., None] * 255], -1) + pm(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    bruto = RC.de_pm(x)
    tc = np.array([[255, 255, 255, 0]], np.uint8); vis = bruto[..., 3] > 0
    q, err = PR.refina(tc, bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = q
    camadas = {"ORN149_ornament_nova.png": o, "fundo_limpo.png": RC.de_pm(pm(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca.png": RC.de_pm(np.concatenate([VERM * h[..., None], h[..., None] * 255], -1)),
               "EN_lettering.png": RC.de_pm(np.concatenate([np.full(3, 255.) * rt.cw[..., None], rt.cw[..., None] * 255], -1)),
               "EN_contorno_fumaca.png": RC.de_pm(np.concatenate([VERM * (rt.h * (rt.cw < 0.5))[..., None], (rt.h * (rt.cw < 0.5))[..., None] * 255], -1)),
               "anterior_lettering.png": RC.de_pm(np.concatenate([np.full(3, 255.) * c_hib[..., None], c_hib[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a, b: round(float(ndi.distance_transform_edt(~mk[a])[mk[b]].min()), 2)
    alt = lambda m: int(np.ptp(np.where(m.any(1))[0]) + 1)
    enreg = np.zeros((128, 128), bool); enreg[0:72, 55:128] = True; enreg[42:70, 58:90] = False
    cw_en = np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255, 0, 1) * enreg
    ff, _ = RC.fundo_limpo(jp, en)
    res = dict(fundo=str(FUNDO.relative_to(IF)), fundo_sha256=hashlib.sha256(FUNDO.read_bytes()).hexdigest(), registro_fundo=REG,
               letras_de=str(HIB.relative_to(IF)), deslocamento_E_px=DESLOC_E, letras=len(ids), alturas={k: alt(m) for k, m in mk.items()},
               folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum()), EN=int((en[..., 3] == 0).sum())),
               alfa_fundo_vs_JP_fora_do_texto=dict(media=round(float(np.abs(bg[..., 3] - jp[..., 3])[~fi["txtJ"]].mean()), 1)),
               cranio_px=int(fi["cranio"].sum()), personagem_sem_tinta=bool((h[fi["personagem"]] == 0).all() and (cl[fi["personagem"]] == 0).all()),
               aneis_sobre_escuro=dict(EN=BE.aneis_escuro(en, cw_en, ff.astype(np.float32), info), nova=BE.aneis_escuro(o, cl, ff.astype(np.float32), info)),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_nova.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
