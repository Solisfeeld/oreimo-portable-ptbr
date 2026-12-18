#!/usr/bin/env python3
"""CUT_ORN47 (Disco 1) — exceção da propagação v12 (só leitura da oficial; grava só em candidatas/excecoes/CUT_ORN47/).
A oficial (build/imagens/pt_ui/CUT_ORN47.gim.png = a da entrega do Disco 1) tem a edição pixel a pixel do Mike de 25/10:
miolos das letras condensadas abertos nos pixels que ele marcou (traducao/disco1/sistema/ref_mike/pegou_ORN47_marcas_mike_1x1.png).
Compara a candidata v12 (gerada isolada por propagar_pegou_v12.py) com a oficial: pixels que mudam, e quantos dos pixels
marcados pelo Mike a v12 alteraria (conflito se > 0). Folha 3×: JP | oficial | marcas do Mike | v12 | mapa de diferenças.
"""
import json, sys
from pathlib import Path
import hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
D = (Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else PG / "candidatas") / "excecoes/CUT_ORN47"
OFI = ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png"
MAR = ROOT / "traducao/disco1/sistema/ref_mike/pegou_ORN47_marcas_mike_1x1.png"
JP = ROOT / "build/imagens/jp/image_cutin__CUT_ORN47.gim.png"
CAND = D / "CUT_ORN47_v12_candidata.png"


def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def main():
    o = np.array(Image.open(OFI).convert("RGBA")).astype(int)
    c = np.array(Image.open(CAND).convert("RGBA")).astype(int)
    j = np.array(Image.open(JP).convert("RGBA")).astype(int)
    mk = np.array(Image.open(MAR).convert("RGBA"))[..., 3] > 0
    pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    dd = np.abs(pre(c) - pre(o)).max(-1)
    dif0 = dd > 0                  # inclui o ruído da requantização (paleta nova de 256 cores)
    dif = dd > 8                   # mudança visível
    ys, xs = np.where(dif)
    conflito = int((dif & mk).sum())
    # letreiro oficial (diferença oficial × JP) que a v12 não cobriria: sobra da letra antiga?
    letra_ofi = np.abs(pre(o) - pre(j)).max(-1) > 24
    letra_v12 = np.abs(pre(c) - pre(j)).max(-1) > 24
    r = dict(oficial=str(OFI.relative_to(ROOT)), oficial_md5=md5(OFI), candidata=str(CAND.relative_to(ROOT)), candidata_md5=md5(CAND),
             marcas_mike=str(MAR.relative_to(ROOT)), pixels_marcados_mike=int(mk.sum()),
             pixels_diferentes_qualquer=int(dif0.sum()), pixels_alterados_pela_v12_mais_8=int(dif.sum()), caixa_alterada_mais_8=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())],
             pixels_marcados_que_a_v12_alteraria=conflito, conflito=conflito > 0,
             area_letreiro_oficial_px=int(letra_ofi.sum()), area_letreiro_v12_px=int(letra_v12.sum()),
             arte_jp_coberta_a_mais_px=int((letra_v12 & ~letra_ofi).sum()))
    json.dump(r, open(D / "EXCECAO_CUT_ORN47.json", "w"), indent=1, ensure_ascii=False)
    for k, v in r.items():
        print(f"{k}: {v}")
    # folha 3×
    E = 3
    def sob(a):
        im = Image.fromarray(a.astype(np.uint8), "RGBA"); bg = Image.new("RGBA", im.size, (96, 96, 96, 255)); bg.alpha_composite(im)
        return bg.convert("RGB").resize((128 * E, 128 * E), Image.NEAREST)
    mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255
    mapa[dif] = (255, 200, 0, 255); mapa[mk] = (0, 120, 255, 255); mapa[dif & mk] = (255, 0, 0, 255)
    mar = o.copy(); mar[mk] = (0, 120, 255, 255)
    pain = [("JP", sob(j)), ("OFICIAL (edição do Mike)", sob(o)), ("marcas do Mike (azul)", sob(mar)), ("v12 candidata", sob(c)),
            ("Δ>8: amarelo muda; vermelho = marca do Mike alterada", Image.fromarray(mapa).convert("RGB").resize((128 * E, 128 * E), Image.NEAREST))]
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    folha = Image.new("RGB", (len(pain) * (128 * E + 8) + 8, 128 * E + 30), (235, 235, 235)); dr = ImageDraw.Draw(folha)
    for i, (t, im) in enumerate(pain):
        x = 8 + i * (128 * E + 8); dr.text((x, 4), t, fill=(0, 0, 0), font=f); folha.paste(im, (x, 24))
    folha.save(D / "CUT_ORN47_comparacao_3x.png")


if __name__ == "__main__":
    main()
