#!/usr/bin/env python3
"""Manifesto 22NOV_i (29/11): = 22NOV_h (intacto) com a linha D2 image_main/ORN199.gim trocada: o reuso direto do D1 ORN99 foi REJEITADO pelo Mike
(requantização do D1 + vão sob a moldura preenchido → borda aparenta mais grossa). Agora aponta para a candidata v2 (base = JP do D2; só o texto
trocado) como CANDIDATA pendente (a A3 não a integra sem --incluir-pendentes). Demais linhas = h byte a byte."""
import hashlib
from pathlib import Path
IF = Path(__file__).resolve().parent.parent; H = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_h.tsv"; I = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_i.tsv"
assert hashlib.sha256(H.read_bytes()).hexdigest() == "42e4c48afb7c27816c0f2ecb6ca5e4b96c49d15031cac71095e9003da47a435d"
assert not I.exists(), "22NOV_i já existe"
REL = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"; b = (IF.parent.parent / REL).read_bytes()
assert hashlib.md5(b).hexdigest() == "5297da4b89bf71db1a786db269b8f1fb"
out = []; n = 0
for l in H.read_text(encoding="utf-8").split("\n"):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] == "image_main/ORN199.gim":
        c[2] = "Correção própria do D2 (29/11)"; c[4] = REL; c[5] = "/home/mike/Documentos/Oreimo/" + REL; c[6] = hashlib.md5(b).hexdigest(); c[7] = hashlib.sha256(b).hexdigest()
        c[8] = ("CANDIDATA v2 — aguarda aprovação visual do Mike. Base = JP do D2 pixel a pixel; só o retângulo do texto (linhas 39–47 × colunas 0–47) recebe o "
                "lettering 'CUIDADO!' aprovado do D1; vão (linha 38), triângulo, moldura e transparência = JP. Reuso direto do D1 ORN99 REJEITADO (29/11)")
        c[9] = "não testado no jogo"
        c[11] = ("ciclo PNG→GIM no formato do JP do D2 (tipo 5) sem quantização, 0 px visíveis diferentes; 225 cores; folha folhas/ORN199_CUIDADO_v2_base_D2_29nov.png; "
                 "o arquivo do reuso rejeitado (ORN199_main_CUIDADO_reuso_D1_ORN99.png) fica só como histórico")
        n += 1
    out.append("\t".join(c))
assert n == 1
I.write_text("\n".join(out), encoding="utf-8"); I.chmod(0o444); print(I, "sha256", hashlib.sha256(I.read_bytes()).hexdigest())
