"""Fase 7: percorre a cena da ISO de inspeção com ○ e responde aos pedidos de Record, registrando o ORÁCULO (bloco
em execução, Disco 2) antes e depois de cada escolha. Baseado em escolher_record.py (detecção dos dois ícones laranja
"ESCOLHA" nos cantos de cima); não altera nenhuma ferramenta.

--lados L R ...: lado escolhido em cada pedido, em ordem (o último se repete). left = ← + □, right = → + □,
none = não escolhe (deixa o prazo passar). Encerra quando o oráculo passa de --ate-bloco ou em --max s.
Saída: q/<t>_b<bloco>[_pedido].png (1/s), relatorio.json (trilha de blocos, escolhas, bloco antes/depois).
"""
import argparse
import json
import struct
import sys
import time
from pathlib import Path

CEN = Path("/home/mike/Documentos/Oreimo/ferramentas/ppsspp/cenarios")
sys.path.insert(0, str(CEN))
sys.path.insert(0, str(CEN.parent))
sys.path.insert(0, str(CEN.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
from escolher_record import laranja  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

ORACULO = 0x08B0B1E8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--lados", nargs="+", default=["left"])
    ap.add_argument("--passo", type=float, default=2.2)
    ap.add_argument("--ate-bloco", type=int, default=10 ** 6)
    ap.add_argument("--max", type=float, default=1500)
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "q").mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    o = osc.parse_obj(rd.obj("_AKYO_0000A"))
    textos = {i: b.text for i, b in enumerate(o.blocks) if b.type == 100}
    p = PPSSPP(a.porta)
    rep = {"iso": a.iso, "lados": a.lados, "inicializacao": None, "escolhas": [], "trilha": []}
    rep["inicializacao"] = iniciar_novo_jogo(p, out, [], o.text_blocks((100,))[0][1].text, so_ate_carregar=True)
    t0, ult, ult_cap, desde, ultimo_bloco, n_esc = time.time(), 0, 0, None, None, 0

    def ler():
        p.pause()
        try:
            return p.read(VRAM, FB_SIZE), struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()

    while time.time() - t0 < a.max:
        fb, pc = ler()
        t = round(time.time() - t0, 1)
        if pc != ultimo_bloco:
            rep["trilha"].append({"t": t, "bloco": pc, "texto": textos.get(pc)})
            ultimo_bloco = pc
        if a.ate_bloco <= pc < 100000:
            (out / "q" / f"{t:07.1f}_b{pc:04d}_fim.png").write_bytes(rgba_to_png(fb))
            break
        pedido = laranja(fb, 20, 10, 80, 60) >= 200 and laranja(fb, 400, 10, 460, 60) >= 200
        if time.time() - ult_cap >= 1.0:
            (out / "q" / f"{t:07.1f}_b{pc:04d}{'_pedido' if pedido else ''}.png").write_bytes(rgba_to_png(fb))
            ult_cap = time.time()
        if pedido:
            desde = desde if desde is not None else t
            if t - desde > 1.5:
                lado = a.lados[min(n_esc, len(a.lados) - 1)]
                antes = pc
                (out / "q" / f"{t:07.1f}_b{pc:04d}_pedido_antes_{lado}.png").write_bytes(rgba_to_png(fb))
                if lado != "none":
                    p.press(lado, 4)
                    time.sleep(0.8)
                    fb2, _ = ler()
                    (out / "q" / f"{t:07.1f}_b{pc:04d}_pedido_cursor_{lado}.png").write_bytes(rgba_to_png(fb2))
                    p.press("square", 4)
                time.sleep(3.0)
                fb3, depois = ler()
                (out / "q" / f"{round(time.time() - t0, 1):07.1f}_b{depois:04d}_apos_escolha.png").write_bytes(rgba_to_png(fb3))
                rep["escolhas"].append({"t": t, "lado": lado, "bloco_antes": antes, "bloco_depois": depois,
                                        "texto_depois": textos.get(depois)})
                n_esc += 1
                desde = None
                ult = time.time()
                if lado == "none":
                    time.sleep(6)
                continue
        else:
            desde = None
            if time.time() - ult > a.passo:
                p.press("circle", 4)
                ult = time.time()
        time.sleep(0.3)
    rep["duracao_s"] = round(time.time() - t0, 1)
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("escolhas:", rep["escolhas"])


if __name__ == "__main__":
    main()
