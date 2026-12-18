#!/usr/bin/env python3
"""T-8 (17/12/2026) — captura REAL de todas as páginas das Dicas no PPSSPP isolado (servidor_comandos.py já rodando).

Pré-condição: jogo reiniciado, save carregado (`carregar SLOT`) com a Lista O.R.E. completa. O roteiro abre a lista (L), entra no
No. 01 (○) e percorre: página seguinte da mesma entrada = direcional →; entrada seguinte = R. Nº de páginas por entrada = levantamento
de 16/12 (revisao_diagnostico_16dez). Captura software 1× (shot da API) com o nome <ROTULO>_D<d>_No<NN>_p<k>.
Captura ESTÁVEL (17/12, depois de capturas parciais na 1ª rodada: a página revela o texto aos poucos e a velocidade varia): depois de
navegar, repete a captura a cada 0,8 s até duas seguidas coincidirem na área da página (x 40–440, y 30–243; tolerância de 40 px para o
piscar do personagem do fundo), no máximo 10 vezes; senão registra INSTAVEL.
Uso: [T8_ESPERA=s] t8_capturar_dicas_17dez.py <sessão> <disco> <ROTULO> [NO_INICIAL NO_FINAL]
"""
import csv
import json
import subprocess
import numpy as np
from PIL import Image
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
import os
ESPERA = os.environ.get("T8_ESPERA")  # segundos extras parado em cada página (só para a gravação em OpenGL 2×)
NOS = {int(x) for x in os.environ.get("T8_NOS", "").split(",") if x}  # opcional: só estas entradas (ex. "6,8,18,46,64")
LEV = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez/LEVANTAMENTO_TITULOS_DICAS_D1_D2.tsv"


def cmd(s, *cs):
    r = subprocess.run([sys.executable, str(ROOT / "ferramentas/ppsspp/cmd.py"), str(s), *cs, "--prazo", "600"],
                       capture_output=True, text=True, timeout=900)
    ruins = [ln for ln in r.stdout.splitlines() if not ln.startswith("OK")]
    if ruins:
        raise SystemExit("falha: " + " | ".join(ruins)[:400])


def estavel(s, nome):
    cap = s / "capturas"
    def area(n):
        return np.asarray(Image.open(cap / f"{n}_a.png").convert("RGB"), dtype=np.int16)[30:244, 40:440]
    cmd(s, "shot " + nome)
    for k in range(10):
        cmd(s, "wait 0.8", "shot _chk")
        dif = int((np.abs(area(nome) - area("_chk")).max(axis=2) > 24).sum())
        (cap / "_chk_a.png").replace(cap / f"{nome}_a.png")
        (cap / "_chk_b.png").replace(cap / f"{nome}_b.png")
        if dif <= 40:
            return k + 1
    return "INSTAVEL"


def main():
    s, d, rot = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    ent = [r for r in csv.DictReader(open(LEV, encoding="utf-8"), delimiter="\t") if r["disco"] == d]
    ent.sort(key=lambda r: int(r["no"]))
    ini, fim = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1, 999)
    cmd(s, "press ltrigger 4", "wait 3", "press circle 4", "wait 2.5")
    feitas = []
    for k, e in enumerate(ent):
        no, n = int(e["no"]), int(e["n_paginas"])
        if k:
            cmd(s, "press rtrigger 4", "wait 2.2")
        if not ini <= no <= fim or (NOS and no not in NOS):
            continue
        nomes = [f"{rot}_D{d}_No{no:02d}_p{p}" for p in range(1, n + 1)]
        for j, nm in enumerate(nomes):
            if j:
                cmd(s, "press right 4", "wait 2.2")
            if ESPERA:                       # OpenGL 2× (vídeo): a captura da API sai preta; espera fixa para o quadro do vídeo
                cmd(s, f"wait {ESPERA}")
            feitas.append([nm, estavel(s, nm)])
    (s / f"capturas_{rot}_D{d}.json").write_text(json.dumps(feitas, indent=0), encoding="utf-8")
    print(json.dumps({"disco": d, "rotulo": rot, "paginas": len(feitas)}))


if __name__ == "__main__":
    main()
