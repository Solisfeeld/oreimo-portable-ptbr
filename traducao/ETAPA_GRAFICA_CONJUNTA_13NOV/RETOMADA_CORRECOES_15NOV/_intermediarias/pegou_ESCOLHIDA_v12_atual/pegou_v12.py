#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v12: UM desenho-mestre (mesma geometria em todos os cut-ins), com a altura do "Get!" JP e
uma largura única que cabe em todos; só a posição muda por cut-in (translação de px inteiros → geometria idêntica pixel a
pixel).

Desenho-mestre (alta resolução, HR px por px de 1×):
  * letras = as da v11 (contornos do Figma + "o" da ref5, cada uma com a escala h/v e a posição ajustadas à ref5 —
    _intermediarias/pegou_v11/ajuste_ref5.json), em escala uniforme até a ALTURA das letras (P topo → pé do g) = ALT px;
  * para caber na LARGURA-MESTRE sem compressão global, cada letra (menos o "!") é condensada como num desenho condensado:
    a largura cai, mas a espessura das hastes é preservada na fração ALFA (reduz-se em escala horizontal c1 e
    engrossa-se na horizontal por morfologia até a haste voltar a s·(1 − (1−ALFA)(1−c)); miolos e curvas estreitam);
  * vãos entre letras = os da ref5 × c, com no mínimo VAO_MIN px a 1× entre preenchimentos;
  * c (o mesmo para P, e, g, o, u) por busca binária até a largura da palavra (pixels ≥ 0,5 a 1×) = LARG.
Posição por cut-in: x — centro visual (média do meio da caixa com o centroide) o mais perto possível do centro visual do
"Get!"; y — mesma faixa vertical do "Get!" (meio da caixa no meio da caixa do "Get!"). Limites: contorno e sombra dentro do
quadro (preenchimento entre x 2 e x 124, y ≤ 124).

  pegou_v12.py SAIDA [--ks D1:5,D1:10,D2:113] [--alt 44] [--larg 118] [--alfa 0.5] [--ajuste-x k:px,...] [--png-mestre ARQ]
"""
import argparse, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_v9 as v9, pegou_v10 as v10  # noqa: E402
rp = v9.rp

AJUSTE = Path(__file__).resolve().parents[1] / "_intermediarias/pegou_v11/ajuste_ref5.json"
S0 = 1 / 1.930
HR = 16          # px de alta resolução por px de 1×
K = 4            # resolução da camada do gerador (forma/contorno)
VAO_MIN = 1.0
MESTRE = {}
AJUSTE_X = {}     # k → px inteiros (--ajuste-x), escolhido pela medida pixel a pixel do centro visual


def _glifos():
    if not v9.GLIFOS:
        v9.GLIFOS.update(v9._extrai())
    al, ox, oy, _ = v10.o_novo()
    return {**{k: v9.GLIFOS[k][0] for k in "Pegu!"}, "o": al}


def _haste(b):
    """espessura típica das hastes verticais (px HR): mediana das corridas horizontais na faixa 30–70 % da altura,
    sem as corridas longas (barras/curvas horizontais)"""
    ys = np.where(b.any(1))[0]
    y0, y1 = ys.min(), ys.max()
    runs = []
    for y in range(int(y0 + 0.3 * (y1 - y0)), int(y0 + 0.7 * (y1 - y0))):
        lin = np.r_[0, b[y].astype(np.int8), 0]
        d = np.diff(lin)
        ini, fim = np.where(d == 1)[0], np.where(d == -1)[0]
        runs += list(fim - ini)
    runs = np.array(runs)
    W = b.any(0).sum()
    runs = runs[runs < 0.5 * W] if (runs < 0.5 * W).any() else runs
    return float(np.median(runs))


def letra_hr(g, sx, sy, k, c, alfa, condensa=True):
    """glifo → binário HR na escala k (px de 1× por px da ref5) com escala h/v da ref5; condensado a c preservando hastes"""
    w = g.shape[1] * S0 * sx * k * HR; h = g.shape[0] * S0 * sy * k * HR
    base = cv2.resize(g, (max(1, int(round(w))), max(1, int(round(h)))), interpolation=cv2.INTER_CUBIC)
    b = cv2.GaussianBlur(base, (0, 0), HR * 0.15) > 0.5
    if not condensa or c >= 0.999:
        return b, 1.0
    W = b.any(0).sum(); s = _haste(b)
    s_alvo = s * (1 - (1 - alfa) * (1 - c))
    c1 = (c * W - s_alvo) / (W - s)                # escala horizontal antes de engrossar
    d = max(0.0, (s_alvo - c1 * s) / 2)            # engrossa d px HR de cada lado (só na horizontal)
    bb = cv2.resize(b.astype(np.uint8) * 255, (max(1, int(round(b.shape[1] * c1))), b.shape[0]), interpolation=cv2.INTER_AREA) > 127
    n = int(round(d))
    if n > 0:
        bb = cv2.dilate(bb.astype(np.uint8), np.ones((1, 2 * n + 1), np.uint8)) > 0
    return bb, c1


def monta(k, c, alfa, vaos):
    """palavra binária HR; vaos[i] = vão (px de 1×) depois da letra i. Devolve (img HR, x das letras)"""
    aj = json.loads(AJUSTE.read_text()); G = _glifos()
    partes = []
    for ch in "Pegou!":
        p = aj[ch]
        b, _ = letra_hr(G[ch], p["sx"], p["sy"], k, c, alfa, condensa=(ch != "!"))
        ys = np.where(b.any(1))[0]; xs = np.where(b.any(0))[0]
        topo = p["ty"] * k * HR + ys.min()             # topo do preenchimento (HR, referencial da ref5)
        partes.append((b[ys.min():ys.max() + 1, xs.min():xs.max() + 1], topo))
    topo0 = min(t for _, t in partes); fundo = max(t + b.shape[0] for b, t in partes)
    H = int(np.ceil(fundo - topo0)) + 2 * HR
    Wt = sum(b.shape[1] for b, _ in partes) + int(sum(vaos) * HR) + 4 * HR
    img = np.zeros((H, Wt), np.uint8)
    x = 2 * HR
    for i, (b, t) in enumerate(partes):
        y = int(round(t - topo0)) + HR
        img[y:y + b.shape[0], x:x + b.shape[1]] |= b
        x += b.shape[1] + (int(round(vaos[i] * HR)) if i < len(vaos) else 0)
    return img


def para_1x(img, fase_x=0, fase_y=0):
    """HR → cobertura a 1× (área); recorta na caixa dos pixels ≥ 0,02"""
    h, w = img.shape
    pad = np.zeros((h + 2 * HR, w + 2 * HR), np.float32)
    pad[HR + fase_y:HR + fase_y + h, HR + fase_x:HR + fase_x + w] = img
    H1, W1 = pad.shape[0] // HR, pad.shape[1] // HR
    m = cv2.resize(pad[:H1 * HR, :W1 * HR], (W1, H1), interpolation=cv2.INTER_AREA)
    return m


def medidas_1x(m):
    ys, xs = np.where(m >= 0.5)
    return xs.max() + 1 - xs.min(), ys.max() + 1 - ys.min()


def mestre(alt, larg, alfa, log=print):
    """procura k (altura) e c (largura) até a palavra a 1× medir exatamente alt × larg px (cobertura ≥ 0,5)"""
    aj = json.loads(AJUSTE.read_text()); G = _glifos()
    # vãos da ref5 (px da ref5) entre preenchimentos: das posições ajustadas
    def caixa_ref(ch):
        p = aj[ch]; g = G[ch]
        b = cv2.resize(g, (int(round(g.shape[1] * S0 * p["sx"] * 8)), int(round(g.shape[0] * S0 * p["sy"] * 8))), interpolation=cv2.INTER_AREA) > 0.5
        xs = np.where(b.any(0))[0]
        return p["tx"] + xs.min() / 8, p["tx"] + (xs.max() + 1) / 8
    cx = [caixa_ref(ch) for ch in "Pegou!"]
    vaos_ref = [cx[i + 1][0] - cx[i][1] for i in range(5)]
    k = alt / 55.0
    for _ in range(12):
        lo, hi = 0.55, 1.0
        for _ in range(18):
            c = (lo + hi) / 2
            vaos = [max(VAO_MIN + 0.6, v * k * c) for v in vaos_ref]     # +0,6: margem p/ a borda suave a 1×
            img = monta(k, c, alfa, vaos)
            w1, h1 = medidas_1x(para_1x(img))
            if w1 > larg:
                hi = c
            else:
                lo = c
        c = lo
        vaos = [max(VAO_MIN + 0.6, v * k * c) for v in vaos_ref]
        img = monta(k, c, alfa, vaos)
        w1, h1 = medidas_1x(para_1x(img))
        if h1 == alt and w1 == larg:
            break
        k *= alt / h1 if h1 != alt else 1.0
        if h1 == alt and w1 != larg:
            k *= 1.0005
    log(f"mestre: altura {h1} px, largura {w1} px (alvos {alt} × {larg}); k {k:.4f} px/px-ref5; condensação c = {c:.3f} "
        f"(hastes preservadas a {alfa:.0%}); vãos (1×) {[round(v, 2) for v in vaos]}")
    return img, dict(k=k, c=c, vaos=vaos, alt=h1, larg=w1, alfa=alfa, vaos_ref=vaos_ref)


def camada_v12(est, ESP_MIN, corte_haste, gancho, desce, Kx=4):
    """mesma interface de refazer_pegou.camada: posiciona o mestre (translação inteira a 1×)"""
    m1 = MESTRE["m1"]                       # cobertura a 1× (recortada)
    letra4 = MESTRE["m4"]                   # cobertura a 4× (recortada, alinhada a m1)
    ys, xs = np.where(est["miolo"])
    gx = ((xs.min() + xs.max() + 1) / 2 + xs.mean() + 0.5) / 2
    gy0, gy1 = ys.min(), ys.max() + 1
    b = m1 >= 0.5
    yy, xx = np.where(b)
    mx = ((xx.min() + xx.max() + 1) / 2 + xx.mean() + 0.5) / 2          # centro visual do mestre (no recorte)
    bx0, bx1, by0, by1 = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1
    esp, (dxs, dys, sg, _) = est["espessura"], est["sombra"]
    cands = []
    for X in range(-10, 40):
        x0, x1 = X + bx0, X + bx1
        if x0 < esp or x1 > 128 - esp - dxs:
            continue
        cands.append((abs(X + mx - gx), X))
    X = min(cands)[1]
    # correção medida pixel a pixel na imagem final (medir_png_letreiro.py): px inteiros, para a geometria seguir idêntica
    X += AJUSTE_X.get(est["k"], 0)
    meio_get = (gy0 + gy1) / 2
    ycands = []
    for Y in range(40, 110):
        y0, y1 = Y + by0, Y + by1
        if y1 > 128 - esp - dys:
            continue
        ycands.append((abs((y0 + y1) / 2 - meio_get), -Y, Y))
    Y = min(ycands)[2]
    cl = np.zeros((128, 128), np.float32)
    h, w = m1.shape
    cl[Y:Y + h, X:X + w] = m1
    L4 = np.zeros((128 * K, 128 * K), np.float32)
    L4[Y * K:Y * K + letra4.shape[0], X * K:X * K + letra4.shape[1]] = letra4
    dist = cv2.distanceTransform(((L4 < 0.5) * 255).astype(np.uint8), cv2.DIST_L2, 5)
    forma = np.maximum(np.clip(esp * K - dist + 0.5, 0, 1), L4)
    cf = cv2.resize(forma, (128, 128), interpolation=cv2.INTER_AREA)
    cf = np.maximum(cf, cl)
    bb = cl >= 0.5
    yy, xx = np.where(bb)
    cvx = ((xx.min() + xx.max() + 1) / 2 + xx.mean() + 0.5) / 2
    info = dict(X=X, Y=Y, letra_x=(int(xx.min()), int(xx.max() + 1)), letra_y=(int(yy.min()), int(yy.max() + 1)),
                larg=int(xx.max() + 1 - xx.min()), alt=int(yy.max() + 1 - yy.min()), centro_vis_x=round(cvx, 2),
                centro_get_x=round(gx, 2), dx=round(cvx - gx, 2), meio_y=(yy.min() + yy.max() + 1) / 2, meio_get_y=meio_get,
                centroide_y=round(yy.mean() + .5, 2), centroide_get_y=round(ys.mean() + .5, 2))
    MESTRE.setdefault("pos", {})[est["k"]] = info
    MESTRE.setdefault("cl", {})[est["k"]] = cl
    return cl, cf, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--ks", default="D1:5,D1:10,D2:113")
    ap.add_argument("--alt", type=int, default=44); ap.add_argument("--larg", type=int, default=118)
    ap.add_argument("--alfa", type=float, default=0.5); ap.add_argument("--png-mestre", default=None)
    ap.add_argument("--ajuste-x", default="", help="k:px,... (ex.: 5:-1,10:-1,113:-1)")
    a = ap.parse_args()
    AJUSTE_X.update({int(kv.split(":")[0]): int(kv.split(":")[1]) for kv in a.ajuste_x.split(",") if kv})
    img, par = mestre(a.alt, a.larg, a.alfa)
    # cobertura a 1× e a 4× com a mesma origem (recorte comum: múltiplos de HR)
    m1 = para_1x(img); m4 = cv2.resize(np.pad(img.astype(np.float32), ((HR, HR), (HR, HR)))[:m1.shape[0] * HR, :m1.shape[1] * HR],
                                       (m1.shape[1] * K, m1.shape[0] * K), interpolation=cv2.INTER_AREA)
    MESTRE.update(m1=m1, m4=m4, par=par)
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    np.save(sai / "mestre_1x.npy", m1)
    if a.png_mestre:
        Image.fromarray((np.clip(m1, 0, 1) * 255).astype(np.uint8)).save(a.png_mestre)
    rp.camada = camada_v12
    for item in a.ks.split(","):
        disco, k = item.split(":")
        sys.argv = ["refazer_pegou.py", disco[1], str(sai / disco), "--ks", k, "--fonte", "nunito"]
        rp.main()
    np.savez_compressed(sai / "camadas_letra.npz", **{f"k{kk}": vv for kk, vv in MESTRE["cl"].items()})
    json.dump(dict(par={kk: (vv if not isinstance(vv, np.floating) else float(vv)) for kk, vv in par.items()},
                   pos={str(kk): {a_: (b_ if not isinstance(b_, (np.floating, np.integer)) else b_.item()) for a_, b_ in vv.items()}
                        for kk, vv in MESTRE["pos"].items()}),
              open(sai / "mestre.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
