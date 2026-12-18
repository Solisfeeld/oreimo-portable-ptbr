"""Verificador de posição por TEXTO (alternativa ao oráculo de índice, que no Disco 2 se perde a partir do bloco 39).

A cada caixa estável, lê a RAM e procura o começo do texto (UTF-16LE, como no OBJ) de cada caixa da cena. O motor guarda
as falas espalhadas na memória (não só no OBJ): uma cópia estática tem sempre a MESMA fala no mesmo endereço; o buffer de
exibição troca de fala a cada avanço. Endereço com falas diferentes ao longo dos passos = buffer → a fala nele é a caixa
na tela (decidido no fim, com todos os passos; durante a execução, os endereços que já mudaram contam como buffer).
Avança com ○ e responde aos pedidos de Record (ícones SELECT) com direcional + □, como escolher_record.py.

Uso (via rodar_ppsspp.sh): --iso ISO [--cena _AKYO_0000A] [--max 420] [--lado left]
Saída: q/*.png (uma captura por passo, com a caixa detectada no nome), relatorio.json (sequência detectada, endereços).
"""
import argparse
import collections
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE.parent))
from ppsspp_api import PPSSPP, rgba_to_png  # noqa: E402
from inicializacao import iniciar_novo_jogo  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
import teste_cena as tc  # noqa: E402
from escolher_record import laranja  # noqa: E402

PARADA = "＿¶｛｝\n\r「」"


def sonda(texto, n=8):
    """Primeiro trecho contínuo (sem quebra/código) do corpo da fala, até n caracteres; None se curto demais."""
    _spk, corpo = osc.split_speaker(texto)
    atual = ""
    for c in corpo:
        if c in PARADA:
            if len(atual) >= 4:
                break
            atual = ""
            continue
        atual += c
        if len(atual) >= n:
            break
    return atual.encode("utf-16-le") if len(atual) >= 4 else None


def achar(ram, pat):
    out, i = [], ram.find(pat)
    while i >= 0:
        if i % 2 == 0:
            out.append(i)
        i = ram.find(pat, i + 2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--cena", default="_AKYO_0000A")
    ap.add_argument("--max", type=float, default=420)
    ap.add_argument("--lado", default="left")
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "q").mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    boxes = tc.scene_boxes(rd, a.cena)
    sondas = {k: sonda(t) for k, (_i, t) in enumerate(boxes)}
    cont = collections.Counter(s for s in sondas.values() if s)
    unicas = {k: s for k, s in sondas.items() if s and cont[s] == 1}
    p = PPSSPP(a.porta)
    r = tc.Runner(p, out)
    rep = {"iso": a.iso, "cena": a.cena, "caixas": len(boxes), "sondas_unicas": len(unicas), "passos": [], "escolhas": 0}
    rep["inicializacao"] = iniciar_novo_jogo(p, out, r.events, boxes[0][1])
    t0 = time.time()
    historico = collections.defaultdict(set)
    while time.time() - t0 < a.max:
        fb, _ok = r.wait_stable(timeout=8)
        if laranja(fb, 20, 10, 80, 60) >= 200 and laranja(fb, 400, 10, 460, 60) >= 200:
            time.sleep(1.5)
            p.press(a.lado, 4)
            time.sleep(0.8)
            p.press("square", 4)
            rep["escolhas"] += 1
            time.sleep(2.5)
            continue
        p.pause()
        try:
            ram = p.dump_ram(tc.RAM0, tc.RAMSZ)
        finally:
            p.resume()
        hits = {k: achar(ram, s) for k, s in unicas.items()}
        por_end = {}
        for k, ads in hits.items():
            for ad in ads:
                por_end[tc.RAM0 + ad] = k
        for ad, k in por_end.items():
            historico[ad].add(k)
        dinam = {ad: k for ad, k in por_end.items() if len(historico[ad]) > 1}
        ks = sorted(set(dinam.values()))
        t = round(time.time() - t0, 1)
        rep["passos"].append({"t": t, "por_endereco": {hex(ad): k for ad, k in por_end.items()}})
        (out / "q" / f"{t:07.1f}_k{'-'.join(map(str, ks[:4])) or 'x'}.png").write_bytes(rgba_to_png(fb))
        p.press("circle", 4)
        time.sleep(1.2)
    # buffers = endereços que mostraram mais de uma fala ao longo da execução; caixa atual de cada passo = fala neles
    buffers = {ad for ad, ks in historico.items() if len(ks) > 1}
    seq = []
    for p_ in rep["passos"]:
        ks = sorted({k for ad, k in p_["por_endereco"].items() if int(ad, 16) in buffers})
        p_["caixa_no_buffer"] = ks
        seq.append(ks)
        del p_["por_endereco"]
    unico = [s[0] for s in seq if len(s) == 1]
    rep["resumo"] = {
        "passos": len(seq), "com_uma_caixa": len(unico), "sem_caixa": sum(1 for s in seq if not s),
        "varias": sum(1 for s in seq if len(s) > 1),
        "regressoes": sum(1 for x, y in zip(unico, unico[1:]) if y < x),
        "ultima_caixa": unico[-1] if unico else None,
        "buffers": sorted(hex(b) for b in buffers)[:12], "n_buffers": len(buffers),
    }
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("resumo:", rep["resumo"], "escolhas:", rep["escolhas"])


if __name__ == "__main__":
    main()
