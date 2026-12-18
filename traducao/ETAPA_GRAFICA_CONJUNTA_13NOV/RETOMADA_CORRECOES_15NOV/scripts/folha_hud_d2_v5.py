#!/usr/bin/env python3
"""Retomada 16/11: HUD do Disco 2 — v4 × v5 (balões refinados como no D1). Medidas no PRÓPRIO D2.
Visível = ≥ 40 % de branco, estimado no canal de maior contraste com o círculo (laranja: B 145 → 255; lilás: R 204 → 255).
  H19a: balão "vidas" v4 × v5 (0–5, 8×) com margens; H19b: balão "bloco" v4 × v5 (7 valores, 9×) com vãos e centro;
  H19c: alturas de "bloco"/"vidas" (12×); H19d: 1× nativo e 2×; H19e: capturas reais (escolha + partida) medidas."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
R = N / "recursos"; F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)
JPB = textura(2, "image_block/game_sharing/bd_blno.gim")
V4 = dict(g=R / "d2_bd_gbg_v4.png", b=JPB, z=R / "d2_bd_zano_v1.png", zl=16, bx=402)
V5 = dict(g=R / "d2_bd_gbg_v5.png", b=R / "d2_bd_blno_v1.png", z=R / "d2_bd_zano_v2.png", zl=24, bx=403)
jp = np.array(textura(2, "image_block/game_sharing/bd_gbg.gim").convert("RGB")).astype(int)
ORANGE = lambda r: (r[..., 0] > 235) & (r[..., 1] > 170) & (r[..., 1] < 225) & (r[..., 2] < 175)
LILAC = lambda r: (r[..., 2] > 225) & (r[..., 0] < 220) & (r[..., 0] > 170) & (r[..., 1] < 225)
def lim(y, cor, x0, x1):
    xs = np.where(cor(jp[y, x0:x1]))[0]; return x0 + xs.min(), x0 + xs.max()
def al_laranja(a): return np.clip((a[..., 2] - 145) / 110, 0, 1)
def al_lilas(a): return np.clip((a[..., 0] - 204) / 51, 0, 1)
def sim(v, bl, vi): return np.array(hud(v["g"], v["b"], v["z"], bl, vi, v["zl"], v["bx"], 10)).astype(int)


def medir_vidas(a):
    al = al_laranja(a.astype(float)); vis = al >= 0.4
    vid = {y: [x for x in range(lim(y, ORANGE, 420, 490)[0], 460) if vis[y, x]] for y in range(178, 198)}
    vid = {y: v for y, v in vid.items() if v}
    num = {}
    fim_vid = max(max(v) for v in vid.values()) if vid else 0
    for y in range(176, 198):
        xs = [x for x in range(fim_vid + 2, 476) if vis[y, x] and ORANGE(jp[y:y + 1, x:x + 1])[0, 0]]
        if xs: num[y] = xs
    esq = min((min(v) - lim(y, ORANGE, 420, 490)[0], y) for y, v in vid.items())
    dir_ = min((lim(y, ORANGE, 420, 490)[1] - max(v), y) for y, v in num.items())
    folga = min(min(v) for v in num.values()) - fim_vid - 1
    ys = sorted(num)
    return dict(esq=esq, dir=dir_, folga=folga, vid=(min(min(v) for v in vid.values()), fim_vid, min(vid), max(vid)),
                num=(min(min(v) for v in num.values()), max(max(v) for v in num.values()), ys[0], ys[-1]))


def marcar(im, m, X0, Y0, X1, Y1, Z):
    out = Image.fromarray(im[Y0:Y1, X0:X1].astype(np.uint8)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", out.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sx = lambda x: (x - X0) * Z; sy = lambda y: (y - Y0) * Z
    (me, ye), (md, yd) = m["esq"], m["dir"]
    a0 = lim(ye, ORANGE, 420, 490)[0]; d.rectangle((sx(a0), sy(ye + 0.3), sx(a0 + me) - 1, sy(ye + 0.7)), fill=(0, 150, 255, 255))
    d.text((sx(a0), sy(ye + 1)), str(me), fill=(0, 90, 220, 255), font=F)
    b1 = lim(yd, ORANGE, 420, 490)[1] + 1; d.rectangle((sx(b1 - md), sy(yd + 0.3), sx(b1) - 1, sy(yd + 0.7)), fill=(0, 150, 255, 255))
    d.text((sx(b1 - md), sy(yd + 1)), str(md), fill=(0, 90, 220, 255), font=F)
    d.text((sx(m["vid"][1] + 1), sy(197)), str(m["folga"]), fill=(200, 0, 120, 255), font=F)
    out.alpha_composite(ov); return out.convert("RGB")


if __name__ == "__main__":
    cel = []
    for rot, v in (("v4", V4), ("v5", V5)):
        for vi in range(6):
            a = sim(v, 101, vi); m = medir_vidas(a)
            cel.append((f"{rot} {vi}: esq {m['esq'][0]} │ vidas→nº {m['folga']} │ dir {m['dir'][0]}" + (" (simul.)" if vi >= 4 else ""), marcar(a, m, 428, 172, 480, 202, 8)))
    folha("H19a_HUD_D2_balao_vidas_v4_v5.png", "Disco 2 — balão de “vidas”: v4 × v5 (8×), margens medidas linha a linha na borda laranja do D2",
          ["Azul = borda interna laranja → conteúdo no ponto mais próximo (esquerda e direita); rosa = “vidas” → número (px).",
           "v5: “vidas” corpo 10 (= “bloco”), Bold −0,45 91 %, x 438–457; número = algarismos JP do D2 reduzidos (11×14, y 181–194, centro 188)",
           "na área de 24 px do envpsp.dat do D2 (registro das vidas 452,176,24,20)."], cel, 52 * 8, 30 * 8, ncol=6)
    # contador azul
    def medir_bloco(blno, x0, n):
        b = np.array(blno if isinstance(blno, Image.Image) else Image.open(blno))[..., 3]; cx = []
        for k, c in enumerate(f"{n:03d}"):
            vis = np.where((b[12 * int(c):12 * int(c) + 12] >= 102).any(0))[0]; cx.append((x0 + 10 * k + vis.min(), x0 + 10 * k + vis.max()))
        return cx, [cx[k + 1][0] - cx[k][1] - 1 for k in range(2)], (cx[0][0] + cx[2][1] + 1) / 2
    cel = []
    for rot, v in (("v4", V4), ("v5", V5)):
        for n in (101, 100, 83, 61, 10, 1, 0):
            a = sim(v, n, 3); cx, gaps, cen = medir_bloco(v["b"], v["bx"], n)
            X0, Y0, X1, Y1, Z = 396, 150, 440, 180, 9
            im = Image.fromarray(a[Y0:Y1, X0:X1].astype(np.uint8)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST).convert("RGBA")
            ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            sx = lambda x: (x - X0) * Z; sy = lambda y: (y - Y0) * Z
            d.line((sx(418), 0, sx(418), im.height), fill=(255, 200, 0, 220), width=2)
            d.line((sx(cen), sy(176), sx(cen), sy(179)), fill=(255, 100, 0, 255), width=3)
            for k in range(2):
                d.rectangle((sx(cx[k][1] + 1), sy(176.4), sx(cx[k + 1][0]) - 1, sy(177.2)), fill=(230, 0, 90, 255))
                d.text((sx(cx[k][1] + 1) + 1, sy(177.3)), str(gaps[k]), fill=(150, 0, 60, 255), font=F)
            im.alpha_composite(ov)
            cel.append((f"{rot} {n:03d}: vãos {gaps[0]}/{gaps[1]} · grupo {cx[0][0]}–{cx[2][1]} · centro {cen - 418:+.1f}", im.convert("RGB")))
    folha("H19b_HUD_D2_balao_bloco_v4_v5.png", "Disco 2 — balão de “bloco”: v4 × v5 (9×), vãos e centro do grupo",
          ["Amarelo = centro de “bloco” e do círculo lilás (x 418); laranja = centro do grupo; rosa = vão entre algarismos (px).",
           "v5: algarismos JP do D2 INTACTOS (só 1 −1 px e 2 +1 px na célula, como a v18 do D1); células 403/413/423 (envpsp.dat azul 423)."],
          cel, 44 * 9, 30 * 9, ncol=7)
    # alturas
    cel = []
    for rot, v in (("v4", V4), ("v5", V5)):
        g = np.array(Image.open(v["g"]).convert("RGB")).astype(float)
        for nome, (y0, y1, x0, x1), alf, cor, (cx0, cx1) in (("bloco", (150, 168, 402, 436), al_lilas, LILAC, (385, 450)), ("vidas", (178, 196, 434, 462), al_laranja, ORANGE, (420, 490))):
            al = alf(g[y0:y1, x0:x1]); vis = al >= 0.4
            for yy in range(y1 - y0):                      # só o interior do círculo (medido no JP do D2)
                try: l0, l1 = lim(y0 + yy, cor, cx0, cx1)
                except ValueError: vis[yy] = False; continue
                for xx in range(x1 - x0):
                    if not (l0 < x0 + xx < l1): vis[yy, xx] = False
            r = np.where(vis.any(1))[0]; c = np.where(vis.any(0))[0]; corpo = [y for y in r if vis[y].sum() >= 4]
            im = Image.fromarray(g[y0:y1, x0:x1].astype(np.uint8)).resize(((x1 - x0) * 12, (y1 - y0) * 12), Image.NEAREST).convert("RGBA")
            d = ImageDraw.Draw(im)
            for yy, cor in ((r.min(), (0, 120, 255)), (r.max() + 1, (0, 120, 255)), (min(corpo), (230, 0, 120)), (max(corpo) + 1, (230, 0, 120))):
                d.line((0, yy * 12, im.width, yy * 12), fill=cor + (230,), width=2)
            cel.append((f"{rot} “{nome}”: y {y0 + r.min()}–{y0 + r.max()} ({r.max() - r.min() + 1} linhas) · corpo {max(corpo) - min(corpo) + 1} · x {x0 + c.min()}–{x0 + c.max()} ({c.max() - c.min() + 1} px)", im.convert("RGB")))
    folha("H19c_HUD_D2_alturas_bloco_vidas.png", "Disco 2 — altura visível de “bloco” × “vidas” (12×)",
          "Azul = primeira/última linha visível; rosa = corpo das letras. v5: “vidas” no mesmo corpo de “bloco” (10).", cel, 34 * 12, 18 * 12, ncol=2)
    cel = []
    for rot, v in (("v4", V4), ("v5", V5)):
        for bl, vi in ((101, 3), (83, 0)):
            h = Image.fromarray(sim(v, bl, vi)[140:212, 392:480].astype(np.uint8))
            cel.append((f"{rot} {bl:03d}/{vi} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
    folha("H19d_HUD_D2_nativo.png", "Disco 2 — resolução nativa do PSP (1×) e 2×, v4 × v5", "", cel, 176, 144, ncol=4)
    X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes/H33_hud_d2_v5b")
    if not (X / "f").exists(): X = X.parent / "H32_hud_d2_v5"
    if (X / "f").exists():
        cel = []
        for nome in ("selecao_0", "selecao_4"):
            fs = sorted(glob.glob(str(X / f"sh/*_{nome}.png")))
            if fs: cel.append((f"real — escolha ({nome}, bd_sbg)", Image.open(fs[0]).convert("RGB").crop((392, 140, 480, 212)).resize((352, 288), Image.NEAREST)))
        vis_, prev = [], None
        for f in sorted(glob.glob(str(X / "f/*partida*.png"))):
            a = np.array(Image.open(f).convert("RGB")).astype(int)
            if a[150:200, 395:480].mean() < 120: continue
            h = (a[164:196, 400:476].min(-1) > 240).tobytes()
            if h != prev: vis_.append(f)
            prev = h
        for f in vis_[:6]:
            a = np.array(Image.open(f).convert("RGB")).astype(int)
            try:
                m = medir_vidas(a); lab = f"real — partida {Path(f).name.split('_')[0]}: esq {m['esq'][0]} │ {m['folga']} │ dir {m['dir'][0]}"
            except Exception:
                lab = f"real — partida {Path(f).name.split('_')[0]}"
            cel.append((lab, Image.fromarray(a[140:212, 392:480].astype(np.uint8)).resize((352, 288), Image.NEAREST)))
        folha("H19e_HUD_D2_v5_capturas.png", f"Disco 2 v5 — capturas REAIS do PPSSPP (4×), minijogo do próprio Disco 2 ({X.name.split('_')[0]})",
              "Escolha de personagem (bd_sbg) e partida (bd_gbg); margens medidas no quadro (esquerda │ vidas→nº │ direita).", cel, 352, 288, ncol=4)
