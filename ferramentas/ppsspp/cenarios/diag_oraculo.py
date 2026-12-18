"""Diagnóstico do oráculo: inicializa sozinho e tira instantâneos RAM+tela a cada avanço lento."""
import argparse, sys, time, json
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1])); sys.path.insert(0, str(HERE.parents[2]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
a = ap.parse_args(); out = Path(a.saida); log = []
p = PPSSPP(a.porta)
r = iniciar_novo_jogo(p, out, log, "O nome da minha irmã é Kousaka Kirino. É uma＿estudante do ensino fundamental, numa escola aqui do＿bairro.")
log.append(r)
for k in range(6):
    time.sleep(10)
    p.pause()
    try:
        (out / f"ram_{k:02d}.bin").write_bytes(p.dump_ram())
        fb = p.read(VRAM, FB_SIZE)
        st = p.request("cpu.status")
    finally:
        p.resume()
    (out / f"tela_{k:02d}.png").write_bytes(rgba_to_png(fb))
    log.append((k, st.get("ticks")))
    p.press("circle", 4)
(out / "log.json").write_text(json.dumps(log, ensure_ascii=False))
print("ok")
