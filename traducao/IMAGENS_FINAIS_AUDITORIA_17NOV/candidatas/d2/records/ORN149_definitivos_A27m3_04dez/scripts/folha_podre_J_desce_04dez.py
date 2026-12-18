#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — J com "PODRE" e caveira descidos (J_d2, J_d3, J_d4). EXPERIMENTAL; só leitura; nada formalizado.
  Jdesce_1  JP × EN × J × J_d2 × J_d3 × J_d4: ícone 1× (4 fundos) e 3×
  Jdesce_2  ícone 6× (preto e xadrez)
  Jdesce_3  detalhes 10×: junção cabeça–P, fumaça acima do P, O–caveira, caveira–mão
  Jdesce_4  SIMULAÇÕES de pequeno 64×48 e cut-in (não são derivados): 1× (4 fundos) e 4×
  Jdesce_5  mapas de diferença × J (ícone 4×, pequeno 6×, cut-in 4×)
  Jdesce_6  tabela de medidas
  build/venv/bin/python folha_podre_J_desce_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma pasta usada em podre_lettering_J_desce_04dez.py)"""
import json, os, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, cel, folha, FS, FT, FUNDO  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref, quatro, mapa_dif  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_desce_04dez")); FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"
VS = ("J_d2", "J_d3", "J_d4")
f2 = lambda v: f"{v:.2f}".replace(".", ",")


def arq(v, k):
    if v == "J":
        return JD / {"o": "ORN149_ornament.png", "m": "ORN149_main.png", "c": "CUT_ORN149.png"}[k]
    return D / v / {"o": f"ORN149_ornament_{v}.png", "m": f"SIMULACAO_pequeno_64x48_{v}_nao_e_derivado.png",
                    "c": f"SIMULACAO_cutin_pegou_limpo_{v}_nao_e_derivado.png"}[k]


def par(a, b, gap=6):
    o = Image.new("RGB", (a.width + b.width + gap, max(a.height, b.height)), (70, 70, 70)); o.paste(a, (0, 0)); o.paste(b, (a.width + gap, 0)); return o


def tabela(linhas, saida, titulo, notas):
    larg = [max(len(str(l[j])) for l in linhas) * 8 + 24 for j in range(len(linhas[0]))]
    W = sum(larg) + 28; H = 70 + 22 * len(notas) + 24 * len(linhas)
    out = Image.new("RGB", (W, H), FUNDO); d = ImageDraw.Draw(out); d.text((14, 10), titulo, font=FT, fill=(255, 255, 255))
    for i, n in enumerate(notas):
        d.text((14, 36 + 22 * i), n, font=FS, fill=(200, 200, 200))
    y = 50 + 22 * len(notas)
    for i, l in enumerate(linhas):
        x = 14
        for j, c in enumerate(l):
            d.text((x, y), str(c), font=FT if i == 0 or j == 0 else FS, fill=(255, 230, 120) if i == 0 else (230, 230, 230)); x += larg[j]
        y += 24
    out.save(saida); saida.chmod(0o444); print(saida, out.size)


def main():
    FD.mkdir(exist_ok=False)
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); mv = {"J": med["J"], **med["variantes"]}
    seis = ["JP", "EN", "J (vigente, 22NOV_ao)"] + [f"{v} (desce {v[-1]} px)" for v in VS]
    quatro_ = ["J (vigente)"] + [f"{v} (desce {v[-1]} px)" for v in VS]
    tod = lambda k: [ref("jp", k), ref("en", k)] + [arq(v, k) for v in ("J",) + VS]
    nota = ["J_dN = a J com o lettering PODRE inteiro e a caveira descidos N px, juntos (translação de px inteiros: desenho, ângulo, tamanho, peso,",
            "espaçamento e posição relativa idênticos aos da J). Personagem, mão, fundo e vórtice como na J. EXPERIMENTAL: nada formalizado; a J segue vigente."]

    folha(seis, [("1× xadrez | preto |\nbranco | cinza", [quatro(p, 1) for p in tod("o")]),
                 ("3× xadrez", [cel(p, 3) for p in tod("o")]), ("3× preto", [cel(p, 3, fundo=(0, 0, 0)) for p in tod("o")])],
          "ORN149 PODRE — J × J descida (ícone 128×128)", FD / "Jdesce_1_icone_1x_3x.png", nota)
    js = [arq(v, "o") for v in ("J",) + VS]
    folha(quatro_, [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in js]), ("6× xadrez", [cel(p, 6) for p in js])],
          "ORN149 PODRE — ícone 6×", FD / "Jdesce_2_icone_6x.png", nota)
    cx = {"junção cabeça–P\n(x 40–100, y 0–48)": (40, 0, 100, 48), "fumaça acima do P\n(x 48–84, y 0–20)": (48, 0, 84, 20),
          "O–caveira–mão\n(x 56–100, y 34–76)": (56, 34, 100, 76), "base da caveira\n(x 56–100, y 56–84)": (56, 56, 100, 84)}
    folha(quatro_, [(r, [cel(p, 10, c, fundo=(0, 0, 0)) for p in js]) for r, c in cx.items()],
          "ORN149 PODRE — detalhes 10× (fundo preto)", FD / "Jdesce_3_detalhes_10x.png",
          nota + ["As linhas de grade marcam os px. A caveira e o lettering descem juntos: o espaço O–caveira e D–caveira é o mesmo da J."])
    folha(seis, [("pequeno 1× (4 fundos)", [quatro(p, 1) for p in tod("m")]), ("pequeno 4× xadrez", [cel(p, 4) for p in tod("m")]),
                 ("cut-in 1× (4 fundos)", [quatro(p, 1) for p in tod("c")]), ("cut-in 4× xadrez", [cel(p, 4) for p in tod("c")])],
          "ORN149 PODRE — pequeno 64×48 e cut-in: SIMULAÇÕES pelos métodos aprovados (não são derivados)", FD / "Jdesce_4_pequeno_cutin.png",
          nota + ["J = derivados formalizados da J. J_dN = pequeno (método dos Records + refino) e cut-in (camada limpa do Pegou) aplicados à J_dN."])
    lin = []
    for k, e, rot in (("o", 4, "ícone 4×"), ("m", 6, "pequeno 6×"), ("c", 4, "cut-in 4×")):
        ims = []
        for v in VS:
            im, n = mapa_dif(arq(v, k), arq("J", k), e); ims.append(im)
        lin.append((rot + "\n(px ≠ J; mais claro =\ndiferença maior)", ims))
    folha([f"{v} × J" for v in VS], lin, "ORN149 PODRE — mapas de diferença × J", FD / "Jdesce_5_mapas.png", nota)
    L = [["medida", "J", *VS]]
    g = lambda f: [f(mv[v]) for v in ("J",) + VS]
    L += [["topo do P / base do E (px)", *g(lambda m: f"{f2(m['letras']['P']['topo'])} / {f2(m['E_base'])}")],
          ["caveira topo–base (px)", *g(lambda m: f"{m['caveira']['topo']}–{m['caveira']['base']}")],
          ["vãos (menor) P–O, O–D, D–R, R–E", *g(lambda m: ", ".join(f2(x["menor"]) for x in m["vaos"].values()))],
          ["P: folga personagem / cópia EN", *g(lambda m: f"{f2(m['P']['folga_personagem'])} / {f2(m['P']['folga_copia_EN'])}")],
          ["caveira: distância à personagem", *g(lambda m: f2(m["caveira"]["distancia_a_personagem_px"]))],
          ["miolo: massa de letra (px²) / px brancos", *g(lambda m: f"{m['miolo']['massa_de_letra_px2']} / {m['miolo']['px_brancos_no_icone']}")],
          ["folga E–Pegou (cut-in, px)", *g(lambda m: f2(m["folga_E_pegou_px"]))],
          ["pequeno: brancura P–O, O–D, D–R, R–E", *g(lambda m: ", ".join(f"{x:.0f}" for x in m["pequeno_brancura_nos_vaos"].values()))],
          ["personagem / cópia EN / junção = J", *g(lambda m: " / ".join("sim" if m[k] else "NÃO" for k in ("personagem_identica_a_J", "copia_EN_identica_a_J", "juncao_identica_a_J")))],
          ["px ≠ J (ícone)", *g(lambda m: m["px_diferentes_da_J"])],
          ["paleta / cor transparente", *g(lambda m: f"{m['paleta']} / {tuple(m['cor_transparente'][0]) if m['cor_transparente'] else '-'}")],
          ["ciclo GIM ícone / pequeno / cut-in", *g(lambda m: " / ".join("ok" if m.get(k, {}).get("identico") else "-" for k in ("ciclo_gim", "pequeno_ciclo_gim", "cutin_ciclo_gim")))]]
    tabela(L, FD / "Jdesce_6_tabela.png", "ORN149 PODRE — medidas J × J descida (EXPERIMENTAL)",
           ["Vãos: maior = mais aberto. Brancura no vão do pequeno: maior = vão mais FECHADO (corrigido em 04/12). Folgas em px do ícone. Detalhe em medidas.json."])


if __name__ == "__main__":
    main()
