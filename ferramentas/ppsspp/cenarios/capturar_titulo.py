"""Tela de título: chega ao MENU aberto (depois de "push start button") e captura cada item
selecionado (↓ entre as capturas), para comparar JP × EN × PT no MESMO estado.

Uso (via rodar_ppsspp.sh): --passos 7   -> menu_00.png … menu_NN.png + push_start.png (se aparecer)
"""
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import chegar_ao_titulo  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--passos", type=int, default=7)
    ap.add_argument("--seq", default="", help="teclas separadas por vírgula (ex.: right,right,down,left,left)")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log = []

    def shot(nome):
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{nome}.png").write_bytes(rgba_to_png(fb))

    res = chegar_ao_titulo(p, out, log)
    print("título:", res, flush=True)
    time.sleep(2.5)
    shot("menu_00")
    teclas = a.seq.split(",") if a.seq else ["down"] * a.passos
    for k, t in enumerate(teclas, 1):
        p.press(t, 4)
        time.sleep(1.2)
        shot(f"menu_{k:02d}_{t}")
    (out / "log.txt").write_text("\n".join(map(str, log)))


if __name__ == "__main__":
    main()
