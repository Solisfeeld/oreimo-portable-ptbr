#!/usr/bin/env python3
"""Folhas e validação do PODRE final (arte do Mike): captura × textura (mesma geometria) × mapa de diferenças; representações; ciclo GIM."""
import sys, numpy as np, hashlib, json, cv2
from pathlib import Path
from types import SimpleNamespace
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from oreimo_core.scene_images import encode_to_gim
from oreimo_core.vendor_gim.gim import gim2png
R = OUT / "candidatas/d2/records"; B = "/home/mike/Documentos/Oreimo/build/imagens/disco2/"
cap = Image.open(OUT / "referencias_mike/ORN149_PODRE_APROVADO_arte_do_Mike.png").convert("RGB")
C = np.array(cap).astype(np.float32)[6:179, 4:174]
t = np.array(Image.open(R / "ORN149_ornament.png").convert("RGBA")).astype(np.float32)
sob = t[..., :3] * t[..., 3:] / 255 + 255 * (1 - t[..., 3:] / 255)
uu, vv = np.meshgrid((np.arange(170) + 0.5) * 128 / 170 - 0.5, (np.arange(173) + 0.5) * 128 / 173 - 0.5)
volta = cv2.remap(sob, uu.astype(np.float32), vv.astype(np.float32), cv2.INTER_NEAREST)
d = np.abs(volta - C).max(-1)
pura = cv2.resize(cv2.resize(C, (128, 128), interpolation=cv2.INTER_AREA), (170, 173), interpolation=cv2.INTER_NEAREST)
d0 = np.abs(pura - C).max(-1)
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
Z = 3
big = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((170 * Z, 173 * Z), Image.NEAREST)
heat = np.zeros((173, 170, 3)); heat[..., 0] = np.clip(d * 3, 0, 255); heat[..., 1] = np.clip(d * 3 - 255, 0, 255)
cinza = t[..., :3] * t[..., 3:] / 255 + 110 * (1 - t[..., 3:] / 255)
painel = [("1 Sua edição (captura)", big(C)), ("2 Nova candidata (sobre branco, mesma geometria)", big(volta)), ("3 Diferença por pixel (×3)", big(heat))]
o = Image.new("RGB", (16 + 3 * (170 * Z + 16) + 16 + 256 + 16, 40 + 173 * Z + 16), (32, 32, 32)); dd = ImageDraw.Draw(o)
for i, (n, im) in enumerate(painel):
    x = 16 + i * (170 * Z + 16); dd.text((x, 10), n, font=f, fill=(255, 255, 255)); o.paste(im, (x, 40))
x = 16 + 3 * (170 * Z + 16); dd.text((x, 10), "textura 1× e 2× (sobre cinza)", font=f, fill=(255, 255, 255))
g = Image.fromarray(cinza.astype(np.uint8)); o.paste(g, (x, 40)); o.paste(g.resize((256, 256), Image.NEAREST), (x, 40 + 140))
o.save(OUT / "folhas/ORN149_PODRE_final_arte_mike.png")
def comp(p, fundo=(255, 255, 255)):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, fundo + (255,)); bg.alpha_composite(im); return bg.convert("RGB")
rows = [("ícone 128", [B + "en/image_ornament__ORN149.gim.png", R / "ORN149_ornament.png"], (256, 256)),
        ("ícone pequeno 64×48", [B + "en/image_main__ORN149.gim.png", R / "ORN149_main.png"], (256, 192)),
        ("cut-in", [B + "en/image_cutin__CUT_ORN149.gim.png", R / "cutins/D2/CUT_ORN149.png"], (256, 256))]
o2 = Image.new("RGB", (16 + 2 * (256 + 16) + 2 * (128 + 16), 40 + sum(sz[1] + 40 for _, _, sz in rows)), (32, 32, 32)); d2 = ImageDraw.Draw(o2); y = 10
for n, ps, sz in rows:
    d2.text((16, y), n + ": EN | PT (sua arte)  2×  e  1×", font=f, fill=(255, 255, 255)); y += 28
    for i, p in enumerate(ps):
        im = comp(p); o2.paste(im.resize(sz, Image.NEAREST), (16 + i * (256 + 16), y)); o2.paste(im, (16 + 2 * (256 + 16) + i * (128 + 16), y))
    y += sz[1] + 12
o2.save(OUT / "folhas/ORN149_PODRE_final_representacoes.png")
res = dict(diferenca_vs_sua_captura=dict(media=round(float(d.mean()), 2), p95=round(float(np.percentile(d, 95)), 2)),
           perda_inevitavel_so_pela_resolucao_128=dict(media=round(float(d0.mean()), 2), p95=round(float(np.percentile(d0, 95)), 2)))
for nome, p in (("icone_128", R / "ORN149_ornament.png"), ("icone_pequeno", R / "ORN149_main.png"), ("cutin", R / "cutins/D2/CUT_ORN149.png")):
    b = open(p, "rb").read(); g_, av = encode_to_gim(b, 5)
    with gim2png(g_, SimpleNamespace(verbose=False)) as dec:
        dd_ = np.array(dec.convert("RGBA"))
    x_ = np.array(Image.open(p).convert("RGBA")); vis = lambda q: np.where(q[..., 3:] == 0, 0, q)
    res[nome] = dict(tamanho=f"{x_.shape[1]}×{x_.shape[0]}", alfa=f"{x_[..., 3].min()}–{x_[..., 3].max()}", cores=int(len(np.unique(x_.reshape(-1, 4), axis=0))),
                     ciclo_GIM_px=int((vis(dd_) != vis(x_)).any(2).sum()), sha256=hashlib.sha256(b).hexdigest())
json.dump(res, open(R / "validacao_ORN149_final_arte_mike.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(res, ensure_ascii=False))
