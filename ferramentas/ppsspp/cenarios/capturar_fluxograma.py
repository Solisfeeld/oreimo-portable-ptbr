"""Fluxograma (Extras): título → Extras → Fluxograma; captura após cada ↓ / → (nós e títulos no cabeçalho)."""
import argparse, sys, time
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import chegar_ao_titulo  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--seq", default="down,down,down,down,right,down,down,right,down")
    a = ap.parse_args()
    out = Path(a.saida); out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)

    def shot(n):
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{n}.png").write_bytes(rgba_to_png(fb))
    print("título:", chegar_ao_titulo(p, out, []), flush=True)
    time.sleep(2)
    for b in ("down", "left"):
        p.press(b, 4); time.sleep(1.0)
    p.press("circle", 6); time.sleep(5)
    for _ in range(3):
        p.press("right", 4); time.sleep(1.0)
    shot("00_extras_fluxo")
    p.press("circle", 6); time.sleep(6)
    shot("01_fluxograma")
    for k, t in enumerate(a.seq.split(","), 2):
        p.press(t, 4); time.sleep(2.5)
        shot(f"{k:02d}_{t}")
    print("fim", flush=True)


if __name__ == "__main__":
    main()
