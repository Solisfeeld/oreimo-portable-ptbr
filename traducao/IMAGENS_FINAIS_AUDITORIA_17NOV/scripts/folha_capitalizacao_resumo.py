#!/usr/bin/env python3
"""RESUMO — capitalização da faixa superior nas CG304A–CG311A (variantes para avaliação conjunta; nada aprovado): antes × depois 1× e 4×.
  build/venv/bin/python folha_capitalizacao_resumo.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
ARQS = [f"CG3{k:02d}A" for k in range(4, 12)]
NOMES = {"CG304A": "Kirino", "CG305A": "Kuroneko", "CG306A": "Saori", "CG307A": "um interlúdio", "CG308A": "Manami", "CG309A": "Ayase", "CG310A": "Kanako", "CG311A": "Sena"}


def br(p):
    im = Image.open(p).convert("RGBA"); f = Image.new("RGBA", im.size, (255, 255, 255, 255)); return Image.alpha_composite(f, im).convert("RGB")


def main():
    LARG = 2200; DEST = C.OUT / "candidatas/_variantes_CG30x_capitalizacao"
    P = [rot("CAPITALIZAÇÃO DA FAIXA SUPERIOR — CG304A–CG311A: “Mudança de perspectiva” → “Mudança de Perspectiva” (variantes; NENHUMA aprovada) · geometria = CG302A V1 / CG303A aprovadas", LARG, FL.FB, 24)]
    for n in ARQS:
        i = json.load(open(DEST / f"{n}_maiusculas_sup.json")); ant = br(C.OUT / "candidatas/_pt_CG30x" / i["aprovada_base"]); nov = br(DEST / f"{n}_maiusculas_sup.png")
        P.append(rot(f"{n} — {NOMES[n]} · base {i['aprovada_base']} · {i['px_alterados']} px alterados (x {i['regiao'][0]}–{i['regiao'][2]}, y {i['regiao'][1]}–{i['regiao'][3]})", LARG, FL.FB, 16))
        P.append(rot(f"      faixa inferior intacta {i['faixa_inferior_intacta']} · alfa idêntico {i['alfa_identico']} · cores novas {i['cores_novas']} · sombra K {i['sombra_K']} · quantização máx. {i['quantizacao_max']} · "
                     f"PNG→GIM→PNG {i['ciclo_gim_px']} px · md5 {i['md5'][:12]}…", LARG))
        P.append(lado([pilha([rot("ANTES 1×", 480), ant.crop((0, 0, 480, 272))], 0), pilha([rot("DEPOIS 1×", 480), nov.crop((0, 0, 480, 272))], 0),
                       pilha([rot("ANTES 4× (faixa superior)", 1000), ant.crop((60, 206, 310, 240)).resize((1000, 136), Image.NEAREST),
                              rot("DEPOIS 4×", 1000), nov.crop((60, 206, 310, 240)).resize((1000, 136), Image.NEAREST)], 0)], 20))
    out = FL.F / "CAPITALIZACAO_CG304A-CG311A_resumo.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
