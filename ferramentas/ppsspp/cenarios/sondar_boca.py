"""Sincronia de boca: em cada fala da cena, grava vários quadros seguidos e mede o que muda na imagem acima da caixa de texto.

ISO de inspeção com salto (iso_gravacao_jp.py --saltar-msg). Uso (via rodar_ppsspp.sh): --iso ISO [--quadros 8] [--max 400]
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
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

ORACULO = 0x08B0D1E8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--quadros", type=int, default=8)
    ap.add_argument("--max", type=float, default=420)
    ap.add_argument("--intervalo", type=float, default=0.22)
    ap.add_argument("--espera", type=float, default=0, help="sem quadros: fica S segundos em cada fala (para gravar vídeo com OREIMO_GRAVAR=1)")
    ap.add_argument("--ate", type=int, default=100000, help="encerra ao chegar a este bloco")
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "quadros").mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    blocos = osc.parse_obj(rd.obj("AKYO_0000A")).blocks
    tb = list(osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,)))
    p = PPSSPP(a.porta)
    rep = {"iso": a.iso, "inicializacao": iniciar_novo_jogo(p, out, [], tb[0][1].text, so_ate_carregar=True), "blocos": []}
    t0, vistos, desde = time.time(), set(), time.time()
    while time.time() - t0 < a.max:
        p.pause()
        try:
            pc = struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()
        if pc >= len(blocos) or pc in vistos or blocos[pc].type != 100:
            time.sleep(0.1)
            if pc >= 100000:
                continue
            if pc in vistos and time.time() - desde > 0.8:
                p.press("circle", 4)
                desde = time.time()
            continue
        if pc >= a.ate:
            break
        vistos.add(pc)
        desde = time.time()
        rep.setdefault("tempos", []).append([pc, round(time.time() - t0, 2)])
        if a.espera:
            time.sleep(a.espera)
        for k in range(0 if a.espera else a.quadros):
            p.pause()
            try:
                fb = p.read(VRAM, FB_SIZE)
            finally:
                p.resume()
            (out / "quadros" / f"b{pc:04d}_{k}.png").write_bytes(rgba_to_png(fb))
            time.sleep(a.intervalo)
        rep["blocos"].append(pc)
        p.press("circle", 4)
        desde = time.time()
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("fim", len(rep["blocos"]))


if __name__ == "__main__":
    main()
