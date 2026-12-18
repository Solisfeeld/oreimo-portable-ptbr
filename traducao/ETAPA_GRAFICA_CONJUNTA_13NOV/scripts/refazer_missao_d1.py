#!/usr/bin/env python3
"""Etapa gráfica (lote 8): letreiros de missão do DISCO 1 (bd_mstart / bd_mclear / bd_mlost / bd_mcomp, 256×88) —
SÓ a formatação (pedido do Mike, 15/11). Cópia isolada; a ISO de entrega do Disco 1 não é tocada.

  build/venv/bin/python refazer_missao_d1.py PASTA_SAIDA [--tam-missao 44] [--tam-baixo 33] [--margem 11]

O estilo do Disco 1 fica como está: as letras, o brilho e a paleta saem das MESMAS funções do gerador aprovado
(imagens_texto.tinta_linha, halo_jp, na_paleta_jp) — fonte Anton, branco, brilho com a curva e o degradê do JP de
cada faixa. Nada da tipografia ou dos efeitos do Disco 2 é usado aqui.
Muda só a composição (antes: duas linhas no mesmo corpo 38, centradas):
  * "Missão" maior (corpo --tam-missao), idêntica nos 4 letreiros;
  * palavra de baixo menor (corpo --tam-baixo), o mesmo corpo nas 4 ("Iniciada!", "Cumprida!", "Fracassada!",
    "Completa!"), sem escala horizontal;
  * a TINTA das duas linhas começa na mesma coluna (--margem; no JP do Disco 1 a tinta começa em x 9–12) nos 4;
    as pontas direitas variam;
  * vertical: a tinta de "Missão" começa na linha em que começava (y 5) e a descendente do "p" termina onde
    terminava (y 82); as mesmas linhas de base nos 4 letreiros.
"""
import argparse
import contextlib
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
TEXTOS = (("bd_mstart.gim", "Iniciada!"), ("bd_mclear.gim", "Cumprida!"), ("bd_mlost.gim", "Fracassada!"), ("bd_mcomp.gim", "Completa!"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--tam-missao", type=float, default=44); ap.add_argument("--tam-baixo", type=float, default=33)
    ap.add_argument("--margem", type=int, default=11); ap.add_argument("--topo", type=int, default=5); ap.add_argument("--fim", type=int, default=82)
    a = ap.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        import imagens_texto as it
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    W, H = 256, 88

    def tinta(tam, texto, base):
        m = it.tinta_linha((W, H + 60), "anton", tam, texto, base + 30, x=20)       # folga vertical para medir
        return m

    def caixa(m):
        ys, xs = np.where(m > 127)
        return xs.min(), ys.min() - 30, xs.max(), ys.max() - 30
    # linhas de base comuns: "Missão" com a tinta começando em --topo; embaixo, a palavra com descendente mais funda
    # ("Cumprida!"/"Completa!") terminando em --fim
    c1 = caixa(tinta(a.tam_missao, "Missão", 60))
    base1 = 60 + (a.topo - c1[1])
    fundo = max(caixa(tinta(a.tam_baixo, t, 60))[3] for _, t in TEXTOS)
    base2 = 60 + (a.fim - fundo)
    for nome, palavra in TEXTOS:
        jp = np.array(it.jp(nome))
        linhas = []
        for tam, texto, base in ((a.tam_missao, "Missão", base1), (a.tam_baixo, palavra, base2)):
            m = it.tinta_linha((W, H), "anton", tam, texto, base, x=20)
            xs = np.where((m > 127).any(0))[0]
            linhas.append(np.roll(m, a.margem - xs.min(), 1))
        alfa = np.maximum(*linhas)
        camada = np.zeros((H, W, 4), np.uint8)
        camada[..., :3] = 255
        camada[..., 3] = alfa
        xs = np.where((alfa > 127).any(0))[0]
        im = it.na_paleta_jp(nome, it.halo_jp(Image.fromarray(camada, "RGBA"), jp, xs.min(), xs.max()))
        arq = f"d1_{nome[:-4]}_v1.png"
        im.save(sai / arq)
        b = [(np.where(l > 127)) for l in linhas]
        f = lambda q: f"x {q[1].min()}–{q[1].max()} y {q[0].min()}–{q[0].max()} ({q[1].max() - q[1].min() + 1}×{q[0].max() - q[0].min() + 1})"
        vis = np.array(im)[..., 3] > 8
        vy, vx = np.where(vis)
        print(f"{arq} | Missão {f(b[0])} | {palavra} {f(b[1])} | brilho x {vx.min()}–{vx.max()} y {vy.min()}–{vy.max()} | bases {base1}/{base2} | cores {len(np.unique(np.array(im).reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
