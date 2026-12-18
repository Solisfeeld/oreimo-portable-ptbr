"""Disco 2: testa a "Conexão de dados" do título (lê os saves do Disco 1, NPJH50568, no cartão ISOLADO do projeto).

Só roda sobre o memory stick isolado (build/ppsspp/...); faça backup antes (build/checkpoints/SAVEDATA_backup_*).
Sequência: título → ↓ --descer vezes → ○ → (opção --opcao: 0 = Disc 1) → ○ nas confirmações, capturando cada tela.
Uso (via rodar_ppsspp.sh): [--descer 5] [--opcao 0] [--confirmacoes 6]. Saída: passos/NN_*.png, relatorio.json.
"""
import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import chegar_ao_titulo  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--descer", type=int, default=0)
    ap.add_argument("--teclas", default="left", help="teclas para chegar a データ連動 a partir de はじめから (ex.: left)")
    ap.add_argument("--opcao", type=int, default=0)
    ap.add_argument("--tecla-opcao", default="left", help="tecla para ir de Voltar até a opção (Disc 1 = 2× left)")
    ap.add_argument("--confirmacoes", type=int, default=6)
    a = ap.parse_args()
    out = Path(a.saida)
    (out / "passos").mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log = []
    rep = {"titulo": chegar_ao_titulo(p, out, log)}
    n = [0]

    def cap(nome, espera=1.2):
        time.sleep(espera)
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / "passos" / f"{n[0]:02d}_{nome}.png").write_bytes(rgba_to_png(fb))
        n[0] += 1

    time.sleep(3)
    cap("titulo")
    for i in range(a.descer):
        p.press("down", 4)
        cap(f"baixo{i + 1}", 0.8)
    for i, k in enumerate(x for x in a.teclas.split(",") if x):
        p.press(k, 4)
        cap(f"tecla{i + 1}_{k}", 0.8)
    p.press("circle", 4)
    cap("menu_conexao", 2.0)
    for i in range(a.opcao):
        p.press(a.tecla_opcao, 4)
        cap(f"opcao_{a.tecla_opcao}{i + 1}", 0.8)
    for i in range(a.confirmacoes):
        p.press("circle", 4)
        cap(f"confirma{i + 1}", 3.0)
    for i in range(6):
        cap(f"depois{i + 1}", 2.0)
    rep["capturas"] = n[0]
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("título:", rep["titulo"], "capturas:", n[0])


if __name__ == "__main__":
    main()
