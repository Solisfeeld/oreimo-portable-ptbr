#!/usr/bin/env python3
"""Manifesto 22NOV_g (29/11, autorizado pelo Mike): a partir do 22NOV_f (intacto), corrige SÓ o estado administrativo da linha do
et_bg D1 (disco 1, et_bg.gim.gz): CANDIDATA → APROVADO. Imagem, caminho, md5 e sha256 inalterados; exige que o arquivo seja exatamente o
aprovado visualmente em 20/11 (DECISOES_IMAGENS linha 51, md5 7b1b24a9…) e formalizado em 22/11 (DECISOES_MIKE_22NOV linha 34).
Demais linhas = 22NOV_f byte a byte."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parent.parent; F = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_f.tsv"; G = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_g.tsv"
MD5, SHA = "7b1b24a9803ac15285cb79ece1033d7e", "53a7c064b68afa940ad5741c0f8f9524ec26a8ad4ddbe21abfca13e6732e7491"
assert hashlib.sha256(F.read_bytes()).hexdigest() == "1d8c4218105756e6020e08392b71d8149d9279b751420c87c9ced2d083d6070a"
assert not G.exists(), "22NOV_g já existe"
b = (IF / "candidatas/d1/et_bg.gim.gz.png").read_bytes()
assert hashlib.md5(b).hexdigest() == MD5 and hashlib.sha256(b).hexdigest() == SHA, "et_bg D1 não é o arquivo aprovado em 20/11"
linhas = F.read_text(encoding="utf-8").split("\n"); trocas = 0; out = []
for i, l in enumerate(linhas):
    c = l.split("\t")
    if i > 0 and len(c) >= 12 and c[0] == "1" and c[1] == "et_bg.gim.gz":
        assert c[4].endswith("candidatas/d1/et_bg.gim.gz.png") and c[6] == MD5 and c[7] == SHA
        c[8] = ("APROVADO — D1 (aprovação visual do Mike em 20/11, 'ficou boa', DECISOES_IMAGENS linha 51; tipografia confirmada na linha 53; "
                "formalizada em 22/11 com o mesmo hash; estado administrativo corrigido no manifesto 22NOV_g, 29/11): lettering pixel a pixel "
                "(fonte de pixel no estilo do EN do D2, romanização do EN do D1 sem mudança, núcleo/sombra do EN do D2, 1 px entre letras e 3 "
                "entre palavras) sobre a placa do JP — d1_extras_lettering.py. (O et_bg do D2 tem linha própria.)")
        c[11] = "29/11 (manifesto g): só o estado administrativo mudou (era CANDIDATA no 22NOV_f); imagem e hashes idênticos. " + c[11]
        trocas += 1
    out.append("\t".join(c))
assert trocas == 1, trocas
G.write_text("\n".join(out), encoding="utf-8"); G.chmod(0o444)
print(G, "linhas trocadas:", trocas, "sha256", hashlib.sha256(G.read_bytes()).hexdigest())
