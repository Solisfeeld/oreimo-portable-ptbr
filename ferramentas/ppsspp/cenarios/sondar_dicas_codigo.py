"""Onde o jogo LÊ a opção "Dicas da Conversa a Dois" (BOA!!/RUIM!) — investigação do desbloqueio (27/10).

Checkpoint → escreve as flags de progresso (--escrever, liberam o item no menu) → Opções → último item (Dicas) e alterna
Não/Sim/Não/Sim com despejo da RAM a cada passo: candidatos = bytes que acompanham a alternância (A==C, B==D, A!=B).
Sai com Dicas = Sim, põe breakpoint de LEITURA nos candidatos e segue a Conversa a Dois (□ nas --janelas): registra cada
PC que lê a opção (com o bloco do oráculo e a desmontagem ao redor) em relatorio.json. Só memory stick isolado.

Uso (via rodar_ppsspp.sh): --iso ISO --checkpoint NOME --escrever 08B0C490=01…,08B0C554=01 [--janelas 46] [--duracao 120]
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
from inicializacao import chegar_ao_titulo  # noqa: E402
import checkpoint as cp  # noqa: E402

ORACULO = 0x08B0D1E8
BASE, TAM = 0x08800000, 0x01800000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--escrever", default="")
    ap.add_argument("--janelas", type=int, nargs="*", default=[46])
    ap.add_argument("--duracao", type=float, default=120)
    ap.add_argument("--enderecos", default="", help="só estes candidatos (hexa, vírgulas), se acompanharem a alternância")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso}

    def salvar():
        (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))

    def shot(name, wait=0.8):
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
        time.sleep(0.8)
        p.pause()
        try:
            return p.dump_ram(BASE, TAM)
        finally:
            p.resume()

    def reg(nome):
        r = p.request("cpu.getReg", name=nome)
        return r.get("uintValue", r.get("value"))

    rep["checkpoint"] = cp.restaurar(a.checkpoint)
    rep["titulo"] = chegar_ao_titulo(p, out, log)
    if rep["titulo"] != "OK":
        rep["resultado"] = "INCONCLUSIVO (título)"
        return salvar()
    rep["bloco_apos_load"] = cp.carregar(p, rep["checkpoint"].get("slot", 1), log=log)
    time.sleep(2)
    if a.escrever:
        p.pause()
        try:
            for par in a.escrever.split(","):
                end, val = par.split("=")
                p.write(int(end, 16), bytes.fromhex(val))
        finally:
            p.resume()
    def dicas(lado, nome):
        # 27/10: compara a RAM DEPOIS de sair das Opções (o jogo pode só gravar a opção ao fechar o menu)
        btn("start", 3)
        for _ in range(4):
            btn("down", 1.2)
        btn("circle", 3)
        for _ in range(11):
            btn("down", 0.7)
        btn(lado, 1)
        shot(nome, 0)
        btn("cross", 2.5)
        btn("cross", 2.5)
        return ram()

    A = dicas("right", "01_nao")
    B = dicas("left", "02_sim")
    C = dicas("right", "03_nao")
    D = dicas("left", "04_sim")
    cand = [i for i in range(TAM) if A[i] == C[i] and B[i] == D[i] and A[i] != B[i]]
    rep["n_candidatos_todos"] = len(cand)
    cand = [i for i in cand if {A[i], B[i]} == {0, 1}]        # opção liga/desliga: byte booleano
    if a.enderecos:
        quero = {int(x, 16) for x in a.enderecos.split(",")}
        cand = [i for i in cand if BASE + i in quero]
    rep["candidatos"] = [{"end": hex(BASE + i), "nao": A[i], "sim": B[i]} for i in cand[:64]]
    rep["n_candidatos"] = len(cand)
    salvar()
    if not cand or len(cand) > 16:
        rep["resultado"] = f"INCONCLUSIVO ({len(cand)} candidatos)"
        return salvar()
    for i in cand:
        p.request("memory.breakpoint.add", address=BASE + i, size=1, read=True, write=True, change=False,
                  enabled=True, log=False)
    leituras, apertos, t0 = {}, set(), time.time()
    while time.time() - t0 < a.duracao:
        st = p.request("cpu.status")
        if st.get("stepping"):
            pc = reg("pc")
            try:
                bloco = struct.unpack("<I", p.read(ORACULO, 4))[0]
            except Exception:
                bloco = None
            k = hex(pc)
            if k not in leituras:
                dis = []
                try:
                    d = p.request("memory.disasm", address=pc - 0x60, count=48)
                    dis = [f"{hex(x.get('address', 0))} {x.get('name', '')} {x.get('params', '')}" for x in d.get("lines", [])]
                except Exception as e:  # noqa: BLE001
                    dis = [f"erro disasm: {e}"]
                ra = reg("ra")
                leituras[k] = {"vezes": 0, "blocos": [], "ra": hex(ra) if ra is not None else None, "disasm": dis,
                               "t": round(time.time() - t0, 2)}
                salvar()
            leituras[k]["vezes"] += 1
            if bloco not in leituras[k]["blocos"] and len(leituras[k]["blocos"]) < 20:
                leituras[k]["blocos"].append(bloco)
            rep["leituras"] = leituras
            p.resume()
            continue
        pc_bloco = struct.unpack("<I", p.read(ORACULO, 4))[0]
        if not leituras.get("_iniciou"):
            leituras["_iniciou"] = {"vezes": 0, "blocos": [], "ra": None, "disasm": [], "t": 0}
            p._send("input.buttons.press", button="circle", duration=4)     # 1 ○ como no sondar_dicas_conversa (a Conversa a Dois anda sozinha)
        for b in a.janelas:
            if b not in apertos and pc_bloco in (b, b + 1) and not p.request("cpu.status").get("stepping"):
                apertos.add(b)
                time.sleep(1.2)
                p._send("input.buttons.press", button="square", duration=4)   # sem esperar: a CPU pode parar no breakpoint
                log.append(f"□ na janela {b} (t={time.time() - t0:.1f})")
        time.sleep(0.05)
    for i in cand:
        try:
            p.request("memory.breakpoint.remove", address=BASE + i, size=1)
        except Exception:  # noqa: BLE001
            pass
    rep["leituras"] = leituras
    rep["log"] = log
    rep["resultado"] = f"{len(leituras)} PCs leram a opção"
    salvar()
    print("ok", rep["n_candidatos"], "candidatos;", rep["resultado"])


if __name__ == "__main__":
    main()
