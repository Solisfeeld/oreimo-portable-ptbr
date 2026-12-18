#!/usr/bin/env python3
"""Folha (30/11): et_bg D1, et_bg D2, et_bg2 D2 — EN | PT anterior à V3 | V3 (rejeitada) | NOVA v4e. 1×, 6×, 12×, 24× sem interpolação; letras
isoladas EN × PT (colunas casadas pelo alinhamento); mapa dos pixels alterados (base → v4e) com a confirmação de zero fora do lettering."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas"
sys.path.insert(0, str(IF / "scripts"))
import etbg_acabamento_en_v4_30nov as V4  # noqa: E402
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
REC = [("D1 et_bg", R / "build/imagens/en/image_title__image_title__et_bg.gim.gz.png", C / "d1/et_bg.gim.gz.png", C / "d1/et_bg_acabamentoEN_v3_29nov.png", C / "d1/et_bg_acabamentoEN_v4e_30nov.png", 0),
       ("D2 et_bg", R / "build/imagens/disco2/en/image_title__image_title__et_bg.gim.gz.png", C / "d2/et_bg_D2_padrao20nov_29nov.png", C / "d2/et_bg_acabamentoEN_v3_29nov.png", C / "d2/et_bg_acabamentoEN_v4e_30nov.png", 1),
       ("D2 et_bg2", R / "build/imagens/disco2/en/image_title__image_title__et_bg2.gim.gz.png", C / "d2/et_bg2.gim.gz.png", C / "d2/et_bg2_acabamentoEN_v3_29nov.png", C / "d2/et_bg2_acabamentoEN_v4e_30nov.png", 2)]


def ler(p): return np.array(Image.open(p).convert("RGBA")).astype(int)


def z(a, box, e, grade=False):
    im = Image.fromarray(a.astype(np.uint8), "RGBA").crop(box); im = im.resize((im.width * e, im.height * e), Image.NEAREST)
    b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); o = b.convert("RGB")
    if grade:
        d = ImageDraw.Draw(o)
        for x in range(0, o.width + 1, e): d.line([(x, 0), (x, o.height)], fill=(150, 150, 150))
        for y in range(0, o.height + 1, e): d.line([(0, y), (o.width, y)], fill=(150, 150, 150))
    return o


W = 2120; can = Image.new("RGB", (W, 16000), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "Lettering dos Extras — acabamento do EN transferido pixel a pixel (v4e, 30/11) sobre a base anterior à V3; fundo intocado", font=FB, fill="black")
d.text((10, 30), "Colunas: EN original | PT anterior à V3 | V3 (REJEITADA) | NOVA v4e. Referência do acabamento: EN D2 et_bg (D1 e D2 et_bg), EN D2 et_bg2 (et_bg2).", font=F, fill="black")
y = 60
for nome, en_p, pre_p, v3_p, v4_p, idx in REC:
    A = [ler(p) for p in (en_p, pre_p, v3_p, v4_p)]
    frase, xini, vl, vp = V4.ALVOS[idx][3]; nuc, pos = V4.V3.compor(frase, xini, vl, vp)
    som = np.zeros_like(nuc); som[1:, 1:] = nuc[:-1, :-1]; som &= ~nuc; letra = nuc | som
    x0 = pos[0][1]
    d.text((10, y), f"{nome}", font=FB, fill="black"); y += 26
    for i, a in enumerate(A): can.paste(z(a, (0, 0, 512, 272), 1).resize((512, 272)), (10 + i * 524, y))
    y += 280
    d.text((10, y), "6× (início da frase)", font=F, fill="black"); y += 20
    for i, a in enumerate(A):
        bx = (x0 - 4, 158, x0 + 82, 178) if i else (x0 - 4 + (0 if idx == 2 else 1), 158, x0 + 82 + (0 if idx == 2 else 1), 178)
        can.paste(z(a, (x0 - 4, 158, x0 + 82, 178) if i else bx, 6), (10 + (i % 2) * 530, y + (i // 2) * (20 * 6 + 8)))
    y += 2 * (20 * 6 + 8) + 4
    d.text((10, y), "12× (palavra 'imouto') e 24× com grade (palavra 'ore')", font=F, fill="black"); y += 20
    pal = []; i0 = 0
    for w in frase.split(" "): pal.append((pos[i0][1], pos[i0 + len(w) - 1][2])); i0 += len(w)
    (o0, o1), (m0, m1) = pal[0], pal[2]
    for i, a in enumerate(A):
        can.paste(z(a, (m0 - 2, 162, m1 + 3, 175), 12), (10 + i * 520, y))
    y += 13 * 12 + 6
    for i, a in enumerate(A):
        can.paste(z(a, (o0 - 1, 162, o1 + 3, 175), 24, grade=True), (10 + i * 520, y))
    y += 13 * 24 + 8
    # letras isoladas: EN (colunas casadas) × PT anterior × v4e
    en = A[0][..., :3]; tinta, creme = V4.mascaras_en(en, 30, 400); exs = np.where(tinta[V4.Y0:V4.Y1].any(0))[0]; ex0 = int(exs.min())
    mapa = V4.alinha_colunas(nuc[V4.Y0:V4.Y1, pos[0][1]:pos[-1][2] + 1].sum(0).astype(float), tinta[V4.Y0:V4.Y1, ex0:int(exs.max()) + 1].sum(0).astype(float))
    d.text((10, y), "Letras isoladas a 24× (o, k, a, w, e): EN (coluna casada) | PT anterior | NOVA v4e", font=F, fill="black"); y += 20
    xx = 10
    for ch, word in (("o", 0), ("k", 4), ("a", 4), ("w", 6), ("e", 7)):
        i0 = sum(len(w) for w in frase.split(" ")[:word]); cpos = [p for p in pos[i0:i0 + len(frase.split(" ")[word])] if p[0] == ch][0]
        ea = ex0 + mapa.get(cpos[1] - pos[0][1], 0); eb = ex0 + mapa.get(cpos[2] - pos[0][1], 0)
        for k_, (a, bx) in enumerate(((A[0], (ea - 1, 163, eb + 3, 174)), (A[1], (cpos[1] - 1, 163, cpos[2] + 3, 174)), (A[3], (cpos[1] - 1, 163, cpos[2] + 3, 174)))):
            im = z(a, bx, 24, grade=True); can.paste(im, (xx, y + k_ * (11 * 24 + 6)))
        d.text((xx, y + 3 * (11 * 24 + 6)), f"'{ch}'", font=FB, fill="black"); xx += max(eb - ea + 4, cpos[2] - cpos[1] + 4) * 24 + 20
    y += 3 * (11 * 24 + 6) + 30
    # mapa de alterados
    base, nova = A[1], A[3]; mud = (base != nova).any(-1)
    m = Image.new("RGB", (512 * 2, 30 * 2), (255, 255, 255)); dm = ImageDraw.Draw(m)
    for yy in range(155, 185):
        for xx_ in range(0, 512):
            c = (230, 0, 200) if mud[yy, xx_] else (200, 230, 255) if letra[yy, xx_] else (245, 245, 245)
            dm.rectangle([xx_ * 2, (yy - 155) * 2, xx_ * 2 + 1, (yy - 155) * 2 + 1], fill=c)
    d.text((10, y), f"Mapa (linhas 155–184, 2×): magenta = pixel alterado; azul-claro = máscara do texto + sombra. Alterados: {int(mud.sum())}; dentro da máscara: "
           f"{int((mud & letra).sum())}; FORA da máscara: {int((mud & ~letra).sum())} (imagem inteira).", font=F, fill="black"); y += 22
    can.paste(m, (10, y)); y += 60 + 30
out = IF / "folhas/ETBG_acabamento_EN_v4e_30nov.png"; can.crop((0, 0, W, y + 10)).save(out); print(out, y)
