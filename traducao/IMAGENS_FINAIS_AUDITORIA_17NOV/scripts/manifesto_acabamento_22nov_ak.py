#!/usr/bin/env python3
"""Manifesto 22NOV_ak (01/12): = 22NOV_aj +
* acabamento final APROVADO pelo Mike (01/12) nos balões D2 já aprovados e auditados (88): arquivo → versão final (candidatas/d2/acabamento_01dez/
  <NOME>_acab_01dez.png se existir, senão candidatas/d2/contorno_jp_01dez/<NOME>_contorno_01dez.png) — inclui contorno original = RGBA do JP,
  ilhas/furos/fios de 1 px, resíduo verde (20) e, por herança, as correções anteriores; aprovação de cada linha PRESERVADA; md5 anterior registrado;
* GSEN_0005TA (reservado) APROVADO DEFINITIVO (Mike, 01/12) na versão final — LINHA NOVA no fim.
NÃO entram: KIFK_0028TD (ficou fora das auditorias — candidata em avaliação), KIFK_0030TA (reservado em avaliação) e nada do D1.
Demais linhas byte a byte. Rodar com build/venv/bin/python."""
import hashlib, re
from pathlib import Path
import numpy as np
from PIL import Image

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]; C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2"
AJ = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_aj.tsv"; AK = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ak.tsv"
assert hashlib.sha256(AJ.read_bytes()).hexdigest() == "31658ea3d3c6a313a3c5a4aa115b8f43b686bab102a1895c37c052d81d0f02bf"
assert not AK.exists()
FORA = {"KIFK_0028TD"}
md5 = lambda b: hashlib.md5(b).hexdigest()
alt = lambda a, b: int((np.array(Image.open(a).convert("RGBA")) != np.array(Image.open(b).convert("RGBA"))).any(-1).sum())


def final(n):
    p = f"{C}/acabamento_01dez/{n}_acab_01dez.png"
    return p if (ROOT / p).exists() else f"{C}/contorno_jp_01dez/{n}_contorno_01dez.png"


linhas = AJ.read_text(encoding="utf-8").rstrip("\n").split("\n"); out = []; feitos = []; modelo = None
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and "image_tukkomi/" in c[3] and c[1][:-4] not in FORA:
        n = c[1][:-4]; ant_p = Path(c[5]); assert md5(ant_p.read_bytes()) == c[6], n
        rel = final(n); p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0, rel
        assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", c[8].split("(registro:")[0]), (n, c[8])
        ant = c[6]; px = alt(ant_p, p); c[4], c[5], c[6], c[7] = rel, str(p), md5(b), hashlib.sha256(b).hexdigest()
        c[11] = (c[11] + f" | 22NOV_ak: acabamento final (contorno original = RGBA do JP; ilhas/furos/fios; resíduo verde; aprovado pelo Mike 01/12; {px} px; anterior md5 {ant})").strip(" |")
        feitos.append(n)
    if len(c) >= 12 and c[:2] == ["2", "CKUR_0016TC.gim"]:
        modelo = list(c)
    out.append("\t".join(c))
assert len(feitos) == 88, len(feitos)
rel = final("GSEN_0005TA"); p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
assert not any(l.split("\t")[1:2] == ["GSEN_0005TA.gim"] for l in out)
nova = ["2", "GSEN_0005TA.gim", "E. balões de réplica", "image_tukkomi/GSEN_0005TA.gim", rel, str(p), md5(b), hashlib.sha256(b).hexdigest(),
        "APROVADO DEFINITIVO (Mike, 01/12): versão final — 'Isso é um problemão!'; anel contínuo, faixa branca, sem resíduo verde, contorno original = RGBA do JP",
        "não testado no jogo (só textura; folhas 1×/3×/6× e 12×/24×)", modelo[10].replace("CKUR_0016TC", "GSEN_0005TA"),
        "22NOV_ak: balão reservado (29/11) → v1 + contorno 30/11 + anel contínuo + faixa + resíduo verde (v3/v4) + acabamento do contorno 01/12; linha nova"]
assert "0016TC" not in "\t".join(nova)
AK.write_text("\n".join(out) + "\n" + "\t".join(nova), encoding="utf-8"); AK.chmod(0o444)
print(AK, len(feitos), "+ 1 linha nova; sha256", hashlib.sha256(AK.read_bytes()).hexdigest())
