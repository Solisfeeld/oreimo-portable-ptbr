#!/usr/bin/env python3
"""PRÉVIA (não promovida) — fl_info2 D2: corpo das letras de "Informações" +1 px para baixo, nos pixels da PT aprovada
(mesmo método do ICON0: em cada letra repete-se a linha mais baixa do corpo que é só haste; o que está abaixo dela, na
coluna da letra, desce 1 px — o til e a cedilha não mudam de desenho; largura, espaçamento e posição horizontal iguais).
Medido: base das letras PT em y 15 × base dos kanas JP em y 16. Saída: candidatas/_testes_FLINFO2/fl_info2_corpo_mais_1px.png
  build/venv/bin/python fl_info2_mais_1px.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent
BASE = OUT / "candidatas/d2/fl_info2.gim.gz.png"; SAI = OUT / "candidatas/_testes_FLINFO2"
Y0, Y1, X0, X1 = 4, 20, 5, 125                  # interior da faixa do título (dentro da moldura pontilhada; y 21 = linha pontilhada)


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    a = np.array(Image.open(BASE).convert("RGBA")).astype(int)
    fundo = a[30, 100, :3].astype(float)
    cov = np.clip((fundo[2] - a[..., 2]) / fundo[2], 0, 1); cov[:Y0] = 0; cov[Y1 + 1:] = 0; cov[:, :X0] = 0; cov[:, X1:] = 0
    tem = (cov >= 0.6).any(0); nuc = []; x = 0
    while x < 144:
        if tem[x]:
            x0 = x
            while x < 144 and tem[x]:
                x += 1
            nuc.append([x0, x - 1])
        else:
            x += 1
    letras = [(0 if i == 0 else (nuc[i - 1][1] + n0) // 2 + 1, X1 if i == len(nuc) - 1 else (n1 + nuc[i + 1][0]) // 2) for i, (n0, n1) in enumerate(nuc)]
    out = a.copy(); esc = []
    for x0, x1 in letras:
        x0 = max(x0, X0); seg = a[:, x0:x1 + 1]
        difs = {r: max(int(np.abs(seg[r] - seg[r + 1]).max()), int(np.abs(seg[r] - seg[r - 1]).max())) for r in range(10, 15)}
        iguais = [r for r, d in difs.items() if d <= 40]
        r = max(iguais) if iguais else min(difs, key=lambda rr: (difs[rr], -rr))
        novo = seg.copy(); novo[r + 1:Y1 + 1] = seg[r:Y1]
        out[:, x0:x1 + 1] = novo; esc.append(dict(colunas=[x0, x1], linha_repetida=r, dif=difs[r]))
    out = np.clip(out, 0, 255).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(SAI / "fl_info2_corpo_mais_1px.png")
    dif = (out != a.astype(np.uint8)).any(-1); ys, xs = np.where(dif)
    info = dict(letras=len(letras), escolhas=esc, px_diferentes=int(dif.sum()), linhas=[int(ys.min()), int(ys.max())], colunas=[int(xs.min()), int(xs.max())],
                fora_do_interior=int(dif[:Y0].sum() + dif[Y1 + 1:].sum() + dif[:, :X0].sum() + dif[:, X1:].sum()),
                cores=int(len(np.unique(out.reshape(-1, 4), axis=0))))
    json.dump(info, open(SAI / "medidas_corpo_mais_1px.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in info.items() if k != "escolhas"}), [(e["colunas"], e["linha_repetida"], e["dif"]) for e in esc])


if __name__ == "__main__":
    main()
