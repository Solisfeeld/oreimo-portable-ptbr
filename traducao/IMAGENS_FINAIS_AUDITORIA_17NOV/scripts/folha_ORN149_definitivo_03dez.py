#!/usr/bin/env python3
"""Folha consolidada (03/12): ORN149 DEFINITIVO — JP × EN × PT, ícone 128×128, pequeno 64×48 e cut-in 128×128 em 1×/3×/6×. Só leitura.
PT = candidatas/d2/records/ORN149_definitivos_03dez/ (cópias byte a byte dos aprovados pelo Mike).
  build/venv/bin/python folha_ORN149_definitivo_03dez.py"""
import shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha  # noqa: E402

D = C / "ORN149_definitivos_03dez"


def main():
    ref = lambda lg: {"o": B / f"{lg}/image_ornament__ORN149.gim.png", "m": B / f"{lg}/image_main__ORN149.gim.png", "c": B / f"{lg}/image_cutin__CUT_ORN149.gim.png"}
    cols = [ref("jp"), ref("en"), {"o": D / "ORN149_ornament.png", "m": D / "ORN149_main.png", "c": D / "CUT_ORN149.png"}]
    lin = [(f"{nome}\n{e}×", [cel(c[k], e) for c in cols]) for nome, k in (("ícone 128×128", "o"), ("pequeno 64×48", "m"), ("cut-in 128×128", "c")) for e in (1, 3, 6)]
    saida = IF / "folhas/ORN149_PODRE_DEFINITIVO_03dez.png"
    folha(["JP", "EN", "PT DEFINITIVO"], lin, "ORN149 PODRE — versões definitivas aprovadas (03/12) — JP × EN × PT", saida,
          ["Ícone = matriz podre_R_retoque_02dez · pequeno = podre_pequeno_refino_02dez (refino localizado) · cut-in = podre_pegou_limpo_02dez ('Pegou!' limpo).",
           "Cópias byte a byte em candidatas/d2/records/ORN149_definitivos_03dez/. Fundo xadrez = transparência. Ainda não formalizado."])
    dst = D / "folhas" / saida.name
    if not dst.exists():
        shutil.copy2(saida, dst)


if __name__ == "__main__":
    main()
