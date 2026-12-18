#!/usr/bin/env python3
"""Folha (30/11) do REFINAMENTO FINAL (antisserrilhado à direita das pontas): EN original | candidata atual com sombra | nova (aa). Derivada da folha das candidatas do acabamento por vizinhança: et_bg D1, et_bg D2, et_bg2 D2 — EN original | PT anterior à V3 | NOVA.
1× (placa), 6× (início da frase), 12× ('imouto'), 24× com grade ('ore'), sem interpolação; mapa: região autorizada (núcleo + anel de
1 px), pixels alterados e pixels alterados fora da região (0)."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etbg_acabamento_halo_30nov as H  # noqa: E402
import etbg_sombra_en_30nov as S  # noqa: E402
import etbg_antisserrilhado_en_30nov as A  # noqa: E402

IF = H.IF; C = H.C; R = IF.parents[1]
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F = ImageFont.truetype(FN, 16); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 20)
REC = [("D1 et_bg", R / "build/imagens/en/image_title__image_title__et_bg.gim.gz.png", H.V3.base_d1),
       ("D2 et_bg", H.V4.EN_D2_ETBG, H.V3.base_d2_etbg), ("D2 et_bg2", H.V4.EN_D2_ETBG2, H.V3.base_d2_etbg2)]


def ler(p): return Image.open(p).convert("RGBA")


def grade(im, k):
    im = im.resize((im.width * k, im.height * k), Image.NEAREST); d = ImageDraw.Draw(im)
    if k >= 12:
        for x in range(0, im.width, k): d.line([(x, 0), (x, im.height)], fill=(120, 120, 120, 255))
        for y in range(0, im.height, k): d.line([(0, y), (im.width, y)], fill=(120, 120, 120, 255))
    return im


def palavras_en(p, x0):
    en = np.array(ler(p).convert("RGB")).astype(float); L = H.lum(en)
    esc = (L[164:173] < 160).any(0); esc[:x0] = False; xs = np.where(esc)[0]
    pal, ini, ant = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - ant > 2: pal.append((ini, ant)); ini = x
        ant = x
    pal.append((ini, ant)); return pal


Y0, Y1 = 158, 178
W = 2200; can = Image.new("RGB", (W, 14000), "white"); d = ImageDraw.Draw(can); y = 8
d.text((10, y), "Lettering dos Extras — refinamento final (30/11): EN original | candidata atual com sombra | NOVA com antisserrilhado das pontas corrigido", font=FB, fill="black"); y += 28
d.text((10, y), "Só mudam os pixels logo à DIREITA das pontas dos traços (fora da sombra (+1,+1), fora de baixo do traço, fora dos vãos de 1 px entre letras): "
       "creme claro (+10) -> meio-tom da tinta do EN (cobertura mediana medida no EN: 0,11; EN nessas posições: mediana -13). Sombra, núcleo e glifos intactos.", font=F, fill="black"); y += 22
d.text((10, y), "Referência: EN D2 et_bg (D1 e D2 et_bg — o EN do D1 tem a faixa escura atrás do texto, mostrada aqui como está); EN D2 et_bg2 (et_bg2).",
       font=F, fill="black"); y += 30
for nome, en_p, fbase in REC:
    pre_p, _, _ = H.BASES[nome]; novo_p = H.SAIDA[nome]
    _, _, nuc, pos, _ = fbase(); px0 = pos[0][1]; ws = [b for ch, a, b in pos]
    # fins de palavra PT: "ore"(3) "no"(5) "imouto"(11)
    pe = [ws[2], ws[4], ws[10]]
    cor = np.array(ler(en_p).convert("RGB")); hx = int(np.where(((cor[..., 0] > 180) & (cor[..., 1] < 120))[164:173, :120].any(0))[0].max()) + 2
    pen = palavras_en(en_p, hx)
    ims = [("EN original", ler(en_p), hx - 8, pen), ("Candidata atual com sombra", ler(S.SAIDA[nome]), px0 - 8, None), ("NOVA (antisserrilhado das pontas)", ler(A.SAIDA[nome]), px0 - 8, None)]
    d.text((10, y), nome, font=FB, fill="black"); y += 28
    x = 10
    for rot, im, a, pw in ims:
        d.text((x, y), rot + " — 1×", font=F, fill="black"); can.paste(im.convert("RGB"), (x, y + 20)); x += im.width + 20
    y += 272 + 30
    for k, rotk in ((6, "6× — 'ore no imouto ga konna'"), (12, "12× — 'imouto'"), (24, "24× com grade — 'ore'")):
        d.text((10, y), rotk, font=FB, fill="black"); y += 26
        for rot, im, a, pw in ims:
            if pw is not None:
                ini, fim = {6: (a, pw[4][1] + 3), 12: (pw[2][0] - 3, pw[2][1] + 3), 24: (a + 4, pw[0][1] + 3)}[k]
            else:
                ini, fim = {6: (a, ws[17] + 3 if len(ws) > 17 else ws[-1]), 12: (pos[5][1] - 3, pe[2] + 3), 24: (a + 4, pe[0] + 3)}[k]
            cr = grade(im.crop((ini, Y0, fim + 1, Y1)), k).convert("RGB")
            if cr.width > W - 20: cr = cr.crop((0, 0, W - 20, cr.height))
            d.text((10, y), rot, font=F, fill="black"); can.paste(cr, (10, y + 20)); y += cr.height + 26
        y += 4
    # ampliação específica da sombra: 'o' + 'r' a 24×; à direita, só a sombra (demais pixels esmaecidos)
    d.text((10, y), "Ampliação 24× ('or'): EN | atual | nova; embaixo, destaque das posições à direita das pontas (EN: mesma regra) + sombra; resto esmaecido", font=FB, fill="black"); y += 26
    nucb = nuc.astype(bool); som = H.desloca(nucb, 1, 1) & ~nucb; pts, _ = A.posicoes(nucb)
    en_a = np.array(ler(en_p).convert("RGB")).astype(float); Len = H.lum(en_a)
    bgr = np.zeros_like(en_a)
    for yy in range(160, 176):
        u, c = np.unique(en_a[yy, 386:404].astype(int), axis=0, return_counts=True); bgr[yy, :] = u[c.argmax()]
    dl = Len - H.lum(bgr); okm = np.zeros(dl.shape, bool); okm[163:174, hx:386] = True; tin = okm & (dl < -45)
    som_en = (H.desloca(tin, 1, 1) & ~tin & okm) | (A.posicoes(tin)[0] & okm)
    xx = 10
    for rot, im, a, pw, msk in [("EN", ims[0][1], hx - 1, pen, som_en), ("atual com sombra", ims[1][1], px0 - 1, None, som | pts), ("nova", ims[2][1], px0 - 1, None, som | pts)]:
        fim = (pw[0][0] + 6) if pw is not None else (pos[1][2] + 2)
        arr = np.array(im.convert("RGB")).astype(float)
        cr = grade(Image.fromarray(arr[162:175, a:fim + 1].astype(np.uint8)), 24).convert("RGB")
        es = arr.copy(); es[~msk] = es[~msk] * 0.25 + 255 * 0.75
        cr2 = grade(Image.fromarray(es[162:175, a:fim + 1].astype(np.uint8)), 24).convert("RGB")
        d.text((xx, y), rot, font=F, fill="black"); can.paste(cr, (xx, y + 20)); can.paste(cr2, (xx, y + 30 + cr.height)); xx += cr.width + 20
    y += 2 * (13 * 24) + 60
    base = np.array(ler(S.SAIDA[nome])); novo = np.array(ler(A.SAIDA[nome])); mud = (base != novo).any(-1)
    pre = np.array(ler(pre_p)); regiao = nucb | (H.grau(nucb) > 0); fora_pre = int(((pre != novo).any(-1) & ~regiao).sum())
    fora = int((mud & ~pts).sum())
    m = np.full(base.shape[:2] + (3,), 245, np.uint8); m[pts] = (190, 220, 255); m[mud & pts] = (230, 0, 200); m[mud & ~pts] = (255, 0, 0)
    d.text((10, y), f"Mapa (linhas 158–177, 2×), atual com sombra -> nova: azul-claro = posições à direita das pontas; magenta = alterado; vermelho = alterado FORA. "
           f"Alterados {int(mud.sum())}; fora dessas posições: {fora}. Em relação à versão anterior à V3, fora do núcleo + anel de 1 px: {fora_pre}.", font=F, fill="black"); y += 22
    mi = Image.fromarray(m[158:178]).resize((512 * 2, 20 * 2), Image.NEAREST); can.paste(mi, (10, y)); y += 60
out = IF / "folhas/ETBG_acabamento_EN_halo_sombra_aa_30nov.png"
assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
