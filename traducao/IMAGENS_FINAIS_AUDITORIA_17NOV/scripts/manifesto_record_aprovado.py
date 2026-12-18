#!/usr/bin/env python3
"""Nova revisão do manifesto (30/11) com UM Record do D2 aprovado nos três formatos (image_ornament/ORNk, image_main/ORNk, CUT_ORNk): só o texto de aprovação
dessas 3 linhas muda (arquivos e hashes = os da revisão anterior, conferidos). Uso: manifesto_record_aprovado.py K ANTERIOR NOVA SHA256_ANTERIOR "descr. do ícone" [ornament=PNG main=PNG cut=PNG]  (arquivos novos opcionais) """
import hashlib, sys
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
k, ant, nova, sha_ant, descr = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
NOVOS = dict(a.split('=', 1) for a in sys.argv[6:])   # ornament / main / cut → caminho relativo à raiz
A = IF / f"MANIFESTO_IMAGENS_FINAIS_{ant}.tsv"; N = IF / f"MANIFESTO_IMAGENS_FINAIS_{nova}.tsv"
assert hashlib.sha256(A.read_bytes()).hexdigest() == sha_ant and not N.exists()
TXT = {f"image_ornament/ORN{k}.gim": f"APROVADO DEFINITIVO (Mike, 30/11): ícone — {descr}",
       f"image_main/ORN{k}.gim": "APROVADO DEFINITIVO (Mike, 30/11): pequeno = redução do ícone aprovado",   # sem a palavra que a A3 lê como pendência
       f"CUT_ORN{k}.gim": "APROVADO DEFINITIVO (Mike, 30/11): ícone aprovado + 'Pegou!' definitivo (base do olho do 'e' simétrica)"}
out = []; n = 0
for l in A.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in TXT:
        chave = "cut" if c[1].startswith("CUT_") else ("main" if c[1].startswith("image_main") else "ornament")
        if chave in NOVOS:
            rel = NOVOS[chave]; b = (ROOT / rel).read_bytes(); ant_md5 = c[6]
            c[4], c[5], c[6], c[7] = rel, str(ROOT / rel), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
            c[11] = (c[11] + f" | {nova}: arquivo novo (anterior md5 {ant_md5})").strip(" |")
        b = (ROOT / c[4]).read_bytes(); assert hashlib.md5(b).hexdigest() == c[6] and hashlib.sha256(b).hexdigest() == c[7]
        (ROOT / c[4]).chmod(0o444)
        c[8] = TXT[c[1]]; c[11] = (c[11] + f" | {nova}: ORN{k} aprovado (Mike, 30/11)").strip(" |"); n += 1
    out.append("\t".join(c))
assert n == 3, n
N.write_text("\n".join(out), encoding="utf-8"); N.chmod(0o444)
print(N, n, "sha256", hashlib.sha256(N.read_bytes()).hexdigest())
