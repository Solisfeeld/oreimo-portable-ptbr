#!/usr/bin/env python3
"""Manifesto 22NOV_ag (01/12): = 22NOV_af +
* correção sistêmica do degradê do fundo (fio/mancha no miolo translúcido fora do lettering) APROVADA pelo Mike (01/12) nos 56 balões D2 já
  aprovados com o defeito (IF/auditoria_fundo_bordas_01dez): arquivo → candidatas/d2/fundo_bordas_01dez/<NOME>_fundo_01dez.png (base = arquivo
  vigente no 22NOV_af, com anel contínuo e faixa branca preservados); aprovação de cada linha PRESERVADA; observação registra o md5 anterior;
* CKUR_0020TB (D2, reservado) APROVADO DEFINITIVO (Mike, 01/12) na V3 (faixa branca + degradê do fundo) — LINHA NOVA no fim.
NÃO entram: CKUR_0020TC, GSEN_0001TC, KIFK_0030TA (candidatas) e nada do D1. Demais linhas byte a byte. Rodar com build/venv/bin/python."""
import hashlib, re
from pathlib import Path
import numpy as np
from PIL import Image

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AF = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_af.tsv"; AG = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ag.tsv"
assert hashlib.sha256(AF.read_bytes()).hexdigest() == "83a08cd650551758c43bc2eb9f9c2e4e712db81e04f062e55c7043ae3eb5cb33"
assert not AG.exists()
C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/fundo_bordas_01dez"
ALVO = sorted(p.name[: -len("_fundo_01dez.png")] for p in (ROOT / C).glob("*_fundo_01dez.png"))
assert len(ALVO) == 56, len(ALVO)
md5 = lambda b: hashlib.md5(b).hexdigest()
alt = lambda a, b: int((np.array(Image.open(a).convert("RGBA")) != np.array(Image.open(b).convert("RGBA"))).any(-1).sum())
linhas = AF.read_text(encoding="utf-8").rstrip("\n").split("\n"); out = []; feitos = []; modelo = None
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1].endswith(".gim") and c[1][:-4] in ALVO:
        n = c[1][:-4]; ant_p = Path(c[5]); assert md5(ant_p.read_bytes()) == c[6], n
        rel = f"{C}/{n}_fundo_01dez.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
        assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", c[8].split("(registro:")[0]), (n, c[8])
        assert c[8].startswith(("APROVAÇÃO GERAL DO MIKE", "APROVADO DEFINITIVO")), (n, c[8])
        ant = c[6]; px = alt(ant_p, p); c[4], c[5], c[6], c[7] = rel, str(p), md5(b), hashlib.sha256(b).hexdigest()
        c[11] = (c[11] + f" | 22NOV_ag: degradê do fundo corrigido (fio/mancha fora do lettering; correção sistêmica aprovada pelo Mike 01/12; {px} px, só alfa; anterior md5 {ant})").strip(" |")
        feitos.append(n)
    if len(c) >= 12 and c[:2] == ["2", "CKUR_0016TC.gim"]:
        modelo = list(c)
    out.append("\t".join(c))
assert sorted(feitos) == ALVO, set(ALVO) - set(feitos)
assert not any(l.split("\t")[1:2] == ["CKUR_0020TB.gim"] for l in out)
rel = f"{C}/CKUR_0020TB_v3.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
nova = ["2", "CKUR_0020TB.gim", "E. balões de réplica", "image_tukkomi/CKUR_0020TB.gim", rel, str(p), md5(b), hashlib.sha256(b).hexdigest(),
        "APROVADO DEFINITIVO (Mike, 01/12): V3 — 'Não vi'; acabamento branco sem a faixa P8 e degradê do fundo restaurado (fios da linha 71 e cauda)",
        "não testado no jogo (só textura; folhas 1×/3×/6× e 6×/12×/24×)", modelo[10].replace("CKUR_0016TC", "CKUR_0020TB"),
        "22NOV_ag: balão reservado (29/11) → v1 + faixa branca + degradê do fundo 01/12; linha nova"]
assert "0016TC" not in "\t".join(nova)
AG.write_text("\n".join(out) + "\n" + "\t".join(nova), encoding="utf-8"); AG.chmod(0o444)
print(AG, len(feitos), "+ 1 linha nova; sha256", hashlib.sha256(AG.read_bytes()).hexdigest())
