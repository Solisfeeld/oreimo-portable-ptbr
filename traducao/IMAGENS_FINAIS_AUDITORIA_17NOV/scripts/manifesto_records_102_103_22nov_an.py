#!/usr/bin/env python3
"""Manifesto 22NOV_an (02/12): = 22NOV_am com o TEXTO DE APROVAÇÃO de 4 linhas no padrão das linhas aprovadas — image_main/ORN102, image_main/ORN103,
CUT_ORN102, CUT_ORN103. No am o texto novo foi acrescentado ao antigo, que contém "derivado" → a A3 (TEXTO_PENDENTE) lia as 4 como PENDENTES
(simulação 02dez: 2 entram, 4 fora por estado). Agora: texto = só a aprovação (como image_main/ORN155, CUT_ORN155, 30/11); texto antigo → observação.
Arquivos, md5 e sha256 idênticos ao am; demais linhas byte a byte; sem quebra final (como al/am)."""
import hashlib
from pathlib import Path
IF = Path(__file__).resolve().parents[1]
AM = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_am.tsv"; AN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_an.tsv"
assert hashlib.sha256(AM.read_bytes()).hexdigest() == "46616ba4ca187856df58991676ebf8adfb6f3441bc6c27d06c8dcddb8a75f3a3"; assert not AN.exists()
TXT = {"image_main/ORN102.gim": "APROVADO DEFINITIVO (Mike, 02/12): pequeno = redução do ícone aprovado (records_pequenos, base EN)",
       "image_main/ORN103.gim": "APROVADO DEFINITIVO (Mike, 02/12): pequeno = redução do ícone aprovado (records_pequenos, base EN)",
       "CUT_ORN102.gim": "APROVADO DEFINITIVO (Mike, 02/12): ícone aprovado + 'Pegou!' definitivo recomposto ('sobre'); 'Pegou!' opaco byte a byte",
       "CUT_ORN103.gim": "APROVADO DEFINITIVO (Mike, 02/12): ícone aprovado + 'Pegou!' definitivo recomposto ('sobre'); 'Pegou!' opaco byte a byte"}
linhas = AM.read_text(encoding="utf-8").split("\n"); out = []; feitos = set()
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in TXT:
        ant = c[8]; c[8] = TXT[c[1]]; c[11] = (c[11] + f" | 22NOV_an: texto de aprovação no padrão (o am lia 'derivado' → pendente na A3); antes: {ant}").strip(" |")
        feitos.add(c[1])
    out.append("\t".join(c))
assert feitos == set(TXT)
AN.write_text("\n".join(out), encoding="utf-8"); AN.chmod(0o444)
print(AN, "sha256", hashlib.sha256(AN.read_bytes()).hexdigest())
