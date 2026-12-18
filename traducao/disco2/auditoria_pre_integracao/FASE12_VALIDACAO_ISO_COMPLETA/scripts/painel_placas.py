#!/usr/bin/env python3
"""Fase 12: painel com o recorte SÓ da placa do nome (x 0–200, y 186–209; o texto da fala começa em y ≈ 211) de cada caixa-alvo
conferida, rotulado com o locutor do OBJ, para conferência visual do locutor. Saída: capturas/painel_placas.png"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw

F12 = Path(__file__).resolve().parents[1]
EXE = Path("/home/mike/Documentos/Oreimo/testes/inspecao_f12/execucoes")
itens = []
for p in sorted((F12 / "evidencias/execucoes").glob("*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    for a in d["alvos"]:
        for e in a["caixas"]:
            if e.get("capturada") and (a["cena"], e["bloco"]) not in {(x[0], x[1]) for x in itens}:
                itens.append((a["cena"], e["bloco"], e["medida"]["locutor"] or "(narracao: sem placa)", EXE / d["execucao"] / e["captura"]))
W, H = 200, 24
img = Image.new("RGB", (W * 2 + 230, H * len(itens)), "white")
dr = ImageDraw.Draw(img)
for i, (c, b, loc, f) in enumerate(itens):
    cr = Image.open(f).convert("RGB").crop((0, 186, 200, 210)).resize((W * 2, H * 1), Image.NEAREST) if False else \
        Image.open(f).convert("RGB").crop((0, 186, 200, 210))
    img.paste(cr, (0, i * H))
    dr.text((210, i * H + 6), f"{c} @{b}  OBJ: {loc}", fill="black")
img = img.resize((img.width * 2, img.height * 2), Image.NEAREST)
(F12 / "capturas").mkdir(exist_ok=True)
img.save(F12 / "capturas/painel_placas.png")
print(len(itens), "placas")
