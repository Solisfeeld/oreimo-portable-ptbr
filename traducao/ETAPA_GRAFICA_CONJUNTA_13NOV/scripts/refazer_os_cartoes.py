#!/usr/bin/env python3
"""Etapa gráfica (lote 8): cartões de personagem dos Cenários extras do DISCO 2 (image_title/os01–os07) — nome em
kanji vertical → nome em letras latinas girado 90° (lê-se de baixo para cima). Cópia isolada.

  build/venv/bin/python refazer_os_cartoes.py PASTA_SAIDA [--corpo 19]

Critério JP × EN × PT (15/11): JP = nome em kanji/hiragana (rótulo que identifica a personagem na tela de seleção
"Omake Scenario"); EN = nome romanizado girado 90°; PT anterior = JP. Função de rótulo de seleção → adaptar, como
os nomes do bd_smenu. os08–os14 (silhuetas com "???") e a marca d'água "Omake Scenario" do os_bg (inglês já no JP)
não mudam.
Medido no JP: traço branco fino (~2 px) com halo suave na cor do cartão. Não existe no disco versão do cartão sem o
nome → os traços são retirados por inpaint (TELEA) restrito à caixa do nome de cada cartão (traços finos brancos +
3 px de halo); o nome PT ocupa a mesma coluna e cobre boa parte da área. Fonte: Noto Sans CJK Regular (gótica de peso
regular, como a do JP).
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
from textura_jp import textura  # noqa: E402

FONTE = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
K = 4
# cartão: (nome, caixa do nome JP x0, y0, x1, y1)
CARTOES = {1: ("Kirino", (31, 147, 57, 201)), 2: ("Kuroneko", (29, 148, 57, 204)), 3: ("Saori", (4, 148, 33, 202)),
           4: ("Manami", (30, 121, 60, 204)), 5: ("Ayase", (29, 123, 58, 204)), 6: ("Kanako", (30, 121, 59, 200)),
           7: ("Sena", (4, 146, 34, 202))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--corpo", type=float, default=19)
    a = ap.parse_args()
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    for k, (nome, (x0, y0, x1, y1)) in CARTOES.items():
        jp = np.array(textura(2, f"image_title/image_title/os{k:02d}.gim.gz"))
        ai = jp.astype(int)
        branco = (ai[..., :3].min(-1) > 215) & (ai[..., 3] > 200)
        aberto = cv2.morphologyEx(branco.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        fino = branco & ~(cv2.dilate(aberto, np.ones((5, 5), np.uint8)) > 0)
        caixa = np.zeros(fino.shape, bool)
        caixa[y0:y1, x0:x1] = True
        fino &= caixa
        # cor do halo: anel a 2–3 px dos traços, dentro da caixa
        d = cv2.distanceTransform((~fino).astype(np.uint8), cv2.DIST_L2, 3)
        anel = (d >= 2) & (d <= 3) & caixa
        halo_cor = np.median(jp[anel][:, :3], 0)
        mask = (cv2.dilate(fino.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > 0) & (jp[..., 3] > 0)
        rgb = cv2.inpaint(np.ascontiguousarray(jp[..., :3]), mask.astype(np.uint8), 4, cv2.INPAINT_TELEA).astype(np.float32)
        # nome girado 90° (anti-horário): centro da coluna do nome JP, pé na base da caixa JP
        f = ImageFont.truetype(FONTE, int(a.corpo * K), index=0)
        bb = f.getbbox(nome, anchor="ls")
        t = Image.new("L", (bb[2] - bb[0] + 4 * K, bb[3] - bb[1] + 4 * K), 0)
        ImageDraw.Draw(t).text((2 * K - bb[0], 2 * K - bb[1]), nome, font=f, anchor="ls", fill=255)
        t = t.rotate(90, expand=True, resample=Image.BICUBIC)
        t = t.crop(t.getbbox())
        H, W = jp.shape[:2]
        camada = Image.new("L", (W * K, H * K), 0)
        cx = (x0 + x1) / 2 * K
        px, py = int(round(cx - t.width / 2)), int(round((y1 - 2) * K - t.height))
        camada.paste(t, (px, py), t)
        m4 = np.array(camada).astype(np.float32) / 255
        halo = cv2.GaussianBlur(cv2.dilate(m4, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * K + 1, 2 * K + 1))), (0, 0), 1.3 * K)
        let = cv2.resize(m4, (W, H), interpolation=cv2.INTER_AREA)
        hal = np.clip(cv2.resize(halo, (W, H), interpolation=cv2.INTER_AREA) * 0.85, 0, 1) * (jp[..., 3] > 0)
        out = rgb * (1 - hal[..., None]) + halo_cor * hal[..., None]
        out = out * (1 - let[..., None]) + 255 * let[..., None]
        o = np.dstack([out.round().clip(0, 255), jp[..., 3]]).astype(np.uint8)
        fora = (~mask) & (hal < 0.01) & (let < 0.01)
        o[fora] = jp[fora]
        pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
        flat = o.reshape(-1, 4).astype(float)
        un, inv = np.unique(flat, axis=0, return_inverse=True)
        pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
        idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
        o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)
        Image.fromarray(o, "RGBA").save(sai / f"d2_os{k:02d}_v1.png")
        print(f"d2_os{k:02d}_v1.png | {nome}: máscara {int(mask.sum())} px, halo {tuple(int(v) for v in halo_cor)}, "
              f"texto x {px / K:.0f}–{(px + t.width) / K:.0f} y {py / K:.0f}–{(py + t.height) / K:.0f}")


if __name__ == "__main__":
    main()
