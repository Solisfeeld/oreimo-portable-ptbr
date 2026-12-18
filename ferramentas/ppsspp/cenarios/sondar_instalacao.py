"""Instalação pelo menu do título (memory stick ISOLADO): captura as telas/perguntas da instalação e, no fim, lê o
PARAM.SFO dos dados de instalação (título e descrição — envpsp 4540/4542) para conferir o texto PT.

Título: o cursor começa em "Novo jogo"; ↓ Opções; → Instalar (sem saves "Continuar" fica desativado). ○ abre; a pergunta "Salvar os dados de
instalação?" vem com "Não" selecionado → ← (Sim) e ○, com uma captura a cada passo.

Uso (via rodar_ppsspp.sh): --iso ISO [--espera 240]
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
from inicializacao import chegar_ao_titulo  # noqa: E402


def sfo(caminho):
    """PARAM.SFO → {chave: valor}"""
    import struct
    d = Path(caminho).read_bytes()
    _, _, kt, dt, n = struct.unpack_from("<4sIIII", d, 0)
    out = {}
    for i in range(n):
        ko, fmt, ln, mx, do = struct.unpack_from("<HHIII", d, 20 + 16 * i)
        k = d[kt + ko:d.index(b"\0", kt + ko)].decode()
        v = d[dt + do:dt + do + ln]
        out[k] = v.rstrip(b"\0").decode("utf-8", "replace") if fmt != 0x0404 else struct.unpack("<I", v[:4])[0]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--espera", type=float, default=240)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso}

    def shot(name, wait=1.0):
        time.sleep(wait)
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{name}.png").write_bytes(rgba_to_png(fb))

    rep["titulo"] = chegar_ao_titulo(p, out, log)
    shot("00_titulo", 0)
    for i, b in enumerate(("down", "right")):
        p.press(b, 6)
        shot(f"0{i + 1}_{b}", 1.2)
    # ○ abre a tela Instalar; ○ no item; ○ fecha o aviso "Sobre a instalação"; ○ chega à pergunta (padrão "Não");
    # ← escolhe "Sim"; ○ confirma — depois espera a cópia (~2 min) capturando
    for k, b in enumerate(("circle", "circle", "circle", "circle", "left", "circle")):
        p.press(b, 6)
        shot(f"{10 + k:02d}_{b}", 3.0)
    t0 = time.time()
    k = 0
    while time.time() - t0 < a.espera:
        shot(f"{20 + k:02d}_espera", 15.0)
        if k % 4 == 3:
            p.press("circle", 6)                     # dispensa o aviso de fim, se houver
        k += 1
    base = Path(os.environ.get("XDG_CONFIG_HOME", "")) / "ppsspp" / "PSP" / "SAVEDATA"
    achados = {}
    for f in base.glob("*/PARAM.SFO"):
        try:
            achados[f.parent.name] = sfo(f)
        except Exception as e:                              # noqa: BLE001
            achados[f.parent.name] = f"erro: {e}"
    rep["param_sfo"] = achados
    rep["eventos"] = log
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("fim", list(achados))


if __name__ == "__main__":
    main()
