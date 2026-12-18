#!/usr/bin/env python3
"""Manifesto 22NOV_j (29/11): = 22NOV_i (intacto) com
(1) a linha D2 image_main/ORN199.gim apontando para a V13 APROVADA DEFINITIVAMENTE pelo Mike (29/11);
(2) uma linha NOVA D1 image_main/ORN99.gim com o MESMO arquivo V13 (padronização dos dois discos pedida pelo Mike; o GIM JP do D1 ORN99 é
    byte a byte igual ao do D2 ORN199, md5 575381507452372e16a98b50d7c5bc03). O 'CUIDADO!' anterior do D1 (GIM entregue md5 3d5c6432…) fica no
    histórico (traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/) e na ISO entregue, que não é tocada.
Demais linhas = i byte a byte."""
import hashlib
from pathlib import Path
IF = Path(__file__).resolve().parent.parent; I = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_i.tsv"; J = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_j.tsv"
assert hashlib.sha256(I.read_bytes()).hexdigest() == "74df6f08697d711291c563cd5d3252aac276ccbdb8067b4f25a26bffdad51f05"
assert not J.exists(), "22NOV_j já existe"
REL = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/ORN199_main_CUIDADO_v13_centralizada_29nov.png"; b = (IF.parent.parent / REL).read_bytes()
MD5, SHA = hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
assert MD5 == "1f3f63919037f2dedde0fdb44bfe1f1e" and SHA == "d5c9b528a7e21f608b4214aae271bef8d3715c18e8471dea953d83e544492b0e"
APROV = ("APROVADO (Mike, 29/11, definitivo) — 'CUIDADO!' V13: base = JP pixel a pixel fora do texto; letras da V4 com o 'A' do 'WARNING!' original "
         "(inclusive os 2 px do pé), 1 px de contorno compartilhado entre letras, palavra centralizada (bloco −1 px; centróide 23,62 × eixo do triângulo 24,0). "
         "Mesmo arquivo nos dois discos (JP do D1 ORN99 = JP do D2 ORN199)")
linhas = I.read_text(encoding="utf-8").split("\n"); out = []; n = 0
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] == "image_main/ORN199.gim":
        c[2] = "Correção própria do D2 (29/11) — V13 aprovada"; c[4] = REL; c[5] = "/home/mike/Documentos/Oreimo/" + REL; c[6] = MD5; c[7] = SHA; c[8] = APROV
        c[9] = "não testado no jogo (só textura)"; c[10] = "RES.DAT: image_main/ORN199.gim (1 entrada no D2), formato do GIM JP (P8)"
        c[11] = ("histórico: reuso direto do D1 REJEITADO; V2, V4, V5 (rej.), v6/v6b (testes), V7, v8/v8b (rej.), V9, V10, v11/v11b, V12 preservadas em candidatas/d2/; "
                 "folha final folhas/ORN199_CUIDADO_v13_centralizada_29nov.png; GIM sem quantização, ciclo 0")
        n += 1
    out.append("\t".join(c))
assert n == 1
nova = ["1", "image_main/ORN99.gim", "Padronização D1 = D2 (29/11) — V13 aprovada", "", REL, "/home/mike/Documentos/Oreimo/" + REL, MD5, SHA, APROV,
        "não testado no jogo (só textura); a versão anterior do D1 foi vista no PPSSPP (bateria55)",
        "RES.DAT: image_main/ORN99.gim (1 entrada no D1), formato do GIM JP (P8) — idêntico ao do D2 ORN199",
        "substitui o 'CUIDADO!' aprovado em 26/10 (GIM entregue md5 3d5c6432c689f9a7016cc7fc9064217d, preservado em traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/ e na ISO entregue, intocada)"]
txt = "\n".join(out)
txt = txt.rstrip("\n") + "\n" + "\t".join(nova) + ("\n" if txt.endswith("\n") else "")
J.write_text(txt, encoding="utf-8"); J.chmod(0o444); print(J, "sha256", hashlib.sha256(J.read_bytes()).hexdigest())
