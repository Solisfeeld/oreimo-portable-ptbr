"""Exploração: durante a 1ª fala do prólogo, testa cada botão e captura a tela
(para descobrir o menu de sistema: salvar, carregar, Q.Save, opções...)."""
import argparse, sys, time, json
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1])); sys.path.insert(0, str(HERE.parents[2]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--porta", type=int); ap.add_argument("--saida")
ap.add_argument("--botoes", default="triangle,square,start,select,rtrigger,ltrigger")
a = ap.parse_args(); out = Path(a.saida); log = []
p = PPSSPP(a.porta)

def shot(name):
    p.pause()
    try:
        fb = p.read(VRAM, FB_SIZE)
    finally:
        p.resume()
    (out / f"{name}.png").write_bytes(rgba_to_png(fb)); log.append(name)

r = iniciar_novo_jogo(p, out, log, "O nome da minha irmã é Kousaka Kirino. É uma＿estudante do ensino fundamental, numa escola aqui do＿bairro.")
log.append(r); time.sleep(8); shot("00_base")
for i, b in enumerate(a.botoes.split(","), 1):
    p.press(b, 6); time.sleep(2.5); shot(f"{i:02d}a_{b}")
    p.press("cross", 6); time.sleep(2.5); shot(f"{i:02d}b_{b}_depois_x")
(out / "log.json").write_text(json.dumps(log, ensure_ascii=False))
print("ok")
