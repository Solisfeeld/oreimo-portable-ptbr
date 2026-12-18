"""Pontos de parada de LEITURA nas entradas da tabela de texturas e nos objetos dos selos, durante uma Conversa a Dois.

Os objetos são resolvidos na hora a partir da tabela (ver sondar_selos_ram.py). Uso (via rodar_ppsspp.sh): --iso ISO --checkpoint NOME [--duracao 170]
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
from ppsspp_api import PPSSPP  # noqa: E402
from inicializacao import chegar_ao_titulo  # noqa: E402
import checkpoint as cp  # noqa: E402

ORACULO = 0x08B0D1E8
TEXTURAS = 0x08BD1890            # std::vector das 120 texturas de image_main, na ordem do pacote; T[i] → *T[i] → objeto (vtable 0x08A84930)
VTABLE = 0x08A84930
INDICES = {104: "hint_bad", 105: "hint_good", 114: "systex"}


def u32(p, a):
    return struct.unpack("<I", p.read(a, 4))[0]


def resolver(p, indices):
    """{nome: (entrada da tabela, objeto)} lidos da RAM; só vale com a vtable certa (a heap muda de uma execução para outra)."""
    r = {}
    for i, n in indices.items():
        t = TEXTURAS + i * 4
        h = u32(p, t)
        o = u32(p, u32(p, h)) if 0x08800000 <= h < 0x0A000000 else 0
        if 0x08800000 <= o < 0x0A000000 and u32(p, o) == VTABLE:
            r[n] = (t, o)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--duracao", type=float, default=170)
    ap.add_argument("--janelas", type=int, nargs="*", default=[46, 96, 144])
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso}

    def salvar():
        (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))

    def reg(nome):
        for cat in p.request("cpu.getAllRegs").get("categories", []):
            for n, v in zip(cat.get("registerNames", []), cat.get("uintValues", [])):
                if n == nome:
                    return v
        return None

    rep["checkpoint"] = cp.restaurar(a.checkpoint)
    rep["titulo"] = chegar_ao_titulo(p, out, log)
    if rep["titulo"] != "OK":
        rep["resultado"] = "INCONCLUSIVO (título)"
        return salvar()
    rep["bloco_apos_load"] = cp.carregar(p, rep["checkpoint"].get("slot", 1), log=log)
    time.sleep(2)
    p.press("circle", 6)
    t0 = time.time()
    alvos = {}
    while time.time() - t0 < 230:                                       # só depois de a cena assentar: a heap se rearruma na troca de cena
        p.pause()
        try:
            bloco = u32(p, ORACULO)
            if 10 <= bloco < 60:
                alvos = resolver(p, INDICES)
        finally:
            p.resume()
        if len(alvos) == len(INDICES):
            break
        time.sleep(0.3)
    rep["alvos"] = {n: [hex(t), hex(o)] for n, (t, o) in alvos.items()}
    salvar()
    if len(alvos) != len(INDICES):
        rep["resultado"] = "INCONCLUSIVO (objetos não resolvidos)"
        return salvar()
    armados = []
    for n, (t, o) in alvos.items():
        armados += [(t, 4), (o, 0x30)]
    for end, tam in armados:
        p.request("memory.breakpoint.add", address=end, size=tam, read=True, write=False, change=False, enabled=True, log=False)
    leituras, apertos, t0, ult_circ, blocos = {}, set(), time.time(), 0, []
    while time.time() - t0 < a.duracao:
        if p.request("cpu.status").get("stepping"):
            pc, ra = reg("pc"), reg("ra")
            k = hex(pc)
            if k not in leituras:
                d = p.request("memory.disasm", address=pc - 0x30, count=28)
                leituras[k] = {"vezes": 0, "ra": hex(ra) if ra else None, "t": round(time.time() - t0, 1),
                               "bloco": struct.unpack("<I", p.read(ORACULO, 4))[0],
                               "disasm": [f"{hex(x.get('address', 0))} {x.get('name', '')} {x.get('params', '')}" for x in d.get("lines", [])]}
                rep["leituras"] = leituras
                salvar()
            leituras[k]["vezes"] += 1
            try:
                p.resume()
            except Exception:  # noqa: BLE001                            parou de novo antes de confirmar a retomada
                pass
            continue
        pc_bloco = struct.unpack("<I", p.read(ORACULO, 4))[0]
        if not blocos or blocos[-1] != pc_bloco:
            blocos.append(pc_bloco)
        for b in a.janelas:
            if b not in apertos and pc_bloco in (b, b + 1):
                apertos.add(b)
                time.sleep(1.2)
                p._send("input.buttons.press", button="square", duration=4)
                log.append(f"□ na janela {b} (t={time.time() - t0:.1f})")
        if time.time() - ult_circ > 7 and pc_bloco not in [x for b in a.janelas for x in (b, b + 1)]:
            p._send("input.buttons.press", button="circle", duration=4)
            ult_circ = time.time()
        time.sleep(0.05)
    for end, tam in armados:
        try:
            p.request("memory.breakpoint.remove", address=end, size=tam)
        except Exception:  # noqa: BLE001
            pass
    rep["leituras"] = leituras
    rep["blocos_percorridos"] = blocos
    rep["log"] = log
    rep["resultado"] = f"{len(leituras)} PCs"
    salvar()
    print("ok", rep["resultado"])


if __name__ == "__main__":
    main()
