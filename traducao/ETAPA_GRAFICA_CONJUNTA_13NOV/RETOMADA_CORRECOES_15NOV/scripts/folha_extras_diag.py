#!/usr/bin/env python3
"""Retomada 16/11 — folhas do diagnóstico do menu Extras (capturas reais do PPSSPP, perfil descartável):
  E1a: Disco 1, 1× — cada opção selecionada: JP original (X1) × PT atual v4 (R15d);
  E1b: Disco 1, legendas ampliadas 4× (opção selecionada) JP × PT;
  E2a: Disco 2, 1× — cada opção selecionada: JP (X2) × PT atual v4 (R15b) × candidata v5 (X3);
  E2b: Disco 2, legendas ampliadas 4× JP × v4 × v5 (TROCA-ROUPA/QUEBRA-BLOCOS selecionado e o menu inteiro)."""
import sys
from pathlib import Path
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402

D1 = {"JP original": [X / (f"X1b_extras_d1_jp/sel_{i}.png" if i == 3 else f"X1_extras_d1_jp/sel_{i}.png") for i in range(5)],   # X1 perdeu o quadro 3, X1b o 4
      "PT atual (v4)": [X / f"R15d_extras_d1_v4/sel_{i}.png" for i in range(5)]}
d2 = lambda r: [X / r / "sh/007_extras_sel_0_volta.png"] + [X / r / f"sh/{i + 1:03d}_extras_sel_{i}.png" for i in range(1, 6)]
D2 = {"JP": d2("X2_extras_d2_jp"), "PT atual v4": d2("R15b_extras_d2_v4"), "candidata v5": d2("X3b_extras_d2_v5")}
NOMES1 = ["ÁLBUM", "MÚSICAS", "CENAS", "FLUXOGRAMA", "LISTA O.R.E."]
NOMES2 = ["TROCA-ROUPA", "ÁLBUM", "MÚSICAS", "CENAS", "FLUXOGRAMA", "LISTA O.R.E."]
CORTE1 = (92, 160, 392, 238)
CORTE2 = (62, 165, 420, 236)


def abre(p): return Image.open(p).convert("RGB")


def main():
    for nome, D, nomes, corte, rot in (("E1a_Extras_D1_nativo.png", D1, NOMES1, CORTE1, "Disco 1"),
                                       ("E2a_Extras_D2_nativo.png", D2, NOMES2, CORTE2, "Disco 2")):
        if not all(p.exists() for v in D.values() for p in v):
            print("faltam capturas para", nome); continue
        w, h = corte[2] - corte[0], corte[3] - corte[1]
        cel = []
        for i, n in enumerate(nomes):
            for ver, ps in D.items():
                cel.append((f"{ver} · {n}", abre(ps[i]).crop(corte)))
        folha(nome, f"Extras {rot} — opções selecionadas, 1× (PPSSPP)",
              "Colunas: " + " · ".join(D.keys()), cel, w, h, ncol=len(D))
    # ampliadas: faixa das legendas
    for nome, D, nomes, corte, rot, sel in (("E1b_Extras_D1_legendas_4x.png", D1, NOMES1, CORTE1, "Disco 1", [0, 3]),
                                            ("E2b_Extras_D2_legendas_4x.png", D2, NOMES2, CORTE2, "Disco 2", [0, 4])):
        if not all(p.exists() for v in D.values() for p in v):
            continue
        y0 = corte[1] + (44 if rot == "Disco 1" else 40)
        cel = []
        for i in sel:
            for ver, ps in D.items():
                im = abre(ps[i]).crop((corte[0], y0, corte[2], corte[3]))
                cel.append((f"{ver} · {nomes[i]} selecionado (4×)", im.resize((im.width * 4, im.height * 4), Image.NEAREST)))
        folha(nome, f"Extras {rot} — legendas ampliadas 4×", "",
              cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=1)
    print("ok")


if __name__ == "__main__":
    main()
