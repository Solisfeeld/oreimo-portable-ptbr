"""Acha o byte da opção "Dicas da Conversa a Dois" no bloco de opções do sistema (RAM 0x08B0C460…).

Partida nova → escreve as flags de progresso (--escrever) → lê 0x08B0C400–0x08B0C600 (A) → START → Opções → último item
(Dicas) → ← (Sim) → sai → lê de novo (B) → também alterna "Comentários" (penúltimo) → (C). Grava A/B/C e as diferenças.

Uso (via rodar_ppsspp.sh): --iso ISO --escrever 08B0C490=0101…,08B0C554=01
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

INI, TAM = 0x08B0C400, 0x200


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--escrever", default="")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log = []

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

    def ler():
        time.sleep(0.8)
        p.pause()
        try:
            return p.read(INI, TAM)
        finally:
            p.resume()

    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    first = osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,))[0][1].text
    rep = {"inicializacao": iniciar_novo_jogo(p, out, log, first)}
    time.sleep(4)
    if a.escrever:
        p.pause()
        try:
            for par in a.escrever.split(","):
                end, val = par.split("=")
                p.write(int(end, 16), bytes.fromhex(val))
        finally:
            p.resume()
    A = ler()

    def opcoes_alterna(passos_baixo, nome):
        btn("start", 3)
        for _ in range(4):
            btn("down", 1.2)
        btn("circle", 3)
        for _ in range(passos_baixo):
            btn("down", 0.7)
        btn("left", 1)
        shot(nome, 0.5)
        btn("cross", 2.5)
        btn("cross", 2.5)

    opcoes_alterna(11, "01_dicas_sim")
    B = ler()
    opcoes_alterna(10, "02_comentarios_sim")
    C = ler()
    dif = lambda x, y: [(hex(INI + i), x[i], y[i]) for i in range(TAM) if x[i] != y[i]]
    rep["A_B_dicas"] = dif(A, B)
    rep["B_C_comentarios"] = dif(B, C)
    rep["A_hex"] = A.hex()
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("ok", rep["A_B_dicas"][:8], rep["B_C_comentarios"][:8])


if __name__ == "__main__":
    main()
