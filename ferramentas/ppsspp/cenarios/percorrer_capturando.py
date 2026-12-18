"""Percorre a cena (ISO de inspeção) apertando ○ a cada --passo s e captura a tela a cada ~0,4 s (para achar
cut-ins, carimbos e janelas que aparecem rápido). Para no bloco --ate-bloco ou em --max s.
Uso: --iso ISO --ate-bloco 160 [--botao circle] [--passo 1.5]"""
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
    ap.add_argument("--botao", default="circle"); ap.add_argument("--passo", type=float, default=1.5)
    ap.add_argument("--max", type=float, default=1200)
    ap.add_argument("--lista-ore", action="store_true", help="no fim abre a Lista O.R.E. (L) e as dicas (○) e captura")
    ap.add_argument("--quadrado", type=int, default=0, help="(Disco 2) aperta □ a cada N passos (escolha de Record)")
    ap.add_argument("--intervalo", type=float, default=0.4, help="segundos entre capturas")
    a = ap.parse_args()
    out = Path(a.saida); (out / "q").mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    global ORACULO
    prologo = "_AKYO_0000A" if "_AKYO_0000A" in rd.scene_names() else "AKYO_0000A"   # Disco 2: cenas com "_"
    if prologo.startswith("_"):
        ORACULO = 0x08B0B1E8   # só vale nas 3 narrações iniciais do Disco 2 (sondar_oraculo.py); use --max
    tb = list(osc.parse_obj(rd.obj(prologo)).text_blocks((100,)))
    p = PPSSPP(a.porta)
    print("init", iniciar_novo_jogo(p, out, [], tb[0][1].text, so_ate_carregar=True), flush=True)
    t0 = time.time(); ult = 0; passos = 0
    while time.time() - t0 < a.max:
        p.pause()
        try:
            pc = struct.unpack("<I", p.read(ORACULO, 4))[0]; fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / "q" / f"{time.time() - t0:07.1f}_b{pc:05d}.png").write_bytes(rgba_to_png(fb))
        if a.ate_bloco <= pc < 100000:
            break
        if time.time() - ult > a.passo:
            passos += 1
            p.press("square" if a.quadrado and passos % a.quadrado == 0 else a.botao, 3); ult = time.time()
        time.sleep(a.intervalo)
    if a.lista_ore:
        for i, (b, w) in enumerate((("ltrigger", 3), ("circle", 2.5), ("rtrigger", 2), ("cross", 2), ("cross", 2))):
            p.press(b, 6); time.sleep(w)
            p.pause()
            try:
                fb = p.read(VRAM, FB_SIZE)
            finally:
                p.resume()
            (out / f"lista_ore_{i}_{b}.png").write_bytes(rgba_to_png(fb))
    print("fim", flush=True)


if __name__ == "__main__":
    main()
