"""Localiza na RAM o texto das falas exibidas (UTF-16LE) ao avançar o prólogo."""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP, capture_framebuffers, rgba_to_png  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
a = ap.parse_args(); out = Path(a.saida); log = []
p = PPSSPP(a.porta)
time.sleep(42); p.press("start", 6); time.sleep(7)
probes = ["O nome da minha irm", "Cabelo tingido", "Um rosto de tra", "Um ar tão adulto"]
for k, txt in enumerate(probes):
    p.pause()
    try:
        addrs = p.search_bytes(txt.encode("utf-16-le"), max_results=20)
        info = len(addrs)
        ctx = {}
        for ad in addrs[:6]:
            raw = p.read(ad - 32, 256)
            ctx[hex(ad)] = raw.decode("utf-16-le", errors="replace")
        log.append({"texto": txt, "resp": info, "enderecos": [hex(x) for x in addrs], "contexto": ctx})
    finally:
        p.resume()
    bufs = capture_framebuffers(p)
    (out / f"linha{k}.png").write_bytes(rgba_to_png(bufs[0][1]))
    p.press("circle", 4); time.sleep(5)
(out / "achar_texto.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
print("ok")
