"""Descobre o endereço de RAM que guarda o índice do bloco em execução (oráculo do teste_cena) numa ISO qualquer.

Novo jogo; em cada caixa conhecida da cena inicial, mantém só os endereços (u32 alinhados) iguais ao índice esperado.
Uso (via rodar_ppsspp.sh): --iso ISO --cena _AKYO_0000A [--caixas 8]. Saída: relatorio.json (candidatos por passo).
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
sys.path.insert(0, str(HERE.parent))   # teste_cena (python3 -I não põe a pasta do script no caminho)
from ppsspp_api import PPSSPP  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
import teste_cena as tc  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--cena", default="_AKYO_0000A")
    ap.add_argument("--caixas", type=int, default=8)
    ap.add_argument("--inicio", type=int, default=0, help="caixas a avançar antes de começar o filtro")
    ap.add_argument("--tolerante", action="store_true",
                    help="aceita o índice da caixa anterior/atual/seguinte (captura antes ou depois do avanço)")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    boxes = tc.scene_boxes(rd, a.cena)
    p = PPSSPP(a.porta)
    r = tc.Runner(p, out)
    rep = {"iso": a.iso, "cena": a.cena, "passos": []}
    rep["inicializacao"] = iniciar_novo_jogo(p, out, r.events, boxes[0][1])
    cands = None
    for k in range(a.inicio):
        r.wait_stable()
        p.press("circle", 4)
        time.sleep(1.5)
    time.sleep(3)
    for k in range(a.inicio, min(a.inicio + a.caixas, len(boxes))):
        idx = boxes[k][0]
        r.wait_stable()
        time.sleep(1.0)
        p.pause()
        try:
            ram = p.dump_ram(tc.RAM0, tc.RAMSZ)
        finally:
            p.resume()
        ok = {idx} if not a.tolerante else {boxes[j][0] for j in (k - 1, k, k + 1) if 0 <= j < len(boxes)}
        if cands is None:
            cands = []
            for v in ok:
                pat, i = struct.pack("<I", v), ram.find(struct.pack("<I", v))
                while i >= 0:
                    if i % 4 == 0:
                        cands.append(tc.RAM0 + i)
                    i = ram.find(pat, i + 1)
            serie = {c: [] for c in cands}
        else:
            cands = [c for c in cands if struct.unpack_from("<I", ram, c - tc.RAM0)[0] in ok]
        for c in cands:
            serie.setdefault(c, []).append(struct.unpack_from("<I", ram, c - tc.RAM0)[0])
        rep["passos"].append({"caixa": k, "bloco": idx, "candidatos": len(cands), "amostra": [hex(c) for c in cands[:8]]})
        p.press("circle", 4)
        time.sleep(0.8)
    rep["candidatos_finais"] = [hex(c) for c in cands or []]
    # candidatos que mudam ao longo da cena (acompanham o avanço), com a série de valores lida
    rep["series"] = {hex(c): serie[c] for c in (cands or []) if len(set(serie[c])) > 2}
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("candidatos finais:", rep["candidatos_finais"][:10], len(cands or []))


if __name__ == "__main__":
    main()
