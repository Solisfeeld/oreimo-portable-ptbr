#!/usr/bin/env python3
"""Manifesto 22NOV_ao (03/12): = 22NOV_an com as 3 linhas do Record ORN149 (PODRE) trocadas pelos arquivos APROVADOS DEFINITIVAMENTE pelo
Mike em 03/12 (consolidação candidatas/d2/records/ORN149_definitivos_J_03dez/: matriz J "família condensada", pequeno pelo refino
localizado, cut-in A com a camada limpa do "Pegou!"; a variante B fica só como alternativa experimental documentada, fora do manifesto).
  linha 482  CUT_ORN149.gim             → ORN149_definitivos_J_03dez/CUT_ORN149.png     md5 ea513fb4…
  linha 550  image_ornament/ORN149.gim  → ORN149_definitivos_J_03dez/ORN149_ornament.png md5 8582ff11…
  linha 551  image_main/ORN149.gim      → ORN149_definitivos_J_03dez/ORN149_main.png     md5 f033d371…
Nessas 3 linhas mudam: candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual (só o texto de aprovação — sem nenhuma palavra
de TEXTO_PENDENTE da A3), ppsspp ("não testado no jogo (só textura)") e observacao (texto anterior + caminho/md5 anteriores preservados).
grupo, original_jp e destino_integracao não mudam. Demais linhas byte a byte; sem quebra final (como al/am/an). Não sobrescreve nada.
  build/venv/bin/python manifesto_ORN149_22nov_ao.py"""
import hashlib, re
from pathlib import Path
IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_an.tsv"; AO = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv"
CONS = IF / "candidatas/d2/records/ORN149_definitivos_J_03dez"
assert hashlib.sha256(AN.read_bytes()).hexdigest() == "6767f39faba9bad011cccd50a5554ece5f187c6210dabc8602f6e0d749015019"; assert not AO.exists()
NOVO = {  # recurso: (linha esperada no an, arquivo, sha256, md5, texto de aprovação)
    "CUT_ORN149.gim": (482, CONS / "CUT_ORN149.png", "9bc76ba4729568f31a99e9fe59fc4f715abf838e015f5119a9bf30da8eabb04a", "ea513fb45f0d530cb6281b604c6bfa51",
                       "APROVADO DEFINITIVO (Mike, 03/12): ícone final J + 'Pegou!' camada limpa recomposta (opção A); 'Pegou!' opaco byte a byte do lote aprovado"),
    "image_ornament/ORN149.gim": (550, CONS / "ORN149_ornament.png", "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40", "8582ff1100e9c6888ec4dfb19e163815",
                                  "APROVADO DEFINITIVO (Mike, 03/12): PODRE — matriz final J (família condensada); trabalho artístico encerrado"),
    "image_main/ORN149.gim": (551, CONS / "ORN149_main.png", "b29dd4ae75d28205fbe68a0dbcfb4433a2e4d3c81517303a4c0652dbcad64739", "f033d37106bf91d52a93c9bdf23d1ef1",
                              "APROVADO DEFINITIVO (Mike, 03/12): pequeno = refino localizado sobre a matriz J (base, paleta e enquadramento EN)")}
TEXTO_PENDENTE = re.compile(r"CANDIDATA|aguarda|conferir|pendente|derivado")      # o mesmo da A3
linhas = AN.read_text(encoding="utf-8").split("\n"); out = []; feitos = {}
for i, l in enumerate(linhas, 1):
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in NOVO:
        n, p, s, m, txt = NOVO[c[1]]
        assert i == n, (c[1], i, n)
        b = p.read_bytes(); assert hashlib.sha256(b).hexdigest() == s and hashlib.md5(b).hexdigest() == m, p
        assert not TEXTO_PENDENTE.search(txt), txt
        ant = dict(caminho=c[4], md5=c[6], aprovacao=c[8], ppsspp=c[9])
        c[4] = str(p.relative_to(ROOT)); c[5] = str(p); c[6] = m; c[7] = s; c[8] = txt; c[9] = "não testado no jogo (só textura)"
        c[11] = (c[11] + f" | 22NOV_ao: versão definitiva 03/12 (consolidação ORN149_definitivos_J_03dez); anterior {ant['caminho']} md5 {ant['md5']}; "
                 f"aprovação anterior: {ant['aprovacao']}; ppsspp anterior: {ant['ppsspp']}").strip(" |")
        feitos[c[1]] = i
    out.append("\t".join(c))
assert set(feitos) == set(NOVO)
AO.write_text("\n".join(out), encoding="utf-8"); AO.chmod(0o444)
print(AO, "sha256", hashlib.sha256(AO.read_bytes()).hexdigest(), feitos)
