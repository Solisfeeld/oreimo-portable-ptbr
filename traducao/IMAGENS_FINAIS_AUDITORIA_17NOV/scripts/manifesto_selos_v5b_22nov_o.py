#!/usr/bin/env python3
"""Manifesto 22NOV_o (30/11): = 22NOV_n + selos sg_title_disc V5b APROVADOS (Mike, 30/11) no D1 e no D2. Só essas 2 linhas mudam; o resto = n byte a byte."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
Nn = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_n.tsv"; Oo = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_o.tsv"
assert hashlib.sha256(Nn.read_bytes()).hexdigest() == "81c542f4a46c921579509c311f194c48f59915cfc9010c3583d6361dec4a41a9"
assert not Oo.exists()
V5B = {"1": ("traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_DISCO/D1_sg_title_disc_V5b_caixa_22nov.png", "bf33ecde195d8031b2d96f4065f949eb"),
       "2": ("traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_DISCO/D2_sg_title_disc_V5b_caixa_22nov.png", None)}
APROV = ("APROVADO (Mike, 30/11, definitivo) — selo sg_title_disc V5b: 'Disco' dentro da caixa do 'Disc' do EN (escala 0,805, x 16–43; vão do 'i' aberto à mão); "
         "número e alfa idênticos ao aprovado de 22/11")
out = []; n = 0
for l in Nn.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] in V5B and c[1] == "sg_title_disc.gim.gz":
        rel, md5e = V5B[c[0]]; b = (ROOT / rel).read_bytes(); md5 = hashlib.md5(b).hexdigest()
        assert md5e is None or md5 == md5e; assert (ROOT / rel).stat().st_mode & 0o222 == 0
        ant = c[6]; c[4], c[5], c[6], c[7] = rel, str(ROOT / rel), md5, hashlib.sha256(b).hexdigest(); c[8] = APROV
        c[11] = (c[11] + f" | 22NOV_o: selo V5b aprovado (anterior md5 {ant})").strip(" |"); n += 1
    out.append("\t".join(c))
assert n == 2, n
Oo.write_text("\n".join(out), encoding="utf-8"); Oo.chmod(0o444)
print(Oo, n, "sha256", hashlib.sha256(Oo.read_bytes()).hexdigest())
