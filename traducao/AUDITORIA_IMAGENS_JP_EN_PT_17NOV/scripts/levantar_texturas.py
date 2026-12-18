#!/usr/bin/env python3
"""Auditoria JP × EN × PT-BR (17/11) — PASSO 1: levantamento COMPLETO das texturas a partir dos próprios RES.DAT (JP e EN de cada
disco), sem usar inventários anteriores. Recursão em todo GPDA (inclusive dentro de entradas gzip). Cada textura GIM é
decodificada; registra caminho completo, nome, tamanho, formato e hash dos pixels (RGBA decodificado).
Agrupa por NOME de textura (a mesma textura aparece global + cópias por cena): uma "chave" = conteúdo distinto por nome.
  build/venv/bin/python levantar_texturas.py   → dados/texturas_d{1,2}.json  e  dados/png/d{n}/{jp,en}/<chave>.png (1 por conteúdo)
"""
import gzip, hashlib, io, json, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
from oreimo_core import gpda  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


def entradas(blob):
    """= gpda.parse_gpda, tolerante: nomes em Shift-JIS e blocos que só parecem GPDA (devolve [] se a tabela for inválida)"""
    import struct
    try:
        _, _, n = struct.unpack_from("<III", blob, 4)
        out = []
        off = 0x10
        for _ in range(n):
            do, _r, ds, no = struct.unpack_from("<IIII", blob, off); off += 16
            (nl,) = struct.unpack_from("<I", blob, no)
            if do + ds > len(blob) or nl > 512:
                return []
            out.append(SimpleNamespace(data_offset=do, data_size=ds, name=blob[no + 4:no + 4 + nl].decode("cp932", "replace")))
        return out
    except struct.error:
        return []


COMP = {"gz": 0}


def walk(blob, cam, out, dentro_gz=False):
    for x in entradas(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]; nm = x.name.strip(); p = f"{cam}/{nm}" if cam else nm
        gz = d[:2] == b"\x1f\x8b"
        try:
            raw = gzip.decompress(d) if gz else d
        except Exception:  # noqa: BLE001
            continue
        if raw[:4] == b"GPDA":
            walk(raw, p, out, dentro_gz or gz); continue
        if raw[:11] == b"MIG.00.1PSP":
            out.append((p, nm, raw, dentro_gz))


def main():
    for disco in ("1", "2"):
        dados = {}
        for ver in ("jp", "en"):
            ents = []
            walk((ROOT / f"build/extraido/disco{disco}_{ver}/RES.DAT").read_bytes(), "", ents)
            pngdir = OUT / f"dados/png/d{disco}/{ver}"; pngdir.mkdir(parents=True, exist_ok=True)
            cache = {}
            for p, nm, raw, em_gz in ents:
                hb = hashlib.md5(raw).hexdigest()
                if hb not in cache:
                    try:
                        with gim2png(raw, SimpleNamespace(verbose=False)) as im:
                            a = np.array(im.convert("RGBA"))
                        vis = np.where(a[..., 3:] == 0, 0, a)
                        hp = hashlib.md5(vis.tobytes() + str(a.shape).encode()).hexdigest()
                        fn = f"{hp}.png"
                        if not (pngdir / fn).exists():
                            Image.fromarray(a, "RGBA").save(pngdir / fn)
                        cache[hb] = dict(px=hp, w=int(a.shape[1]), h=int(a.shape[0]), png=str((pngdir / fn).relative_to(OUT)))
                    except Exception as e:  # noqa: BLE001
                        cache[hb] = dict(px=None, erro=str(e)[:80])
                dados.setdefault(ver, []).append(dict(caminho=p, nome=nm, bin=hb, dentro_de_gpda_comprimido=em_gz, **cache[hb]))
            print(f"D{disco} {ver}: {len(ents)} entradas GIM, {len(cache)} binários distintos, "
                  f"{len({c['px'] for c in cache.values()})} conteúdos distintos")
        json.dump(dados, open(OUT / f"dados/texturas_d{disco}.json", "w"))


if __name__ == "__main__":
    main()
