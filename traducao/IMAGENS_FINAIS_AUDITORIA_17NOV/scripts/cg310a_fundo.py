#!/usr/bin/env python3
"""CG310A — fundo v2 da faixa inferior (20/11). Nada é integrado; o v1 fica preservado.
Defeito do v1: nas linhas 246–250, x 389–399, o detector do texto JP marcou como "texto" pixels que são ARTE (a borda escura da perna e
o topo do vão claro entre as pernas, atenuados pela faixa) por estarem colados ao "w" — e o v1 os pintou com a cor lisa da linha.
Prova: o texto JP e a sombra terminam na linha 245 (pixels 89 da sombra do "w"); o EN, com o texto em outra posição, mostra o MESMO
desenho nessas linhas; as linhas 247–248 (já abaixo de qualquer sombra) continuam o padrão da 246.
Correção:
  1. EXATO — linhas 246–250, x 386–401: pixels do JP original restaurados (não há texto nessas linhas);
  2. INFERIDO — linhas 243–245 (sob as letras), só nas colunas em que a linha 246 difere da cor lisa da faixa: diferença da linha 246
     em relação à cor da própria linha, continuada para cima (cor = cor da linha + diferença), cor mais próxima já existente na textura.
     Sem amostras visíveis nessas linhas: registrado como inferido, não exato.
  build/venv/bin/python cg310a_fundo.py
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

N = "CG310A"; X0, X1 = 386, 402


def main():
    a = C.jp(N); v1 = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int); out = v1.copy()
    exatos = []
    for y in range(246, 251):
        for x in range(X0, X1):
            if (out[y, x] != a[y, x]).any():
                exatos.append(dict(x=x, y=y, v1=[int(v) for v in out[y, x]], restaurado=[int(v) for v in a[y, x]])); out[y, x] = a[y, x]
    # cor lisa de cada linha = pixel fora da zona (x 380); diferença da linha 246 continuada para cima
    pal = np.unique(a.reshape(-1, 4), axis=0); inferidos = []
    d246 = a[246, X0:X1, :3].astype(int) - a[246, 380, :3].astype(int)
    for y in (245, 244, 243):
        for k, x in enumerate(range(X0, X1)):
            if np.abs(d246[k]).max() == 0:
                continue
            alvo = np.r_[v1[y, 380, :3] + d246[k], 255]; novo = pal[int(np.abs(pal - alvo).max(1).argmin())]
            inferidos.append(dict(x=x, y=y, v1=[int(v) for v in out[y, x]], inferido=[int(v) for v in novo])); out[y, x] = novo
    p = C.SAI / f"{N}_fundo_limpo_v2.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    zona = np.zeros(a.shape[:2], bool); zona[243:251, X0:X1] = True
    info = dict(exatos_restaurados_do_JP=exatos, inferidos=inferidos, n_exatos=len(exatos), n_inferidos=len(inferidos),
                fora_da_zona_igual_ao_v1=bool((out[~zona] == v1[~zona]).all()), alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()),
                cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), md5=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_fundo_v2.json", "w"), indent=1, ensure_ascii=False)
    print({k: v for k, v in info.items() if k not in ("exatos_restaurados_do_JP", "inferidos")})
    print("inferidos:", [(d["x"], d["y"], d["inferido"][:3]) for d in inferidos])


if __name__ == "__main__":
    main()
