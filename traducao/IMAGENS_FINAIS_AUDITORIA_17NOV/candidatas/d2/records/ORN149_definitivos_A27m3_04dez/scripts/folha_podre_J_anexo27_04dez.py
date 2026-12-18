#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — J reposicionada pela referência do Mike (anexo 27). Só leitura; EXPERIMENTAL.
  Ja27_1  EN × J × REFERÊNCIA × A27 × A27b: ícone 3× (xadrez, como a referência) e 6×
  Ja27_2  junção do P com a cabeça/cabelo 12×
  Ja27_3  caveira × O × mão 12×
  Ja27_4  ícone 1× (4 fundos) + SIMULAÇÕES de pequeno e cut-in (não são derivados)
  Ja27_5  mapas de diferença × J e sobreposição com a referência
  Ja27_6  tabela
A referência é uma captura a 3× (origem (8, 7)); aparece na escala nativa (3×) ou ampliada a partir dela (6× = 2×, 12× = 4×).
  build/venv/bin/python folha_podre_J_anexo27_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma usada em podre_lettering_J_anexo27_04dez.py)"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, IF, cel, folha  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref, quatro, mapa_dif  # noqa: E402
from folha_podre_J_desce_04dez import tabela, f2  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_anexo27_04dez")); FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"; REFP = IF / "referencias_mike/ORN149_ref_J_posicao_anexo27_04dez.png"; OY, OX = 8, 7
VS = ("A27", "A27b")


def arq(v, k):
    if v == "J":
        return JD / {"o": "ORN149_ornament.png", "m": "ORN149_main.png", "c": "CUT_ORN149.png"}[k]
    return D / v / {"o": f"ORN149_ornament_J_{v}.png", "m": f"SIMULACAO_pequeno_64x48_J_{v}_nao_e_derivado.png",
                    "c": f"SIMULACAO_cutin_pegou_limpo_J_{v}_nao_e_derivado.png"}[k]


REF3 = np.array(Image.open(REFP).convert("RGB"))[OY:OY + 384, OX:OX + 384]


def ref_img(f, caixa=None):
    """referência a 3× ampliada por f (inteiro); caixa em coordenadas do ícone 1× (x0, y0, x1, y1)"""
    a = REF3 if caixa is None else REF3[caixa[1] * 3:caixa[3] * 3, caixa[0] * 3:caixa[2] * 3]
    a = np.kron(a, np.ones((f, f, 1), np.uint8)).astype(float)
    if f >= 4:
        a[::3 * f] *= 0.86; a[:, ::3 * f] *= 0.86
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def main():
    FD.mkdir(exist_ok=False)
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); mv = med["variantes"]
    rot = {"A27": "A27 (posição da referência)", "A27b": "A27b (caveira 1 px mais à esq.)"}
    cols = ["EN", "J (vigente)", "REFERÊNCIA (anexo 27)"] + [rot[v] for v in VS]
    js = [arq(v, "o") for v in ("J",) + VS]
    nota = ["A27: lettering da J transladado 3 px para baixo e 1 px para a direita (desenho, ângulo, tamanho, peso e espaçamento idênticos); caveira 1 px",
            "para baixo e 1 px para a esquerda — a posição medida na referência (2,90 / 0,94 px e 0,97 / −1,4 px, escala 1,00). EXPERIMENTAL: nada formalizado."]
    folha(cols, [("3× xadrez", [cel(ref("en", "o"), 3), cel(js[0], 3), ref_img(1)] + [cel(p, 3) for p in js[1:]]),
                 ("6× xadrez", [cel(ref("en", "o"), 6), cel(js[0], 6), ref_img(2)] + [cel(p, 6) for p in js[1:]])],
          "ORN149 PODRE — J reposicionada pela referência do Mike", FD / "Ja27_1_icone_3x_6x.png", nota)
    cx = (42, 0, 74, 56)
    folha(cols, [("junção P × cabeça\n12× xadrez\n(x 42–74, y 0–56)", [cel(ref("en", "o"), 12, cx), cel(js[0], 12, cx), ref_img(4, cx)] + [cel(p, 12, cx) for p in js[1:]]),
                 ("12× preto", [cel(ref("en", "o"), 12, cx, fundo=(0, 0, 0)), cel(js[0], 12, cx, fundo=(0, 0, 0)), ref_img(4, cx)] + [cel(p, 12, cx, fundo=(0, 0, 0)) for p in js[1:]])],
          "ORN149 PODRE — junção do P com a cabeça/cabelo (12×)", FD / "Ja27_2_juncao_P_12x.png",
          nota + ["A referência é uma captura suavizada (só posição). Conferir nas candidatas: borda vermelha contínua entre o P e o contorno; P inteiro."])
    cc = (56, 30, 100, 76)
    folha(cols, [("caveira × O × mão\n12× xadrez\n(x 56–100, y 30–76)", [cel(ref("en", "o"), 12, cc), cel(js[0], 12, cc), ref_img(4, cc)] + [cel(p, 12, cc) for p in js[1:]])],
          "ORN149 PODRE — caveira (12×)", FD / "Ja27_3_caveira_12x.png", nota)
    c4 = ["JP", "EN", "J (vigente)"] + [rot[v] for v in VS]
    t = lambda k: [ref("jp", k), ref("en", k)] + [arq(v, k) for v in ("J",) + VS]
    folha(c4, [("ícone 1× (4 fundos)", [quatro(p, 1) for p in t("o")]),
               ("pequeno 1× (4 fundos)", [quatro(p, 1) for p in t("m")]), ("pequeno 4× xadrez", [cel(p, 4) for p in t("m")]),
               ("cut-in 1× (4 fundos)", [quatro(p, 1) for p in t("c")]), ("cut-in 3× xadrez", [cel(p, 3) for p in t("c")])],
          "ORN149 PODRE — ícone 1× e SIMULAÇÕES de pequeno 64×48 e cut-in (não são derivados)", FD / "Ja27_4_1x_pequeno_cutin.png", nota)
    lin = [(r + "\n(px ≠ J)", [mapa_dif(arq(v, k), arq("J", k), e)[0] for v in VS]) for k, e, r in (("o", 4, "ícone 4×"), ("m", 6, "pequeno 6×"), ("c", 4, "cut-in 4×"))]
    sob = []
    for v in VS:
        a = np.array(cel(arq(v, "o"), 3)).astype(float); b = REF3.astype(float)
        wa, wb = a.min(-1) > 200, b.min(-1) > 200; im = (a * 0.35).astype(np.uint8)
        im[wa & wb] = (255, 255, 255); im[wa & ~wb] = (0, 200, 255); im[~wa & wb] = (255, 150, 0)
        sob.append(Image.fromarray(np.kron(im, np.ones((2, 2, 1), np.uint8))))
    lin.append(("brancos × referência\n6×: branco = nos dois;\nazul = só candidata;\nlaranja = só referência", sob))
    folha([f"{v} × J" for v in VS], lin, "ORN149 PODRE — diferença × J e sobreposição com a referência", FD / "Ja27_5_mapas.png",
          nota + ["A referência é suavizada: as bordas azul/laranja de 1 px são o desfoque dela; desvio de posição apareceria como faixa grossa de um lado."])
    T = {"J": med["J"], **mv}
    g = lambda f: [f(T[v]) for v in ("J",) + VS]
    L = [["medida", "J", *VS],
         ["letras ↓ / → (px)", *g(lambda m: f"{m['deslocamento']['letras_dy']} / {m['deslocamento']['letras_dx']}")],
         ["caveira ↓ / ← (px)", *g(lambda m: f"{m['deslocamento']['caveira_dy']} / {-m['deslocamento']['caveira_dx']}")],
         ["P: folga à cabeça / área recortada (px²)", *g(lambda m: f"{f2(m['P']['folga_personagem'])} / {f2(m['P']['cobertura_sobre_copia_EN_px2'])}")],
         ["caveira: distância personagem / cópia EN", *g(lambda m: f"{f2(m['caveira']['distancia_personagem'])} / {f2(m['caveira']['distancia_copia_EN'])}")],
         ["caveira: distância ao O / D / R", *g(lambda m: " / ".join(f2(m["caveira"]["distancia_letras"][k]) for k in "ODR"))],
         ["margem direita do E (px)", *g(lambda m: f2(m["margem_direita_E"]))],
         ["miolo: massa de letra (px²)", *g(lambda m: m["miolo"]["massa_de_letra_px2"])],
         ["folga E–Pegou (cut-in)", *g(lambda m: f2(m["folga_E_pegou_px"]))],
         ["pequeno: brancura P–O, O–D, D–R, R–E", *g(lambda m: ", ".join(f"{x:.0f}" for x in m["pequeno_brancura_nos_vaos"].values()))],
         ["personagem / cópia EN / junção = J", *g(lambda m: " / ".join("sim" if m[k] else "NÃO" for k in ("personagem_identica_a_J", "copia_EN_identica_a_J", "juncao_identica_a_J")))],
         ["paleta / ciclo GIM (ícone, pequeno, cut-in)", *g(lambda m: f"{m['paleta']} / " + ", ".join("ok" if m.get(k, {}).get("identico") else "-" for k in ("ciclo_gim", "pequeno_ciclo_gim", "cutin_ciclo_gim")))]]
    tabela(L, FD / "Ja27_6_tabela.png", "ORN149 PODRE — J reposicionada pela referência (anexo 27): medidas (EXPERIMENTAL)",
           ["Folgas em px do ícone. Área recortada = quanto do P cairia sobre a cópia EN protegida. Brancura no vão do pequeno: maior = vão mais FECHADO."])


if __name__ == "__main__":
    main()
