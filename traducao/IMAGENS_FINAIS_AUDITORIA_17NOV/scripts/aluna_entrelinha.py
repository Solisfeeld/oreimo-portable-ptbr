#!/usr/bin/env python3
"""TESTE (pedido do Mike, 18/11): marcas d'água dos ORN102/103 com vão de 1 px entre letras (escolhido) e a distância entre as
duas linhas (FUNDA/MENTAL, ENSINO/MÉDIO) reduzida em 2 px (variante A) e em 3 px (variante B). Nada é promovido: grava em
candidatas/d2/records/aluna_en/entrelinha/.
  * letras, tamanho e peso = teste "vão 1 px" (aluna_espacamento.py): o tamanho é limitado pela LARGURA (MENTAL com a margem
    aprovada de 2 px); aproximar as linhas não libera largura, então o tamanho só cresceria esticando — não muda;
  * distância entre as linhas (base da 1ª → topo da versal da 2ª) = a do teste 1 px − 2 / − 3 px (o vão até o acento de
    MÉDIO cai na mesma medida); bloco das duas linhas centrado no mesmo ponto; mesmas linhas nos dois cards;
  * opacidade, texto principal, spray e brilho = os aprovados.
  build/venv/bin/python aluna_entrelinha.py
"""
import json

import numpy as np
from PIL import Image

import aluna_en as M
import aluna_espacamento as A

N = M.SAI; L = N / "entrelinha"
GAP = 1.0
REDUCOES = {"A": 2.0, "B": 3.0}


def main():
    L.mkdir(exist_ok=True)
    val = json.load(open(N / "validacao_EN.json"))
    mh = val["103"]["marca_EN"]; centro_en = mh["topo"] + mh["versal_px"] / 2
    ref = json.load(open(N / "espacamento" / "medidas_espacamento.json"))["vao_1px"]
    cap = ref["versal_px"]
    # confere que o tamanho é limitado pela largura (o maior que cabe com 1 px de vão = o do teste)
    todas = A.PALAVRAS[102] + A.PALAVRAS[103]
    lim = 128 - 2 * A.MARGEM - 0.25
    largura_max = max(A.layout(t, cap, GAP)[1] for t in todas)
    a, t0, t1, x_pen, base = A.glifo("É", cap); ys = np.where(a.max(1) > 0)[0]
    acento = (base - int(round(cap * M.K)) - ys.min()) / M.K
    entre_1px = M.VAO_MARCA + acento                      # base da 1ª → topo da versal da 2ª, no teste 1 px
    D = {k: M.decompor(k) for k in (102, 103)}
    res = dict(teste_1px=dict(versal_px=cap, entre_linhas_px=round(entre_1px, 2), vao_ate_acento_px=M.VAO_MARCA,
                              largura_max_px=round(largura_max, 2), limite_largura_px=lim))
    for nome, red in REDUCOES.items():
        entre = entre_1px - red; vao_acento = M.VAO_MARCA - red
        bloco = cap + entre + cap
        y1 = centro_en - bloco / 2; y2 = y1 + cap + entre
        r = dict(reducao_px=red, versal_px=round(cap, 2), vao_letras_px=GAP, entre_linhas_px=round(entre, 2),
                 vao_ensino_ate_acento_px=round(vao_acento, 2), topos=[round(y1, 2), round(y2, 2)], ganho_tamanho="nenhum (limite = largura)")
        for k in (102, 103):
            mw = A.desenha(list(zip(A.PALAVRAS[k], (y1, y2))), cap, GAP)
            tc = np.load(N / f"camada_texto_{k}.npy"); d = D[k]; F = np.load(N / f"spray_EN{k}.npy")
            out = M.compor(d, F, val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255, mw, tc, val[str(k)]["brilho"], vazada=True)
            out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
            q = M.p8(out)
            Image.fromarray(q, "RGBA").save(L / f"ORN{k}_entrelinha_{nome}_menos{int(red)}px_ornament.png")
            np.save(L / f"camada_marca_{k}_{nome}.npy", mw)
            xs = np.where((mw > 0.004).any(0))[0]; yy = np.where((mw > 0.5).any(1))[0]
            r[str(k)] = dict(palavras={t: round(A.layout(t, cap, GAP)[1], 2) for t in A.PALAVRAS[k]},
                             margens=[int(xs.min()), int(127 - xs.max())], linhas_y=[int(yy.min()), int(yy.max())],
                             cores=int(len(np.unique(q.reshape(-1, 4), axis=0))))
        res[nome] = r
    json.dump(res, open(L / "medidas_entrelinha.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
