"""Sondagem: verifica a API disponível e captura a tela periodicamente."""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP, WSError  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--porta", type=int, required=True)
ap.add_argument("--saida", required=True)
ap.add_argument("--segundos", type=int, default=40)
a = ap.parse_args()
out = Path(a.saida)
log = []
p = PPSSPP(a.porta)
log.append(("conectado", time.time()))
for ev in ("game.status", "game.speed.get", "cpu.status", "replay.status"):
    try:
        log.append((ev, p.request(ev)))
    except Exception as e:  # noqa: BLE001
        log.append((ev, f"ERRO: {e}"))
t0 = time.time()
k = 0
while time.time() - t0 < a.segundos:
    time.sleep(4)
    try:
        png, w, h = p.screenshot_png()
        (out / f"sonda_{k:02d}.png").write_bytes(png)
        log.append((f"shot{k}", w, h, round(time.time() - t0, 1)))
    except Exception as e:  # noqa: BLE001
        log.append((f"shot{k}", f"ERRO: {e}"))
    k += 1
log.append(("status_final", p.request("game.status")))
(out / "sondagem.json").write_text(json.dumps(log, ensure_ascii=False, indent=1, default=str))
print("ok")
