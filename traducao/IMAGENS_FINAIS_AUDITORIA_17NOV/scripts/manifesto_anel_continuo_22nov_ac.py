#!/usr/bin/env python3
"""Manifesto 22NOV_ac (01/12): = 22NOV_ab +
* CKUR_0016TA (D2, balão reservado) APROVADO DEFINITIVO (Mike, 01/12) na V2 — anel amarelo contínuo (candidatas/d2/anel_continuo_01dez/
  CKUR_0016TA_v2.png); LINHA NOVA no fim do manifesto (as demais não mudam de número);
* correção de intensidade/continuidade do anel AUTORIZADA pelo Mike (01/12) nos balões D2 JÁ APROVADOS em que a auditoria achou núcleo
  escurecido (9; FAYA_0009TA era falso positivo — o texto não sai do balão): arquivo → candidatas/d2/anel_continuo_01dez/<NOME>_anel_01dez.png;
  estado de aprovação de cada linha PRESERVADO; observação registra o md5 anterior.
NÃO entram: CKUR_0016TC e GSEN_0005TA (corrigidos, candidatas até a avaliação) e nada do D1.
Demais linhas byte a byte. Confere sha256 do 22NOV_ab, md5 do arquivo vigente, proteção 0444; px alterados = vigente × novo. Rodar com build/venv/bin/python."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AB = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ab.tsv"; AC = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ac.tsv"
assert hashlib.sha256(AB.read_bytes()).hexdigest() == "9a2f4e4444bd38816a8bb9063c28617c0423dadb26b2c17ea98f18f2b48b8091"
assert not AC.exists()
C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/anel_continuo_01dez"
import numpy as np
from PIL import Image
alt = lambda a, b: int((np.array(Image.open(a).convert("RGBA")) != np.array(Image.open(b).convert("RGBA"))).any(-1).sum())
APROVADOS = ["BKIR_0020TB", "BKIR_0030TA", "CKUR_0001TC", "DSAO_0003TB", "EMAN_0008TC", "EMAN_0015TC", "FAYA_0013TA", "FAYA_0013TB", "GSEN_0001TA"]
md5 = lambda b: hashlib.md5(b).hexdigest()
out = []; feitos = []; modelo = None
for l in AB.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1][:-4] in APROVADOS and c[1].endswith(".gim"):
        n = c[1][:-4]
        assert md5(Path(c[5]).read_bytes()) == c[6]
        rel = f"{C}/{n}_anel_01dez.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
        assert c[2] == "E. balões de réplica" and c[8].startswith("APROVAÇÃO GERAL DO MIKE"), (n, c[8])
        ant = c[6]; c_ant = Path(c[5]); c[4], c[5], c[6], c[7] = rel, str(p), md5(b), hashlib.sha256(b).hexdigest()
        c[11] = (c[11] + f" | 22NOV_ac: anel contínuo sem degradê (correção autorizada pelo Mike 01/12; {alt(c_ant, p)} px; anterior md5 {ant})").strip(" |")
        feitos.append(n)
    if len(c) >= 12 and c[0] == "2" and c[1] == "BKIR_0020TB.gim":
        modelo = list(c)
    out.append("\t".join(c))
assert sorted(feitos) == sorted(APROVADOS), set(APROVADOS) - set(feitos)
assert not any(l.split("\t")[1:2] == ["CKUR_0016TA.gim"] for l in out)
rel = f"{C}/CKUR_0016TA_v2.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
nova = ["2", "CKUR_0016TA.gim", "E. balões de réplica", "image_tukkomi/CKUR_0016TA.gim", rel, str(p), md5(b), hashlib.sha256(b).hexdigest(),
        "APROVADO DEFINITIVO (Mike, 01/12): V2 — 'Então tudo bem'; anel amarelo contínuo na cor, intensidade e opacidade do JP, antisserrilhado só nas extremidades",
        "não testado no jogo (só textura; folhas 12×/24×)", modelo[10].replace("BKIR_0020TB", "CKUR_0016TA"),
        "22NOV_ac: balão reservado (29/11) → v1 + contorno 30/11 + anel contínuo 01/12 (140 px); linha nova"]
assert "BKIR" not in "\t".join(nova)
texto = "\n".join(out).rstrip("\n") + "\n" + "\t".join(nova)
AC.write_text(texto, encoding="utf-8"); AC.chmod(0o444)
print(AC, len(feitos), "+ 1 linha nova; sha256", hashlib.sha256(AC.read_bytes()).hexdigest())
