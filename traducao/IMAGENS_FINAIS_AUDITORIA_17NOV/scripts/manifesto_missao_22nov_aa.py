#!/usr/bin/env python3
"""Manifesto 22NOV_aa (01/12): = 22NOV_z + os 8 letreiros de missão APROVADOS DEFINITIVAMENTE pelo Mike (01/12):
D1 = V3b (candidatas/missao_01dez_v3b/d1), D2 = V2 (candidatas/missao_01dez_v2/d2). As linhas existentes (D1 v1 / D2 v5, "CANDIDATA
PROVISÓRIA") recebem o novo arquivo, os hashes e o texto de aprovação; a observação registra o md5 anterior. Demais linhas: byte a byte.
Histórico preservado: v1/v5 (RECURSOS_CORRIGIDOS), candidatas missao_01dez, _v2 (D1), _v3 e rascunhos. Recusa sobrescrever; 0444."""
import hashlib, re
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
Z = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_z.tsv"; AA = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_aa.tsv"
assert hashlib.sha256(Z.read_bytes()).hexdigest() == "f049b264b12831dd6ae99dd14e6b402a4a2a89e233af0a6d624ffe856b9201f2" and not AA.exists()
C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas"
NOVO = {"1": f"{C}/missao_01dez_v3b/d1", "2": f"{C}/missao_01dez_v2/d2"}
TXT = {"1": ("APROVADO DEFINITIVO (Mike, 01/12): letreiro de missão D1 V3b — 'Missão' em Archivo (mesma altura, comprimento, traço e espaçamento "
             "do D2); palavra de baixo com as letras do próprio inglês do D1 (n/d/I adaptados de u/p/l), '!' do inglês; brilho do JP calibrado e "
             "limitado junto das bordas ao envelope do JP. Recurso encerrado"),
       "2": ("APROVADO DEFINITIVO (Mike, 01/12): letreiro de missão D2 V2 — 'Missão' Bowlby One (a da v5); palavra de baixo com as letras do próprio "
             "inglês do D2 (escala 0,915; n/d/I adaptados de u/p/l), '!' do inglês, vão do inglês; brilho do JP calibrado. Recurso encerrado")}
PPSSPP = {"1": "não testável (minijogo do Disco 1 sem acesso pelo jogo); simulação da A3", "2": "não testado no jogo nesta versão (só textura; a v5 foi vista em L8e)"}
for t in TXT.values():
    assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", t)
out = []; feitos = []
for l in Z.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] in "12" and re.fullmatch(r"bd_m(start|clear|lost|comp)\.gim", c[1]):
        rel = f"{NOVO[c[0]]}/{c[1][:-4]}.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
        ant = c[6]; c[4], c[5], c[6], c[7] = rel, str(p), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
        c[8] = TXT[c[0]]; c[9] = PPSSPP[c[0]]
        c[11] = (c[11] + f" | 22NOV_aa: versão aprovada (Mike, 01/12); anterior md5 {ant}").strip(" |"); feitos.append((c[0], c[1]))
    out.append("\t".join(c))
assert len(feitos) == 8, feitos
AA.write_text("\n".join(out), encoding="utf-8"); AA.chmod(0o444)
print(AA, len(feitos), "sha256", hashlib.sha256(AA.read_bytes()).hexdigest())
