#!/usr/bin/env python3
"""Manifesto 22NOV_p (30/11): = 22NOV_o +
* 'Pegou!' com a BASE SIMÉTRICA do olho do 'e' (aprovada pelo Mike a partir do CUT_ORN123) em TODOS os cut-ins do D1 e do D2 (exceto o CUT_ORN47, edição do Mike):
  candidata → correcao_cor_29nov/lote_final_c_30nov/D{n}/CUT_ORNk.png (corrigidos ou cópia byte a byte); estado de aprovação de cada linha PRESERVADO;
* Record ORN123 (D2) APROVADO definitivamente nos três formatos (ícone, pequeno, cut-in).
Demais linhas = o byte a byte. Confere md5 contra MD5SUMS_lote_final_c.txt e a proteção 0444."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
Oo = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_o.tsv"; Pp = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_p.tsv"
assert hashlib.sha256(Oo.read_bytes()).hexdigest() == "60a34a7128fd770c45e0162a83287f5716e4620a03745cfd266637b639168ff6"
assert not Pp.exists()
LC = "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov"
md5s = {l.split()[1]: l.split()[0] for l in (ROOT / LC / "MD5SUMS_lote_final_c.txt").read_text().splitlines()}
APROV123 = {"image_ornament/ORN123.gim": "APROVADO DEFINITIVO (Mike, 30/11): ícone 'Ufuu~n' = cópia do EN (decisão do Mike)",
            "image_main/ORN123.gim": "APROVADO DEFINITIVO (Mike, 30/11): pequeno = cópia do EN",
            "CUT_ORN123.gim": "APROVADO DEFINITIVO (Mike, 30/11): ícone do EN + 'Pegou!' definitivo com a base do olho do 'e' simétrica"}
out = []; cont = {"1": 0, "2": 0, "123": 0}
for l in Oo.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[1].startswith("CUT_ORN") and c[0] in "12" and (ROOT / c[4]).exists() and LC not in c[4]:
        k = int(c[1][7:].split(".")[0]); rel = f"{LC}/D{c[0]}/CUT_ORN{k:02d}.png"; b = (ROOT / rel).read_bytes(); md5 = hashlib.md5(b).hexdigest()
        assert md5 == md5s[f"D{c[0]}/CUT_ORN{k:02d}.png"] and (ROOT / rel).stat().st_mode & 0o222 == 0
        ant = c[6]; c[4], c[5], c[6], c[7] = rel, str(ROOT / rel), md5, hashlib.sha256(b).hexdigest()
        c[11] = (c[11] + f" | 22NOV_p: base do olho do 'e' simétrica (anterior md5 {ant})").strip(" |"); cont[c[0]] += 1
    if len(c) >= 12 and c[0] == "2" and c[1] in APROV123:
        c[8] = APROV123[c[1]]; c[11] = (c[11] + " | 22NOV_p: ORN123 aprovado (Mike, 30/11)").strip(" |"); cont["123"] += 1
    out.append("\t".join(c))
assert cont == {"1": 63, "2": 56, "123": 3}, cont
Pp.write_text("\n".join(out), encoding="utf-8"); Pp.chmod(0o444)
print(Pp, cont, "sha256", hashlib.sha256(Pp.read_bytes()).hexdigest())
