"""Fase 7 (inspeção V4 do Disco 2): captura o Histórico (△), onde o título da cena (bloco 700) é o cabeçalho.

Novo jogo -> avança com ○ até o oráculo do Disco 2 chegar à caixa --ate-caixa da cena em _AKYO_0000A (ISO de
inspeção) -> captura a caixa -> △ (Histórico) -> captura -> ↑ algumas vezes, capturando cada página -> × fecha.
Baseado em teste_backlog.py (que usa o endereço do oráculo do Disco 1); não altera nenhuma ferramenta.
"""
import argparse
import json
import struct
import sys
import time
from pathlib import Path

CEN = Path("/home/mike/Documentos/Oreimo/ferramentas/ppsspp/cenarios")
sys.path.insert(0, str(CEN.parent))
sys.path.insert(0, str(CEN.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

ORACULO = 0x08B0B1E8   # Disco 2 (teste_cena.ORACULO_DISCO2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--ate-caixa", type=int, default=1)
    ap.add_argument("--paginas", type=int, default=3)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    o = osc.parse_obj(rd.obj("_AKYO_0000A"))
    tb = list(o.text_blocks((100,)))
    titulo = next((b.text for b in o.blocks if b.type == 700), None)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso, "titulo_bloco_700": titulo}
    t0 = time.time()

    def shot(name):
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{name}.png").write_bytes(rgba_to_png(fb))
        log.append((round(time.time() - t0, 1), name))

    def oraculo():
        p.pause()
        try:
            return struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()

    res = iniciar_novo_jogo(p, out, log, tb[0][1].text)
    rep["inicializacao"] = res
    if res == "OK":
        alvo = tb[min(a.ate_caixa, len(tb) - 1)][0]
        rep["alvo_bloco"] = alvo
        t1, ok = time.time(), False
        while time.time() - t1 < 300:
            pc = oraculo()
            if alvo <= pc < 100000:
                ok = True
                break
            p.press("circle", 3)
            time.sleep(1.5)
        rep["alvo_ok"], rep["oraculo"] = ok, oraculo()
        time.sleep(6)
        shot("00_dialogo")
        p.press("triangle", 6)
        time.sleep(3)
        shot("01_historico")
        for i in range(a.paginas):
            p.press("up", 4)
            time.sleep(1.2)
            shot(f"{i + 2:02d}_historico_cima")
        p.press("cross", 4)
        time.sleep(1.5)
        shot("99_fechado")
    rep["log"] = log
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("historico:", res, rep.get("alvo_ok"), titulo)


if __name__ == "__main__":
    main()
