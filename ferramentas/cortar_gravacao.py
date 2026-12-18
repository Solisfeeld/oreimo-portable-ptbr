#!/usr/bin/env python3
"""Corta a gravação (AVI+WAV do dump do PPSSPP) usando o relógio do roteiro gravar_cena.

  python3 ferramentas/cortar_gravacao.py <dir_rec com .avi/.wav> <dir testes/gravacao/X> <t_ini_log> <t_fim_log> <saida.mp4>
O deslocamento AVI × relógio do log é medido casando as capturas de quadros/ (nome = tempo do log) com o AVI.
"""
import os, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image


def deslocamento(avi, quadros, t_max):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg", "-v", "error", "-i", avi, "-t", str(t_max), "-vf", "fps=10,scale=120:68",
                        f"{td}/f%05d.png"], check=True)
        A = np.stack([np.asarray(Image.open(f"{td}/{f}").convert("L"), float) for f in sorted(os.listdir(td))])
    difs = []
    for q in sorted(os.listdir(quadros))[::4]:
        t = float(q.split("_")[0])
        b = np.asarray(Image.open(f"{quadros}/{q}").convert("L").resize((120, 68)), float)
        d = np.abs(A - b).mean((1, 2))
        i = d.argmin()
        if d[i] < 3 and np.sort(d)[min(5, len(d) - 1)] > d[i] + 0.5:   # casamento inequívoco
            difs.append(t - ((i + 1) / 10 - 0.05))
    return float(np.median(difs)), len(difs), float(np.std(difs))


def main():
    rec, gdir, t0, t1, saida = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    avi = str(next(Path(rec).glob("*.avi")))
    wav = avi[:-4] + ".wav"
    off, n, sd = deslocamento(avi, f"{gdir}/quadros", t1 + 30)
    ini = t0 - off
    print(f"deslocamento {off:.2f} s (n={n}, desvio {sd:.3f}); corte do AVI em {ini:.2f}–{ini + t1 - t0:.2f}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{t1 - t0:.3f}", "-i", avi,
                    "-ss", f"{ini:.3f}", "-t", f"{t1 - t0:.3f}", "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-vf", "scale=960:544:flags=lanczos", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", saida], check=True)


if __name__ == "__main__":
    main()
