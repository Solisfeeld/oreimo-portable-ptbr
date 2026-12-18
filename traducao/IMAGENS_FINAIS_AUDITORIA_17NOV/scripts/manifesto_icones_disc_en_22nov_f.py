#!/usr/bin/env python3
"""Manifesto 22NOV_f (22/11): a partir do 22NOV_e (intacto), troca SÓ as 8 linhas dos ícones 144×80 (D1/D2: ISO ICON0 raiz, ISO INSDIR/ICON0,
first.dat save/ICON1, first.dat save/ICON0) pelos arquivos APROVADOS com o círculo 'Disc 1/2' ORIGINAL (decisão definitiva do Mike, 22/11):
candidatas/_ICONES_DISC_EN_ORIGINAL/*_Disc_EN_original_22nov.png. Demais linhas = 22NOV_e byte a byte."""
import csv, hashlib, io
from pathlib import Path

IF = Path(__file__).resolve().parent.parent; E = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv"; F = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_f.tsv"
ABS = "/home/mike/Documentos/Oreimo/"; REL = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/"
assert hashlib.sha256(E.read_bytes()).hexdigest() == "6acc336f473c4daa8cc68d3ba0c6801d3cb0f41f321ca2609b6726d94fb6f654"
assert not F.exists(), "22NOV_f já existe"
linhas = E.read_text(encoding="utf-8").split("\n"); trocas = 0; out = []
for i, l in enumerate(linhas):
    c = l.split("\t")
    if i > 0 and len(c) >= 12 and "_ICONES_FINAIS_22nov/" in c[4] and c[4].endswith("_FINAL_APROVADO_22nov.png"):
        k = c[4].split("/")[-1].replace("_FINAL_APROVADO_22nov.png", "")
        novo = f"_ICONES_DISC_EN_ORIGINAL/{k}_Disc_EN_original_22nov.png"; b = (IF / "candidatas" / novo).read_bytes()
        c[4] = REL + novo; c[5] = ABS + REL + novo; c[6] = hashlib.md5(b).hexdigest(); c[7] = hashlib.sha256(b).hexdigest()
        c[8] = "APROVADO (Mike, 22/11, definitivo) — legendas/arte PT aprovadas + círculo 'Disc 1/2' ORIGINAL (JP/EN) restaurado pixel a pixel"
        c[11] = ("22/11 (manifesto f): substitui o ícone com círculo 'Disco' (22NOV_c/e). Tentativas de traduzir o círculo ENCERRADAS "
                 "(V3, V1U, V1UF, V1UH rejeitadas/substituídas). " + c[11])
        trocas += 1
    out.append("\t".join(c))
assert trocas == 8, trocas
F.write_text("\n".join(out), encoding="utf-8"); F.chmod(0o444)
print(F, "linhas trocadas:", trocas, "sha256", hashlib.sha256(F.read_bytes()).hexdigest())
