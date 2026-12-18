#!/usr/bin/env python3
"""Folhas de contato do LOTE 'Pegou!' polida (30/11), uma por disco: todas as texturas (aprovada | polida, 2×) + ampliações 6× de exemplos
por tipo de fundo atrás das letras (vermelho, claro, escuro, azul, transparência), escolhidos automaticamente pela cor/alfa do fundo
(pixels do contorno externo/sombra, fora da letra). Uso: folha_lote_polida_30nov.py LOTE_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402

FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F = ImageFont.truetype(FN, 16); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)


def xadrez(w, h, k=4):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def sobre(im):
    bg = xadrez(*im.size); bg.alpha_composite(im); return bg.convert("RGB")


def tipo_fundo(ap, cl, cf):
    """tipo de fundo pela ARTE visível em volta das letras (fora da forma e longe da sombra), linhas 70–127"""
    perto = np.zeros_like(cf, bool)
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            perto |= np.roll(np.roll(cf > 0, dy, 0), dx, 1)
    m_ = ~perto; m_[:70] = False; px = ap[m_]
    if not len(px): return "médio", 0
    transp = float((px[:, 3] < 128).mean())
    if transp > 0.35: return "transparência", transp
    rgb = px[px[:, 3] >= 128][:, :3].astype(float); m = np.median(rgb, 0); L = 0.299 * m[0] + 0.587 * m[1] + 0.114 * m[2]
    if m[0] > 150 and m[1] < 100 and m[2] < 100: return "vermelho", L
    if m[2] > m[0] + 25 and m[2] >= m[1]: return "azul", L
    if L < 80: return "escuro", L
    if L > 185: return "claro", L
    return "médio", L


def main():
    lote = Path(sys.argv[1]); med = json.loads((lote / "conferencia_final.json").read_text())
    for d in ("1", "2"):
        ks = sorted(int(k.split("CUT_ORN")[1]) for k in med if k.startswith(f"D{d} "))
        W = 3300; can = Image.new("RGB", (W, 20000), "white"); dr = ImageDraw.Draw(can); y = 10
        dr.text((10, y), f"'Pegou!' — LOTE FINAL (30/11; polida + 'e' +1 px + miolo do 'u' + olho do 'e' simétrico), DISCO {d}: {len(ks)} texturas — aprovada (22NOV_k) | FINAL, 2×", font=FB, fill="black"); y += 34
        tipos = {}; x = 10; col = 0
        for k in ks:
            m = med[f"D{d} CUT_ORN{k:02d}"]
            ap = Image.open(m["aprovado_abs"]).convert("RGBA"); po = Image.open(m["polida"]).convert("RGBA")
            z = np.load(lote / f"camadas_d{d}" / f"camadas_polidas_{k}.npz")
            t, v = tipo_fundo(np.array(ap).astype(int), z["letra"], z["forma"]); tipos.setdefault(t, []).append(k)
            dr.text((x, y), f"CUT_ORN{k:02d}  [{t}]  alterados {m['px_mudados']} px, fora 0, GIM {'ok' if m['gim_ok'] else 'FALHA'}", font=F, fill="black")
            can.paste(sobre(ap).resize((256, 256), Image.NEAREST), (x, y + 20)); can.paste(sobre(po).resize((256, 256), Image.NEAREST), (x + 262, y + 20))
            col += 1; x += 540
            if col == 6: col = 0; x = 10; y += 290
        y += 300 if col else 10
        dr.text((10, y), "Ampliações 6× (aprovada | FINAL) por tipo de fundo atrás das letras", font=FB, fill="black"); y += 34
        for t in ("vermelho", "claro", "escuro", "azul", "transparência", "médio"):
            for k in tipos.get(t, [])[:2]:
                m = med[f"D{d} CUT_ORN{k:02d}"]
                ap = sobre(Image.open(m["aprovado_abs"]).convert("RGBA")); po = sobre(Image.open(m["polida"]).convert("RGBA"))
                dr.text((10, y), f"{t}: CUT_ORN{k:02d}", font=F, fill="black")
                can.paste(ap.crop((0, 60, 128, 128)).resize((768, 408), Image.NEAREST), (10, y + 20))
                can.paste(po.crop((0, 60, 128, 128)).resize((768, 408), Image.NEAREST), (800, y + 20)); y += 440
        out = lote / f"FOLHA_CONTATO_D{d}_lote_final_30nov.png"; assert not out.exists(), out
        can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y, {t: len(v) for t, v in tipos.items()})


if __name__ == "__main__":
    main()
