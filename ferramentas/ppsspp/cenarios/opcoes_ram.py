"""Opções do jogo × RAM — para achar onde ficam as opções e os desbloqueios (Comentários/Dicas da Conversa a Dois).

Partida nova → START → Opções. Grava em <saida>/: A1.bin e A2.bin (RAM 0x08800000–0x0A000000 com 2 s de intervalo, sem
tocar em nada: o que muda sozinho é ruído), B.bin (depois de alternar "Salvar rápido auto.", item 9) e C.bin (voltando).
Com --escrever ENDEREÇO=VALOR[,…] (hexa) escreve bytes na RAM ANTES de abrir as Opções e captura a lista (para testar
um desbloqueio). Sai das Opções sem mudar nada. Só usa o memory stick isolado.

Uso (via rodar_ppsspp.sh): --iso ISO [--escrever 08A1B2C3=01,...] [--sem-dumps]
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

BASE, TAM = 0x08800000, 0x01800000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--escrever", default="")
    ap.add_argument("--sem-dumps", action="store_true")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso, "escrever": a.escrever}

    def shot(name, wait=1.2):
        time.sleep(wait)
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{name}.png").write_bytes(rgba_to_png(fb))

    def btn(b, wait=1.0):
        p.press(b, 6)
        time.sleep(wait)

    def dump(nome):
        time.sleep(1.0)
        p.pause()
        try:
            (out / f"{nome}.bin").write_bytes(p.dump_ram(BASE, TAM))
        finally:
            p.resume()

    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    first = osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,))[0][1].text
    rep["inicializacao"] = iniciar_novo_jogo(p, out, log, first)
    time.sleep(4)
    if a.escrever:
        p.pause()
        try:
            for par in a.escrever.split(","):
                end, val = par.split("=")
                p.write(int(end, 16), bytes.fromhex(val))
        finally:
            p.resume()
    btn("start", 3)
    for _ in range(4):
        btn("down", 1.2)
    btn("circle", 3)
    shot("00_opcoes", 0)
    for k in range(1, 13):
        btn("down", 0.8)
        if k in (4, 8, 9, 10, 11, 12):
            shot(f"{k:02d}_opcoes_item", 0)
    for _ in range(12):
        btn("up", 0.5)
    if not a.sem_dumps:
        for _ in range(9):
            btn("down", 0.8)
        dump("A1")
        time.sleep(2)
        dump("A2")
        btn("right", 1)
        dump("B")
        btn("left", 1)
        dump("C")
    btn("cross", 2.5)
    btn("cross", 2.5)
    shot("99_fim", 0)
    rep["eventos"] = log
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("ok")


if __name__ == "__main__":
    main()
