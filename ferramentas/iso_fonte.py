#!/usr/bin/env python3
"""Instala a fonte PT na ISO de base japonesa: usa a entrada do arquivo de enchimento DUMMY.DAT, que não é lida pelo jogo, renomeada para FONTE.PGF.

Uma entrada existente, com nome do mesmo tamanho, dispensa alterar o diretório do disco.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from oreimo_core import iso_grow  # noqa: E402

DUMMY, NOME, SETOR = "/PSP_GAME/INSDIR/DUMMY.DAT", "/PSP_GAME/INSDIR/FONTE.PGF", 2048


def instalar(iso, fonte):
    with open(iso, "r+b") as f:
        vds = iso_grow._volume_descriptors(f)
        ents = {e.path.upper(): e for e in iso_grow.read_entries(f)}
        e = ents[DUMMY]
        f.seek(e.record_offset + 32)
        n = f.read(1)[0]
        nome = f.read(n)
        if nome.split(b";")[0] != b"DUMMY.DAT":
            raise ValueError(f"entrada inesperada: {nome!r}")
        fim = iso_grow._volume_sectors(f)
        setores = (len(fonte) + SETOR - 1) // SETOR
        extent = e.extent if e.length >= len(fonte) else fim
        f.seek(extent * SETOR)
        f.write(fonte + b"\0" * (setores * SETOR - len(fonte)))
        iso_grow._patch_record(f, e.record_offset, extent, len(fonte))
        f.seek(e.record_offset + 33)
        f.write(b"FONTE.PGF")
        if extent + setores > fim:
            iso_grow._patch_volume_size(f, vds, extent + setores)
    return extent
