"""Instantâneos de RAM + tela em passos de avanço regulares (para achar o 'PC' do script)."""
import argparse, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP, capture_framebuffers, rgba_to_png  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
ap.add_argument("--passos", type=int, default=9)
a = ap.parse_args(); out = Path(a.saida)
p = PPSSPP(a.porta)
time.sleep(40); p.press("start", 6); time.sleep(9)
for k in range(a.passos):
    p.pause()
    try:
        (out / f"ram_{k:02d}.bin").write_bytes(p.dump_ram())
        fb = p.read(0x04000000, 512 * 272 * 4)
    finally:
        p.resume()
    (out / f"tela_{k:02d}.png").write_bytes(rgba_to_png(fb))
    p.press("circle", 4); time.sleep(6)
print("ok")
