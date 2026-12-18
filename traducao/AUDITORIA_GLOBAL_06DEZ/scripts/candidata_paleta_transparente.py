#!/usr/bin/env python3
"""Candidata mínima: no GIM (P8 + paleta RGBA8888), troca só o RGB das entradas de paleta com alfa 0 por uma cor de
sangramento (padrão branco, como o JP). Índices, alfas e todas as cores visíveis ficam idênticos: a imagem 1:1 não muda; muda só
o que a filtragem bilinear mistura na borda. Grava o GIM candidato e um relatório. Nunca altera a entrada.

Uso: candidata_paleta_transparente.py ENTRADA.gim SAIDA.gim [R,G,B]
"""
import hashlib
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gim_estrutura import analisar  # noqa: E402


def main():
    ent, sai = Path(sys.argv[1]), Path(sys.argv[2])
    cor = tuple(int(v) for v in (sys.argv[3] if len(sys.argv) > 3 else "255,255,255").split(","))
    g = bytearray(ent.read_bytes())
    p = analisar(bytes(g))["pal"]
    assert p["fmt"] == 3, f"paleta não é RGBA8888 (fmt {p['fmt']})"
    trocadas = []
    for i in range(p["w"] * p["h"]):
        o = p["px_ini"] + 4 * i
        if o + 4 > p["px_fim"]:
            break
        r, gg, b, a = g[o:o + 4]
        if a == 0 and (r, gg, b) != cor:
            trocadas.append((i, (r, gg, b)))
            g[o:o + 3] = bytes(cor)
    sai.parent.mkdir(parents=True, exist_ok=True)
    sai.write_bytes(bytes(g))
    print(f"{ent} -> {sai}: {len(trocadas)} entradas alfa 0 trocadas para {cor}: {trocadas[:8]}")
    print("md5 entrada", hashlib.md5(ent.read_bytes()).hexdigest(), "md5 saída", hashlib.md5(bytes(g)).hexdigest())


if __name__ == "__main__":
    main()
