"""Grava a RAM do usuário (0x08800000–0x0A000000) depois de N segundos de boot, para análise offline.

Uso (via rodar_ppsspp.sh): --segundos 60 --arquivo build/experimentos/ram.bin
Não aperta nenhum botão (o jogo chega sozinho ao vídeo/título).
"""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--segundos", type=int, default=60)
    ap.add_argument("--arquivo", required=True)
    a = ap.parse_args()
    p = PPSSPP(a.porta)
    time.sleep(a.segundos)
    p.pause()
    try:
        ram = b"".join(p.read(x, 0x100000) for x in range(0x08800000, 0x0A000000, 0x100000))
    finally:
        p.resume()
    Path(a.arquivo).write_bytes(ram)
    print("ok", len(ram))


if __name__ == "__main__":
    main()
