#!/usr/bin/env python3
"""Folha de evidência (03/12): correção dos 6 px de sombra do ORN149 — definitivo × candidata × cut aprovado do ORN149 × um cut do
subgrupo de "consenso" (ORN150) × um cut da maioria. Só leitura. Saída: ORN149_sombra_borda_03dez/folhas/.
  build/venv/bin/python folha_ORN149_sombra_borda_03dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, LOTE, CUT_APROVADO, cel, folha  # noqa: E402

D = C / "ORN149_sombra_borda_03dez"; DEF = C / "ORN149_definitivos_03dez"; L2 = LOTE / "lote_final_c_30nov/D2"


def main():
    cols = [DEF / "CUT_ORN149.png", D / "CUT_ORN149.png", CUT_APROVADO, L2 / "CUT_ORN150.png", L2 / "CUT_ORN140.png"]
    rot = ["PT definitivo (43fcc70b)", "candidata 6 px (d17e8a06)", "cut aprovado ORN149 (lote_final_c)", "ORN150 (subgrupo 58/110/19)", "ORN140 (maioria)"]
    R1, R2 = (50, 116, 74, 128), (116, 80, 128, 128)   # (x0, y0, x1, y1): borda inferior; borda direita
    lin = [("cut-in 1×", [cel(c, 1) for c in cols]), ("cut-in 3×", [cel(c, 3) for c in cols])]
    for nome, cx, esc in (("borda inferior\ny116–127 x50–73", R1, 24), ("borda direita\ny80–127 x116–127", R2, 12)):
        for fundo, fn in (("branco", (255, 255, 255)), ("preto", (0, 0, 0))):
            lin.append((f"{nome}\n{esc}× sobre {fundo}", [cel(c, esc, cx, fn) for c in cols]))
    folha(rot, lin, "ORN149 — correção dos 6 px de sombra: o 'consenso' 58/110/19 é de um subgrupo de 12 Records — NÃO RECOMENDADA",
          D / "folhas/ORN149_sombra_borda_evidencia_03dez.png",
          ["Alfa nos 6 px (127,57) (119,125) (117,126) (127,67) (127,68) (87,127):",
           "  definitivo 76/127/127/76/25/25 · candidata 50/111/111/50/25/25 · cut aprovado ORN149 86/126/126/69/25/25 · camada limpa 81/126/125/69/31/30",
           "  ORN150 58/110/110/58/23/23 · ORN140 89/127/127/66/32/32 · mediana dos 43–48 cut-ins com fundo vazio 79/124,5/124/65/26/25",
           "  moda do subgrupo (ORN110,111,113,114,122,126,138,139,145,147,148,150) 58/110/110/58/19/19",
           "Fundo branco/preto = só a sombra cinza do Pegou (o ícone é transparente nesses px)."])


if __name__ == "__main__":
    main()
