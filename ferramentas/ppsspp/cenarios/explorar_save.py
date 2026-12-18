"""Exploração do fluxo de save/load do jogo (memory stick ISOLADO em build/ppsspp).

Partida nova -> algumas falas -> START -> Save -> ○ ... capturando cada passo e
listando o SAVEDATA isolado antes/depois. Depois reinicia o jogo e tenta Load
a partir do título. Só captura; a interpretação é feita olhando as imagens.

Uso (via rodar_ppsspp.sh): --iso ISO [--passos 8]
"""
import argparse
import json
import os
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


def savedata_listing():
    base = Path(os.environ.get("XDG_CONFIG_HOME", "")) / "ppsspp" / "PSP" / "SAVEDATA"
    if not base.exists():
        return {}
    return {str(f.relative_to(base)): f.stat().st_size for f in base.rglob("*") if f.is_file()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--passos", type=int, default=8)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    first = osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,))[0][1].text
    p = PPSSPP(a.porta)
    log, rep = [], {"savedata_antes": savedata_listing()}

    def shot(name, wait=2.5):
        time.sleep(wait)
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{name}.png").write_bytes(rgba_to_png(fb))
        log.append(name)

    rep["inicializacao"] = iniciar_novo_jogo(p, out, log, first)
    for _ in range(5):
        p.press("circle", 3)
        time.sleep(2.0)
    shot("s00_dialogo", 5)
    p.press("start", 6)
    shot("s01_menu")
    for k in range(1, a.passos + 1):      # ○ repetido: Save -> slot -> confirmação -> ...
        p.press("circle", 6)
        shot(f"s{k + 1:02d}_circulo", 3.5)
    rep["savedata_depois_save"] = savedata_listing()
    for k in range(3):
        p.press("cross", 6)
        shot(f"s9{k}_cross")
    # reinício e Load pelo título
    p.request("game.reset")
    time.sleep(20)
    for k in range(4):                    # logos/vídeo
        p.press("start", 4)
        time.sleep(6)
    shot("t00_titulo", 3)
    p.press("down", 4)
    shot("t01_baixo", 1.5)
    p.press("circle", 6)
    shot("t02_circulo", 3)
    p.press("circle", 6)
    shot("t03_circulo", 3)
    p.press("circle", 6)
    shot("t04_circulo", 3)
    p.press("circle", 6)
    shot("t05_circulo", 6)
    rep["eventos"] = log
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in rep.items() if k != "eventos"}, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    main()
