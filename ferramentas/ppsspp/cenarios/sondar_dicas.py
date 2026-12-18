"""Sondagem da opção "Dicas da Conversa a Dois" (ツーショットヒント → ícones sg_hint_good/bad).

A opção fica oculta numa partida nova (liberada depois de uma rota). Para achar onde o jogo guarda as opções:
partida nova → START → Opções → RAM antes/depois de alternar "Salvar rápido auto." (último item visível) e
"Destacar O.R.E. lido"; os bytes que mudam com a opção e voltam ao desfazer são o lugar da opção, e as opções
ocultas (Comentários / Dicas) devem estar ao lado. Sai das Opções sem salvar. Só lê memória.

Uso (via rodar_ppsspp.sh): --iso ISO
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
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso}

    def shot(name, wait=1.5):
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

    def ram():
        time.sleep(1.0)
        p.pause()
        try:
            return p.dump_ram(BASE, TAM)
        finally:
            p.resume()

    def candidatos(antes, depois, volta):
        res = []
        for i in range(len(antes)):
            if antes[i] != depois[i] and volta[i] == antes[i]:
                res.append(i)
        return res

    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    first = osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,))[0][1].text
    rep["inicializacao"] = iniciar_novo_jogo(p, out, log, first)
    time.sleep(4)
    btn("start", 3)
    for _ in range(4):
        btn("down", 1.2)
    btn("circle", 3)
    shot("00_opcoes", 0)
    for _ in range(9):
        btn("down", 0.8)
    shot("01_cursor_auto_qsave", 0)
    r = {}
    r["A"] = ram()
    btn("right", 1)
    shot("02_auto_qsave_alterado", 0)
    r["B"] = ram()
    btn("left", 1)
    r["C"] = ram()
    for _ in range(4):
        btn("up", 0.8)
    shot("03_cursor_destacar_ore", 0)
    btn("right", 1)
    shot("04_destacar_ore_alterado", 0)
    r["D"] = ram()
    btn("left", 1)
    r["E"] = ram()
    btn("cross", 2.5)
    shot("05_saida", 0)
    btn("right", 1)
    btn("circle", 2.5)
    shot("06_apos", 0)

    achados = {}
    for nome, (x, y, z) in {"auto_qsave": ("C", "B", "C"), "destacar_ore": ("E", "D", "E")}.items():
        idx = candidatos(r[x], r[y], r[z])
        achados[nome] = []
        for i in idx[:40]:
            ctx = r[x][max(0, i - 32):i + 32]
            achados[nome].append({"endereco": hex(BASE + i), "antes": r[x][i], "depois": r[y][i],
                                  "contexto_hex": ctx.hex(), "inicio_contexto": hex(BASE + max(0, i - 32))})
        achados[nome + "_total"] = len(idx)
    rep["achados"] = achados
    rep["eventos"] = log
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("ok", {k: v for k, v in achados.items() if k.endswith("_total")})


if __name__ == "__main__":
    main()
