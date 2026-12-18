"""Fase 14: captura em rajada do início da cena colocada no lugar do prólogo (ISO de inspeção de pasta inteira).
Usado para os cartões CG30x (bloco 212 logo no início da cena, exibidos antes da 1ª fala, quando o oráculo salta do bloco
inicial para a 1ª fala e o percorrer_f14.py não captura nada). Nenhum botão é apertado; nada é escrito na memória.
Saída: r/<t>_b<oraculo>.png (só quadros que mudaram), relatorio.json
  --segundos N   duração da rajada (padrão 14)
"""
import argparse
import json
import struct
import sys
import time
from pathlib import Path

CEN = Path("/home/mike/Documentos/Oreimo/ferramentas/ppsspp/cenarios")
sys.path.insert(0, str(CEN))
sys.path.insert(0, str(CEN.parent))
sys.path.insert(0, str(CEN.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

ORACULO = 0x08B0B1E8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--segundos", type=float, default=14)
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "r").mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    o = osc.parse_obj(rd.obj("_AKYO_0000A"))
    p = PPSSPP(a.porta)
    rep = {"inicializacao": iniciar_novo_jogo(p, out, [], o.text_blocks((100,))[0][1].text, so_ate_carregar=True), "quadros": []}
    t0 = time.time()
    ult = None
    while time.time() - t0 < a.segundos:
        p.pause()
        try:
            fb, pc = p.read(VRAM, FB_SIZE), struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()
        if fb != ult:
            t = round(time.time() - t0, 2)
            (out / "r" / f"{t:06.2f}_b{pc:04d}.png").write_bytes(rgba_to_png(fb))
            rep["quadros"].append({"t": t, "bloco": pc})
            ult = fb
        time.sleep(0.2)
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print("quadros:", len(rep["quadros"]), flush=True)


if __name__ == "__main__":
    main()
