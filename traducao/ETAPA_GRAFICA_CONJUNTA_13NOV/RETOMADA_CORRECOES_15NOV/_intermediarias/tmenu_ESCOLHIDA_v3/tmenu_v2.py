#!/usr/bin/env python3
"""Retomada 16/11 — botões Iniciar/Ajuda/Sair (bd_tmenu.gim, minijogo) v2, Discos 1 e 2. Cópia isolada.

Diagnóstico (medir_tmenu.py + capturas X4 JP / L8b PT):
  * JP: texto RETO — o traço longo de スタート é horizontal e as legendas Start/Help/Exit têm base a 0° ± 2° (os dois
    discos); a mancha preta é a mesma pincelada nos 3 botões (mais larga à esquerda, afinando para a direita; eixo +4°),
    idêntica no JP e no PT. No jogo (JP e PT) o botão é desenhado como está na textura, sem rotação → TIPO B (reto).
  * PT atual (entrega/F14) e v1: palavra GIRADA +1,2° / +3,9° / −3,0° ("rotação medida no JP" em 23/10 — medida no
    formato dos caracteres, não numa inclinação real) sobre a mancha JP → texto torto numa mancha reta; e mais estreita
    que o japonês (Iniciar 52–56 × スタート 66; Ajuda 46–49 × ヘルプ 55–56; Sair 31–35 × やめる 53–54).
v2:
  * mancha = a do JP (texto JP pintado com a cor da mancha); saliências com forma de letra das legendas inglesas que
    saíam da borda da mancha (pé de "Help", "Exit") removidas — só pixels que vieram do texto; pontas de pincel intactas;
  * palavra RETA (0°), mesma fonte e altura da v1 (Barlow Condensed ExtraBold, maiúscula de 17 px), mesma espessura de
    haste; largura = a do texto japonês correspondente do mesmo disco: espaçamento (até TRK_MAX px) e letras alargadas
    com a haste mantida (alarga na horizontal e devolve a haste à espessura original por erosão horizontal);
  * centro = centro visual da mancha (meio da mancha nas linhas e colunas ocupadas pelo texto, não a caixa);
  * mesma geometria nas duas colunas (branco / verde ou rosa; desloca 128 px); cores do JP do disco.

  tmenu_v2.py DISCO SAIDA.png [--trk-max 2.0]
"""
import argparse, glob
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FONTE = "/home/mike/Documentos/Oreimo/ferramentas/fontes/barlowcondensed/BarlowCondensed-ExtraBold.ttf"
K = 8
CAP = 17.0
PALAVRAS = ["Iniciar", "Ajuda", "Sair"]


def jp_tex(d):
    return np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{d}/jp/*__bd_tmenu.gim.png"))[0]).convert("RGBA"))


def mascaras(a):
    """texto JP = o que muda entre a coluna branca e a colorida (mesmo desenho deslocado 128 px); o contorno claro e
    pontilhado da mancha (Disco 2) é igual nas duas colunas e não entra"""
    pm = a[..., :3].astype(float) * a[..., 3:4] / 255
    L, R = pm[:, :128], pm[:, 128:]
    d = np.abs(L - R).max(-1) > 24
    t = np.zeros(a.shape[:2], bool)
    t[:, :128] = d; t[:, 128:] = d
    return t & (a[..., 3] > 12)


def largura_jp(a):
    """largura do texto japonês principal (katakana, sem a legenda inglesa) de cada botão, coluna branca"""
    T = mascaras(a) & (a[..., 3] > 128)
    out = []
    for lin in range(3):
        t = T[lin * 56:(lin + 1) * 56, 0:128]
        prof = t.sum(1); r = np.nonzero(prof)[0]
        meio = r.min() + 8 + int(np.argmin(prof[r.min() + 8: r.max() - 6]))
        ys, xs = np.nonzero(t[:meio])
        out.append(int(xs.max() + 1 - xs.min()))
    return out


def mancha_limpa(a):
    """texto JP → cor da mancha; saliências do texto para fora da borda removidas"""
    a = a.copy()
    T = mascaras(a)
    Td = cv2.dilate(T.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    preto = (a[..., 3] > 200) & ~Td
    cor = np.median(a[preto][:, :3], 0).round().astype(np.uint8)
    m = Td & (a[..., 3] > 0)
    a[m, :3] = cor
    F = a[..., 3] > 12
    O = cv2.morphologyEx(F.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
    rem = F & ~O & Td                                    # só pixels que eram texto (ou a borda dele)
    a[rem] = 0
    return a, cor, int(rem.sum())


def cores_texto(a):
    T = mascaras(a) & (a[..., 3] > 240)
    rgb = a[..., :3].astype(float)
    esq = T.copy(); esq[:, 128:] = False
    dir_ = T.copy(); dir_[:, :128] = False
    sat = rgb.max(-1) - rgb.min(-1)
    b = np.median(rgb[esq & (sat < 30)], 0)
    c = np.median(rgb[dir_ & (sat > 60)], 0)
    return tuple(int(round(v)) for v in b), tuple(int(round(v)) for v in c)


def fonte_cap():
    """corpo (px a K×) em que a maiúscula "I" mede CAP px"""
    for corpo in np.arange(18, 40, 0.25):
        f = ImageFont.truetype(FONTE, int(round(corpo * K)))
        bb = f.getbbox("I", anchor="ls")
        if (bb[3] - bb[1]) / K >= CAP:
            return f, corpo
    return f, corpo


def glifo(ch, f):
    r = Image.new("L", (40 * K, 40 * K), 0)
    ImageDraw.Draw(r).text((8 * K, 30 * K), ch, font=f, anchor="ls", fill=255)
    return np.array(r) > 127


def palavra(texto, f, trk, ext, s):
    """palavra a K×: letras alargadas × ext com a haste mantida (erosão horizontal), espaçamento extra trk px (1×)"""
    xs, x = [], 0.0
    for ch in texto:
        xs.append(x); x += f.getlength(ch) * ext + trk * K
    W = int(x + 40 * K)
    out = np.zeros((40 * K, W), np.uint8)
    for ch, x0 in zip(texto, xs):
        g = glifo(ch, f)
        cols = np.nonzero(g.any(0))[0]
        g = g[:, cols.min():cols.max() + 1]
        w = g.shape[1]
        gg = cv2.resize(g.astype(np.uint8) * 255, (max(1, int(round(w * ext))), g.shape[0]), interpolation=cv2.INTER_LINEAR) > 127
        n = int(round((ext - 1) * s / 2))
        if n > 0 and w > s * 1.5:
            gg = cv2.erode(gg.astype(np.uint8), np.ones((1, 2 * n + 1), np.uint8)) > 0
        xi = int(round(x0 + (cols.min() - 8 * K) * ext)) + 8 * K   # recuo esquerdo do glifo (origem de desenho em 8·K)
        out[:, xi:xi + gg.shape[1]] |= gg.astype(np.uint8) * 255
    ys, xs_ = np.nonzero(out)
    return out[:, xs_.min():xs_.max() + 1], ys.min(), 30 * K   # máscara, topo, linha de base (na máscara)


def haste(f):
    g = glifo("I", f); return int(g.any(0).sum())


def ajusta(texto, f, s, alvo, trk_max):
    """espaçamento primeiro (até trk_max px por vão, só 40 % do que falta), o resto com letras alargadas"""
    w0 = palavra(texto, f, 0.0, 1.0, s)[0].shape[1] / K
    falta = alvo - w0
    vaos = len(texto) - 1
    trk = min(trk_max, max(0.0, 0.4 * falta / vaos))
    ext = 1.0
    for _ in range(30):
        w = palavra(texto, f, trk, ext, s)[0].shape[1] / K
        if abs(w - alvo) < 0.05: break
        ext *= 1 + (alvo - w) / max(w, 1) * 0.9
    return trk, ext, w0


def centro_visual(B, larg, alt, cx0, cy0):
    """centro do texto pelo meio da mancha nas faixas que o texto ocupa (2 iterações)"""
    cx, cy = cx0, cy0
    for _ in range(3):
        x0, x1 = int(round(cx - larg / 2)), int(round(cx + larg / 2))
        y0, y1 = int(round(cy - alt / 2)), int(round(cy + alt / 2))
        meios_y = [(np.nonzero(B[:, x])[0].min() + np.nonzero(B[:, x])[0].max() + 1) / 2 for x in range(x0, x1) if B[:, x].any()]
        meios_x = [(np.nonzero(B[y])[0].min() + np.nonzero(B[y])[0].max() + 1) / 2 for y in range(y0, y1) if B[y].any()]
        cx, cy = float(np.mean(meios_x)), float(np.mean(meios_y))
    return cx, cy


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--trk-max", type=float, default=2.0)
    a_ = ap.parse_args()
    a = jp_tex(a_.disco)
    alvos = largura_jp(a)
    branco, cor = cores_texto(a)
    a, cor_mancha, n_rem = mancha_limpa(a)
    f, corpo = fonte_cap(); s = haste(f)
    print(f"Disco {a_.disco}: larguras JP {alvos}; branco {branco}, cor {cor}; mancha {tuple(cor_mancha)}; saliências removidas {n_rem} px;"
          f" corpo {corpo:.2f} (maiúscula {CAP} px), haste {s / K:.2f} px")
    B = a[..., 3] > 128
    out = a.copy().astype(np.float32)
    for li, (txt, alvo) in enumerate(zip(PALAVRAS, alvos)):
        trk, ext, w0 = ajusta(txt, f, s, alvo, a_.trk_max)
        m, topo, base = palavra(txt, f, trk, ext, s)
        Hm, Wm = m.shape
        yy = np.nonzero(m.any(1))[0]
        alt_t = (yy.max() + 1 - yy.min()) / K
        bb = B[li * 56:(li + 1) * 56, 0:128]
        ys, xs = np.nonzero(bb)
        cx, cy = centro_visual(bb, Wm / K, alt_t, (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2)
        # coloca a máscara (K×) com o centro da tinta em (cx, cy) e reduz por área
        tela = np.zeros((56 * K, 128 * K), np.float32)
        px = int(round(cx * K - Wm / 2)); py = int(round(cy * K - (yy.min() + yy.max() + 1) / 2))
        tela[max(0, py):py + Hm, max(0, px):px + Wm] = (m[max(0, -py):, max(0, -px):] / 255.0)[:tela.shape[0] - max(0, py), :tela.shape[1] - max(0, px)]
        cob = cv2.resize(tela, (128, 56), interpolation=cv2.INTER_AREA)
        cc = np.nonzero(cob.max(0) >= 0.5)[0]
        print(f"  {txt}: natural {w0:.1f} px → alvo {alvo} (JP) | espaçamento {trk:+.2f} px, letras ×{ext:.3f} (haste mantida) | "
              f"medido {cc.max() + 1 - cc.min()} px | centro ({cx:.1f}, {li * 56 + cy:.1f}) | 0°")
        for col, c in ((0, branco), (1, cor)):
            reg = out[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128]
            k = cob[..., None]
            reg[..., :3] = reg[..., :3] * (1 - k) + np.array(c, np.float32) * k
            reg[..., 3] = np.maximum(reg[..., 3], cob * 255)
    o = out.round().clip(0, 255).astype(np.uint8)
    o[o[..., 3] == 0] = 0                                   # transparente sem cor (não pesa na paleta)
    im = Image.fromarray(o, "RGBA")
    # textura P8 (256 cores) como o JP: libimagequant sem pontilhado; pixels com erro > 40 vão para a cor mais próxima
    q = np.array(im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")).astype(int)
    ruins = np.abs(q - o.astype(int)).max(-1) > 40
    if ruins.any():
        pal = np.unique(q.reshape(-1, 4), axis=0)
        q[ruins] = pal[((o[ruins][:, None].astype(int) - pal[None]) ** 2).sum(2).argmin(1)]
    print(f"  quantização: erro médio {np.abs(q - o.astype(int)).mean():.2f}, máx {np.abs(q - o.astype(int)).max()}")
    o = q.astype(np.uint8)
    Image.fromarray(o, "RGBA").save(a_.saida)
    print("  cores:", len(np.unique(o.reshape(-1, 4), axis=0)))


if __name__ == "__main__":
    main()
