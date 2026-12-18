#!/usr/bin/env python3
"""Atlas de glifos do EN do Disco 2 (image_block/title/bd_thelp01.gim) — 20/11.
Para cada caractere do texto inglês escolhe o exemplar mais isolado (mais colunas de fundo puro dos dois lados) e guarda os
pixels RGBA EXATOS (só os ≠ fundo (0,0,0,191)) num recorte relativo à linha de base: linhas base−12 … base+4, colunas da
letra (segmento de tinta) ± 1 coluna quando a vizinha não a ocupa. Também guarda o "núcleo" (colunas com lum > 90) usado para o
espaçamento. Saída: candidatas/_testes_BLOCO/atlas_en.npz + atlas_en.json
  build/venv/bin/python bloco_atlas_en.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import glifos_bd_thelp01 as G  # noqa: E402

T = G.T
FUNDO = np.array([0, 0, 0, 191])
CIMA, BAIXO = 12, 4                         # linhas acima / abaixo da linha de base (base = última linha do corpo)


def main():
    en = np.array(Image.open(T / "D2_EN.png").convert("RGBA")).astype(int)
    lum = en[..., :3].mean(-1) * en[..., 3] / 255
    m = json.load(open(T / "auditoria_bd_thelp01.json"))["campos"]["D2_EN"]
    cand = {}
    for r in m:
        g, ns, nc = G.glifos(lum, r["caixa"], r["texto"])
        if g is None:
            continue
        base = r["base"]
        for k, x in enumerate(g):
            a, b = x["x"]
            esq = g[k - 1]["x"][1] if k else a - 10
            dir_ = g[k + 1]["x"][0] if k + 1 < len(g) else b + 10
            folga = min(a - esq - 1, dir_ - b - 1)
            x0 = a - 1 if a - 1 > esq else a; x1 = b + 1 if b + 1 < dir_ else b
            patch = en[base - CIMA:base + BAIXO + 1, x0:x1 + 1].copy()
            fundo = (patch == FUNDO).all(-1)
            # sem pixels de outra letra: nas colunas extras, só mantém o que encosta na letra
            cand.setdefault(x["c"], []).append(dict(folga=folga, x0=x0, a=a, b=b, base=base, patch=patch, fundo=fundo, campo=r["texto"],
                                                    limiar=x["limiar_separacao"]))
    atlas = {}; info = {}
    for c, L in cand.items():
        melhor = max(L, key=lambda d: (d["limiar"] == 90, d["folga"]))
        atlas[c] = melhor["patch"]; info[c] = dict(campo=melhor["campo"], x=[melhor["x0"], melhor["x0"] + melhor["patch"].shape[1] - 1],
                                                   nucleo=[melhor["a"] - melhor["x0"], melhor["b"] - melhor["x0"]], base=melhor["base"],
                                                   folga=melhor["folga"], limiar=melhor["limiar"], ocorrencias=len(L))
    np.savez(T / "atlas_en.npz", **{f"c{ord(c)}": v for c, v in atlas.items()})
    json.dump(info, open(T / "atlas_en.json", "w"), indent=1, ensure_ascii=False)
    print("caracteres no atlas:", "".join(sorted(atlas)))
    return atlas, info


def ascii(p):
    L = p[..., :3].mean(-1) * p[..., 3] / 255
    return ["".join(" .:-=+*#%@"[min(9, int(v / 25.5))] for v in row) for row in L]


if __name__ == "__main__":
    atlas, info = main()
    for c in sys.argv[1:] or []:
        print(f"'{c}' de \"{info[c]['campo']}\" (núcleo col {info[c]['nucleo']}, folga {info[c]['folga']}):")
        for k, l in enumerate(ascii(atlas[c])):
            print(f"  {k - CIMA:+3d} {l}")
