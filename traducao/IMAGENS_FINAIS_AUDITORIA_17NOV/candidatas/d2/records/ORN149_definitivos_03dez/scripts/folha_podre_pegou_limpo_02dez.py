#!/usr/bin/env python3
"""Folhas (02/12): ORN149 — "Pegou!" limpo (podre_pegou_limpo_02dez) e pequeno experimental (podre_pequeno_refino_02dez). Só leitura.
  E  "Pegou!" isolado: anterior (estimado px a px) × limpo, sobre xadrez/branco/preto; pontos apontados pelo Mike em 24×
  F  cut-in: JP × EN × definitivo anterior × limpo (1×/3×/6×, detalhes 12×) + mapa anterior × limpo
  G  pequeno: JP × EN × atual × candidata refino (× redução linear total, descartada) em 1×/3×/6×/14× + mapa atual × refino
  build/venv/bin/python folha_podre_pegou_limpo_02dez.py"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, mapa, rgba  # noqa: E402

O = C / "podre_derivados_definitivos_02dez"; N = C / "podre_pegou_limpo_02dez"; PQ = C / "podre_pequeno_refino_02dez"
S = IF / "folhas"


def main():
    pa, pn = O / "pegou_isolado.png", N / "pegou_isolado.png"
    fundos = (("xadrez", "xadrez"), ("branco", (255, 255, 255)), ("preto", (0, 0, 0)))
    cols = [f"{q} — {f}" for f, _ in fundos for q in ("anterior", "LIMPO")]
    linha = lambda rot, e, cx=None: (rot, [cel(p, e, cx, fundo=fd) for _, fd in fundos for p in (pa, pn)])
    lin = [linha("3× inteiro", 3), linha("6× faixa do Pegou", 6, (0, 72, 128, 128)),
           linha("24× pé do P\n(y 119, x 6)", 24, (0, 108, 16, 124)), linha("24× acima do g e o", 24, (40, 76, 72, 92)),
           linha("24× lateral direita\ndo bojo do P", 24, (22, 76, 40, 100)), linha("24× sombra inferior\ndo e", 24, (26, 112, 52, 128)),
           linha("24× u ! (contorno,\nsombra, fenda)", 24, (92, 88, 128, 128))]
    folha(cols, lin, "ORN149 — 'Pegou!' isolado: anterior (estimado sobre o fundo antigo) × LIMPO (compositor do disco)",
          S / "ORN149_PODRE_pegou_limpo_E_isolado_02dez.png",
          ["LIMPO: opacos = bytes do cut aprovado; contorno parcial + sombra = _compor_get_d2 com os parâmetros exatos (desloc. 2,2; σ 0,4; 0,512; cor 129,127,126);",
           "fenda do u e olho do e = mediana dos 56 cut-ins do D2, tom neutralizado. Camada: 1 componente, 0 px rosados, tom R−GB entre 0 e 2,4."])
    ref = lambda lg: {"o": B / f"{lg}/image_ornament__ORN149.gim.png", "m": B / f"{lg}/image_main__ORN149.gim.png",
                      "c": B / f"{lg}/image_cutin__CUT_ORN149.gim.png"}
    ca, cn = O / "CUT_ORN149.png", N / "CUT_ORN149.png"
    cs = [ref("jp")["c"], ref("en")["c"], ca, cn]
    lin = [(f"cut-in {e}×", [cel(p, e) for p in cs]) for e in (1, 3, 6)]
    for rot, cx in (("12× P e g", (0, 76, 64, 128)), ("12× o u !", (64, 76, 128, 128))):
        lin.append((rot, [cel(p, 12, cx) for p in cs]))
    lin.append(("mapa anterior × limpo\n(ganho 4) 3× e 12×", [cel(mapa(rgba(ca), rgba(cn)), 3), cel(mapa(rgba(ca), rgba(cn)), 12, (0, 76, 64, 128)),
                                                            cel(mapa(rgba(ca), rgba(cn)), 12, (64, 76, 128, 128)), cel(np.zeros((1, 1, 4)), 1)]))
    folha(["JP", "EN", "PT definitivo anterior", "PT com Pegou LIMPO"], lin, "ORN149 — cut-in: JP × EN × anterior × Pegou limpo",
          S / "ORN149_PODRE_pegou_limpo_F_cutin_02dez.png",
          ["Ícone e PODRE idênticos (matriz byte a byte). Muda só a camada do 'Pegou!' nos px parciais (contorno, sombra, fendas)."])
    ms = [ref("jp")["m"], ref("en")["m"], O / "ORN149_main.png", PQ / "ORN149_main_refino.png", PQ / "ORN149_main_linear.png"]
    lin = [(f"pequeno {e}×", [cel(p, e) for p in ms]) for e in (1, 3, 6)]
    lin.append(("14× letras", [cel(p, 14, (22, 2, 48, 30)) for p in ms]))
    at, rf = rgba(ms[2]), rgba(ms[3])
    lin.append(("mapa atual × refino\n6× e 14×", [cel(mapa(at, rf), 6), cel(mapa(at, rf), 14, (22, 2, 48, 30)),
                                                 cel(np.zeros((1, 1, 4)), 1), cel(np.zeros((1, 1, 4)), 1), cel(np.zeros((1, 1, 4)), 1)]))
    folha(["JP", "EN (retocado)", "PT atual", "PT refino (CANDIDATA)", "PT redução linear total (descartada)"], lin,
          "ORN149 — pequeno 64×48: atual × candidata com refino localizado (miolo das letras)", S / "ORN149_PODRE_pequeno_refino_G_02dez.png",
          ["O pequeno EN = redução bicúbica em luz linear (erro 6,4 × 10,6 da sRGB). Candidata: esse acabamento só no miolo dos traços (cobertura ≥ 0,65, 113 px);",
           "contraformas, bordas, caveira, personagem e enquadramento iguais ao atual. A redução linear total fecha o O e o D e engrossa: descartada."])


if __name__ == "__main__":
    main()
