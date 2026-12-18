#!/usr/bin/env python3
"""Manifesto 22NOV_ae (01/12): = 22NOV_ad + correção sistêmica da faixa branca APROVADA pelo Mike (01/12) nos 81 balões D2 JÁ APROVADOS com o
defeito (auditoria IF/auditoria_faixa_branca_01dez): arquivo → candidatas/d2/faixa_branca_01dez/<NOME>_faixa_01dez.png (base = o arquivo vigente
no 22NOV_ad, com o anel contínuo preservado); aprovação de cada linha PRESERVADA; observação registra o md5 anterior.
NÃO entram: os 7 reservados (candidatas <NOME>_v2.png) e nada do D1. Demais linhas byte a byte. Rodar com build/venv/bin/python."""
import hashlib, re
from pathlib import Path
import numpy as np
from PIL import Image

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AD = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ad.tsv"; AE = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ae.tsv"
assert hashlib.sha256(AD.read_bytes()).hexdigest() == "4f20b831b45be79fd737f6ee4f62aa6cb5af351227cee7574fdacdf43015a654"
assert not AE.exists()
C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/faixa_branca_01dez"
ALVO = sorted(p.name[: -len("_faixa_01dez.png")] for p in (ROOT / C).glob("*_faixa_01dez.png"))
assert len(ALVO) == 81, len(ALVO)
md5 = lambda b: hashlib.md5(b).hexdigest()
alt = lambda a, b: int((np.array(Image.open(a).convert("RGBA")) != np.array(Image.open(b).convert("RGBA"))).any(-1).sum())
out = []; feitos = []
for l in AD.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1].endswith(".gim") and c[1][:-4] in ALVO:
        n = c[1][:-4]; ant_p = Path(c[5]); assert md5(ant_p.read_bytes()) == c[6], n
        rel = f"{C}/{n}_faixa_01dez.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
        assert c[2] == "E. balões de réplica" and not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", c[8].split("(registro:")[0]), (n, c[8])
        assert c[8].startswith(("APROVAÇÃO GERAL DO MIKE", "APROVADO DEFINITIVO")), (n, c[8])
        ant = c[6]; px = alt(ant_p, p); c[4], c[5], c[6], c[7] = rel, str(p), md5(b), hashlib.sha256(b).hexdigest()
        c[11] = (c[11] + f" | 22NOV_ae: faixa branca corrigida (quantização P8; correção sistêmica aprovada pelo Mike 01/12; {px} px, só alfa; anterior md5 {ant})").strip(" |")
        feitos.append(n)
    out.append("\t".join(c))
assert sorted(feitos) == ALVO, set(ALVO) - set(feitos)
AE.write_text("\n".join(out), encoding="utf-8"); AE.chmod(0o444)
print(AE, len(feitos), "sha256", hashlib.sha256(AE.read_bytes()).hexdigest())
