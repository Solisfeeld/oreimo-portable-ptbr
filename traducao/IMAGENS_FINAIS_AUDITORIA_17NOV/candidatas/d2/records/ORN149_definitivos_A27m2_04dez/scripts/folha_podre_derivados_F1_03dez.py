#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — derivados da MATRIZ FINAL F1 (aprovada definitivamente pelo Mike). Só leitura das imagens.
Mesmas folhas de folha_podre_derivados_anexo24_03dez.py, com a F1, mais:
  F1  JP × EN × PT: ícone, pequeno e cut-in (A) a 1× e 3× nos quatro fundos (xadrez, preto, branco, cinza)
  F2  ícone 6× nos quatro fundos          F3  cut-in 6× nos quatro fundos
  F4  pequeno: JP × EN × PT anterior × base dos Records × linear integral (descartado) × PT novo — 1×, 6× (4 fundos), letras 12×/24×, mapas
  F5  cut-in: cut aprovado do lote (fundo antigo) × cut anterior (9a49fae1, anexo 24) × A × B — 1×, 3×, 6×, região do Pegou 12×, mapas
  F6  "Pegou!" isolado (A e B) e os 6 px de sombra a 24× (camada limpa, cut aprovado, anterior, A, B)
  F7  detalhes do ícone JP × EN × PT: lettering 12×/24×, P × personagem, personagem, fumaça, pé do P, junção (12×/24×)
  F8  matriz anterior (anexo 24) × F1: lettering 6×/12×, P × personagem 12× com contornos das máscaras, mapa de diferença
  build/venv/bin/python folha_podre_derivados_F1_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, CUT_APROVADO, cel, folha, rgba  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402

D = C / "podre_derivados_F1_03dez"; ANT = C / "ORN149_definitivos_anexo24_03dez"; FD = D / "folhas"
DF1 = C / "podre_lettering_F1_03dez"
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
LET12, MEIA1, MEIA2 = (44, 0, 128, 72), (44, 0, 92, 48), (80, 18, 128, 70)
f2 = lambda v: f"{v:.2f}".replace(".", ",")


def ref(lg, k):
    return B / f"{lg}/image_{ {'o': 'ornament', 'm': 'main', 'c': 'cutin'}[k] }__{'CUT_' if k == 'c' else ''}ORN149.gim.png"


def quatro(p, esc, caixa=None):
    ims = [cel(p, esc, caixa, fundo=f) for f in FUNDOS.values()]; w = sum(i.width for i in ims) + 6 * 3
    o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def vazio(w=8, h=8):
    return Image.new("RGB", (w, h), (70, 70, 70))


def zoom_px(img, y, x, esc=24, r=5, fundo="xadrez"):
    x0, x1, y0, y1 = max(0, x - r), min(128, x + r + 1), max(0, y - r), min(128, y + r + 1)
    im = cel(img, esc, (x0, y0, x1, y1), fundo=fundo); d = ImageDraw.Draw(im)
    d.rectangle([(x - x0) * esc, (y - y0) * esc, (x - x0 + 1) * esc - 1, (y - y0 + 1) * esc - 1], outline=(0, 200, 255), width=2)
    a = int(round(rgba(img)[y, x, 3])) if isinstance(img, Path) else int(round(img[y, x, 3]))
    d.text(((x - x0) * esc + 2, (y - y0) * esc + 2), str(a), fill=(0, 120, 255)); return im


def main():
    FD.mkdir(exist_ok=True)
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); mq = med["ORN149_main"]; ca, cb = med["CUT_ORN149_A"], med["CUT_ORN149_B"]
    PT = {"o": D / "ORN149_ornament.png", "m": D / "ORN149_main.png", "c": D / "A/CUT_ORN149.png"}
    cols = ["JP", "EN", "PT (F1)"]; tri = lambda k: [ref("jp", k), ref("en", k), PT[k]]
    nota = ["Ícone = matriz final F1 aprovada pelo Mike (sha256 0d41f666…), cópia byte a byte. Pequeno e cut-in = derivados CANDIDATOS, aguardam aprovação do Mike.",
            f"Pequeno: método dos Records + refino localizado (cobertura ≥ 0,65; {mq['px_trocados_pelo_refino']} px). Cut-in A: camada limpa do Pegou (3ea7cb81…) "
            "sobre a matriz; opacos do Pegou = bytes do cut aprovado. Xadrez = transparência. Nada formalizado."]
    saidas = []

    def salva(colunas, linhas, titulo, nome, notas):
        p = FD / nome; folha(colunas, linhas, titulo, p, notas); saidas.append(p)

    # F1
    lin = [(f"{n} 1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in tri(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c"))]
    lin += [(f"{n} 3× {fn}", [cel(p, 3, fundo=fv) for p in tri(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c")) for fn, fv in FUNDOS.items()]
    salva(cols, lin, "ORN149 PODRE — matriz final F1 e derivados: JP × EN × PT (1× e 3×) — 03/12", "ORN149_PODRE_F1_deriv_1_JP_EN_PT_1x_3x_03dez.png", nota)
    # F2, F3
    salva(cols, [(f"ícone 6× {fn}", [cel(p, 6, fundo=fv) for p in tri("o")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — ícone 128×128 a 6× (matriz final F1)", "ORN149_PODRE_F1_deriv_2_icone_6x_03dez.png", nota[:1])
    salva(cols, [(f"cut-in 6× {fn}", [cel(p, 6, fundo=fv) for p in tri("c")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — cut-in 128×128 a 6× (A, candidato)", "ORN149_PODRE_F1_deriv_3_cutin_6x_03dez.png", nota)
    # F4 pequeno
    PQ = [ref("jp", "m"), ref("en", "m"), ANT / "ORN149_main.png", D / "ORN149_main_base_records.png", D / "ORN149_main_linear_integral_DESCARTADO.png", D / "ORN149_main.png"]
    cq = ["JP", "EN", "PT anterior\n(f03c208e, anexo 24)", "base dos Records\n(sem refino)", "linear integral\n(DESCARTADO)", "PT NOVO\n(refino localizado)"]
    cq = [c.replace("\n", " ") for c in cq]
    LQ = (16, 0, 48, 30)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in PQ])] + [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in PQ]) for fn, fv in FUNDOS.items()]
    lin += [(f"letras 12× {fn}\ny 0–29, x 16–47", [cel(p, 12, LQ, fundo=fv) for p in PQ]) for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [("D–R–E 24× preto\ny 4–25, x 26–47", [cel(p, 24, (26, 4, 48, 26), fundo=(0, 0, 0)) for p in PQ])]
    mp = lambda n: np.array(Image.open(D / "mapas" / n).convert("RGB"))
    lin += [("mapas 8×\n(novo × anterior;\nrefino × base)", [vazio(), vazio(), cel(mp("mapa_pequeno_novo_x_anterior.png"), 1, fundo=None, grade=False), vazio(), vazio(),
                                                      cel(mp("mapa_pequeno_refino_x_base.png"), 1, fundo=None, grade=False)])]
    v = mq["vaos_entre_letras"]
    salva(cq, lin, "ORN149 PODRE — pequeno 64×48: anterior × novo (método do refino localizado sobre a F1)",
          "ORN149_PODRE_F1_deriv_4_pequeno_03dez.png",
          [f"Refino: {mq['px_miolo_refinado']} px no miolo (cobertura ≥ 0,65); {mq['px_trocados_pelo_refino']} trocam em relação à base. {mq['cores']} cores, paleta do pequeno EN; colunas 48–63 transparentes.",
           "Brancura (G·α) no vão entre letras, pequeno novo × base: " + "; ".join(f"{k} {v[k]['novo']['brancura_no_vao']:.0f} × {v[k]['base_sem_refino']['brancura_no_vao']:.0f}" for k in v)
           + " (vão a 48 px: " + ", ".join(f"{k} {f2(v[k]['novo']['distancia_48_px'])}" for k in v) + " px).",
           "A linear integral (descartada) fecha as contraformas do O e do D; mostrada só como referência. Mapas: vermelho→amarelo = diferença (pré-mult.)."])
    # F5 cut-ins
    CT = [CUT_APROVADO, ANT / "CUT_ORN149.png", D / "A/CUT_ORN149.png", D / "B/CUT_ORN149.png"]
    cc = ["cut aprovado do lote (fundo antigo)", "cut anterior (9a49fae1, anexo 24)", "A — camada limpa (recomendado)", "B — 6 px experimentais"]
    peg = np.load(C / "podre_pegou_limpo_02dez/camada_pegou.npz")["L"][..., 3] > 2; ys, xs = np.nonzero(peg)
    PG = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in CT])] + [(f"3× {fn}", [cel(p, 3, fundo=fv) for p in CT]) for fn, fv in FUNDOS.items()]
    lin += [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in CT]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    lin += [(f"Pegou 12× {fn}\ny {PG[1]}–{PG[3] - 1}, x {PG[0]}–{PG[2] - 1}", [cel(p, 12 if PG[2] - PG[0] < 70 else 8, PG, fundo=fv) for p in CT]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    m4 = lambda n: cel(mp(n), 1, fundo=None, grade=False)
    lin += [("mapas 4×", [m4("mapa_icone_novo_x_anterior.png"), vazio(), m4("mapa_cut_A_x_anterior.png"), m4("mapa_cut_B_x_A.png")])]
    salva(cc, lin, "ORN149 PODRE — cut-in: cut aprovado × anterior × A × B (03/12)", "ORN149_PODRE_F1_deriv_5_cutin_A_B_03dez.png",
          [f"A e B: opacos do Pegou idênticos ao cut aprovado; {ca['cores']} cores; transparente (221,0,0,0); erro de quantização médio {f2(ca['erro_quant_vs_composicao']['medio'])} "
           f"(máx. {ca['erro_quant_vs_composicao']['max']}); vermelho do fundo antigo: {ca['vermelho_do_fundo_antigo_px']} px. B difere de A em {cb['px_diferentes_de_A']} px.",
           f"A × anterior: {ca['px_diferentes_do_cut_anterior']} px diferentes (a matriz mudou: lettering da rodada final e P da F1; o resto da matriz é o mesmo).",
           "Mapas: col. 1 = ícone novo × ícone anterior (o que a matriz mudou); col. 3 = A × cut anterior; col. 4 = B × A (só os 4 px da sombra)."])
    # F6 Pegou isolado + 6 px
    LA, LB = D / "camadas/pegou_isolado_A.png", D / "camadas/pegou_isolado_B.png"
    lin = [(f"Pegou isolado 6× {fn}", [cel(LA, 6, PG, fundo=fv), cel(LB, 6, PG, fundo=fv)]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)), ("branco", (255, 255, 255)))]
    salva(["A — camada limpa (3ea7cb81)", "B — 6 px no alfa experimental"], lin, "ORN149 PODRE — \"Pegou!\" isolado (A e B)",
          "ORN149_PODRE_F1_deriv_6a_pegou_isolado_03dez.png",
          ["Contorno branco neutro, sombra cinza (129,127,126), contraformas do u/e neutralizadas, pé do P limpo; sem rosa/vermelho (R−GB máx. "
           f"{f2(med['camada_pegou']['tom_R_menos_GB_max'])}); 1 componente, 0 px soltos."])
    SX = [LA, CUT_APROVADO, ANT / "CUT_ORN149.png", D / "A/CUT_ORN149.png", D / "B/CUT_ORN149.png"]
    rows = med["comparacao_AB_seis_px"]["linhas"]
    lin = [(f"({y},{x}) 24×\ncamada {f2(r['camada_limpa'])}\nmediana {f2(r['mediana_cutins_fundo_vazio'])} (n={r['n_fundo_vazio']})\n"
            f"aprovado {r['cut_aprovado_ORN149']}\nA {r['A']} · B {r['B']}\nexperimental {r['experimental']}", [zoom_px(p, y, x) for p in SX])
           for ((y, x), _, _), r in zip(SEIS, rows)]
    s = med["comparacao_AB_seis_px"]["soma_dif_abs_alfa"]
    salva(["camada limpa (A)", "cut aprovado (lote)", "cut anterior (9a49fae1)", "A", "B"], lin,
          "ORN149 PODRE — os 6 px de sombra do Pegou a 24× (alfa escrito no px, contorno azul)", "ORN149_PODRE_F1_deriv_6b_seis_px_03dez.png",
          [f"Soma |Δα| dos 6 px — ao cut aprovado: A {s['ao_cut_aprovado']['A']} × B {s['ao_cut_aprovado']['B']}; à mediana dos cut-ins com fundo vazio: "
           f"A {f2(s['a_mediana']['A'])} × B {f2(s['a_mediana']['B'])}; à camada limpa: A {f2(s['a_camada_limpa']['A'])} × B {f2(s['a_camada_limpa']['B'])}.",
           "Paleta de A: cinzas da sombra com alfa 13/25/50/81/93/114/128/131; B usa os mesmos (50, 114) — o 58/110/19 exatos não existem na paleta.",
           "O valor experimental vem de um subgrupo fixo de 12 Records (ORN110, 111, 113, 114, 122, 126, 138, 139, 145, 147, 148, 150)."])
    # F7 detalhes do ícone
    I3 = tri("o")
    Z = [("lettering 12× preto\ny 0–71, x 44–127", 12, LET12, (0, 0, 0)), ("lettering 12× xadrez", 12, LET12, "xadrez"),
         ("P–O–D 24× preto\ny 0–47, x 44–91", 24, MEIA1, (0, 0, 0)), ("D–R–E 24× preto\ny 18–69, x 80–127", 24, MEIA2, (0, 0, 0)),
         ("rosto 12×\ny 8–39, x 14–45", 12, (14, 8, 46, 40), "xadrez"), ("auréola e fumaça 12×\ny 0–31, x 0–31", 12, (0, 0, 32, 32), "xadrez"),
         ("braço e fumaça lateral 12×\ny 64–95, x 0–31", 12, (0, 64, 32, 96), "xadrez"), ("pé do P 24×\ny 30–45, x 48–63", 24, (48, 30, 64, 46), "xadrez"), ("P × personagem 12× preto\ny 4–43, x 40–79", 12, (40, 4, 80, 44), (0, 0, 0)),
         ("junção cabeça–P 12×\ny 0–31, x 32–63", 12, (32, 0, 64, 32), "xadrez"), ("junção pescoço 12×\ny 36–67, x 36–67", 12, (36, 36, 68, 68), "xadrez"),
         ("mão 12×\ny 48–79, x 72–103", 12, (72, 48, 104, 80), "xadrez"), ("junção base 12×\ny 96–127, x 36–67", 12, (36, 96, 68, 128), "xadrez")]
    salva(cols, [(r, [cel(p, e, cx, fundo=fv) for p in I3]) for r, e, cx, fv in Z], "ORN149 PODRE — matriz final F1: lettering, P × personagem, fumaça e junção",
          "ORN149_PODRE_F1_deriv_7_detalhes_03dez.png", nota[:1] + ["Nada mudou na matriz aprovada; detalhes só para conferência."])
    # F8 anterior × F1
    import folha_podre_lettering_F1_03dez as FL
    zP = np.load(DF1 / "P_8x.npz"); A24 = ANT / "ORN149_ornament.png"; F1 = PT["o"]
    lin = [(f"lettering 6× {fn}", [cel(p, 6, LET12, fundo=fv) for p in (A24, F1)]) for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [("lettering 12× preto", [cel(p, 12, LET12, fundo=(0, 0, 0)) for p in (A24, F1)])]
    lin += [("P × personagem 12×\ncontornos: ciano personagem,\nazul cópia EN+junção,\nmagenta fumaça a.22,\namarelo pé, verde P F1", [FL.contornos(A24, None, None), FL.contornos(F1, zP["F1"], (0, 255, 0))])]
    lin += [("diferença anexo 24 × F1\n(ganho 4, 12×)", [FL.mapa(F1, A24, caixa=(40, 0, 128, 72)), vazio()])]
    salva(["matriz anterior (anexo 24, 96185d67)", "matriz final F1 (0d41f666)"], lin, "ORN149 PODRE — matriz anterior × F1 (lettering e P × personagem)",
          "ORN149_PODRE_F1_deriv_8_anterior_x_F1_03dez.png", ["F1: P redesenhada com folga de 0,88 px da personagem (borda vermelha preservada); O, D, R, E da rodada final (variante C/F)."])
    for p in saidas:
        dst = IF / "folhas" / p.name
        if not dst.exists():
            shutil.copy2(p, dst)


if __name__ == "__main__":
    main()
