#!/usr/bin/env python3
"""Leitura somente-leitura de ISOs ISO9660 de PSP (biblioteca padrão).

Uso:
  python3 ferramentas/isofs.py listar ISO
  python3 ferramentas/isofs.py extrair ISO /PSP_GAME/INSDIR/RES.DAT destino
  python3 ferramentas/isofs.py info ISO          (serial, volume, setores)

Reaproveita o leitor de diretórios de oreimo_core.iso_grow (que nunca
escreve nada enquanto só lemos).
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from oreimo_core import iso_grow  # noqa: E402

SECTOR = iso_grow.SECTOR


def entries(iso_path):
    with open(iso_path, "rb") as f:
        return iso_grow.read_entries(f)


def find(iso_path, inner):
    for e in entries(iso_path):
        if e.path.upper() == inner.upper():
            return e
    raise FileNotFoundError(f"{inner} não está em {iso_path}")


def read_file(iso_path, inner):
    e = find(iso_path, inner)
    with open(iso_path, "rb") as f:
        f.seek(e.extent * SECTOR)
        return f.read(e.length)


def volume_info(iso_path):
    with open(iso_path, "rb") as f:
        f.seek(16 * SECTOR)
        pvd = f.read(SECTOR)
    info = {
        "volume_id": pvd[40:72].decode("ascii", "replace").strip(),
        "volume_sectors": int.from_bytes(pvd[80:84], "little"),
        "file_size": Path(iso_path).stat().st_size,
    }
    try:
        umd = read_file(iso_path, "/UMD_DATA.BIN")
        m = re.search(rb"[A-Z]{4}-\d{5}", umd)
        info["serial"] = m.group(0).decode() if m else None
    except FileNotFoundError:
        info["serial"] = None
    return info


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("listar"); p.add_argument("iso")
    p = sub.add_parser("info"); p.add_argument("iso")
    p = sub.add_parser("extrair"); p.add_argument("iso"); p.add_argument("interno"); p.add_argument("destino")
    a = ap.parse_args()
    if a.cmd == "listar":
        for e in sorted(entries(a.iso), key=lambda e: e.extent):
            kind = "DIR " if e.is_dir else "FILE"
            print(f"{kind} lba={e.extent:>7} setores={e.sectors:>7} bytes={e.length:>11}  {e.path}")
    elif a.cmd == "info":
        for k, v in volume_info(a.iso).items():
            print(f"{k}: {v}")
    elif a.cmd == "extrair":
        data = read_file(a.iso, a.interno)
        Path(a.destino).parent.mkdir(parents=True, exist_ok=True)
        Path(a.destino).write_bytes(data)
        print(f"{a.interno}: {len(data):,} bytes, sha256={sha256_bytes(data)} -> {a.destino}")


if __name__ == "__main__":
    main()
