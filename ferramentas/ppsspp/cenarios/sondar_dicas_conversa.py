"""Conversa a Dois com a opção "Dicas da Conversa a Dois" ligada — para ver quando surgem sg_hint_good/bad.

Checkpoint no fim da AKYO_0010A (última caixa antes da Conversa a Dois AKYO_0020T) → START → Opções → desce até o
último item (onde fica "Dicas da Conversa a Dois", liberada no SYSTEM.DAT do memory stick isolado) → ← (Sim) → sai →
○ entra na AKYO_0020T. Na Conversa a Dois: com --replica aperta □ em cada janela 1400 (como gravar_cena.py); sem ela
deixa todas passarem. Grava quadros (~4/s) com o bloco do oráculo no nome; o SYSTEM.DAT não é restaurado do checkpoint.

Uso (via rodar_ppsspp.sh): --iso ISO --checkpoint NOME [--replica] [--janelas 46 96 144] [--duracao 240]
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
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, FB_ADDRS, VRAM  # noqa: E402
from inicializacao import chegar_ao_titulo  # noqa: E402
import checkpoint as cp  # noqa: E402

ORACULO = 0x08B0D1E8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--replica", action="store_true")
    ap.add_argument("--janelas", type=int, nargs="*", default=[46, 96, 144])
    ap.add_argument("--duracao", type=float, default=240)
    ap.add_argument("--escrever", default="", help="ENDEREÇO=HEX[,…] escritos na RAM depois do load (ex.: flags que liberam a opção)")
    ap.add_argument("--dois-buffers", action="store_true",
                    help="grava também o 2º framebuffer no mesmo instante (_buf1.png): separa quadro exibido de quadro em desenho")
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "quadros").mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso, "replica": a.replica}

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

    def oraculo():
        p.pause()
        try:
            return struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()

    rep["checkpoint"] = cp.restaurar(a.checkpoint)
    rep["titulo"] = chegar_ao_titulo(p, out, log)
    if rep["titulo"] != "OK":
        rep["resultado"] = "INCONCLUSIVO (título)"
        (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
        return
    rep["bloco_apos_load"] = cp.carregar(p, rep["checkpoint"].get("slot", 1), log=log)
    shot("00_carregado", 2)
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
    for k in range(11):
        btn("down", 0.8)
    shot("01_ultimo_item", 0)
    btn("left", 1)
    shot("02_dicas_sim", 0)
    btn("cross", 2.5)
    btn("cross", 2.5)
    shot("03_de_volta", 0)
    btn("circle", 1)
    t0 = time.time()
    eventos, ultimo, apertos, k = [], None, set(), 0
    while time.time() - t0 < a.duracao:
        p.pause()
        try:
            pc = struct.unpack("<I", p.read(ORACULO, 4))[0]
            fb = p.read(VRAM, FB_SIZE)
            fb1 = p.read(FB_ADDRS[1], FB_SIZE) if a.dois_buffers else None
        finally:
            p.resume()
        t = round(time.time() - t0, 2)
        (out / "quadros" / f"{t:07.2f}_b{pc:05d}.png").write_bytes(rgba_to_png(fb))
        if fb1:
            (out / "quadros" / f"{t:07.2f}_b{pc:05d}_buf1.png").write_bytes(rgba_to_png(fb1))
        if pc != ultimo:
            eventos.append({"t": t, "bloco": pc})
            ultimo = pc
        def capturar_por(seg):
            # continua capturando durante a espera (o ícone de dica aparece justamente na janela da réplica)
            fim_ = time.time() + seg
            while time.time() < fim_:
                p.pause()
                try:
                    pc_ = struct.unpack("<I", p.read(ORACULO, 4))[0]
                    fb_ = p.read(VRAM, FB_SIZE)
                    fb1_ = p.read(FB_ADDRS[1], FB_SIZE) if a.dois_buffers else None
                finally:
                    p.resume()
                t_ = time.time() - t0
                (out / "quadros" / f"{t_:07.2f}_b{pc_:05d}.png").write_bytes(rgba_to_png(fb_))
                if fb1_:
                    (out / "quadros" / f"{t_:07.2f}_b{pc_:05d}_buf1.png").write_bytes(rgba_to_png(fb1_))
                time.sleep(0.08)
        if a.replica:
            for b in a.janelas:
                if b not in apertos and pc in (b, b + 1):
                    apertos.add(b)
                    for tentativa in range(2):
                        capturar_por(1.6 if tentativa == 0 else 0.4)
                        p.press("square", 4)
                        eventos.append({"t": round(time.time() - t0, 2), "acao": f"□ réplica na janela {b}"})
                        capturar_por(0.3)
                        if oraculo() not in (b, b + 1):
                            break
                    capturar_por(2.5)
        k += 1
        time.sleep(0.1)
    rep["eventos"] = eventos
    rep["log"] = log
    rep["resultado"] = "CAPTURADO (revisão visual)"
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("ok", len(eventos), "eventos")


if __name__ == "__main__":
    main()
