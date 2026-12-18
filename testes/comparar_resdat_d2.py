#!/usr/bin/env python3
"""Compara o RES.DAT PT do Disco 2 com o JP original, entrada a entrada (desce em GPDA e .gz).

Mostra: entradas só de um lado (deve ser 0), entradas diferentes por categoria (scripts .obj, imagens .gim, outras) e
confirma que os dados de boca (.wav.vol) e os demais arquivos de áudio estão idênticos ao JP (sincronia labial).
Uso: python3 testes/comparar_resdat_d2.py [build/saida_d2/RES.DAT] [build/extraido/disco2_jp/RES.DAT]
Saída 0 = nenhuma entrada a mais/a menos e nenhum .vol diferente.
"""
import collections
import gzip
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
from oreimo_core import gpda  # noqa: E402


def folhas(b, p="", d=0, o=None):
    o = {} if o is None else o
    try:
        es = gpda.parse_gpda(b) if d < 6 and b[:4] == b"GPDA" else []
    except Exception:
        es = []
    if not es:
        o[p] = b
        return o
    for e in es:
        folhas(b[e.data_offset:e.data_offset + e.data_size], f"{p}/{e.name.strip()}", d + 1, o)
    return o


def abrir(o):
    out = {}
    for k, v in o.items():
        if v[:2] == b"\x1f\x8b":
            try:
                u = gzip.decompress(v)
                if u[:4] == b"GPDA":
                    out.update(folhas(u, k))
                    continue
                v = u
            except Exception:
                pass
        out[k] = v
    return out


def main():
    pt = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "build" / "saida_d2" / "RES.DAT")
    jp = Path(sys.argv[2] if len(sys.argv) > 2 else ROOT / "build" / "extraido" / "disco2_jp" / "RES.DAT")
    J, P = abrir(folhas(jp.read_bytes())), abrir(folhas(pt.read_bytes()))
    so_j, so_p = set(J) - set(P), set(P) - set(J)
    dif = [k for k in J if k in P and J[k] != P[k]]
    cat = collections.Counter()
    for k in dif:
        n = k.split("/")[-1].lower()
        cat["script .obj" if ".obj" in n else "imagem .gim" if ".gim" in n else "áudio/boca" if (".vol" in n or ".wav" in n) else "outro"] += 1
    vol = [k for k in J if ".vol" in k.lower()]
    vol_dif = [k for k in vol if P.get(k) != J[k]]
    print(f"entradas JP {len(J)} PT {len(P)}; só JP {len(so_j)}; só PT {len(so_p)}")
    print(f"diferentes do JP: {len(dif)} {dict(cat)}")
    print(f"dados de boca (.wav.vol): {len(vol)}; diferentes: {len(vol_dif)}")
    print("outros diferentes:", [k for k in dif if not any(x in k.lower() for x in (".obj", ".gim"))])
    return 1 if (so_j or so_p or vol_dif or cat["áudio/boca"]) else 0


if __name__ == "__main__":
    sys.exit(main())
