#!/usr/bin/env python3
"""Retomada 15/11 — Extras do DISCO 1 (et_icon.gim.gz, 5 opções) no MESMO padrão da v4 do Disco 2 (decisão do Mike:
os dois discos seguem o mesmo critério de compactação, alinhamento e organização). Cópia isolada; a entrega do Disco 1
não é tocada.

  build/venv/bin/python extras_d1.py PASTA_SAIDA

Base: a textura PT do Disco 1 (rótulos aprovados em 31/10: M PLUS Rounded Medium 7,25, maiúsculas, marrom do JP, cada
um centrado no bloco amarelo medido no PPSSPP — imagens_texto.ET_CENTROS = 18,5 / 71,5 / 127,5 / 180,5 / 237,5).
Regras da v4 do Disco 2 aplicadas aqui:
  * ÍCONES: deslocados por inteiro (sem reamostragem) para ficar a ±0,5 px do centro do bloco — no Disco 1 estavam a
    −2 / 0 / −0,5 / −1 / −1 px → deslocamentos +2 / 0 / 0 / +1 / +1;
  * RÓTULOS: mesmo corpo (7,25) e mesma regra de largura máxima — 44 px num bloco de 62 px (o seletor do Disco 1 tem
    a mesma largura do Disco 2, medido no R15): primeiro espaçamento (até −0,6 px), depois largura das letras;
    FLUXOGRAMA (48 px) é o único acima → refeito; ÁLBUM, MÚSICAS, CENAS e LISTA O.R.E. já atendem e ficam como estão.
Cores e paleta: as da textura do Disco 1 (o marrom do rótulo refeito vai para a cor mais próxima da paleta existente).
"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FONTE = "/home/mike/Documentos/Oreimo/ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Medium.ttf"
K, CORPO, ALVO, TRK_MIN = 8, 7.25, 44.0, -0.6
CENTROS = (18.5, 71.5, 127.5, 180.5, 237.5)
ICONES = [(1, 33), (56, 88), (111, 144), (165, 195), (221, 253)]
DESLOC = [2, 0, 0, 1, 1]
ROTULOS = ["ÁLBUM", "MÚSICAS", "CENAS", "FLUXOGRAMA", "LISTA O.R.E."]
BASE = 40          # base dos rótulos do Disco 1 (imagens_texto: base na linha 40)


def linha(texto, tracking=0.0, escala=1.0):
    f = ImageFont.truetype(FONTE, int(CORPO * K))
    r = Image.new("L", (int(f.getlength(texto)) + 16 * K, 16 * K), 0)
    d = ImageDraw.Draw(r)
    x = 4.0 * K
    for c in texto:
        d.text((x, 12 * K), c, font=f, anchor="ls", fill=255)
        x += f.getlength(c) + tracking * K
    b = r.getbbox()
    r = r.crop((b[0], 0, b[2], 16 * K))
    if escala != 1.0:
        r = r.resize((max(1, int(round(r.width * escala))), r.height), Image.LANCZOS)
    return r


def main(saida):
    sai = Path(saida); sai.mkdir(parents=True, exist_ok=True)
    pt = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d1/pt/*__et_icon.gim.gz.png"))[0]).convert("RGBA"))
    a = pt.copy()
    # ícones: deslocamento inteiro das colunas de cada ícone (linhas 0–31)
    topo = a[:32].copy(); novo = np.zeros_like(topo)
    for (x0, x1), dx in zip(ICONES, DESLOC):
        novo[:, x0 + dx:x1 + dx] = topo[:, x0:x1]
    a[:32] = novo
    rgb = pt[..., :3].astype(int)
    lab = (pt[..., 3] > 200) & (rgb[..., 0] - rgb[..., 2] > 60) & (np.arange(pt.shape[0])[:, None] >= 32)
    cor = np.median(pt[lab][:, :3], 0).round().astype(int)
    rel = []
    for i, t in enumerate(ROTULOS):
        w0 = linha(t).width / K
        if w0 <= ALVO:
            rel.append(f"{t}: {w0:.1f} px — já atende (sem mudança)")
            continue
        trk = max(TRK_MIN, -(w0 - ALVO) / (len(t) - 1))
        w1 = linha(t, trk).width / K
        esc = min(1.0, ALVO / w1)
        r = linha(t, trk, esc)
        # limpa só a área do rótulo antigo (entre os vizinhos) e desenha o novo, centrado no bloco
        x0, x1 = int(CENTROS[i] - 28), int(CENTROS[i] + 28)
        a[32:, x0:x1] = 0
        tinta = Image.new("L", (a.shape[1] * K, a.shape[0] * K), 0)
        tinta.paste(r, (int(round(CENTROS[i] * K - r.width / 2)), (BASE - 12) * K), r)
        al = (np.array(tinta.resize((a.shape[1], a.shape[0]), Image.BOX)) / 255.0) ** 0.8
        m = al > 0
        a[m, :3] = cor; a[m, 3] = (al[m] * 255).astype(np.uint8)
        rel.append(f"{t}: {w0:.1f} → {r.width / K:.1f} px (espaçamento {trk:+.2f} px, largura das letras {esc:.3f}), centro {CENTROS[i]}")
    a[a[..., 3] == 0] = 0
    pal = np.unique(np.where(pt[..., 3:] == 0, 0, pt).reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    un, inv = np.unique(a.reshape(-1, 4).astype(float), axis=0, return_inverse=True)
    a = pal[((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)][inv.ravel()].reshape(a.shape).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(sai / "d1_et_icon_v4.png")
    print("d1_et_icon_v4.png | cores", len(np.unique(a.reshape(-1, 4), axis=0)), "| ícones deslocados", DESLOC)
    for x in rel:
        print("   ", x)


if __name__ == "__main__":
    main(sys.argv[1])
