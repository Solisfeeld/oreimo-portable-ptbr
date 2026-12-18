#!/usr/bin/env python3
"""T-8 (17/12/2026): conferência de captura incompleta — tinta total (máscara vs SEM TEXTO) do DEPOIS ÷ ANTES por página.
O texto é o mesmo (exceto as 5 redações E4), então razão < 0,9 indica captura no meio da revelação/transição. Uso: <disco> <ANTES> <DEPOIS> <SEM>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from t8_medir_dicas_17dez import mascara
d, da, dd, ds = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
for sem in sorted(ds.glob(f"SEMTEXTO_D{d}_No*_a.png")):
    nome = sem.name.replace("SEMTEXTO_", "")
    a = int(mascara(da / f"ANTES_{nome}", sem)[:244].sum()); b = int(mascara(dd / f"DEPOIS_{nome}", sem)[:244].sum())
    if a == 0 or b / a < 0.9 or b / a > 1.1:
        print(nome.replace("_a.png", ""), a, b, round(b / a, 2) if a else None)
