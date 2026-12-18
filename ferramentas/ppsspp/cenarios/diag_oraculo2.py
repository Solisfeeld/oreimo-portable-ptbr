"""Instantâneos RAM+tela nas primeiras caixas do prólogo (inicialização automática)."""
import argparse, sys, time, json
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1])); sys.path.insert(0, str(HERE.parents[2]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
ap.add_argument("--passos", type=int, default=6)
a = ap.parse_args(); out = Path(a.saida); log = []
p = PPSSPP(a.porta)
r = iniciar_novo_jogo(p, out, log, "O nome da minha irmã é Kousaka Kirino. É uma＿estudante do ensino fundamental, numa escola aqui do＿bairro.")
log.append(r)
for k in range(a.passos):
    time.sleep(9)   # tempo de sobra para a digitação terminar
    p.pause()
    try:
        (out / f"ram_{k:02d}.bin").write_bytes(p.dump_ram())
        fb = p.read(VRAM, FB_SIZE)
    finally:
        p.resume()
    (out / f"tela_{k:02d}.png").write_bytes(rgba_to_png(fb))
    p.press("circle", 4)
(out / "log.json").write_text(json.dumps(log, ensure_ascii=False))
print("ok")
