#!/usr/bin/env python3
"""Auditoria JP × EN × PT-BR (17/11) — folhas de evidência visual: JP original | EN original | PT (o que o jogo PT mostra:
candidata do manifesto se houver, senão o último build PT). Caixa vermelha = onde o EN mudou (Δ forte).
  build/venv/bin/python folhas_auditoria.py   → folhas/*.png
"""
import csv, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)


def manifesto():
    m = {}
    for r in csv.DictReader(open(ROOT / "traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", encoding="utf-8"), delimiter="\t"):
        for k in r["recurso"].split(" / "):
            k = re.sub(r" \(.*\)$", "", k.strip())
            for d in (["1", "2"] if r["disco"] == "1 e 2" else [r["disco"]]):
                m[(d, k)] = r["caminho_completo"].split(" (")[0]
    return m


def img(p, esc):
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, (110, 110, 110, 255)); bg.alpha_composite(im)
    return bg.convert("RGB").resize((im.size[0] * esc, im.size[1] * esc), Image.NEAREST)


def folha(rows, titulo, saida, esc):
    m = manifesto()
    cel = []
    for r in rows:
        d = r["disco"]
        ptm = m.get((d, r["chave"])) or m.get((d, r["nome"]))
        pt, rot = (ptm, "PT: candidata do manifesto") if ptm else (OUT / r["png_build_pt"], f"PT: último build ({r['build_pt']})")
        cel.append((r, [(OUT / r["png_jp"], "JP"), (OUT / r["png_en"], "EN"), (pt, rot)]))
    w0 = max(Image.open(c[1][0][0]).size[0] for c in cel) * esc; h0 = max(Image.open(c[1][0][0]).size[1] for c in cel) * esc
    W = 3 * (w0 + 10) + 10; H = len(cel) * (h0 + 40) + 40
    fol = Image.new("RGB", (W, H), (240, 240, 240)); dr = ImageDraw.Draw(fol)
    dr.text((10, 8), titulo, fill=(0, 0, 0), font=FB)
    for i, (r, trio) in enumerate(cel):
        y = 36 + i * (h0 + 40)
        dr.text((10, y), f"D{r['disco']} {r['chave']} — {r['classe_proposta']} — EN mudou {r['px_fortes']} px", fill=(0, 0, 0), font=F)
        for j, (p, rot) in enumerate(trio):
            x = 10 + j * (w0 + 10)
            im = img(p, esc); fol.paste(im, (x, y + 18))
            if j < 2 and r["caixa"]:
                x0, y0, x1, y1 = (int(v) * esc for v in r["caixa"].split(","))
                dr.rectangle([x + x0, y + 18 + y0, x + x1 + esc, y + 18 + y1 + esc], outline=(230, 0, 0), width=2)
            dr.text((x + 4, y + 20), rot, fill=(255, 255, 0), font=F)
    fol.save(saida)


def main():
    (OUT / "folhas").mkdir(exist_ok=True)
    rows = list(csv.DictReader(open(OUT / "dados/estado_d2.tsv", encoding="utf-8"), delimiter="\t"))
    sel = lambda f: [r for r in rows if f(r)]
    icon = sel(lambda r: r["classe_proposta"] == "CONFIRMAR" and "ornament" in r["chave"])
    folha(icon, "D2 — ícones de Record que o EN traduziu e o PT mantém em JP (Lista O.R.E., 128×128)", OUT / "folhas/D2_A_icones_record_128.png", 2)
    mains = sel(lambda r: r["classe_proposta"] == "CONFIRMAR" and "image_main" in r["chave"])
    folha(mains, "D2 — os mesmos, ícone pequeno 64×48", OUT / "folhas/D2_B_icones_record_64.png", 3)
    ks = [re.search(r"ORN(\d+)", r["chave"]).group(1) for r in icon]
    cuts = sel(lambda r: r["chave"].startswith("image_cutin/") and re.search(r"ORN(\d+)", r["chave"]).group(1) in ks)
    folha(cuts, "D2 — cut-ins desses Records (a arte do ícone aparece no cut-in)", OUT / "folhas/D2_C_cutins_record.png", 2)
    ver = sel(lambda r: r["classe_proposta"] == "VER" and r["chave"].startswith("image_event"))
    folha(ver, "D2 — CGs em que o EN mudou texto (PT = último build)", OUT / "folhas/D2_D_cgs.png", 1)
    out = sel(lambda r: r["classe_proposta"] == "VER" and not r["chave"].startswith("image_event"))
    folha(out, "D2 — outros sem registro no manifesto (PT = último build)", OUT / "folhas/D2_E_outros.png", 1)
    print(sorted(p.name for p in (OUT / "folhas").iterdir()))


if __name__ == "__main__":
    main()
