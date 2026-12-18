#!/usr/bin/env python3
"""Fase 12 (somente leitura): estrutura emitida (OBJ da ISO de ensaio F11) das cenas a testar.
Imprime os blocos de controle (tipo, campos de índice) e, para falas, só locutor e nº de caracteres (não o texto).
uso: estrutura_cenas.py RES.DAT CENA [CENA...]"""
import struct
import sys
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import oreimo_script as osc  # noqa: E402

rd = osc.ResDat.load(sys.argv[1])
for sc in sys.argv[2:]:
    o = osc.parse_obj(rd.obj(sc))
    print(f"== {sc}: {len(o.blocks)} blocos")
    linha = []
    for i, b in enumerate(o.blocks):
        r = b.raw
        if b.type == 100:
            sp, _ = osc.split_speaker(b.text)
            linha.append(f"{i}:T({sp or '-'})")
        else:
            info = ""
            if b.type == 702:
                info = f"->{struct.unpack_from('<I', r, 6)[0]}"
            elif b.type == 1301:
                info = f"[ini {struct.unpack_from('<I', r, 14)[0]} n {struct.unpack_from('<I', r, 18)[0]}]"
            elif b.type == 1400:
                info = f"[{struct.unpack_from('<I', r, 14)[0]},{struct.unpack_from('<I', r, 18)[0]}]"
            elif b.type == 1:
                info = "{" + r[6:min(len(r), 30)].hex() + "}"
            linha.append(f"{i}:{b.type}{info}")
    print(" ".join(linha))
