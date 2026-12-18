#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (fundo reconstruído) × PT corrigida (acabamento: brilho até a linha azul, vãos em V);
ícone 1×/3×/6×; fundo isolado; detalhes 12× e 24× (acima da caveira, caveira, mão, saída dos braços, miolos, R–E). Fundo da folha = (40, 40, 40).
  build/venv/bin/python folha_podre_vortice_acabamento_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_vortice_acabamento_02dez"; A = C / "podre_fundo_reconstruido_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "f": V}), ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "f": V}),
        ("PT atual (reconstruída)", {"o": A / "ORN149_ornament_reconstruido.png", "f": A / "fundo_limpo.png"}),
        ("PT corrigida (acabamento)", {"o": X / "ORN149_ornament_acabamento.png", "f": X / "fundo_limpo.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("fundo isolado 3×", "f", 3, None),
       ("acima da caveira 12×", "o", 12, (52, 14, 100, 48)), ("acima da caveira 24×", "o", 24, (60, 22, 86, 42)),
       ("caveira 12×", "o", 12, (56, 34, 100, 72)), ("caveira 24×", "o", 24, (62, 38, 88, 64)),
       ("mão 12×", "o", 12, (76, 44, 106, 72)), ("mão 24×", "o", 24, (82, 48, 100, 66)),
       ("saída dos braços 12×", "o", 12, (84, 50, 124, 90)), ("saída dos braços 24×", "o", 24, (92, 58, 114, 80)),
       ("miolos P/O/D 12×", "o", 12, (50, 4, 98, 46)), ("R–E 12×", "o", 12, (88, 30, 124, 66))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × PT corrigida (brilho até a linha azul; braços saindo do brilho em V; letras atuais)",
      IF / "folhas/ORN149_PODRE_vortice_acabamento_02dez.png")
