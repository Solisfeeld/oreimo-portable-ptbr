#!/usr/bin/env python3
"""Folhas de conferência da propagação v12 (só leitura): JP | anterior (v4 / emblema v2 / oficial) | v12, por cut-in.
  build/venv/bin/python folhas_pegou_v12.py   → folhas/D{n}_2x_{pp}.png (8 cut-ins por folha, 2×), folhas/D{n}_1x_v12.png (todos, 1×)
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
FONTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
JPDIR = {"1": ROOT / "build/imagens/jp", "2": ROOT / "build/imagens/disco2/jp"}
FUNDO = (96, 96, 96, 255)


def sobre(p, esc):
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, FUNDO); bg.alpha_composite(im)
    return bg.resize((im.size[0] * esc, im.size[1] * esc), Image.NEAREST)


def jp_png(d, nome):
    for c in (JPDIR[d] / f"image_cutin__{nome}.gim.png",):
        if c.exists():
            return c
    raise FileNotFoundError(nome)


def main():
    # opcional: folhas_pegou_v12.py CAND OUT — CAND = pasta de candidatas (padrão candidatas/); a coluna "anterior" passa a ser a
    # versão aprovada anterior (rodada 1 + ajuste_final); OUT = pasta das folhas
    CAND = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else PG / "candidatas"
    out = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else PG / "folhas"; out.mkdir(parents=True, exist_ok=True)
    final = len(sys.argv) > 1
    for d in ("1", "2"):
        med = json.load(open(CAND / f"medidas_d{d}.json"))
        itens = []
        for k, m in med.items():
            k = int(k)
            nome = f"CUT_ORN{k:02d}" if d == "1" else f"CUT_ORN{k}"
            if "emblema" in m["base"]:
                ant, rot = RC / f"recursos/emblema/d2_{nome}_v2.png", "emblema v2"
            elif d == "1" and k == 47:
                ant, rot = ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png", "OFICIAL (Mike)"
            else:
                ant, rot = RC / f"recursos/pegou_v4/d{d}/{nome}.png", "v4"
            if final and not (d == "1" and k == 47):
                aj = PG / "ajuste_final/candidatas" / m["arquivo"]
                ant, rot = (aj, "aprovada (ajuste)") if aj.exists() else (PG / "candidatas" / m["arquivo"], "v12 rodada 1")
            itens.append((nome, jp_png(d, nome), ant, rot, CAND / m["arquivo"], m))
        # 2×: 8 por folha (2 colunas × 4 linhas), cada um JP | anterior | v12
        W1, H1 = 3 * 256 + 2 * 6, 256 + 24
        for f0 in range(0, len(itens), 8):
            parte = itens[f0:f0 + 8]
            folha = Image.new("RGB", (2 * W1 + 30, 4 * (H1 + 14) + 10), (235, 235, 235))
            dr = ImageDraw.Draw(folha)
            for i, (nome, jp, ant, rot, v12, m) in enumerate(parte):
                x, y = 10 + (i % 2) * (W1 + 10), 10 + (i // 2) * (H1 + 14)
                dr.text((x, y), f"D{d} {nome}  —  JP | {rot} | {'FINAL' if final else 'v12'} (ajuste {m['escolhido']:+d}, X {m['X']} Y {m['Y']})", fill=(0, 0, 0), font=FONTE)
                for j, p in enumerate((jp, ant, v12)):
                    folha.paste(sobre(p, 2).convert("RGB"), (x + j * 262, y + 22))
            folha.save(out / f"D{d}_2x_{f0 // 8 + 1:02d}.png")
        # 1×: todas as v12 (10 por linha)
        n = len(itens); cols = 10
        folha = Image.new("RGB", (cols * 138 + 10, ((n + cols - 1) // cols) * 152 + 10), (235, 235, 235))
        dr = ImageDraw.Draw(folha)
        for i, (nome, jp, ant, rot, v12, m) in enumerate(itens):
            x, y = 10 + (i % cols) * 138, 10 + (i // cols) * 152
            dr.text((x, y), nome.replace("CUT_ORN", ""), fill=(0, 0, 0), font=FONTE)
            folha.paste(sobre(v12, 1).convert("RGB"), (x, y + 20))
        folha.save(out / f"D{d}_1x_v12.png")
        print(f"D{d}: {len(itens)} cut-ins, {(len(itens) + 7) // 8} folhas 2×")


if __name__ == "__main__":
    main()
