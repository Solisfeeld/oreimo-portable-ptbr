#!/usr/bin/env python3
"""Manifesto 22NOV_k (30/11): = 22NOV_j (intacto) com as 3 linhas do lettering dos Extras apontando para a série APROVADA DEFINITIVAMENTE
pelo Mike em 30/11 (`*_acabamentoEN_halo_sombra_aa_30nov.png`):
  D1 et_bg.gim.gz, D2 et_bg.gim.gz, D2 et_bg2.gim.gz.
Demais linhas = j byte a byte. As versões anteriores (D1 20/11; D2 et_bg 17/11 e candidata 29/11; D2 et_bg2 20/11; V3, série v4, halo,
halo_sombra) ficam preservadas em candidatas/."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parent.parent; ROOT = IF.parent.parent
J = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_j.tsv"; K = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_k.tsv"
assert hashlib.sha256(J.read_bytes()).hexdigest() == "ddf103237823e34f939f6abaf63eabf9bb4b174e0fff33db39657b05a1b3a507"
assert not K.exists(), "22NOV_k já existe"
C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/"
NOVOS = {("1", "et_bg.gim.gz"): (C + "d1/et_bg_acabamentoEN_halo_sombra_aa_30nov.png", "95eb1d1c9beef3a372b65b9ee7b91281",
                                 "9b39534261a2fbda94c0b7215c4f28b2811afbe4a9fa9c48abdb98f9e45fa6f6",
                                 "anterior: d1/et_bg.gim.gz.png (aprovado 20/11, md5 7b1b24a9…)"),
         ("2", "et_bg.gim.gz"): (C + "d2/et_bg_acabamentoEN_halo_sombra_aa_30nov.png", "86cca2a9c1d3528ffc3171bf9e52998f",
                                 "403d70c9d4135d71b5a6d8dab23c0b594d0ce4d38c5e7e1ecbc91fba29dafe28",
                                 "anteriores: d2/et_bg.gim.gz.png (17/11, md5 0b781525…) e d2/et_bg_D2_padrao20nov_29nov.png (29/11, md5 43fe723b…)"),
         ("2", "et_bg2.gim.gz"): (C + "d2/et_bg2_acabamentoEN_halo_sombra_aa_30nov.png", "586651a7ec6bfdb379b9f2584a0de49d",
                                  "d11a8018a8561327bf9e85000515e8c5d594f2bb09b0a09b045242891df4fede",
                                  "anterior: d2/et_bg2.gim.gz.png (tipografia de 20/11, md5 ec58dc55…)")}
APROV = ("APROVADO (Mike, 30/11, definitivo) — lettering dos Extras: tipografia de 20/11 intacta (glifos, espaçamento, linha de base, posição) "
         "com o acabamento do EN reproduzido por vizinhança: núcleo = tinta do EN misturada à placa, anel de 1 px com creme/antisserrilhado do EN, "
         "sombra creme (+1,+1) de 1 px com a cor do EN e meio-tom à direita das pontas dos traços; referência = EN do D2 sobre a placa rosa (D1, D2 e et_bg2). "
         "Zero pixels alterados fora das letras + anel de 1 px; paleta de 256 cores sem requantização")
linhas = J.read_text(encoding="utf-8").split("\n"); out = []; feitos = set()
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and (c[0], c[1]) in NOVOS:
        rel, md5, sha, ant = NOVOS[(c[0], c[1])]; b = (ROOT / rel).read_bytes()
        assert hashlib.md5(b).hexdigest() == md5 and hashlib.sha256(b).hexdigest() == sha, rel
        assert (ROOT / rel).stat().st_mode & 0o222 == 0, f"{rel} não está protegido contra gravação"
        c[2] = "Lettering dos Extras — acabamento do EN (30/11), aprovado"; c[4] = rel; c[5] = str(ROOT / rel); c[6] = md5; c[7] = sha; c[8] = APROV
        c[9] = "não testado no jogo (só textura)"; c[10] = f"RES.DAT: todas as entradas '{c[1]}', codificadas no formato da textura JP (P8)"
        c[11] = (f"512×272, 256 cores; {ant}; V3 (29/11) rejeitada, série v4 descartada, halo e halo_sombra (30/11) = etapas intermediárias, "
                 "todas preservadas em candidatas/; folha final folhas/ETBG_acabamento_EN_halo_sombra_aa_30nov.png")
        feitos.add((c[0], c[1]))
    out.append("\t".join(c))
assert feitos == set(NOVOS), feitos
K.write_text("\n".join(out), encoding="utf-8"); K.chmod(0o444)
print(K, "sha256", hashlib.sha256(K.read_bytes()).hexdigest())
