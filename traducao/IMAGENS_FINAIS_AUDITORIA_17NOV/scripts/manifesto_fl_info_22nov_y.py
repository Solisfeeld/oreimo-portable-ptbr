#!/usr/bin/env python3
"""Manifesto 22NOV_y (01/12): = 22NOV_x + LINHA NOVA do D2 fl_info (antes fora do manifesto: PT da F14 com halo, md5 2c32813b…),
APROVADO DEFINITIVAMENTE pelo Mike (01/12) na versão sem halo com a tipografia atual preservada
(candidatas/d2/fl_info_sem_halo_01dez.png). Destinos = 'fl_info.gim' (image_main) e 'fl_info.gim.gz' (image_title): no RES.DAT JP do D2
as duas texturas são idênticas (256×136). A linha entra logo depois da do fl_info2. Demais linhas: byte a byte. Recusa sobrescrever; 0444."""
import hashlib, re
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
X = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_x.tsv"; Y = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_y.tsv"
assert hashlib.sha256(X.read_bytes()).hexdigest() == "718cba087a4d54d651f6318d79b61fd1a5bd6276476d7fecbe6fd328f2766520"
assert not Y.exists()
REL = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/fl_info_sem_halo_01dez.png"; P = ROOT / REL
b = P.read_bytes(); assert P.stat().st_mode & 0o222 == 0
APROV = ("APROVADO DEFINITIVO (Mike, 01/12): fl_info corrigido sem halo — letras compostas sobre o fundo semitransparente do painel "
         "(mesmo tratamento do fl_info2); tipografia atual preservada (M PLUS Rounded 1c Black 14, mesma posição e espaçamento; alfa do texto "
         "= PT anterior em 100 % dos pixels); moldura pontilhada e arte do painel = JP")
assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", APROV)
nova = ["2", "fl_info.gim + fl_info.gim.gz", "T. auditoria JP×EN×PT 17/11", "", REL, str(P), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(),
        APROV, "não testado no jogo (só textura)",
        "RES.DAT: todas as entradas 'fl_info.gim' e 'fl_info.gim.gz', codificadas no formato da textura JP (P8)",
        "validação técnica: 256×136, 220 cores; 0 px fora da faixa do título ≠ JP | 22NOV_y: linha nova (antes fora do manifesto: PT da F14, "
        "md5 2c32813b937746af52d55e7fced8be4f, com halo e 12 px de restos dos kanas)"]
linhas = X.read_text(encoding="utf-8").split("\n"); hdr = linhas[0].split("\t"); assert len(hdr) == 12
assert not any(l.split("\t")[:2] == ["2", nova[1]] for l in linhas)
i = next(k for k, l in enumerate(linhas) if l.split("\t")[:2] == ["2", "fl_info2.gim + fl_info2.gim.gz"])
linhas.insert(i + 1, "\t".join(nova))
Y.write_text("\n".join(linhas), encoding="utf-8"); Y.chmod(0o444)
print(Y, "linha", i + 2, "sha256", hashlib.sha256(Y.read_bytes()).hexdigest())
