#!/usr/bin/env python3
"""Etapa gráfica (13/11): fecha o entalhe da silhueta da explosão nos carimbos s2_t001/002/005/006 (Discos 1 e 2).

  build/venv/bin/python fechar_entalhe_carimbo.py <entrada.png> <saida.png>

Defeito (apontado pelo Mike em 13/11): no JP, a etiqueta 「京介」 cobria o alto da explosão entre o 京 e a ponta superior
(x 47–72, y 9–21). Ao trocar por "Kyousuke", o 介 foi apagado e ficou um entalhe transparente: o topo das letras "you"
encosta no fundo, com o contorno serrilhado, e a ponta parece um triângulo solto.
Correção: a borda da explosão passa a ser a reta do topo do "K" (46,20) à base esquerda da ponta (72,17). Os pixels abaixo
dessa reta (até y 22) que não eram opacos recebem a cor do degradê da borda da própria ponta, à mesma distância da borda
(linha de referência y = 18, a partir de x = 72); a tinta semitransparente das letras é composta por cima (alfa da letra);
tudo vai à cor mais próxima da paleta da própria imagem. Nenhum pixel fora da faixa x 46–73, y 15–22 muda.
"""
import sys

import numpy as np
from PIL import Image

X0, Y0, X1, Y1 = 46, 20, 72, 17          # reta da nova borda
YMAX = 22


def main(ent, sai):
    p = np.array(Image.open(ent).convert("RGBA")).astype(float)
    out = p.copy()
    ref = [p[18, 72 + d] for d in range(0, 8)]          # degradê da borda da ponta (de fora para dentro)
    m = np.zeros(p.shape[:2], bool)
    for x in range(X0, X1 + 1):
        yb = Y0 + (Y1 - Y0) * (x - X0) / (X1 - X0)
        for y in range(int(np.floor(yb)), YMAX + 1):
            if p[y, x, 3] >= 255:
                continue
            d = min(7, max(0, int(round(y - yb))))
            burst = ref[d].copy()
            cobertura = np.clip(yb + 1 - y, 0, 1) if y < yb + 1 else 0     # borda: pixel parcialmente fora da reta
            a_b = 255 * (1 - cobertura) if y < yb + 1 else 255
            a_l = p[y, x, 3] / 255                                          # letra/contorno já existente por cima
            rgb = p[y, x, :3] * a_l + burst[:3] * (1 - a_l)
            alfa = max(p[y, x, 3], a_b)
            out[y, x, :3], out[y, x, 3] = rgb, alfa
            m[y, x] = True
    o = out.round().astype(np.uint8)
    orig = p.astype(np.uint8)
    pal = np.unique(orig[~m].reshape(-1, 4), axis=0).astype(int)
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    o[m] = pal[((pre(o[m].astype(float))[:, None] - pre(pal.astype(float))[None]) ** 2).sum(2).argmin(1)]
    Image.fromarray(o, "RGBA").save(sai)
    fora = int(((o != orig).any(2) & ~m).sum())
    print(f"{ent.split('/')[-1]} -> {sai.split('/')[-1]}: {int(m.sum())} px preenchidos; alterados fora da faixa: {fora}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
