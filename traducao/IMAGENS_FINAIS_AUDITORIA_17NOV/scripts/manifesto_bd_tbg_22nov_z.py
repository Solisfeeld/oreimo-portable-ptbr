#!/usr/bin/env python3
"""Manifesto 22NOV_z (01/12): = 22NOV_y + LINHA NOVA do D2 bd_tbg (antes fora do manifesto: PT da F14, md5 ed357280…, subtítulo fino e com
restos do romaji JP), APROVADO DEFINITIVAMENTE pelo Mike (01/12) na V3 (candidatas/d2/bd_tbg_subtitulo_v3_01dez.png = 75 % V1 + 25 % V2 no tom).
V1 e V2 ficam como histórico (não entram). Destino = 'bd_tbg.gim' (image_block/title; 1 entrada no RES.DAT JP do D2). A linha entra logo
depois da do bd_tmenu do D2. Demais linhas: byte a byte. Recusa sobrescrever; 0444."""
import hashlib, re
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
A = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_y.tsv"; N = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_z.tsv"
assert hashlib.sha256(A.read_bytes()).hexdigest() == "13a0a4dd0c06765ff6f3aecf56cbdb7fae4165b5215ea06585b5d8ac1938b16f"
assert not N.exists()
REL = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png"; P = ROOT / REL
b = P.read_bytes(); assert P.stat().st_mode & 0o222 == 0
APROV = ("APROVADO DEFINITIVO (Mike, 01/12): V3 do subtítulo — logotipo 「着せ替えブロック崩し」 e ■ do JP intactos; só a linha em romaji vira "
         "'quebra-blocos troca-roupa' em Jost (OFL) 10,75 px peso 525 ajustada ao romaji JP (base y 103, início x 230), restos do romaji JP "
         "e pixels soltos limpos; tom = 75 % V1 + 25 % V2 (reforço discreto do rosa, mesma nitidez da V1). Recurso encerrado")
assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", APROV)
nova = ["2", "bd_tbg.gim", "F. minijogo", "image_block/title/bd_tbg.gim", REL, str(P), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(),
        APROV, "não testado no jogo (só textura)",
        "RES.DAT: todas as entradas 'bd_tbg.gim', codificadas no formato da textura JP (P8)",
        "validação técnica: 512×272, 240 cores; 0 px fora da faixa do subtítulo ≠ JP | 22NOV_z: linha nova (antes fora do manifesto: PT da F14, "
        "md5 ed3572801a9686ff42aab8c5d854c0c8) | histórico: V1 bd_tbg_subtitulo_01dez.png, V2 bd_tbg_subtitulo_cor_01dez.png"]
linhas = A.read_text(encoding="utf-8").split("\n")
assert not any(l.split("\t")[:2] == ["2", "bd_tbg.gim"] for l in linhas)
i = next(k for k, l in enumerate(linhas) if l.split("\t")[:2] == ["2", "bd_tmenu.gim"])
linhas.insert(i + 1, "\t".join(nova))
N.write_text("\n".join(linhas), encoding="utf-8"); N.chmod(0o444)
print(N, "linha", i + 2, "sha256", hashlib.sha256(N.read_bytes()).hexdigest())
