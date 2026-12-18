#!/usr/bin/env python3
"""Confere, quadro a quadro, se cada legenda de traducao/disco1/sistema/videos.tsv aparece no MP4/AVI.

  python3 ferramentas/conferir_legendas.py OIP_GEB01 arquivo.mp4 [--desloc S]
Legenda = texto branco com contorno escuro na faixa inferior. --desloc = instante do início do vídeo no arquivo.
"""
import csv, subprocess, sys
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def intervalos(arq, desloc=0.0, fps=29.97):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-vf",
                          f"fps={fps},scale=480:272,crop=440:30:20:238,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 30, 440).astype(int)
    on = []
    for a in fr:
        b = a > 215
        p = a < 90
        viz = np.roll(p, 1, 0) | np.roll(p, -1, 0) | np.roll(p, 1, 1) | np.roll(p, -1, 1)
        on.append((b & viz).sum() > 60)
    out, ini = [], None
    for i, o in enumerate(on + [False]):
        if o and ini is None:
            ini = i
        if not o and ini is not None:
            if i - ini > 3:
                out.append((round(ini / fps - desloc, 2), round(i / fps - desloc, 2)))
            ini = None
    return out


def main():
    nome, arq = sys.argv[1], sys.argv[2]
    desloc = float(sys.argv[sys.argv.index("--desloc") + 1]) if "--desloc" in sys.argv else 0.0
    ints = intervalos(arq, desloc)
    print(nome, "intervalos com legenda:", ints)
    with open(ROOT / "traducao" / "disco1" / "sistema" / "videos.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["video"] != nome:
                continue
            a, b = float(r["inicio"]), float(r["fim"])
            hit = [x for x in ints if x[0] < b and x[1] > a]
            cob = sum(min(b, x[1]) - max(a, x[0]) for x in hit) / (b - a)
            print(f"  {a:6.2f}-{b:6.2f} {r['pt']!r:36} -> " + (f"PRESENTE, cobre {cob:.0%} do intervalo {hit}" if hit else "AUSENTE"))


if __name__ == "__main__":
    main()
