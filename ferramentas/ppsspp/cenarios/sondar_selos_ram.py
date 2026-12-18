"""Grava a RAM na Conversa a Dois para ver se os selos sg_hint_* são carregados e por quem são referenciados. Não aperta □.

Checkpoint no fim da AKYO_0010A → ○ entra na AKYO_0020T → ao chegar ao bloco pedido, grava RAM (0x08800000–0x0A000000) e VRAM.

Uso (via rodar_ppsspp.sh): --iso ISO --checkpoint NOME --arquivo build/x.bin [--bloco 46] [--prazo 240]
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
from inicializacao import chegar_ao_titulo  # noqa: E402
import checkpoint as cp  # noqa: E402

ORACULO = 0x08B0D1E8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--arquivo", required=True)
    ap.add_argument("--bloco", type=int, default=46)
    ap.add_argument("--prazo", type=float, default=240)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso}
    rep["checkpoint"] = cp.restaurar(a.checkpoint)
    rep["titulo"] = chegar_ao_titulo(p, out, log)
    if rep["titulo"] != "OK":
        rep["resultado"] = "INCONCLUSIVO (título)"
        (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
        return
    rep["bloco_apos_load"] = cp.carregar(p, rep["checkpoint"].get("slot", 1), log=log)
    time.sleep(2)
    p.press("circle", 6)
    t0, ultimo = time.time(), None
    while time.time() - t0 < a.prazo:
        p.pause()
        try:
            pc = struct.unpack("<I", p.read(ORACULO, 4))[0]
            achou = pc == a.bloco
            if achou:
                ram = b"".join(p.read(x, 0x100000) for x in range(0x08800000, 0x0A000000, 0x100000))
                vram = p.read(0x04000000, 0x200000)
                fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        if pc != ultimo:
            log.append([round(time.time() - t0, 1), pc])
            ultimo = pc
        if achou:
            Path(a.arquivo).write_bytes(ram)
            Path(a.arquivo + ".vram").write_bytes(vram)
            (out / "no_bloco.png").write_bytes(rgba_to_png(fb))
            rep["resultado"] = f"RAM gravada no bloco {pc}"
            break
        time.sleep(0.2)
    else:
        rep["resultado"] = "INCONCLUSIVO (bloco não alcançado)"
    rep["log"] = log
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print(rep["resultado"])


if __name__ == "__main__":
    main()
