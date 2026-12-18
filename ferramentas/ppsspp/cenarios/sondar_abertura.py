"""Do boot até depois do vídeo de abertura: mede cada trecho de imagem parada e guarda um quadro de cada.

Distingue trava (mesma imagem por muitos segundos) de transição. Sem save o jogo espera a pergunta de criar dados salvos: --circulo 40
responde com ○ a cada 4 s nos primeiros 40 s, senão a sonda mede só a espera. Uso (via rodar_ppsspp.sh): --duracao 200 [--circulo 40]
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--duracao", type=float, default=200)
    ap.add_argument("--circulo", type=float, default=0)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    t0 = time.time()
    trechos, ini, ult, n = [], None, None, 0
    apertou = 0.0
    while time.time() - t0 < a.duracao:
        if time.time() - t0 < a.circulo and time.time() - apertou > 4:
            p.press("circle", 6)
            apertou = time.time()
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        h = hashlib.md5(fb).digest()
        agora = time.time() - t0
        if h != ult:
            if ini is not None and agora - ini >= 2.5:
                trechos.append({"inicio": round(ini, 1), "segundos": round(agora - ini, 1), "quadro": n})
            ini, ult = agora, h
            guardado = fb
            n += 1
        elif agora - ini >= 2.5 and (not trechos or trechos[-1].get("q") != n):
            (out / f"parado_{n:04d}.png").write_bytes(rgba_to_png(guardado))
            trechos.append({"inicio": round(ini, 1), "segundos": None, "quadro": n, "q": n})
            trechos = [x for x in trechos if not (x.get("q") == n and x is not trechos[-1])]
        if n % 40 == 1:
            (out / f"amostra_{n:04d}.png").write_bytes(rgba_to_png(fb))
        time.sleep(0.25)
    final = [t for t in trechos if t.get("segundos") or t.get("q")]
    (out / "relatorio.json").write_text(json.dumps({"quadros_distintos": n, "trechos_parados": final}, indent=0), encoding="utf-8")
    print("distintos", n, "parados", [(t["inicio"], t.get("segundos")) for t in final], flush=True)


if __name__ == "__main__":
    main()
