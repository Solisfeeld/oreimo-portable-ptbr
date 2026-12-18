#!/usr/bin/env python3
"""Manifesto 22NOV_ad (01/12): = 22NOV_ac + CKUR_0016TB (D2, balão reservado) APROVADO DEFINITIVO (Mike, 01/12) na V2 — acabamento branco
sob o texto refeito sem o degrau da quantização P8 (candidatas/d2/faixa_branca_01dez/CKUR_0016TB_v2.png). LINHA NOVA no fim; demais linhas
byte a byte. Confere sha256 do 22NOV_ac e proteção 0444."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AC = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ac.tsv"; AD = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ad.tsv"
assert hashlib.sha256(AC.read_bytes()).hexdigest() == "dcd1618a5f7e25036dfca8435beca82851686fe857ba4df5333df7738d648ad9"
assert not AD.exists()
linhas = AC.read_text(encoding="utf-8").rstrip("\n").split("\n")
assert not any(l.split("\t")[1:2] == ["CKUR_0016TB.gim"] for l in linhas)
modelo = next(l.split("\t") for l in linhas if l.split("\t")[:2] == ["2", "CKUR_0016TA.gim"])
rel = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/faixa_branca_01dez/CKUR_0016TB_v2.png"; p = ROOT / rel; b = p.read_bytes()
assert p.stat().st_mode & 0o222 == 0
nova = ["2", "CKUR_0016TB.gim", "E. balões de réplica", "image_tukkomi/CKUR_0016TB.gim", rel, str(p), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(),
        "APROVADO DEFINITIVO (Mike, 01/12): V2 — 'Não é nada'; contorno branco opaco como no JP, transição suave para o miolo (sem a faixa da quantização P8)",
        "não testado no jogo (só textura; folha 1×/6×/12×/24×)", modelo[10].replace("CKUR_0016TA", "CKUR_0016TB"),
        "22NOV_ad: balão reservado (29/11) → v1 + acabamento branco 01/12 (2.626 px, só alfa); linha nova"]
assert "0016TA" not in "\t".join(nova)
AD.write_text("\n".join(linhas) + "\n" + "\t".join(nova), encoding="utf-8"); AD.chmod(0o444)
print(AD, "sha256", hashlib.sha256(AD.read_bytes()).hexdigest())
