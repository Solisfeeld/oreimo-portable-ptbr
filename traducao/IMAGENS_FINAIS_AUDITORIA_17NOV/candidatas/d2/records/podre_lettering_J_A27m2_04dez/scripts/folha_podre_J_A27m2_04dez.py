#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — A27m2 (A27m + topo do D e base do O do Paint do Mike). Só leitura; EXPERIMENTAL.
  Am2_1  topo do D e base do O antes/depois (24×), com a referência pintada
  Am2_2  contexto 10× (P, O, D) e ícone 3×/6×/1× + SIMULAÇÕES de pequeno e cut-in + mapa do que mudou
  build/venv/bin/python folha_podre_J_A27m2_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma usada em podre_lettering_J_A27m2_04dez.py)"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, cel, folha  # noqa: E402
from folha_podre_derivados_K3_2_03dez import quatro, mapa_dif  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_A27m2_04dez")); FD = D / "folhas"
DM = C / "podre_lettering_J_A27m_04dez"; ANT = DM / "A27m/ORN149_ornament_J_A27m.png"; NOVO = D / "A27m2/ORN149_ornament_J_A27m2.png"
CX_D, CX_O, CX = (86, 11, 100, 21), (65, 37, 83, 47), (44, 4, 104, 50)


def main():
    FD.mkdir(exist_ok=False)
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8"))["variante"]
    r = np.load(D / "A27m2/referencia_Mike_1x_rgb_sobre_preto.npy"); RM = np.dstack([np.nan_to_num(r, nan=70.0), np.full((128, 128), 255.0)])
    nota = ["A27m2 = A27m com 4 px trocados, exatamente os que o Mike repintou: 1 no topo do D e 3 na base do O. Todo o resto: A27m byte a byte.",
            "EXPERIMENTAL: nada formalizado; PPSSPP não testado. A referência é uma captura sobre preto (sem transparência)."]
    det = [f"({p['px'][0]}, {p['px'][1]}) {p['onde']}: {p['A27m']} → {p['A27m2']}" for p in med["retoque_Mike"]]
    cols = ["antes (A27m)", "referência pintada (Mike)", "depois (A27m2)"]
    folha(cols, [("topo do D\n24× preto", [cel(ANT, 24, CX_D, fundo=(0, 0, 0)), cel(RM, 24, CX_D), cel(NOVO, 24, CX_D, fundo=(0, 0, 0))]),
                 ("base do O\n24× preto", [cel(ANT, 24, CX_O, fundo=(0, 0, 0)), cel(RM, 24, CX_O), cel(NOVO, 24, CX_O, fundo=(0, 0, 0))]),
                 ("base do O\n24× xadrez", [cel(ANT, 24, CX_O), cel(RM, 24, CX_O), cel(NOVO, 24, CX_O)])],
          "ORN149 PODRE — topo do D e base do O, antes/depois", FD / "Am2_1_D_topo_O_base_24x.png", nota + ["Px (linha, coluna) RGBA:"] + det)
    vazio = lambda w, h: Image.new("RGB", (w, h), (70, 70, 70))
    im, n = mapa_dif(NOVO, ANT, 3)
    folha(cols, [("contexto 10× preto", [cel(ANT, 10, CX, fundo=(0, 0, 0)), cel(RM, 10, CX), cel(NOVO, 10, CX, fundo=(0, 0, 0))]),
                 ("ícone 3× xadrez", [cel(ANT, 3), cel(RM, 3), cel(NOVO, 3)]),
                 ("1× (4 fundos)", [quatro(ANT, 1), vazio(530, 128), quatro(NOVO, 1)]),
                 ("pequeno 4×\n(simulação)", [cel(DM / "A27m/SIMULACAO_pequeno_64x48_J_A27m_nao_e_derivado.png", 4), vazio(256, 192),
                                              cel(D / "A27m2/SIMULACAO_pequeno_64x48_J_A27m2_nao_e_derivado.png", 4)]),
                 ("cut-in 3×\n(simulação)", [cel(DM / "A27m/SIMULACAO_cutin_pegou_limpo_J_A27m_nao_e_derivado.png", 3), vazio(384, 384),
                                             cel(D / "A27m2/SIMULACAO_cutin_pegou_limpo_J_A27m2_nao_e_derivado.png", 3)]),
                 (f"px ≠ A27m: {n}\n(3×)", [vazio(384, 384), vazio(384, 384), im])],
          "ORN149 PODRE — A27m2: contexto, ícone, pequeno e cut-in", FD / "Am2_2_contexto_icone.png",
          nota + ["Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (não são derivados). Cinza na referência = fora do recorte."])


if __name__ == "__main__":
    main()
