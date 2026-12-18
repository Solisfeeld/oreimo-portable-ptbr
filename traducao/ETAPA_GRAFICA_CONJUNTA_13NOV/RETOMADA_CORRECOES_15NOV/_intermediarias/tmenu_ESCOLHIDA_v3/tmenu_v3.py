#!/usr/bin/env python3
"""Retomada 16/11 — botões Iniciar/Ajuda/Sair (bd_tmenu.gim) v3, Discos 1 e 2. Cópia isolada (v1 e v2 preservadas).

Pedido do Mike (v2 não aprovada): fonte da candidata anterior SEM alargar as letras (a v2 alargou "Sair" ~40 % e parecia
outra fonte); um pouco maior/mais presente; larguras naturais (Sair pode ficar mais curto que やめる); texto reto; manchas
fiéis ao JP, sem saliências e sem apagar pincelada legítima; o texto pode passar da mancha.

Manchas: as três manchas JP de cada disco são a MESMA pincelada deslocada (IoU 0,99; D1 desloc. (2,−3) e (1,−1); D2 (0,−3)
e (0,−1)); só diferem onde o texto JP/EN cobria a borda. Cada botão MANTÉM os seus próprios pixels; só os pixels que
eram texto (e a borda antisserrilhada dele) recebem os pixels reais da mesma posição da pincelada nos outros dois botões
(onde lá não havia texto); dentro da mancha coberta nos três, a cor da mancha. Nada é desenhado; nenhuma morfologia.
Texto: Barlow Condensed ExtraBold (a fonte da v1), anatomia intacta (sem escala horizontal), maiúscula CAP px (v1: 17),
espaçamento extra só até TRK_MAX px e só para aproximar a largura do japonês; reto; centro no meio visual da mancha;
mesma geometria nas duas colunas; cores do JP; P8 (≤ 256 cores).

  tmenu_v3.py DISCO SAIDA.png [--cap 19] [--trk-max 0.8]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tmenu_v2 as v2  # noqa: E402  (jp_tex, mascaras [texto JP = diferença entre as colunas], cores_texto, largura_jp, centro_visual)

K = 8


def alinhamentos(al):
    """deslocamento (dx, dy) de cada linha (1, 2) que a alinha à linha 0 (máscara da mancha)"""
    ref = al[0:56, 0:128]
    out = [(0, 0)]
    for r in (1, 2):
        c = al[r * 56:(r + 1) * 56, 0:128]
        best = min(((np.abs(np.roll(np.roll(c, dy, 0), dx, 1) - ref).sum(), (dx, dy)) for dy in range(-5, 6) for dx in range(-5, 6)))
        out.append(best[1])
    return out


def mancha_v3(a):
    """devolve a textura com o texto JP trocado pela pincelada real (dos outros botões); relatório"""
    a = a.copy()
    T = v2.mascaras(a)
    Td = cv2.dilate(T.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0      # texto + borda antisserrilhada
    al = a[..., 3].astype(float) / 255
    desl = alinhamentos(al)
    preto = (a[..., 3] > 200) & ~Td
    cor = np.median(a[preto][:, :3], 0).round().astype(np.uint8)
    rel = {"deslocamentos": desl, "recuperados": 0, "cor_mancha": 0, "transparentes": 0}
    for col in (0, 1):
        x0 = col * 128
        cel = [a[r * 56:(r + 1) * 56, x0:x0 + 128].copy() for r in range(3)]
        tm = [Td[r * 56:(r + 1) * 56, x0:x0 + 128] for r in range(3)]
        # leva cada linha ao referencial da linha 0
        al_ = lambda arr, dx, dy: np.roll(np.roll(arr, dy, 0), dx, 1)
        cel0 = [al_(c, *d) for c, d in zip(cel, desl)]
        tm0 = [al_(m, *d) for m, d in zip(tm, desl)]
        for r in range(3):
            novo = cel0[r].copy()
            buraco = tm0[r]
            outras = [q for q in range(3) if q != r]
            for y, x in zip(*np.nonzero(buraco)):
                fontes = [cel0[q][y, x] for q in outras if not tm0[q][y, x]]
                if fontes:
                    novo[y, x] = fontes[0] if len(fontes) == 1 else np.round(np.mean(fontes, 0)).astype(np.uint8)
                    rel["recuperados"] += 1
                else:
                    if novo[y, x, 3] > 0:
                        novo[y, x, :3] = cor; novo[y, x, 3] = 255 if novo[y, x, 3] > 128 else novo[y, x, 3]
                        rel["cor_mancha"] += 1
            dx, dy = desl[r]
            a[r * 56:(r + 1) * 56, x0:x0 + 128] = al_(novo, -dx, -dy)
    return a, cor, rel


def fonte(cap):
    for corpo in np.arange(18, 44, 0.125):
        f = ImageFont.truetype(v2.FONTE, int(round(corpo * K)))
        bb = f.getbbox("I", anchor="ls")
        if (bb[3] - bb[1]) / K >= cap:
            return f, corpo
    return f, corpo


def palavra(texto, f, trk):
    """palavra a K× com a fonte como ela é (sem escala horizontal), espaçamento extra trk px a 1×"""
    W = int(f.getlength(texto) + (len(texto) * abs(trk) + 40) * K)
    im = Image.new("L", (W, 40 * K), 0); d = ImageDraw.Draw(im)
    x = 8 * K
    for ch in texto:
        d.text((x, 30 * K), ch, font=f, anchor="ls", fill=255)
        x += f.getlength(ch) + trk * K
    m = np.array(im)
    xs = np.nonzero(m.any(0))[0]
    return m[:, xs.min():xs.max() + 1]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--cap", type=float, default=19.0); ap.add_argument("--trk-max", type=float, default=0.8)
    o_ = ap.parse_args()
    jp = v2.jp_tex(o_.disco)
    alvos = v2.largura_jp(jp)
    branco, cor = v2.cores_texto(jp)
    a, cor_mancha, rel = mancha_v3(jp)
    f, corpo = fonte(o_.cap)
    print(f"Disco {o_.disco}: mancha — deslocamentos entre os botões {rel['deslocamentos']}; pixels de texto trocados pela pincelada real "
          f"{rel['recuperados']}, pela cor da mancha (interior coberto nos três) {rel['cor_mancha']}; cor {tuple(int(v) for v in cor_mancha)}")
    print(f"  fonte: Barlow Condensed ExtraBold, corpo {corpo:.3f} px (maiúscula {o_.cap} px; v1 17), sem escala horizontal")
    B = a[..., 3] > 128
    out = a.astype(np.float32)
    medidas = []
    for li, (txt, alvo) in enumerate(zip(v2.PALAVRAS, alvos)):
        w0 = palavra(txt, f, 0.0).shape[1] / K
        trk = float(np.clip((alvo - w0) / (len(txt) - 1), 0, o_.trk_max))
        m = palavra(txt, f, trk)
        Hm, Wm = m.shape
        yy = np.nonzero(m.any(1))[0]
        bb = B[li * 56:(li + 1) * 56, 0:128]
        ys, xs = np.nonzero(bb)
        cx, cy = v2.centro_visual(bb, Wm / K, (yy.max() + 1 - yy.min()) / K, (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2)
        tela = np.zeros((56 * K, 128 * K), np.float32)
        px = int(round(cx * K - Wm / 2)); py = int(round(cy * K - (yy.min() + yy.max() + 1) / 2))
        sub = m[max(0, -py):, max(0, -px):] / 255.0
        h = min(sub.shape[0], tela.shape[0] - max(0, py)); w = min(sub.shape[1], tela.shape[1] - max(0, px))
        tela[max(0, py):max(0, py) + h, max(0, px):max(0, px) + w] = sub[:h, :w]
        cob = cv2.resize(tela, (128, 56), interpolation=cv2.INTER_AREA)
        cc = np.nonzero(cob.max(0) >= 0.5)[0]; rr = np.nonzero(cob.max(1) >= 0.5)[0]
        fora = int(((cob >= 0.5) & ~bb).sum())
        medidas.append((txt, w0, trk, cc.max() + 1 - cc.min(), rr.max() + 1 - rr.min(), alvo, fora))
        print(f"  {txt}: natural {w0:.1f} px, espaçamento {trk:+.2f} → largura {cc.max() + 1 - cc.min()} px × altura {rr.max() + 1 - rr.min()} px"
              f" (JP {alvo}) | centro ({cx:.1f}, {li * 56 + cy:.1f}) | 0° | px de letra fora da mancha: {fora}")
        for col, c in ((0, branco), (1, cor)):
            reg = out[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128]
            k = cob[..., None]
            reg[..., :3] = reg[..., :3] * (1 - k) + np.array(c, np.float32) * k
            reg[..., 3] = np.maximum(reg[..., 3], cob * 255)
    o = out.round().clip(0, 255).astype(np.uint8)
    o[o[..., 3] == 0] = 0
    q = np.array(Image.fromarray(o, "RGBA").quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")).astype(int)
    ruins = np.abs(q - o.astype(int)).max(-1) > 40
    if ruins.any():
        pal = np.unique(q.reshape(-1, 4), axis=0)
        q[ruins] = pal[((o[ruins][:, None].astype(int) - pal[None]) ** 2).sum(2).argmin(1)]
    print(f"  quantização: erro médio {np.abs(q - o.astype(int)).mean():.2f}, máx {np.abs(q - o.astype(int)).max()}; cores {len(np.unique(q.reshape(-1, 4), axis=0))}")
    Image.fromarray(q.astype(np.uint8), "RGBA").save(o_.saida)


if __name__ == "__main__":
    main()
