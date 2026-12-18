"""Gera a referência do MENU do título sem depender de referência (para quando a imagem do menu muda).

Espera o boot, aperta START a cada 6 s (pula vídeos / "push start button") e captura a tela a cada 1,5 s.
O menu é o primeiro quadro que fica ESTÁVEL depois de um START e é diferente do quadro de "push start".
Saída: quadros/*.png e menu_candidato.png (revisar e copiar para ferramentas/ppsspp/referencias/titulo_pt.png).
"""
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import signature_fb, dist  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--segundos", type=int, default=150)
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "quadros").mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    t0, ult_start, hist = time.time(), 0, []
    while time.time() - t0 < a.segundos:
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        t = time.time() - t0
        (out / "quadros" / f"{t:06.1f}.png").write_bytes(rgba_to_png(fb))
        hist.append((t, signature_fb(fb), fb))
        # 3 quadros estáveis seguidos, depois de pelo menos 2 STARTs, com a tela clara (título) -> menu
        if len(hist) >= 3 and t > 40 and all(dist(hist[-1][1], h[1]) < 0.004 for h in hist[-3:-1]) \
                and sum(hist[-1][1]) / len(hist[-1][1]) > 0.5 and getattr(main, "starts", 0) >= 2:
            (out / "menu_candidato.png").write_bytes(rgba_to_png(fb))
            print("menu candidato em", round(t, 1), flush=True)
            if getattr(main, "achou", 0) >= 1:
                break
            main.achou = getattr(main, "achou", 0) + 1
        if t - ult_start > 6 and t > 20:
            # só aperta START enquanto não achou o menu (no menu, START não faz nada que atrapalhe)
            p.press("start", 6)
            ult_start = t
            main.starts = getattr(main, "starts", 0) + 1
        time.sleep(1.5)


if __name__ == "__main__":
    main()
