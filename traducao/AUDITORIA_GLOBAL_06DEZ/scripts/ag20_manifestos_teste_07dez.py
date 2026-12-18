#!/usr/bin/env python3
"""AG20: manifestos SÓ DE TESTE (ISO descartável) = manifestos experimentais E5 de cada disco com a linha do bd_pmenu daquele disco
apontando para a candidata AG20 (base E5). Nenhum manifesto aprovado é alterado. Saída: AG/AG20_bd_pmenu_07dez/MANIFESTO_TESTE_AG20_D{1,2}.tsv"""
import hashlib, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
SRC = {"1": AG / "CANDIDATAS_D1_07DEZ/MANIFESTO_EXP_E5_D1_07DEZ.tsv", "2": AG / "ISO_EXP_D2_07DEZ/MANIFESTO_EXP_E5_D2_07DEZ.tsv"}
for d, src in SRC.items():
    cand = AG / f"AG20_bd_pmenu_07dez/candidata/d{d}_bd_pmenu_AG20_sobre_E5.png"
    b = cand.read_bytes()
    linhas = src.read_text(encoding="utf-8").split("\n")
    cab = linhas[0].split("\t"); ix = {c: i for i, c in enumerate(cab)}
    n = 0
    for k, ln in enumerate(linhas[1:], 1):
        c = ln.split("\t")
        if len(c) > 5 and c[0] == d and c[1] == "bd_pmenu.gim":
            c[ix["candidata_escolhida"]] = str(cand.relative_to(AG.parent))
            c[ix["caminho_completo"]] = str(cand)
            c[ix["md5"]] = hashlib.md5(b).hexdigest(); c[ix["sha256"]] = hashlib.sha256(b).hexdigest()
            c[ix["aprovacao_visual"]] = "EXPERIMENTAL AG20 (só ISO de teste; decisão do Mike em aberto) sobre EXPERIMENTAL E5"
            linhas[k] = "\t".join(c); n += 1
    assert n == 1, (d, n)
    out = AG / f"AG20_bd_pmenu_07dez/MANIFESTO_TESTE_AG20_D{d}.tsv"
    out.write_text("\n".join(linhas), encoding="utf-8")
    print(out, hashlib.sha256(out.read_bytes()).hexdigest())
