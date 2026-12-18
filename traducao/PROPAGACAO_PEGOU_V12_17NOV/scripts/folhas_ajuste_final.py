#!/usr/bin/env python3
"""Folhas do ajuste fino 17/11 (só leitura): JP × PT atual (rodada 1) × nova candidata, casos corrigidos em destaque.
  A_posicao_D1.png        — D1 23/28/29/57: JP | v4 (referência do Mike) | v12 rodada 1 | v12 nova (guias: faixa do "Get!" JP)
  B_lutar_defender*.png   — CUT_ORN153/154: JP | PT atual (16 px) | nova (14 px); guias na faixa do kana (y 57–70)
  C_orn118_love*.png      — cartão dos dois abraçados (fica em INGLÊS, "LOVE"): JP | EN "LOVE" | candidata corrigida (LOVE);
                            C_..._inclinacao: eixo de cada palavra (vermelho = JP, azul = EN, verde = candidata) e centroides;
                            C_..._bordas: contorno do recorte JP sobre os três e canal alfa ampliado
  build/venv/bin/python folhas_ajuste_final.py
"""
from pathlib import Path
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
T2 = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/png/d2"
AF = PG / "ajuste_final"; R1 = PG / "candidatas"
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
sys.path.insert(0, str(Path(__file__).resolve().parent))
from orn118_love import mascaras, eixo  # noqa: E402


def sobre(p, esc, crop=None, alfa=False):
    im = Image.open(p).convert("RGBA")
    if alfa:
        bg = Image.merge("RGB", [im.getchannel("A")] * 3)
    else:
        bg = Image.new("RGBA", im.size, (96, 96, 96, 255)); bg.alpha_composite(im); bg = bg.convert("RGB")
    if crop:
        bg = bg.crop(crop)
    return bg.resize((bg.size[0] * esc, bg.size[1] * esc), Image.NEAREST)


def grade(linhas, titulos, titulo, saida, guias=None, destaque=None, esc=3, crop=None, extra=None, alfa=False, tam=(128, 128)):
    w = (crop[2] - crop[0]) * esc if crop else tam[0] * esc
    h = (crop[3] - crop[1]) * esc if crop else tam[1] * esc
    n = len(titulos)
    folha = Image.new("RGB", (n * (w + 12) + 170, len(linhas) * (h + 16) + 70), (240, 240, 240))
    d = ImageDraw.Draw(folha)
    d.text((10, 8), titulo, fill=(0, 0, 0), font=FB)
    for j, t in enumerate(titulos):
        d.text((170 + j * (w + 12), 38), t, fill=(170, 0, 0) if j == destaque else (0, 0, 0), font=F)
    for i, (rot, ps) in enumerate(linhas):
        y = 60 + i * (h + 16)
        d.text((10, y + h // 2 - 8), rot, fill=(0, 0, 0), font=F)
        for j, p in enumerate(ps):
            x = 170 + j * (w + 12)
            folha.paste(sobre(p, esc, crop, alfa), (x, y))
            for (gy, cor) in (guias or {}).get(j, []):
                yy = y + (gy - (crop[1] if crop else 0)) * esc
                d.line([(x, yy), (x + w - 1, yy)], fill=cor, width=1)
            if extra:
                extra(d, i, j, x, y, esc, crop)
            if j == destaque:
                d.rectangle([x - 3, y - 3, x + w + 2, y + h + 2], outline=(220, 0, 0), width=3)
    folha.save(saida)


def main():
    out = AF / "folhas"; out.mkdir(parents=True, exist_ok=True)
    jp1 = ROOT / "build/imagens/jp"; jp2 = ROOT / "build/imagens/disco2/jp"
    # A — posição (D1)
    linhas = [(f"D1 CUT_ORN{k}", [jp1 / f"image_cutin__CUT_ORN{k}.gim.png", RC / f"recursos/pegou_v4/d1/CUT_ORN{k}.png",
                                  R1 / f"D1/CUT_ORN{k}.png", AF / f"candidatas/D1/CUT_ORN{k}.png"]) for k in ("23", "28", "29", "57")]
    g = [(81, (0, 200, 255)), (125, (0, 200, 255))]
    grade(linhas, ["JP", "v4 (referência)", "PT atual (v12 rodada 1)", "NOVA (topo no topo do Get!)"],
          "Posição — D1 23/28/29/57 ('Get!' JP em y 81–124; linhas azuis). Os outros 115 não mudam.", out / "A_posicao_D1.png",
          guias={j: g for j in range(4)}, destaque=3)
    # B — LUTAR / DEFENDER
    linhas = [(f"D2 CUT_ORN{k}", [jp2 / f"image_cutin__CUT_ORN{k}.gim.png", R1 / f"D2/CUT_ORN{k}.png",
                                  AF / f"candidatas/D2/CUT_ORN{k}.png"]) for k in (153, 154)]
    g = [(57, (0, 200, 255)), (71, (0, 200, 255))]
    grade(linhas, ["JP", "PT atual (texto 16 px)", "NOVA (texto 14 px = kana)"],
          "LUTAR / DEFENDER — mesma altura do kana JP (linhas azuis: topo e base do kana, y 57–70)", out / "B_lutar_defender.png",
          guias={j: g for j in range(3)}, destaque=2)
    grade(linhas, ["JP", "PT atual (16 px)", "NOVA (14 px)"], "LUTAR / DEFENDER — texto ampliado 6× (guias: faixa do kana)",
          out / "B_lutar_defender_zoom.png", guias={j: g for j in range(3)}, destaque=2, esc=6, crop=(14, 44, 114, 84))
    # C — ORN118 (LOVE)
    orn = [T2 / "jp/image_ornament__ORN118.gim.png", T2 / "en/image_ornament__ORN118.gim.png", AF / "orn118/d2_ORN118_ornament_love.png"]
    linhas = [("cut-in", [jp2 / "image_cutin__CUT_ORN118.gim.png", T2 / "en/image_cutin__CUT_ORN118.gim.png", AF / "candidatas/D2/CUT_ORN118.png"]),
              ("ícone (Lista O.R.E.)", orn)]
    tit = ["JP", "EN 'LOVE' (base aprovada)", "CANDIDATA corrigida (LOVE)"]
    grade(linhas, tit, "D2 ORN118 — cartão dos dois abraçados: fica em INGLÊS ('LOVE'); só acabamento corrigido", out / "C_orn118_love.png", destaque=2)
    # inclinação / posição: eixo principal de cada palavra (texto da coluna) + o do JP, e centroides
    eixos = []
    for p in orn:
        a = np.array(Image.open(p).convert("RGBA")).astype(int)
        eixos.append([eixo(m) for m in mascaras(a)])
    crop = (4, 34, 124, 100)

    def tracos(d, i, j, x, y, esc, crop_):
        for (ang, cx, cy), cor in ((eixos[0][0], (255, 0, 0)), (eixos[0][1], (255, 0, 0))) + tuple(
                (e, (0, 90, 255) if j == 1 else (0, 170, 0)) for e in eixos[j]) if j else (((eixos[0][0], (255, 0, 0)), (eixos[0][1], (255, 0, 0)))):
            t = np.radians(ang); L = 22
            px, py = (cx + 0.5 - crop_[0]) * esc + x, (cy + 0.5 - crop_[1]) * esc + y
            d.line([(px - L * esc * np.cos(t), py - L * esc * np.sin(t)), (px + L * esc * np.cos(t), py + L * esc * np.sin(t))], fill=cor, width=2)
            d.ellipse([px - 4, py - 4, px + 4, py + 4], outline=cor, width=2)
        if j:
            d.text((x + 6, y + 4), "  ".join(f"{e[0]:.1f}°" for e in eixos[j]) + f"  (JP {eixos[0][0][0]:.1f}° / {eixos[0][1][0]:.1f}°)",
                   fill=(255, 255, 255), font=F)
        else:
            d.text((x + 6, y + 4), "  ".join(f"{e[0]:.1f}°" for e in eixos[0]), fill=(255, 255, 255), font=F)
    grade([("texto 6×", orn)], tit, "Inclinação e posição — eixo de cada palavra: vermelho = JP (referência), azul = EN, verde = candidata",
          out / "C_orn118_love_inclinacao.png", destaque=2, esc=6, crop=crop, extra=tracos)
    # bordas: contorno do recorte JP desenhado sobre os três; alfa ampliado nos cantos
    ja = np.array(Image.open(orn[0]).convert("RGBA"))[..., 3]
    cnt = max(cv2.findContours((ja > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0, :]

    def contorno(d, i, j, x, y, esc, crop_):
        pts = [((px + 0.5 - crop_[0]) * esc + x, (py + 0.5 - crop_[1]) * esc + y) for px, py in cnt
               if crop_[0] <= px < crop_[2] and crop_[1] <= py < crop_[3]]
        for q in pts:
            d.point(q, fill=(0, 255, 255))
    for nome, cr in (("esq_inf", (2, 70, 42, 100)), ("dir_sup", (90, 30, 126, 60))):
        grade([("cor", orn), ("alfa (recorte)", orn)][:1], tit, f"Bordas — canto {nome} (8×); pontos ciano = recorte do JP",
              out / f"C_orn118_love_bordas_{nome}.png", destaque=2, esc=8, crop=cr, extra=contorno)
        grade([("alfa", orn)], tit, f"Bordas — canal alfa, canto {nome} (8×): a candidata = JP",
              out / f"C_orn118_love_alfa_{nome}.png", destaque=2, esc=8, crop=cr, alfa=True)
    peq = [T2 / "jp/image_main__ORN118.gim.png", T2 / "en/image_main__ORN118.gim.png", AF / "orn118/d2_ORN118_main_love.png"]
    w, h = Image.open(peq[0]).size
    grade([("ícone pequeno", peq), ("alfa", peq)][:1], tit, "Ícone pequeno (6×)", out / "C_orn118_love_pequeno.png", destaque=2, esc=6, tam=(w, h))
    grade([("alfa", peq)], tit, "Ícone pequeno — canal alfa (6×)", out / "C_orn118_love_pequeno_alfa.png", destaque=2, esc=6, tam=(w, h), alfa=True)
    print("folhas:", sorted(p.name for p in out.iterdir()))


if __name__ == "__main__":
    main()
