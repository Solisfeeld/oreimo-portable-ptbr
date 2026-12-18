#!/usr/bin/env python3
"""Retomada da tradução 17/11 — Lote 01 (Disco 2): a última string do Fluxograma sem PT.
Base = map.dat da candidata F14 (build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso, só lida): 117 strings, 116 em PT;
só 「彼方のマンション。」 continuava em JP porque não existe em nenhuma cena nem no envpsp — as duas fontes que
ferramentas/fluxograma.py lê. É o rótulo do nó de _DSAO_0020A (Kaori, Kanata e Kirara, todas adultas; a única cena de diálogo
sem título próprio no Fluxograma). Terminologia: マンション → "apartamento" (_KIFK_0005A, _DSAO_0015A/0018A, Disco 1
DSAO_0067A); 彼方 → Kanata (nomes.tsv do Disco 2).
Saída: map_lote01.dat = o map.dat da F14 com SÓ essa string trocada (u32 do comprimento atualizado); o resto byte a byte.
Nada oficial é alterado (o construtor e o fluxograma.py não mudam); a integração exige ler fluxograma_extra.tsv no
fluxograma.tabela() — só com autorização do Mike.
  python3 gerar_mapdat_lote01.py"""
import csv
import struct
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "ferramentas"))
import fluxograma as fx  # noqa: E402
import construir  # noqa: E402

base = (AQUI / "map_F14.dat").read_bytes()
extra = {r["jp"]: r["pt"] for r in csv.DictReader(open(AQUI / "fluxograma_extra.tsv", encoding="utf-8"), delimiter="\t")}
out, ult, trocas = bytearray(), 0, []
for p, n, s in fx.strings(base):
    if s in extra:
        pt = extra[s]
        larg = construir.width(pt, False)
        assert larg <= fx.LIMITE, (pt, larg)
        out += base[ult:p]; enc = pt.encode("utf-16-le")
        out += struct.pack("<I", len(enc) // 2) + enc
        ult = p + 4 + 2 * n
        trocas.append((p, s, pt, larg))
out += base[ult:]
novo = bytes(out)
(AQUI / "map_lote01.dat").write_bytes(novo)
# conferências
ss = fx.strings(novo)
jp = [s for _, _, s in ss if any(0x3040 <= ord(c) <= 0x9fff for c in s)]
p0, s0, pt0, _ = trocas[0]
n0 = len(s0); antes, depois = base[:p0], base[p0 + 4 + 2 * n0:]
assert novo[:p0] == antes and novo[p0 + 4 + 2 * len(pt0):] == depois
print(f"trocas: {[(s, pt, f'{l} u (limite {fx.LIMITE})') for _, s, pt, l in trocas]}")
print(f"map.dat: {len(base)} → {len(novo)} bytes; strings {len(fx.strings(base))} → {len(ss)}; ainda com japonês: {jp}")
print("fora da string trocada: byte a byte igual à F14")
