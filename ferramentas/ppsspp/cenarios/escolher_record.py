"""Disco 2: percorre a abertura (Novo jogo) e responde aos pedidos de Record com direcional + □.

O pedido de escolha é reconhecido pelos dois ícones SELECT laranja nos cantos de cima da tela (≥ 200 px laranja em cada
canto, medido nas capturas de d2_07: ~350 com pedido, ≤ 3 sem). Fora do pedido, avança com ○ a cada --passo s.
Uso (via rodar_ppsspp.sh): --iso ISO [--lado left|right] [--max 600]. Saída: q/*.png (1 por s), relatorio.json.
"""
import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE.parents[2]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402


def laranja(fb, x0, y0, x1, y1):
    n = 0
    for y in range(y0, y1):
        o = y * 2048
        for x in range(x0, x1):
            r, g, b = fb[o + 4 * x], fb[o + 4 * x + 1], fb[o + 4 * x + 2]
            if r > 220 and 110 < g < 200 and b < 90:
                n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--lado", default="left")
    ap.add_argument("--passo", type=float, default=2.0)
    ap.add_argument("--max", type=float, default=600)
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "q").mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    tb = list(osc.parse_obj(rd.obj("_AKYO_0000A")).text_blocks((100,)))
    p = PPSSPP(a.porta)
    rep = {"inicializacao": iniciar_novo_jogo(p, out, [], tb[0][1].text, so_ate_carregar=True), "escolhas": []}
    t0, ult, ult_cap, escolhendo_desde = time.time(), 0, 0, None
    while time.time() - t0 < a.max:
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        t = time.time() - t0
        pedido = laranja(fb, 20, 10, 80, 60) >= 200 and laranja(fb, 400, 10, 460, 60) >= 200
        if time.time() - ult_cap >= 1.0:
            (out / "q" / f"{t:07.1f}{'_pedido' if pedido else ''}.png").write_bytes(rgba_to_png(fb))
            ult_cap = time.time()
        if pedido:
            if escolhendo_desde is None:
                escolhendo_desde = t
            if t - escolhendo_desde > 1.5:                 # ícones parados: escolhe
                p.press(a.lado, 4)
                time.sleep(0.8)
                p.press("square", 4)
                rep["escolhas"].append({"t": round(t, 1), "lado": a.lado})
                escolhendo_desde = None
                ult = time.time()
                time.sleep(2.5)
                continue
        else:
            escolhendo_desde = None
            if time.time() - ult > a.passo:
                p.press("circle", 4)
                ult = time.time()
        time.sleep(0.3)
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("escolhas:", len(rep["escolhas"]), rep["inicializacao"])


if __name__ == "__main__":
    main()
