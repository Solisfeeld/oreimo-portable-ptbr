#!/usr/bin/env python3
"""Manifesto 22NOV_v (30/11): = 22NOV_u +
* KIFK_0028TD (D2) APROVADO DEFINITIVAMENTE (Mike, 30/11) na versão com o contorno laranja completo (candidatas/contorno_baloes_30nov);
* correção sistêmica do contorno dos balões APROVADA pelo Mike só para o D2 e só para os balões JÁ APROVADOS e vigentes no manifesto
  (grupo "E. balões de réplica"): candidata → candidatas/contorno_baloes_30nov/d2/<RECURSO>.png; estado de aprovação de cada linha
  PRESERVADO; observação registra o md5 anterior.
NÃO entram: os 9 balões reservados (candidatas para uso futuro) e as correções equivalentes do D1 (documentadas, separadas).
Demais linhas = byte a byte. Confere md5 contra medidas.json/arquivo, base = arquivo vigente no 22NOV_u e proteção 0444."""
import hashlib, json
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
U = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_u.tsv"; V = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_v.tsv"
assert hashlib.sha256(U.read_bytes()).hexdigest() == "eedd7ee5d5054b3caeac26157e9d59af78a644161447165cfb56582bf86a1283"
assert not V.exists()
C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/contorno_baloes_30nov"
med = json.loads((ROOT / C / "medidas.json").read_text())
ALVO = {k.split("/")[1] + ".gim": v for k, v in med.items() if k.startswith("2/") and v["origem"] == "manifesto 22NOV_u"}
KIFK = "APROVADO DEFINITIVO (Mike, 30/11): contorno laranja da borda + anel completo abaixo do 'un' de 'assunto' e nas quinas dos espinhos"
out = []; feitos = []
for l in U.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in ALVO:
        v = ALVO[c[1]]; assert Path(v["base"]) == Path(c[5]), (c[1], v["base"], c[5])          # base = o vigente
        assert hashlib.md5(Path(c[5]).read_bytes()).hexdigest() == c[6]
        rel = f"{C}/d2/{c[1][:-4]}.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
        ant = c[6]; c[4], c[5], c[6], c[7] = rel, str(p), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
        if c[1] == "KIFK_0028TD.gim":
            c[8] = KIFK
        else:
            assert c[2] == "E. balões de réplica" and c[8].startswith("APROVAÇÃO GERAL DO MIKE"), (c[1], c[8])
        c[11] = (c[11] + f" | 22NOV_v: contorno do balão completo ({v['px_alterados']} px; anterior md5 {ant})").strip(" |")
        feitos.append(c[1])
    out.append("\t".join(c))
assert sorted(feitos) == sorted(ALVO) and len(feitos) == 42, (len(feitos), set(ALVO) - set(feitos))
V.write_text("\n".join(out), encoding="utf-8"); V.chmod(0o444)
print(V, len(feitos), "sha256", hashlib.sha256(V.read_bytes()).hexdigest())
