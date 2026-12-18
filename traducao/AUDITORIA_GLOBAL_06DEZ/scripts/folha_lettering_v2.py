#!/usr/bin/env python3
"""Folhas e métricas da 2ª rodada do lettering do os_icon (06/12/2026). Só lê PNGs.

Para uma célula (0 = SELECT/ESCOLHER, 2 = SET?/USAR?) e uma lista de versões gera:
  * faixa do rótulo ×ESC com grade de 1 px e guias (magenta = topo das maiúsculas do JP, ciano = base) nos fundos xadrez, branco,
    preto e cinza;
  * mapa de ALFA (cinza = alfa) e mapa da TINTA (cobertura do branco), ×ESC;
  * mapa de DIFERENÇA para a 1ª versão PT da lista (vermelho = mais claro/opaco, azul = mais escuro/transparente);
  * ícone inteiro 1:1 nos 4 fundos e "SIMULAÇÃO 2× bilinear" (aproximação da filtragem do PPSSPP em 2×; NÃO é captura do jogo).
Métricas (TSV): altura e largura da tinta, massa, branco cheio, meios-tons, espessura das hastes (soma da cobertura em cortes
horizontais de traços verticais) e das barras, px de placa opaca, px de borda semitransparente, vazados (transparentes cercados
pela placa na linha) e contraformas (px de placa sem tinta dentro do retângulo da palavra).

Uso: folha_lettering_v2.py SAIDA_PREFIXO CELULA ESCALA "rot=arq.png" [...]   (rótulos sem '=')
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rotulos import fonte  # noqa: E402

FUNDOS = (("xadrez", None), ("branco", (255, 255, 255)), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)))
GUIAS = {0: (31, 36), 1: (31, 36), 2: (30, 36), 3: (30, 36)}


def xadrez(w, h, c):
    im = Image.new("RGB", (w, h), (200, 200, 200))
    d = ImageDraw.Draw(im)
    for y in range(0, h, c):
        for x in range(0, w, c):
            if (x // c + y // c) % 2:
                d.rectangle([x, y, x + c - 1, y + c - 1], fill=(150, 150, 150))
    return im


def sobre(im, cor, c):
    f = xadrez(im.width, im.height, c) if cor is None else Image.new("RGB", im.size, cor)
    f.paste(im, (0, 0), im)
    return f


def grade(im, esc, cor=(120, 120, 120)):
    d = ImageDraw.Draw(im)
    for x in range(0, im.width, esc):
        d.line([(x, 0), (x, im.height)], fill=cor)
    for y in range(0, im.height, esc):
        d.line([(0, y), (im.width, y)], fill=cor)
    return im


def cobertura(cel):
    """Cobertura do branco na faixa do rótulo (linhas 28–39) a partir da cor da placa."""
    band = cel[28:40, :44].astype(float)
    op = (band[..., 3] > 200) & (band[..., :3].min(-1) < 200)
    pl = np.median(band[op], 0)
    ch = int(np.argmin(pl[:3]))
    cov = np.clip((band[..., ch] - pl[ch]) / (255 - pl[ch]), 0, 1) * (band[..., 3] > 150)
    cov[cov < 0.04] = 0
    return cov, band[..., 3] / 255.0


def metricas(cel):
    cov, al = cobertura(cel)
    ys = np.nonzero(cov.max(1) > 0.3)[0]
    xs = np.nonzero(cov.max(0) > 0.1)[0]
    runs_h, runs_v = [], []
    for row in cov:
        s, n = 0.0, 0
        for v in list(row) + [0]:
            if v > 0.04:
                s += v; n += 1
            elif n:
                if n <= 3:
                    runs_h.append(s)
                s, n = 0.0, 0
    for col in cov.T:
        s, n = 0.0, 0
        for v in list(col) + [0]:
            if v > 0.04:
                s += v; n += 1
            elif n:
                if n <= 3:
                    runs_v.append(s)
                s, n = 0.0, 0
    y0, y1 = ys.min(), ys.max()
    x0, x1 = xs.min(), xs.max()
    placa = (cov < 0.08) & (al >= 0.9)
    borda_semi = (al > 0.05) & (al < 0.9)
    vaz = 0
    for y in range(al.shape[0]):
        o = np.nonzero(al[y] > 0.5)[0]
        if len(o):
            vaz += int((al[y, o.min():o.max() + 1] < 0.3).sum())
    contra = int(placa[y0:y1 + 1, x0:x1 + 1].sum())
    return {"altura_tinta": int(y1 - y0 + 1), "largura_tinta": int(x1 - x0 + 1), "massa": round(float(cov.sum()), 1),
            "branco_cheio": int((cov >= 0.9).sum()), "meios_tons": int(((cov > 0.04) & (cov < 0.9)).sum()),
            "espessura_hastes": round(float(np.median(runs_h)), 2) if runs_h else 0,
            "espessura_barras": round(float(np.median(runs_v)), 2) if runs_v else 0,
            "placa_opaca_px": int(placa.sum()), "borda_semitransp_px": int(borda_semi.sum()), "vazados_px": vaz,
            "contraformas_px": contra}


def main():
    pref, cel, esc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    vers = [a.split("=", 1) for a in sys.argv[4:]]
    ims = [np.array(Image.open(f).convert("RGBA")) for _, f in vers]
    y0 = cel * 40
    rec = (0, y0 + 26, 44, y0 + 40)
    W, H = 44 * esc, 14 * esc
    pad, cab = 8, 16
    linhas = len(FUNDOS) + 3          # 4 fundos + alfa + tinta + diferença
    sim_h = 40 * 2 + 4
    folha = Image.new("RGB", (pad + len(vers) * (W + pad), cab + linhas * (H + cab + pad) + 4 * (sim_h + pad) + 40),
                      (36, 36, 36))
    d = ImageDraw.Draw(folha)
    topo, base = GUIAS[cel]
    ref = None
    for k, (rot, _) in enumerate(vers):
        if "JP" not in rot and ref is None:
            ref = k
    for k, ((rot, _), A) in enumerate(zip(vers, ims)):
        x = pad + k * (W + pad)
        im = Image.fromarray(A, "RGBA")
        faixa = im.crop(rec).resize((W, H), Image.NEAREST)
        yy = cab
        for fn, cor in FUNDOS:
            d.text((x, yy), f"{rot} | {fn}", fill=(255, 255, 255), font=fonte(11))
            bg = grade(sobre(faixa, cor, esc), esc, (90, 90, 90) if cor != (0, 0, 0) else (55, 55, 55))
            g = ImageDraw.Draw(bg)
            g.line([(0, (topo - rec[1] + y0) * esc), (W, (topo - rec[1] + y0) * esc)], fill=(255, 0, 255), width=2)
            g.line([(0, (base + 1 - rec[1] + y0) * esc), (W, (base + 1 - rec[1] + y0) * esc)], fill=(0, 220, 255), width=2)
            folha.paste(bg, (x, yy + cab))
            yy += H + cab + pad
        a = A[rec[1]:rec[3], :44, 3]
        d.text((x, yy), f"{rot} | mapa de ALFA", fill=(255, 255, 255), font=fonte(11))
        folha.paste(grade(Image.fromarray(a, "L").convert("RGB").resize((W, H), Image.NEAREST), esc, (60, 60, 160)), (x, yy + cab))
        yy += H + cab + pad
        cov, _ = cobertura(A[y0:y0 + 40])
        d.text((x, yy), f"{rot} | TINTA (cobertura do branco)", fill=(255, 255, 255), font=fonte(11))
        tin = Image.fromarray((np.vstack([np.zeros((2, 44)), cov])[:14] * 255).astype(np.uint8), "L").convert("RGB")
        folha.paste(grade(tin.resize((W, H), Image.NEAREST), esc, (60, 60, 160)), (x, yy + cab))
        yy += H + cab + pad
        if ref is not None and k != ref:
            P = lambda z: np.concatenate([z[..., :3] * z[..., 3:] / 255.0, z[..., 3:]], -1)  # noqa: E731
            dd = (P(A[rec[1]:rec[3], :44].astype(float)) - P(ims[ref][rec[1]:rec[3], :44].astype(float))).mean(-1)
            mapa = np.zeros(dd.shape + (3,))
            mapa[..., 0] = np.clip(dd, 0, 255) * 2
            mapa[..., 2] = np.clip(-dd, 0, 255) * 2
            d.text((x, yy), f"{rot} | DIFERENÇA × {vers[ref][0]}", fill=(255, 255, 255), font=fonte(11))
            folha.paste(grade(Image.fromarray(np.clip(mapa, 0, 255).astype(np.uint8)).resize((W, H), Image.NEAREST), esc,
                              (70, 70, 70)), (x, yy + cab))
        yy += H + cab + pad
        icone = im.crop((0, y0, 64, y0 + 40))
        for j, (fn, cor) in enumerate(FUNDOS):
            yj = yy + j * (sim_h + pad)
            folha.paste(sobre(icone, cor, 4), (x, yj))
            sim = icone.resize((128, 80), Image.BILINEAR)
            folha.paste(sobre(sim, cor, 8), (x + 70, yj))
        if k == 0:
            d.text((x, yy + 4 * (sim_h + pad)), "1:1 e SIMULAÇÃO 2× bilinear (não é captura do jogo)", fill=(255, 255, 0),
                   font=fonte(11))
    Path(pref).parent.mkdir(parents=True, exist_ok=True)
    folha.save(f"{pref}.png")
    with open(f"{pref}_metricas.tsv", "w", encoding="utf-8") as f:
        cab_m = None
        for (rot, arq), A in zip(vers, ims):
            m = metricas(A[y0:y0 + 40])
            if cab_m is None:
                cab_m = list(m)
                f.write("versao\tarquivo\t" + "\t".join(cab_m) + "\n")
            f.write(f"{rot}\t{arq}\t" + "\t".join(str(m[c]) for c in cab_m) + "\n")
    print(f"{pref}.png", folha.size)


if __name__ == "__main__":
    main()
