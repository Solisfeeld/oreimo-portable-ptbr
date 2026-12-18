#!/usr/bin/env python3
"""Manifesto 22NOV_af (01/12): = 22NOV_ae + CKUR_0016TC (D2, balão reservado) APROVADO DEFINITIVO (Mike, 01/12) na V3 — anel contínuo + faixa branca + retoque
(resíduo do espinho e fresta É/um; candidatas/d2/retoque_01dez/CKUR_0016TC_v3.png). LINHA NOVA no fim; demais linhas
byte a byte. Confere sha256 do 22NOV_ae e proteção 0444."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AC = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ae.tsv"; AD = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_af.tsv"
assert hashlib.sha256(AC.read_bytes()).hexdigest() == "c721447038ba3d76fcea3ad24eb2113a6479cdb5e22b3ddddd781017fd4e898e"
assert not AD.exists()
linhas = AC.read_text(encoding="utf-8").rstrip("\n").split("\n")
assert not any(l.split("\t")[1:2] == ["CKUR_0016TC.gim"] for l in linhas)
modelo = next(l.split("\t") for l in linhas if l.split("\t")[:2] == ["2", "CKUR_0016TA.gim"])
rel = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/retoque_01dez/CKUR_0016TC_v3.png"; p = ROOT / rel; b = p.read_bytes()
assert p.stat().st_mode & 0o222 == 0
nova = ["2", "CKUR_0016TC.gim", "E. balões de réplica", "image_tukkomi/CKUR_0016TC.gim", rel, str(p), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(),
        "APROVADO DEFINITIVO (Mike, 01/12): V3 — 'É um mal-entendido!'; anel amarelo contínuo, acabamento branco sem a faixa P8, sem resíduo do espinho e sem fresta entre 'É' e 'um'",
        "não testado no jogo (só textura; folhas 1×/3× e 12×/24×)", modelo[10].replace("CKUR_0016TA", "CKUR_0016TC"),
        "22NOV_af: balão reservado (29/11) → v1 + contorno 30/11 + anel contínuo + faixa branca + retoque 01/12 (33 px); linha nova"]
assert "0016TA" not in "\t".join(nova) and "0016TB" not in "\t".join(nova)
AD.write_text("\n".join(linhas) + "\n" + "\t".join(nova), encoding="utf-8"); AD.chmod(0o444)
print(AD, "sha256", hashlib.sha256(AD.read_bytes()).hexdigest())
