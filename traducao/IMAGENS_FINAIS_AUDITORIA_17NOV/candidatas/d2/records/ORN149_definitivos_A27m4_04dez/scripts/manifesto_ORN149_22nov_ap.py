#!/usr/bin/env python3
"""Manifesto 22NOV_ap (04/12): = 22NOV_ao com as 3 linhas do Record ORN149 (PODRE) trocadas pelos arquivos da A27m4, APROVADOS
DEFINITIVAMENTE pelo Mike em 04/12 (consolidação candidatas/d2/records/ORN149_definitivos_A27m4_04dez/: matriz A27m4 = composição
tipográfica da J reposicionada pelo anexo 27, A27m2 aprovada artisticamente + 6 px de canal; pequeno pelo refino localizado; cut-in A com a
camada limpa do "Pegou!"; a variante B fica só como alternativa experimental documentada, fora do manifesto). Formalização autorizada pelo
Mike em 04/12.
  linha 482  CUT_ORN149.gim             → ORN149_definitivos_A27m4_04dez/CUT_ORN149.png      md5 6673d48b…
  linha 550  image_ornament/ORN149.gim  → ORN149_definitivos_A27m4_04dez/ORN149_ornament.png md5 cf1c4e66…
  linha 551  image_main/ORN149.gim      → ORN149_definitivos_A27m4_04dez/ORN149_main.png     md5 eaed456c…
Nessas 3 linhas mudam: candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual (só o texto de aprovação novo — sem nenhuma
palavra de TEXTO_PENDENTE da A3), ppsspp ("não testado no jogo (só textura)") e observacao (texto anterior + caminho/md5/aprovação da J
preservados). grupo, original_jp e destino_integracao não mudam. Demais linhas byte a byte; sem quebra final (como o ao). Não sobrescreve
nada; confere os PNGs também contra o SHA256SUMS/MD5SUMS da consolidação.
  build/venv/bin/python manifesto_ORN149_22nov_ap.py"""
import hashlib, re
from pathlib import Path
IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AO = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv"; AP = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv"
CONS = IF / "candidatas/d2/records/ORN149_definitivos_A27m4_04dez"
assert hashlib.sha256(AO.read_bytes()).hexdigest() == "fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d"; assert not AP.exists()
NOVO = {  # recurso: (linha esperada no ao, arquivo, sha256, md5, texto de aprovação)
    "CUT_ORN149.gim": (482, CONS / "CUT_ORN149.png", "cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d", "6673d48b1ed5edb743ca553751499d0f",
                       "APROVADO DEFINITIVO (Mike, 04/12): ícone final A27m4 + 'Pegou!' camada limpa recomposta (opção A); 'Pegou!' opaco byte a byte do lote aprovado; variante B só experimental"),
    "image_ornament/ORN149.gim": (550, CONS / "ORN149_ornament.png", "4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6", "cf1c4e668e03bc4a5ce8369c4915a6d1",
                                  "APROVADO DEFINITIVO (Mike, 04/12): PODRE — matriz final A27m4 (composição tipográfica da J reposicionada; A27m2 aprovada artisticamente + 6 px de canal); trabalho gráfico encerrado"),
    "image_main/ORN149.gim": (551, CONS / "ORN149_main.png", "9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3", "eaed456c47452b35974f5909804d2f78",
                              "APROVADO DEFINITIVO (Mike, 04/12): pequeno = refino localizado sobre a matriz A27m4 (base, paleta e enquadramento EN)")}
TEXTO_PENDENTE = re.compile(r"CANDIDATA|aguarda|conferir|pendente|derivado")      # o mesmo da A3
somas = {}
for nome, alg in (("SHA256SUMS", 0), ("MD5SUMS", 1)):
    for l in (CONS / nome).read_text(encoding="utf-8").splitlines():
        h, f = l.split(None, 1); somas.setdefault(f.lstrip("*").removeprefix("./"), [None, None])[alg] = h
linhas = AO.read_text(encoding="utf-8").split("\n"); out = []; feitos = {}
for i, l in enumerate(linhas, 1):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in NOVO:
        n, p, s, m, txt = NOVO[c[1]]
        assert i == n, (c[1], i, n)
        b = p.read_bytes(); assert hashlib.sha256(b).hexdigest() == s and hashlib.md5(b).hexdigest() == m, p
        assert somas[p.name] == [s, m], (p.name, somas.get(p.name))
        assert not TEXTO_PENDENTE.search(txt), txt
        assert "ORN149_definitivos_J_03dez" in c[4], c[4]
        ant = dict(caminho=c[4], md5=c[6], aprovacao=c[8], ppsspp=c[9])
        c[4] = str(p.relative_to(ROOT)); c[5] = str(p); c[6] = m; c[7] = s; c[8] = txt; c[9] = "não testado no jogo (só textura)"
        c[11] = (c[11] + f" | 22NOV_ap: versão definitiva A27m4 04/12 (consolidação ORN149_definitivos_A27m4_04dez; A27m2 aprovada artisticamente + "
                 f"6 px de canal); anterior {ant['caminho']} md5 {ant['md5']}; aprovação anterior: {ant['aprovacao']}; ppsspp anterior: {ant['ppsspp']}; "
                 f"K3.2 (03/12) aprovada e superada, não formalizada").strip(" |")
        feitos[c[1]] = i
    out.append("\t".join(c))
assert set(feitos) == set(NOVO)
AP.write_text("\n".join(out), encoding="utf-8"); AP.chmod(0o444)
print(AP, "sha256", hashlib.sha256(AP.read_bytes()).hexdigest(), feitos)
