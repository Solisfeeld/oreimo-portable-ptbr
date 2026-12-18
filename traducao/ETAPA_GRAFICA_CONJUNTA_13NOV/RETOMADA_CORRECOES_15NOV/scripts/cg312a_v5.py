#!/usr/bin/env python3
"""Retomada 16/11 — CG312A (Disco 2) v5: o LETTERING DO MIKE no Figma (_trabalho/cg312a/ref_figma_mike_16nov.webp,
1787×898), no tamanho que ele escolheu, integrado ao papel original. Cópia isolada; v4 e anteriores preservadas.

Escala e posição da referência no recurso (sem palpite): o papel da referência é o papel do próprio jogo — casamento da
textura (banda 1–5 px, letras e áreas brancas mascaradas) com a arte EN: correlação 0,556 em escala 0,2585 (o jogo →
referência ×3,868), deslocamento (9,75; 8,25); JP e EN têm o mesmo papel (|dif| média 0,49 fora dos textos).
Assim, x_jogo = 0,2585·x_ref + 9,75 (+ ajuste de posição) — o tamanho das letras é exatamente o do Figma.

Etapas:
  1. tinta da referência: cobertura = (papel local − luminância) / (papel local − preto), em resolução total (3,87×);
     fibras do papel que vazaram como tinta fraca saem por histerese (fica a tinta fraca ligada a núcleo ≥ 0,6: bordas de
     pincel seco e respingos);
  2. três grupos (cabeçalho, SALA DE CONSELHOS, DE VIDA) pelo centro de cada mancha;
  3. POSIÇÃO (só translação, px inteiros + a fração do registro; nenhuma escala): conjunto +DX/+DY; cabeçalho +REC px
     (recuo, como no EN +8 e no JP +22);
  4. redução por ÁREA para 1× (sem reamostragem bilinear das letras);
  5. papel: JP fora do texto JP; onde o JP tinha texto e o EN não, o papel do EN (o mesmo papel); só onde os dois
     tinham texto, reconstrução (refazer_cg312a.papel: baixa frequência + textura fina de faixas limpas);
  6. tinta preta (a dos dois originais: núcleo 0,0,0) sobre o papel: papel·(1 − cobertura); paleta P8 do JP.

  cg312a_v5.py SAIDA.png [--dx 8] [--dy -2] [--recuo 6] [--sem-ajuste]
"""
import argparse, glob, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
import refazer_cg312a as base  # noqa: E402

REF = E / "_trabalho/cg312a/ref_figma_mike_16nov.webp"
S, TX, TY = 0.2585, 9.75, 8.25
NOMES = ["cabeçalho", "SALA DE CONSELHOS", "DE VIDA"]


def tinta_ref():
    r = np.array(Image.open(REF).convert("RGB")).astype(np.float32)
    L = r.mean(-1)
    papel = cv2.GaussianBlur(cv2.dilate(L, np.ones((41, 41), np.uint8)), (0, 0), 15)
    a = np.clip((papel - L) / np.maximum(papel - 0.0, 1), 0, 1)
    a[a < 0.06] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.12).astype(np.uint8), 8)
    forte = np.zeros(n, bool); forte[np.unique(lab[a > 0.6])] = True; forte[0] = False
    a = np.where(forte[lab], a, 0).astype(np.float32)
    n, lab, st, cen = cv2.connectedComponentsWithStats((a > 0.02).astype(np.uint8), 8)
    grp = np.array([-1] + [0 if cen[i][1] < 215 else (1 if cen[i][1] < 530 else 2) for i in range(1, n)])
    return a, grp[lab]


def corridas(m, eixo):
    """comprimento da corrida de tinta antes (inclusive) de cada pixel, ao longo do eixo (0: de cima, 1: da esquerda)"""
    m = m.astype(np.int32)
    if eixo == 1:
        return corridas(m.T, 0).T
    c = np.zeros_like(m)
    c[0] = m[0]
    for y in range(1, m.shape[0]):
        c[y] = (c[y - 1] + 1) * m[y]
    return c


def pincel_seco(ahr, sel, forca=0.45, zona=7.0, semente=312):
    """falhas de pincel seco, como no letreiro EN: riscos claros NO SENTIDO DO TRAÇO, só perto das pontas (até `zona` px
    do jogo da extremidade da haste/braço), sem tocar no contorno. Inclinação dos riscos = a das hastes (tensor de
    estrutura). ahr = cobertura em alta resolução; sel = pixels das linhas grandes."""
    m = (ahr > 0.5) & sel
    Z = zona / S
    cima, esq = corridas(m, 0), corridas(m, 1)
    baixo, dire = corridas(m[::-1], 0)[::-1], corridas(m[:, ::-1], 1)[:, ::-1]
    vert = (cima + baixo) >= (esq + dire)                     # haste vertical × braço horizontal
    d_v = np.minimum(cima, baixo).astype(np.float32); d_h = np.minimum(esq, dire).astype(np.float32)
    perto = np.where(vert, d_v, d_h)
    rampa = np.clip(1 - perto / Z, 0, 1) * m
    # inclinação dominante das hastes
    mb = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)
    gx, gy = cv2.Sobel(mb, cv2.CV_32F, 1, 0), cv2.Sobel(mb, cv2.CV_32F, 0, 1)
    sel_h = (np.abs(gx) > 2 * np.abs(gy)) & (np.abs(gx) > 0.05)
    ang = float(np.degrees(np.arctan(np.median(gy[sel_h] / gx[sel_h])))) if sel_h.any() else 0.0
    rng = np.random.default_rng(semente)
    H, W = m.shape
    ruido = rng.standard_normal((H, W)).astype(np.float32)
    def riscos(r, comp, larg, giro):
        k = cv2.getGaussianKernel(int(comp * 6) | 1, comp) @ cv2.getGaussianKernel(int(larg * 6) | 1, larg).T
        M = cv2.getRotationMatrix2D((k.shape[1] / 2, k.shape[0] / 2), giro, 1.0)
        k = cv2.warpAffine(k.astype(np.float32), M, (k.shape[1], k.shape[0]))
        f = cv2.filter2D(r, -1, k / k.sum())
        return (f - f.mean()) / (f.std() + 1e-6)
    rv = riscos(ruido, 14, 1.1, ang)                           # riscos ao longo das hastes (inclinadas)
    rh = riscos(ruido, 1.1, 14, 0)                             # riscos ao longo dos braços
    r = np.where(vert, rv, rh)
    falha = np.clip((r - 0.55) / 0.9, 0, 1)
    dentro = cv2.erode(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0   # o contorno fica intacto
    out = ahr * (1 - forca * falha * rampa * dentro)
    return out, ang


def para_jogo(ahr, Tx, Ty, W=512, H=272):
    """cobertura em alta resolução → 1×: x_jogo = S·x_ref + Tx (idem y); fração do deslocamento aplicada em px da ref
    (erro ≤ 0,13 px do jogo), redução por área"""
    ix, iy = int(np.floor(Tx)), int(np.floor(Ty))
    fx, fy = int(round((Tx - ix) / S)), int(round((Ty - iy) / S))
    hr = np.pad(ahr, ((fy, 0), (fx, 0)))
    w1, h1 = int(round(hr.shape[1] * S)), int(round(hr.shape[0] * S))
    low = cv2.resize(hr, (w1, h1), interpolation=cv2.INTER_AREA)
    out = np.zeros((H, W), np.float32)
    x0, y0 = ix, iy
    sx0, sy0 = max(0, -x0), max(0, -y0)
    x0, y0 = max(0, x0), max(0, y0)
    w, h = min(W - x0, w1 - sx0), min(H - y0, h1 - sy0)
    out[y0:y0 + h, x0:x0 + w] = low[sy0:sy0 + h, sx0:sx0 + w]
    return out


def papel_limpo(jp, en):
    mj = base.mascara_texto(jp)
    lum = en[..., :3].astype(np.float32).mean(-1)
    me = (lum < 232) & (en[..., 3] > 0)
    reg = np.zeros(me.shape, bool); reg[40:225, 20:470] = True; me &= reg
    me = cv2.dilate(me.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
    mix = jp.copy()
    usa_en = mj & ~me
    mix[usa_en] = en[usa_en]
    ambos = mj & me
    return base.papel(mix, ambos), mj, me, ambos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--dx", type=int, default=8); ap.add_argument("--dy", type=int, default=-2)
    ap.add_argument("--recuo", type=int, default=6); ap.add_argument("--sem-ajuste", action="store_true")
    ap.add_argument("--seco", type=float, default=0.45, help="falhas de pincel seco nas pontas (0 = como no Figma)")
    a = ap.parse_args()
    if a.sem_ajuste:
        a.dx = a.dy = a.recuo = 0
    jp = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0]).convert("RGBA"))
    en = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/en/*__CG312A.gim.png"))[0]).convert("RGBA"))
    rgb, mj, me, ambos = papel_limpo(jp, en)
    ahr, G = tinta_ref()
    if a.seco > 0:
        ahr, ang = pincel_seco(ahr, G >= 1, forca=a.seco)
        print(f"  pincel seco: força {a.seco}, inclinação das hastes {ang:.1f}°")
    cob = np.zeros(jp.shape[:2], np.float32)
    rel = {}
    for g in range(3):
        dx = a.dx + (a.recuo if g == 0 else 0)
        c = para_jogo(np.where(G == g, ahr, 0), TX + dx, TY + a.dy)
        cob = np.maximum(cob, c)
        ys, xs = np.where(c > 0.5)
        yr, xr = np.where((G == g) & (ahr > 0.5))
        rel[NOMES[g]] = dict(ref=[int(xr.min()), int(xr.max() + 1), int(yr.min()), int(yr.max() + 1)],
                             ref_larg=int(xr.max() + 1 - xr.min()), ref_alt=int(yr.max() + 1 - yr.min()),
                             jogo=[int(xs.min()), int(xs.max() + 1), int(ys.min()), int(ys.max() + 1)],
                             jogo_larg=int(xs.max() + 1 - xs.min()), jogo_alt=int(ys.max() + 1 - ys.min()),
                             previsto_larg=round((xr.max() + 1 - xr.min()) * S, 1), previsto_alt=round((yr.max() + 1 - yr.min()) * S, 1),
                             desloc=[dx, a.dy])
    out = rgb * (1 - cob[..., None])
    o = np.dstack([out.round().clip(0, 255), jp[..., 3]]).astype(np.uint8)
    o[:, 480:] = jp[:, 480:]
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    un, inv = np.unique(o.reshape(-1, 4).astype(float), axis=0, return_inverse=True)
    o = pal[((un[:, None] - pal[None]) ** 2).sum(2).argmin(1)][inv.ravel()].reshape(o.shape).astype(np.uint8)
    Image.fromarray(o, "RGBA").save(a.saida)
    np.save(Path(a.saida).with_suffix(".cobertura.npy"), cob)
    json.dump(dict(escala=S, desloc_registro=[TX, TY], ajuste=dict(dx=a.dx, dy=a.dy, recuo_cabecalho=a.recuo), linhas=rel,
                   papel=dict(px_texto_jp=int(mj.sum()), px_do_en=int((mj & ~me).sum()), px_reconstruidos=int(ambos.sum()))),
              open(Path(a.saida).with_suffix(".json"), "w"), indent=1, ensure_ascii=False)
    print(Path(a.saida).name, "| cores", len(np.unique(o.reshape(-1, 4), axis=0)))
    for k, v in rel.items():
        print(f"  {k:<18} ref {v['ref_larg']}×{v['ref_alt']} → ×{S} = {v['previsto_larg']}×{v['previsto_alt']} | no jogo {v['jogo_larg']}×{v['jogo_alt']} "
              f"x {v['jogo'][0]}–{v['jogo'][1]} y {v['jogo'][2]}–{v['jogo'][3]} (desloc {v['desloc']})")


if __name__ == "__main__":
    main()
