#!/usr/bin/env python3
"""Nova revisão do manifesto (30/11) aprovando recursos quaisquer: só o texto de aprovação das linhas indicadas muda (arquivo e hashes conferidos; arquivo protegido).
O texto nunca contém as palavras que a A3 lê como pendência (CANDIDATA, aguarda, conferir, pendente, derivado).
Uso: manifesto_aprovar_recursos.py ANTERIOR NOVA SHA_ANTERIOR "D|recurso|texto" [...]"""
import hashlib, os, re, sys
DATA = os.environ.get("OREIMO_DATA", "30/11")      # data da aprovação (padrão 30/11)
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
ant, nova, sha_ant = sys.argv[1:4]; ITENS = {(d, r): txt for d, r, txt in (a.split("|", 2) for a in sys.argv[4:])}
for txt in ITENS.values(): assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", txt), txt
A = IF / f"MANIFESTO_IMAGENS_FINAIS_{ant}.tsv"; N = IF / f"MANIFESTO_IMAGENS_FINAIS_{nova}.tsv"
assert hashlib.sha256(A.read_bytes()).hexdigest() == sha_ant and not N.exists()
out = []; feitos = set()
for l in A.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and (c[0], c[1]) in ITENS:
        arq = ROOT / c[4] if (ROOT / c[4]).is_file() else Path(c[5])      # 01/12: candidata_escolhida pode ser relativa à etapa (ex.: fonte) → caminho_completo
        b = arq.read_bytes(); assert hashlib.md5(b).hexdigest() == c[6] and hashlib.sha256(b).hexdigest() == c[7]
        arq.chmod(0o444)
        c[8] = f"APROVADO DEFINITIVO (Mike, {DATA}): {ITENS[(c[0], c[1])]}"; c[11] = (c[11] + f" | {nova}: aprovado (Mike, {DATA})").strip(" |"); feitos.add((c[0], c[1]))
    out.append("\t".join(c))
assert feitos == set(ITENS), set(ITENS) - feitos
N.write_text("\n".join(out), encoding="utf-8"); N.chmod(0o444)
print(N, len(feitos), "sha256", hashlib.sha256(N.read_bytes()).hexdigest())
