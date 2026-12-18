"""Mede a largura que o motor do Histórico realmente calcula: grava valores de largura de quebra direto na RAM
(variável seg1+0x17B90 lida do envpsp 4017; FORMATOS §6b), reabre o Histórico e captura, para cada valor.
Comparando as capturas, descobre-se a partir de que largura cada linha deixa de ser re-quebrada.
Uso: --iso ISO --ate-caixa 6 --larguras 470 474 ... (EXPERIMENTO em RAM; nada vai para a ISO)
"""
import argparse
import json
import struct
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE.parents[2]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import checkpoint as cp  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

VAR = 0x08804000 + 0x281358 + 0x17B90
PROLOGO = bytes.fromhex("e0ffbd270000b0af0400b1af0800b2af0c00b3af1000b4af1400b5af1800b6af")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--ate-caixa", type=int, default=6)
    ap.add_argument("--larguras", type=int, nargs="+", required=True)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso, "capturas": []}

    def shot(n):
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{n}.png").write_bytes(rgba_to_png(fb))

    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    tb = list(osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,)))
    if iniciar_novo_jogo(p, out, log, tb[0][1].text) != "OK":
        return
    alvo = tb[a.ate_caixa][0]
    while not (alvo <= cp.oraculo(p) < 100000):
        p.press("circle", 3)
        time.sleep(1.3)
    time.sleep(5)
    p.pause()
    try:
        rep["prologo_ok"] = p.read(0x08804000 + 0x5AB8C, len(PROLOGO)) == PROLOGO
        rep["largura_original"] = struct.unpack("<I", p.read(VAR, 4))[0]
    finally:
        p.resume()
    print("largura na RAM:", rep["largura_original"], "prólogo confere:", rep["prologo_ok"], flush=True)
    for w in a.larguras:
        p.pause()
        try:
            p.write(VAR, struct.pack("<I", w))
        finally:
            p.resume()
        p.press("triangle", 6)
        time.sleep(2.0)
        for _ in range(12):
            p.press("up", 2)
            time.sleep(0.25)
        time.sleep(1.0)
        shot(f"w{w}")
        rep["capturas"].append(w)
        p.press("cross", 6)
        time.sleep(2.0)
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("fim", flush=True)


if __name__ == "__main__":
    main()
