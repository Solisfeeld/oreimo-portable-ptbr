"""Boot até o título e medição da personagem animada (Live2D): detecta tela parada de verdade × quadro capturado em transição.

Mede 24 quadros em 12 s na área da personagem (x < 230) e confere se a emulação segue avançando. Só lê a memória de vídeo.
Uso (via rodar_ppsspp.sh): --rotulo TEXTO. Saída: relatorio.json, titulo_a.png, titulo_b.png.
"""
import argparse
import json
import struct
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import chegar_ao_titulo, Estado  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--rotulo", default="")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log = []
    t0 = time.time()
    rep = {"rotulo": a.rotulo, "titulo": chegar_ao_titulo(p, out, log)}
    rep["segundos_ate_titulo"] = round(time.time() - t0, 1)

    def quadro():
        p.pause()
        try:
            f0, f1 = p.read(VRAM, FB_SIZE), p.read(VRAM + FB_SIZE, FB_SIZE)
        finally:
            p.resume()
        return f0, f1

    e = Estado(p, out, log)
    quadros = []
    for _ in range(24):
        time.sleep(0.5)
        quadros.append(quadro())
    (out / "titulo_a.png").write_bytes(rgba_to_png(quadros[0][0]))
    (out / "titulo_b.png").write_bytes(rgba_to_png(quadros[-1][0]))

    def difere(x, y):
        n = 0
        for lin in range(0, 272, 3):
            ini = lin * 512 * 4
            if x[ini:ini + 230 * 4] != y[ini:ini + 230 * 4]:
                n += 1
        return n
    trocas = [max(difere(quadros[i][0], quadros[i + 1][0]), difere(quadros[i][1], quadros[i + 1][1])) for i in range(len(quadros) - 1)]
    rep["linhas_mudando_por_amostra"] = trocas
    rep["amostras_paradas"] = sum(1 for t in trocas if t == 0)
    rep["emulacao_avancando"] = bool(e.emulacao_avancando(0.5))
    rep["log"] = [str(x)[:90] for x in log[-6:]]
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(rep["titulo"], rep["segundos_ate_titulo"], "paradas", rep["amostras_paradas"], flush=True)


if __name__ == "__main__":
    main()
