"""Avança a cena (ISO de inspeção) com ○ até o bloco --ate-bloco e então aperta uma sequência de botões,
capturando a tela algumas vezes depois de cada um (para descobrir o que cada botão abre numa tela de escolha:
lista O.R.E., dicas etc.). Uso: --iso ISO --ate-bloco 25 --sequencia select,down,square,cross"""
import argparse, struct, sys, time
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1])); sys.path.insert(0, str(HERE.parents[2]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import isofs, oreimo_script as osc  # noqa: E402
ORACULO = 0x08B0D1E8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True); ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True); ap.add_argument("--ate-bloco", type=int, required=True)
    ap.add_argument("--sequencia", required=True); ap.add_argument("--espera", type=float, default=2.5)
    ap.add_argument("--capturar-avanco", action="store_true", help="salva a tela a cada ~0,4 s durante o avanço (q/)")
    a = ap.parse_args()
    out = Path(a.saida); out.mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    tb = list(osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,)))
    p = PPSSPP(a.porta)
    print("init", iniciar_novo_jogo(p, out, [], tb[0][1].text, so_ate_carregar=True), flush=True)

    def shot(nome):
        p.pause()
        try:
            pc = struct.unpack("<I", p.read(ORACULO, 4))[0]; fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{nome}_b{pc:05d}.png").write_bytes(rgba_to_png(fb))
        return pc

    t0, ult = time.time(), 0
    while time.time() - t0 < 900:
        p.pause()
        try:
            pc = struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()
        if a.capturar_avanco:
            (out / "q").mkdir(exist_ok=True)
            shot(f"q/{time.time() - t0:07.1f}")
        if a.ate_bloco <= pc < 100000:
            break
        if time.time() - ult > 1.5:
            p.press("circle", 3); ult = time.time()
        time.sleep(0.3)
    time.sleep(2)
    shot("00_parado")
    for i, b in enumerate(a.sequencia.split(","), 1):
        p.press(b, 4)
        for k in range(3):
            time.sleep(a.espera / 3)
            print(i, b, k, shot(f"{i:02d}_{b}_{k}"), flush=True)
    print("fim", flush=True)


if __name__ == "__main__":
    main()
