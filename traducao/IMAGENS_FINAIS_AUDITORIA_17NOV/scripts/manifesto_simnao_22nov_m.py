#!/usr/bin/env python3
"""Manifesto 22NOV_m (30/11): = 22NOV_l + SIM/NÃO ENCERRADOS (aprovação definitiva do Mike, 30/11), 6 recursos do D2:
* CUT_ORN100/101 → cut-ins aprovados (ícone grande aprovado + 'Pegou!' definitivo; simnao_cutins_c_30nov/…/simetrico/final/D2);
* NOVAS linhas: image_ornament/ORN100 (SIM V4), image_main/ORN100 (SIM V4), image_ornament/ORN101 (NÃO F), image_main/ORN101 (NÃO I).
Demais linhas = l byte a byte. Confere sha256 do l, proteção 0444 e md5 de cada arquivo."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
Lm = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_l.tsv"; Mm = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_m.tsv"
assert hashlib.sha256(Lm.read_bytes()).hexdigest() == "827b374a487ea9267be1cce100a5ab0c8f8a1faf6955cdc4a54575b1070d3dca"
assert not Mm.exists(), "22NOV_m já existe"
V3 = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov"
CUT = "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/simnao_cutins_c_30nov/u_miolo/e_olho/simetrico/final/D2"
ESPERADO = {f"{V3}/ORN100_ornament_SIM_v4_M_perna.png": "51f98176b89577816b28d1fec7eb7868", f"{V3}/ORN100_main_SIM_v4_M_perna.png": "79652d407c11d60ec44d86c27f4f3ed5",
            f"{V3}/ORN101_ornament_NAO_F.png": "cc4ba1bffb9c7930206074bcb639f5fa", f"{V3}/ORN101_main_NAO_I_til.png": "8fb00eec35fbb2456c1f34630d655667",
            f"{CUT}/CUT_ORN100.png": "23b2619dbdbcdac2a10fb91a6306798d", f"{CUT}/CUT_ORN101.png": "2bc99b2a1aefad74b1ff552887aa0045"}


def info(rel):
    b = (ROOT / rel).read_bytes(); md5 = hashlib.md5(b).hexdigest(); assert md5 == ESPERADO[rel], rel
    assert (ROOT / rel).stat().st_mode & 0o222 == 0, f"{rel} não está protegido"
    return [rel, str(ROOT / rel), md5, hashlib.sha256(b).hexdigest()]


GRUPO = "R. Records do Disco 2 (auditoria 17/11)"
NOVAS = [("image_ornament/ORN100.gim", f"{V3}/ORN100_ornament_SIM_v4_M_perna.png", "APROVADO DEFINITIVO (Mike, 30/11): SIM V4 — lettering do EN (traço 3,72; papéis Y/E/S do YES); I −2 px centralizado; perna direita do M na inclinação do Figma; palavra centralizada pelo YES (+2/−1)", "validação técnica OK: 128×128, ciclo GIM 0"),
         ("image_main/ORN100.gim", f"{V3}/ORN100_main_SIM_v4_M_perna.png", "APROVADO DEFINITIVO (Mike, 30/11): SIM V4 pequeno (redução 0,375 do 128, método dos Records/EN)", "validação técnica OK: 64×48, ciclo GIM 0"),
         ("image_ornament/ORN101.gim", f"{V3}/ORN101_ornament_NAO_F.png", "APROVADO DEFINITIVO (Mike, 30/11): NÃO F — desenho do Figma com o acabamento do EN; bloco no centro do NO; Ã −1 px; faixa limpa; til 3,2 px", "validação técnica OK: 128×128, ciclo GIM 0"),
         ("image_main/ORN101.gim", f"{V3}/ORN101_main_NAO_I_til.png", "APROVADO DEFINITIVO (Mike, 30/11): NÃO I pequeno — desenhado na própria escala; til redesenhado (onda de 5 px, separada do ápice do Ã)", "validação técnica OK: 64×48, ciclo GIM 0")]
CUT_APROV = ("APROVADO (Mike, 30/11, definitivo) — ícone {ic} aprovado + 'Pegou!' DEFINITIVO do lote final (camadas idênticas ao 22NOV_l; retoques do 'u', olho do 'e' e topo "
             "simétrico; tons do GET!); na cópia do ícone dentro do cut-in, cores ≤ 3 níveis unificadas para o degradê")

linhas = Lm.read_text(encoding="utf-8").split("\n"); out = []; feitos = {"cut": 0, "novas": 0}
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in ("CUT_ORN100.gim", "CUT_ORN101.gim"):
        k = c[1][7:10]; ant = c[6]
        c[4], c[5], c[6], c[7] = info(f"{CUT}/CUT_ORN{k}.png")
        c[8] = CUT_APROV.format(ic="SIM V4" if k == "100" else "NÃO F")
        c[11] = (c[11] + f" | 22NOV_m: cut-in final (anterior md5 {ant}, 'Sim/Não' antigo rejeitado)").strip(" |"); feitos["cut"] += 1
    if len(c) >= 12 and c[0] == "2" and c[1] == "image_ornament/ORN102.gim" and not feitos["novas"]:
        for rec, rel, apr, obs in NOVAS:
            cand, full, md5, sha = info(rel)
            out.append("\t".join(["2", rec, GRUPO, "", cand, full, md5, sha, apr, "não testado no jogo (só textura)",
                                  f"RES.DAT: todas as entradas '{rec}', codificadas no formato da textura JP (P8)", obs + " | 22NOV_m: SIM/NÃO encerrado (30/11)"]))
            feitos["novas"] += 1
    out.append("\t".join(c))
assert feitos == {"cut": 2, "novas": 4}, feitos
Mm.write_text("\n".join(out), encoding="utf-8"); Mm.chmod(0o444)
print(Mm, feitos, "sha256", hashlib.sha256(Mm.read_bytes()).hexdigest())
