"""Diagnóstico da lentidão do Histórico: mede a velocidade da emulação (ticks da CPU por segundo de relógio)
antes e depois de cada ação no Histórico. Jogo novo → caixa N do prólogo → △ → ↑×60 → ○ (Ouvir) → ↓×60 →
× → ○ (avança fala). Roda igual nas ISOs JP, EN e PT para separar comportamento do jogo × defeito da tradução.
Uso: --iso ISO [--ate-caixa 40]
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
import checkpoint as cp  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--ate-caixa", type=int, default=40)
    ap.add_argument("--sem-ouvir", action="store_true", help="não aperta ○ (Ouvir) no topo")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, med = [], []

    def ticks():
        return p.request("cpu.status").get("ticks", 0)

    def velocidade(rotulo, janela=2.0):
        t1, k1 = time.time(), ticks()
        time.sleep(janela)
        t2, k2 = time.time(), ticks()
        v = (k2 - k1) / (t2 - t1) / 1e6          # milhões de ticks por segundo (≈ MHz emulados)
        med.append({"etapa": rotulo, "mticks_s": round(v, 1), "t": round(t2 - t0, 1)})
        print(rotulo, round(v, 1), flush=True)
        return v

    def shot(n):
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{n}.png").write_bytes(rgba_to_png(fb))

    def teclas(t, n, rotulo):
        t1 = time.time()
        for _ in range(n):
            p.press(t, 2)
            time.sleep(0.12)
        dur = time.time() - t1
        med.append({"etapa": rotulo, "segundos_para_%d_teclas" % n: round(dur, 1)})
        print(rotulo, round(dur, 1), "s", flush=True)

    t0 = time.time()
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    tb = list(osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,)))
    res = iniciar_novo_jogo(p, out, log, tb[0][1].text)
    if res != "OK":
        (out / "relatorio.json").write_text(json.dumps({"resultado": "INCONCLUSIVO", "erro": res}))
        return
    alvo = tb[min(a.ate_caixa, len(tb) - 1)][0]
    t1 = time.time()
    while time.time() - t1 < 600 and not (alvo <= cp.oraculo(p) < 100000):
        p.press("circle", 3)
        time.sleep(1.3)
    time.sleep(5)
    velocidade("0_dialogo")
    p.press("triangle", 6)
    time.sleep(2)
    velocidade("1_historico_aberto")
    teclas("up", 60, "2_subir")
    shot("a_topo")
    velocidade("3_topo")
    if not a.sem_ouvir:
        p.press("circle", 4)
    time.sleep(3)
    velocidade("4_apos_ouvir_3s")
    time.sleep(10)
    velocidade("5_apos_ouvir_13s")
    shot("b_apos_ouvir")
    teclas("down", 60, "6_descer")
    velocidade("7_base")
    shot("c_base")
    p.press("cross", 6)
    time.sleep(3)
    velocidade("8_fechado")
    antes = cp.oraculo(p)
    p.press("circle", 4)
    time.sleep(4)
    depois = cp.oraculo(p)
    velocidade("9_apos_avancar")
    shot("d_final")
    rel = {"iso": a.iso, "medicoes": med, "avancou": [antes, depois], "eventos": log}
    (out / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1))
    print("fim", flush=True)


if __name__ == "__main__":
    main()
