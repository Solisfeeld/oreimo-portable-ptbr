"""Executor genérico de roteiros.

Passos (arquivo JSON, lista): ["wait", s] | ["press", botão, quadros] | ["hold", botão, s]
| ["shot", nome] | ["mash", botão, vezes, intervalo_s] (aperta repetidamente)
| ["shots", nome, n, intervalo_s] (capturas periódicas)
Cada "shot" grava <nome>_A.png e <nome>_B.png (os dois buffers de vídeo) quando diferem,
ou só <nome>.png quando iguais.
"""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ppsspp_api import PPSSPP, capture_framebuffers, rgba_to_png  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--porta", type=int); ap.add_argument("--saida"); ap.add_argument("--passos", required=True)
a = ap.parse_args()
out = Path(a.saida); steps = json.loads(Path(a.passos).read_text())
p = PPSSPP(a.porta)
t0 = time.time(); log = []


def shot(name):
    bufs = capture_framebuffers(p)
    if bufs[0][1] == bufs[1][1]:
        (out / f"{name}.png").write_bytes(rgba_to_png(bufs[0][1]))
    else:
        for tag, (_addr, raw) in zip("AB", bufs):
            (out / f"{name}_{tag}.png").write_bytes(rgba_to_png(raw))
    log.append((round(time.time() - t0, 1), "shot", name))


for st in steps:
    op = st[0]
    if op == "wait":
        time.sleep(st[1])
    elif op == "press":
        p.press(st[1], st[2] if len(st) > 2 else 4)
    elif op == "hold":
        p.hold({st[1]: True}); time.sleep(st[2]); p.hold({st[1]: False})
    elif op == "shot":
        shot(st[1])
    elif op == "shots":
        for k in range(st[2]):
            shot(f"{st[1]}{k:02d}"); time.sleep(st[3])
    elif op == "mash":
        for _ in range(st[2]):
            p.press(st[1], 3); time.sleep(st[3])
    log.append((round(time.time() - t0, 1), *st))
(out / "roteiro_log.json").write_text(json.dumps(log, ensure_ascii=False))
print("ok", round(time.time() - t0, 1), "s")
