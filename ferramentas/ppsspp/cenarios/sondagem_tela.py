"""Sondagem dos métodos de captura de tela disponíveis."""
import argparse, base64, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
a = ap.parse_args(); out = Path(a.saida); log = []
p = PPSSPP(a.porta)
time.sleep(25)
p.pause()
for ev, params in [("gpu.buffer.screenshot", {"type": "base64"}), ("gpu.buffer.renderColor", {"type": "uri"}),
                   ("gpu.buffer.renderColor", {"type": "base64"})]:
    try:
        m = p.request(ev, **params)
        info = {k: v for k, v in m.items() if k not in ("uri", "base64")}
        log.append((ev, params, info))
        if "uri" in m:
            (out / f"{ev}.png").write_bytes(base64.b64decode(m["uri"].split(",", 1)[1]))
        if "base64" in m:
            (out / f"{ev}_{params['type']}.raw").write_bytes(base64.b64decode(m["base64"]))
    except Exception as e:  # noqa: BLE001
        log.append((ev, params, f"ERRO {e}"))
try:
    raw = p.read(0x04000000, 512 * 272 * 4)
    (out / "vram_04000000.raw").write_bytes(raw)
    log.append(("vram", len(raw)))
except Exception as e:  # noqa: BLE001
    log.append(("vram", f"ERRO {e}"))
p.resume()
(out / "log.json").write_text(json.dumps(log, indent=1, default=str))
print("ok")
