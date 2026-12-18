#!/usr/bin/env python3
"""Manifesto 22NOV_n (30/11): = 22NOV_m + PIC1 "Disco" V2 APROVADO (Mike, 30/11) nos 6 destinos (D1/D2: ISO:PSP_GAME/PIC1.PNG, ISO:PSP_GAME/INSDIR/PIC1.PNG,
first.dat:save/PIC1.PNG). Só essas 6 linhas mudam (arquivo, hashes, texto de aprovação); o resto = m byte a byte."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
Mm = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_m.tsv"; Nn = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_n.tsv"
assert hashlib.sha256(Mm.read_bytes()).hexdigest() == "52f3a9075204260d807b52312c5e986a3999510ac8ed9aaf30df0960db04b1d9"
assert not Nn.exists()
V2 = {"1": ("traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_PIC1_DISCO_V2/D1_PIC1_Disco_V2_22nov.png", "e424e19dcc738c4d358c819cd131b9c7"),
      "2": ("traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_PIC1_DISCO_V2/D2_PIC1_Disco_V2_22nov.png", "f3a873e36d1e620e02cd36f5c6ab7df6")}
APROV = ("APROVADO (Mike, 30/11, definitivo) — PIC1 'Disco' V2: palavra do círculo redesenhada à mão na altura do original (mesma base e eixo); créditos "
         "'Tradução brasileira de fã / por Solisfeeld' inalterados; resto = PIC1 aprovado de 22/11")
out = []; n = 0
for l in Mm.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] in V2 and c[1] in ("ISO:PSP_GAME/PIC1.PNG", "ISO:PSP_GAME/INSDIR/PIC1.PNG", "first.dat:save/PIC1.PNG"):
        rel, md5e = V2[c[0]]; b = (ROOT / rel).read_bytes(); md5 = hashlib.md5(b).hexdigest(); assert md5 == md5e
        assert (ROOT / rel).stat().st_mode & 0o222 == 0
        ant = c[6]; c[4], c[5], c[6], c[7] = rel, str(ROOT / rel), md5, hashlib.sha256(b).hexdigest(); c[8] = APROV
        c[11] = (c[11] + f" | 22NOV_n: PIC1 V2 aprovado (anterior md5 {ant})").strip(" |"); n += 1
    out.append("\t".join(c))
assert n == 6, n
Nn.write_text("\n".join(out), encoding="utf-8"); Nn.chmod(0o444)
print(Nn, n, "sha256", hashlib.sha256(Nn.read_bytes()).hexdigest())
