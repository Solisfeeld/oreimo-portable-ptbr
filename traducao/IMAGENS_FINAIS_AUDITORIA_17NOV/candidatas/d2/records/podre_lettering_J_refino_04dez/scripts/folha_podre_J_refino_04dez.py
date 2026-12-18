#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — refino de posição da J (R1, R2, R3), com J e J_d4 (1ª rodada) para comparação. Só leitura; EXPERIMENTAL.
  Jrefino_1  JP × EN × J × J_d4 × R1 × R2 × R3: ícone 1× (4 fundos) e 3×
  Jrefino_2  ícone 6× (preto)
  Jrefino_3  junção P × cabeça/cabelo 12× (EN incluído: a junção R × cabeça do ROTTEN como referência)
  Jrefino_4  caveira × letras × mão 10×
  Jrefino_5  SIMULAÇÕES de pequeno e cut-in (não são derivados)
  Jrefino_6  mapas de diferença × J
  Jrefino_7  tabela
  build/venv/bin/python folha_podre_J_refino_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma usada em podre_lettering_J_refino_04dez.py)"""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, cel, folha  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref, quatro, mapa_dif  # noqa: E402
from folha_podre_J_desce_04dez import tabela, f2  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_refino_04dez")); FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"; D1 = C / "podre_lettering_J_desce_04dez"
VS = ("R1", "R2", "R3")


def arq(v, k):
    if v == "J":
        return JD / {"o": "ORN149_ornament.png", "m": "ORN149_main.png", "c": "CUT_ORN149.png"}[k]
    if v == "J_d4":
        return D1 / "J_d4" / {"o": "ORN149_ornament_J_d4.png", "m": "SIMULACAO_pequeno_64x48_J_d4_nao_e_derivado.png",
                              "c": "SIMULACAO_cutin_pegou_limpo_J_d4_nao_e_derivado.png"}[k]
    return D / v / {"o": f"ORN149_ornament_J_{v}.png", "m": f"SIMULACAO_pequeno_64x48_J_{v}_nao_e_derivado.png",
                    "c": f"SIMULACAO_cutin_pegou_limpo_J_{v}_nao_e_derivado.png"}[k]


def main():
    FD.mkdir(exist_ok=False)
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); mv = med["variantes"]
    rot = lambda v: f"{v}: letras ↓{mv[v]['deslocamento']['letras_dy']} →{mv[v]['deslocamento']['letras_dx']}; caveira ↓{mv[v]['deslocamento']['caveira_dy']} ←{-mv[v]['deslocamento']['caveira_dx']}"
    vs = ("J", "J_d4") + VS
    cols = ["JP", "EN", "J (vigente)", "J_d4 (1ª rodada)"] + [rot(v) for v in VS]
    tod = lambda k: [ref("jp", k), ref("en", k)] + [arq(v, k) for v in vs]
    nota = ["Lettering: translação rígida da J (desenho, ângulo, tamanho, peso, espaçamento e posição relativa idênticos). ↓ = px para baixo, → / ← = px",
            "para a direita / esquerda. Caveira movida na cena do compositor. J_d4 = 1ª rodada (só vertical), para comparar. EXPERIMENTAL: nada formalizado."]
    folha(cols, [("1× xadrez | preto |\nbranco | cinza", [quatro(p, 1) for p in tod("o")]),
                 ("3× xadrez", [cel(p, 3) for p in tod("o")]), ("3× preto", [cel(p, 3, fundo=(0, 0, 0)) for p in tod("o")])],
          "ORN149 PODRE — refino de posição da J (ícone 128×128)", FD / "Jrefino_1_icone_1x_3x.png", nota)
    js = [arq(v, "o") for v in vs]; c5 = ["J (vigente)", "J_d4 (1ª rodada)"] + [rot(v) for v in VS]
    folha(c5, [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in js])], "ORN149 PODRE — ícone 6×", FD / "Jrefino_2_icone_6x.png", nota)
    cx = (42, 0, 74, 56)
    folha(["EN (referência)"] + c5, [("junção P × cabeça\n12× preto\n(x 42–74, y 0–56)", [cel(p, 12, cx, fundo=(0, 0, 0)) for p in [ref("en", "o")] + js]),
                                     ("12× xadrez", [cel(p, 12, cx) for p in [ref("en", "o")] + js])],
          "ORN149 PODRE — junção do P com a cabeça/cabelo (12×)", FD / "Jrefino_3_juncao_P_cabeca_12x.png",
          nota + ["Grade = px. Conferir: borda vermelha contínua entre o P e o contorno escuro; P inteiro (sem mordida no pé nem na haste)."])
    cc = (54, 34, 104, 82)
    folha(["EN (referência)"] + c5, [("caveira × letras × mão\n10× preto\n(x 54–104, y 34–82)", [cel(p, 10, cc, fundo=(0, 0, 0)) for p in [ref("en", "o")] + js])],
          "ORN149 PODRE — caveira (10×)", FD / "Jrefino_4_caveira_10x.png", nota)
    folha(cols, [("pequeno 1× (4 fundos)", [quatro(p, 1) for p in tod("m")]), ("pequeno 4× xadrez", [cel(p, 4) for p in tod("m")]),
                 ("cut-in 1× (4 fundos)", [quatro(p, 1) for p in tod("c")]), ("cut-in 4× xadrez", [cel(p, 4) for p in tod("c")])],
          "ORN149 PODRE — pequeno 64×48 e cut-in: SIMULAÇÕES pelos métodos aprovados (não são derivados)", FD / "Jrefino_5_pequeno_cutin.png", nota)
    lin = []
    for k, e, r in (("o", 4, "ícone 4×"), ("m", 6, "pequeno 6×"), ("c", 4, "cut-in 4×")):
        lin.append((r + "\n(px ≠ J)", [mapa_dif(arq(v, k), arq("J", k), e)[0] for v in VS]))
    folha([f"{v} × J" for v in VS], lin, "ORN149 PODRE — mapas de diferença × J", FD / "Jrefino_6_mapas.png", nota)
    m1 = json.loads((D1 / "medidas.json").read_text(encoding="utf-8"))["variantes"]["J_d4"]
    T = {"J": med["J"], **mv}
    g = lambda f, fd4: [f(T["J"]), fd4(m1)] + [f(T[v]) for v in VS]
    L = [["medida", "J", "J_d4", *VS],
         ["letras ↓ / → (px)", *g(lambda m: f"{m['deslocamento']['letras_dy']} / {m['deslocamento']['letras_dx']}", lambda m: "4 / 0")],
         ["caveira ↓ / ← (px)", *g(lambda m: f"{m['deslocamento']['caveira_dy']} / {-m['deslocamento']['caveira_dx']}", lambda m: "4 / 0")],
         ["P: folga à cabeça (personagem)", *g(lambda m: f2(m["P"]["folga_personagem"]), lambda m: f2(m["P"]["folga_personagem"]))],
         ["P: folga à cópia EN / área mordida (px²)", *g(lambda m: f"{f2(m['P']['folga_copia_EN'])} / {f2(m['P']['cobertura_sobre_copia_EN_px2'])}", lambda m: f"{f2(m['P']['folga_copia_EN'])} / 1,78")],
         ["caveira: distância à personagem / cópia EN", *g(lambda m: f"{f2(m['caveira']['distancia_personagem'])} / {f2(m['caveira']['distancia_copia_EN'])}", lambda m: f"{f2(m['caveira']['distancia_a_personagem_px'])} / 0,00")],
         ["caveira: distância ao O / D", *g(lambda m: f"{f2(m['caveira']['distancia_letras']['O'])} / {f2(m['caveira']['distancia_letras']['D'])}", lambda m: f"{f2(m['proximidade_px']['O']['caveira'])} / {f2(m['proximidade_px']['D']['caveira'])}")],
         ["margem direita do E (px)", *g(lambda m: f2(m["margem_direita_E"]), lambda m: "5,62")],
         ["miolo: massa de letra (px²)", *g(lambda m: m["miolo"]["massa_de_letra_px2"], lambda m: m["miolo"]["massa_de_letra_px2"])],
         ["folga E–Pegou (cut-in)", *g(lambda m: f2(m["folga_E_pegou_px"]), lambda m: f2(m["folga_E_pegou_px"]))],
         ["pequeno: brancura P–O, O–D, D–R, R–E", *g(lambda m: ", ".join(f"{x:.0f}" for x in m["pequeno_brancura_nos_vaos"].values()), lambda m: ", ".join(f"{x:.0f}" for x in m["pequeno_brancura_nos_vaos"].values()))],
         ["personagem / cópia EN / junção = J", *g(lambda m: " / ".join("sim" if m[k] else "NÃO" for k in ("personagem_identica_a_J", "copia_EN_identica_a_J", "juncao_identica_a_J")),
                                                    lambda m: " / ".join("sim" if m[k] else "NÃO" for k in ("personagem_identica_a_J", "copia_EN_identica_a_J", "juncao_identica_a_J")))],
         ["paleta / ciclo GIM (ícone, pequeno, cut-in)", *g(lambda m: f"{m['paleta']} / " + ", ".join("ok" if m.get(k, {}).get("identico") else "-" for k in ("ciclo_gim", "pequeno_ciclo_gim", "cutin_ciclo_gim")),
                                                           lambda m: f"{m['paleta']} / " + ", ".join("ok" if m.get(k, {}).get("identico") else "-" for k in ("ciclo_gim", "pequeno_ciclo_gim", "cutin_ciclo_gim")))]]
    tabela(L, FD / "Jrefino_7_tabela.png", "ORN149 PODRE — refino de posição da J: medidas (EXPERIMENTAL)",
           ["Folgas em px do ícone. Área mordida = quanto do P cairia sobre a cópia EN protegida (é recortado). Brancura no vão do pequeno: maior = vão mais FECHADO."])


if __name__ == "__main__":
    main()
