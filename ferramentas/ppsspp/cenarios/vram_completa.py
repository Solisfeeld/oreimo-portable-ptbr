"""Avança o jogo com ○ a cada N s e despeja a VRAM inteira (2 MB) periodicamente."""
import argparse, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
ap.add_argument("--duracao", type=int, default=260); ap.add_argument("--intervalo", type=float, default=3.5)
ap.add_argument("--dump-cada", type=int, default=20)
a = ap.parse_args(); out = Path(a.saida)
p = PPSSPP(a.porta)
time.sleep(40); p.press("start", 6); t0 = time.time(); last = -999
while time.time() - t0 < a.duracao:
    time.sleep(a.intervalo); p.press("circle", 4)
    if time.time() - last > a.dump_cada:
        last = time.time()
        p.pause()
        try:
            (out / f"vram_{int(time.time()-t0):04d}.raw").write_bytes(p.read(0x04000000, 0x200000))
        finally:
            p.resume()
print("ok")
