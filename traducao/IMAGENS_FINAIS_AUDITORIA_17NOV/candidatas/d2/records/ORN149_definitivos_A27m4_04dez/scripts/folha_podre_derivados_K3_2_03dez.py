#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — derivados da MATRIZ K3.2 (aprovada definitivamente pelo Mike em 03/12; substitui a J). Só leitura.
Nada formalizado; pequeno e cut-in = derivados CANDIDATOS. "J" = derivados da J já formalizados no 22NOV_ao (ORN149_definitivos_J_03dez).
  K_deriv_1   JP × EN × J × K3.2: ícone, pequeno e cut-in (A) a 1× (4 fundos) e 3× (cada fundo)
  K_deriv_2   ícone 6× nos quatro fundos             K_deriv_3   cut-in 6× nos quatro fundos
  K_deriv_4   pequeno: JP × EN × J × base dos Records × linear integral (descartado) × K3.2 — 1×, 6×, letras 12×/24×, mapas
  K_deriv_5   cut-in: cut aprovado do lote (fundo antigo) × J × A × B — 1×, 3×, 6×, Pegou 12×, mapas
  K_deriv_6a  "Pegou!" isolado (A e B)              K_deriv_6b  os 6 px de sombra a 24× (camada, aprovado, J, A, B)
  K_deriv_7   detalhes JP × EN × J × K3.2: lettering, P × personagem, rosto, fumaça, pé do P, junções, mão
  K_deriv_8   derivados J × K3.2 lado a lado, com mapas de diferença (ícone, pequeno, cut-in A)
  K_deriv_9   espaçamento (pares 24×), ocupação do miolo e canais vermelhos (as 5 correções) no ícone e no cut-in A
  K_deriv_10  pequeno J × K3.2: 1×, 6× (4 fundos), letras 12×/24×, mapa
  K_deriv_11  tabela técnica definitiva
  build/venv/bin/python folha_podre_derivados_K3_2_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, CUT_APROVADO, cel, folha, rgba  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402
import folha_podre_lettering_F1_03dez as FL  # noqa: E402
import folha_podre_lettering_desenho_03dez as FDz  # noqa: E402
import folha_podre_K3_1_03dez as F31  # noqa: E402
import folha_podre_K3_2_03dez as F32  # noqa: E402

D = C / "podre_derivados_K3.2_03dez"; ANT = C / "ORN149_definitivos_J_03dez"; FD = D / "folhas"
DK = C / "podre_lettering_K3.2_03dez/K3.2"
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
LET12, MEIA1, MEIA2 = (44, 0, 128, 80), (44, 0, 92, 48), (76, 14, 128, 80)
f2 = lambda v: f"{v:.2f}".replace(".", ",")
f1 = lambda v: f"{v:.1f}".replace(".", ",")
MK = json.loads((DK / "medidas.json").read_text(encoding="utf-8"))
CORR = MK["canais"]["correcoes"]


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


def mapa_dif(a, b, esc):
    pmq = lambda p: (lambda q: q[..., :3] * q[..., 3:] / 255)(rgba(p)); dif = np.abs(pmq(a) - pmq(b)).max(-1)
    t_ = np.clip(dif / 40, 0, 1); img = np.where((dif > 0)[..., None], np.stack([np.full_like(t_, 255), 255 * t_, 0 * t_], -1), 25.0)
    return Image.fromarray(np.kron(img, np.ones((esc, esc, 1))).clip(0, 255).astype(np.uint8)), int((dif > 0).sum())


def main():
    FD.mkdir(exist_ok=False)
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); mq = med["ORN149_main"]; ca, cb = med["CUT_ORN149_A"], med["CUT_ORN149_B"]
    mJ = json.loads((ANT / "parametros/medidas_derivados_J.json").read_text(encoding="utf-8"))
    PT = {"o": D / "ORN149_ornament.png", "m": D / "ORN149_main.png", "c": D / "A/CUT_ORN149.png"}
    JJ = {"o": ANT / "ORN149_ornament.png", "m": ANT / "ORN149_main.png", "c": ANT / "CUT_ORN149.png"}
    cols = ["JP", "EN", "J (formalizada, 22NOV_ao)", "K3.2 (matriz aprovada)"]; qua = lambda k: [ref("jp", k), ref("en", k), JJ[k], PT[k]]
    nota = ["Ícone = matriz K3.2 aprovada definitivamente pelo Mike (sha256 ae50a9f4…, md5 176641e3…), cópia byte a byte. Pequeno e cut-in = derivados CANDIDATOS.",
            f"Pequeno: método dos Records + refino localizado em luz linear ({mq['px_trocados_pelo_refino']} px). Cut-in A: camada limpa do Pegou (3ea7cb81…) "
            "sobre a matriz. J = derivados formalizados no 22NOV_ao, só para comparação. Xadrez = transparência. Nada formalizado."]
    saidas = []

    def salva(colunas, linhas, titulo, nome, notas):
        p = FD / nome; folha(colunas, linhas, titulo, p, notas); saidas.append(p)

    # 1
    lin = [(f"{n} 1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in qua(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c"))]
    lin += [(f"{n} 3× {fn}", [cel(p, 3, fundo=fv) for p in qua(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c")) for fn, fv in FUNDOS.items()]
    salva(cols, lin, "ORN149 PODRE — K3.2 e derivados: JP × EN × J × K3.2 (1× e 3×) — 03/12", "ORN149_PODRE_K3.2_deriv_1_JP_EN_J_K3.2_1x_3x_03dez.png", nota)
    # 2, 3
    salva(cols, [(f"ícone 6× {fn}", [cel(p, 6, fundo=fv) for p in qua("o")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — ícone 128×128 a 6× (K3.2 = matriz aprovada)", "ORN149_PODRE_K3.2_deriv_2_icone_6x_03dez.png", nota[:1])
    salva(cols, [(f"cut-in 6× {fn}", [cel(p, 6, fundo=fv) for p in qua("c")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — cut-in 128×128 a 6× (A, candidato)", "ORN149_PODRE_K3.2_deriv_3_cutin_6x_03dez.png", nota)
    # 4 pequeno
    PQ = [ref("jp", "m"), ref("en", "m"), JJ["m"], D / "ORN149_main_base_records.png", D / "ORN149_main_linear_integral_DESCARTADO.png", D / "ORN149_main.png"]
    cq = ["JP", "EN", "J (b29dd4ae, formalizado)", "base dos Records (sem refino)", "linear integral (DESCARTADO)", "K3.2 (refino localizado)"]
    LQ = (16, 0, 48, 30)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in PQ])] + [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in PQ]) for fn, fv in FUNDOS.items()]
    lin += [(f"letras 12× {fn}\ny 0–29, x 16–47", [cel(p, 12, LQ, fundo=fv) for p in PQ]) for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [("D–R–E 24× preto\ny 4–25, x 26–47", [cel(p, 24, (26, 4, 48, 26), fundo=(0, 0, 0)) for p in PQ])]
    mp = lambda n: np.array(Image.open(D / "mapas" / n).convert("RGB"))
    lin += [("mapas 8×\n(K3.2 × J;\nrefino × base)", [vazio(), vazio(), cel(mp("mapa_pequeno_novo_x_anterior.png"), 1, fundo=None, grade=False), vazio(), vazio(),
                                                   cel(mp("mapa_pequeno_refino_x_base.png"), 1, fundo=None, grade=False)])]
    v = mq["vaos_entre_letras"]
    salva(cq, lin, "ORN149 PODRE — pequeno 64×48: J × K3.2 (método do refino localizado)", "ORN149_PODRE_K3.2_deriv_4_pequeno_03dez.png",
          [f"Refino: {mq['px_miolo_refinado']} px no miolo (cobertura ≥ 0,65); {mq['px_trocados_pelo_refino']} trocam em relação à base. {mq['cores']} cores, paleta do pequeno EN; colunas 48–63 transparentes.",
           "Brancura (G·α/255; MAIOR = MAIS FECHADO) no vão, K3.2 × base: " + "; ".join(f"{k} {v[k]['novo']['brancura_no_vao']:.0f} × {v[k]['base_sem_refino']['brancura_no_vao']:.0f}" for k in v)
           + " (vão a 48 px: " + ", ".join(f"{k} {f2(v[k]['novo']['distancia_48_px'])}" for k in v) + " px).",
           "A linear integral (descartada) fecha as contraformas; só referência. Mapas: vermelho→amarelo = diferença pré-multiplicada."])
    # 5 cut-ins
    CT = [CUT_APROVADO, JJ["c"], D / "A/CUT_ORN149.png", D / "B/CUT_ORN149.png"]
    cc = ["cut aprovado do lote (fundo antigo)", "J (9bc76ba4, formalizado)", "A — camada limpa (principal)", "B — 6 px experimentais"]
    peg = np.load(C / "podre_pegou_limpo_02dez/camada_pegou.npz")["L"][..., 3] > 2; ys, xs = np.nonzero(peg)
    PG = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in CT])] + [(f"3× {fn}", [cel(p, 3, fundo=fv) for p in CT]) for fn, fv in FUNDOS.items()]
    lin += [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in CT]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    lin += [(f"Pegou {fn}\ny {PG[1]}–{PG[3] - 1}, x {PG[0]}–{PG[2] - 1}", [cel(p, 12 if PG[2] - PG[0] < 70 else 8, PG, fundo=fv) for p in CT]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    m4 = lambda n: cel(mp(n), 1, fundo=None, grade=False)
    lin += [("mapas 4×", [m4("mapa_icone_novo_x_anterior.png"), vazio(), m4("mapa_cut_A_x_anterior.png"), m4("mapa_cut_B_x_A.png")])]
    salva(cc, lin, "ORN149 PODRE — cut-in: cut aprovado × J × A × B (03/12)", "ORN149_PODRE_K3.2_deriv_5_cutin_A_B_03dez.png",
          [f"A e B: opacos do Pegou idênticos ao cut aprovado; {ca['cores']} cores; transparente (221,0,0,0); erro × composição exata médio {f2(ca['erro_quant_vs_composicao']['medio'])} "
           f"(máx. {f1(ca['erro_quant_vs_composicao']['max'])}); vermelho do fundo antigo: {ca['vermelho_do_fundo_antigo_px']} px. B difere de A em {cb['px_diferentes_de_A']} px.",
           f"A × J: {ca['px_diferentes_do_cut_anterior']} px diferentes (a matriz mudou O, D, R, E e 5 px de canal; o resto é requantização da paleta do cut-in).",
           "Mapas: col. 1 = ícone K3.2 × ícone J (o que a matriz mudou); col. 3 = A × J; col. 4 = B × A (só os px da sombra)."])
    # 6a, 6b
    LA, LB = D / "camadas/pegou_isolado_A.png", D / "camadas/pegou_isolado_B.png"
    lin = [(f"Pegou isolado 6× {fn}", [cel(LA, 6, PG, fundo=fv), cel(LB, 6, PG, fundo=fv)]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)), ("branco", (255, 255, 255)), ("cinza", (128, 128, 128)))]
    salva(["A — camada limpa (3ea7cb81)", "B — 6 px no alfa experimental"], lin, "ORN149 PODRE — \"Pegou!\" isolado (A e B)",
          "ORN149_PODRE_K3.2_deriv_6a_pegou_isolado_03dez.png",
          ["A mesma camada da J (sem alteração): contorno branco neutro, sombra cinza (129,127,126), contraformas neutralizadas; sem rosa/vermelho "
           f"(R−GB máx. {f2(med['camada_pegou']['tom_R_menos_GB_max'])}); 1 componente, 0 px soltos."])
    SX = [LA, CUT_APROVADO, JJ["c"], D / "A/CUT_ORN149.png", D / "B/CUT_ORN149.png"]
    rows = med["comparacao_AB_seis_px"]["linhas"]; rJ = {tuple(r["yx"]): r for r in mJ["comparacao_AB_seis_px"]["linhas"]}
    lin = [(f"({y},{x}) 24×\ncamada {f1(r['camada_limpa'])}\nmediana {f1(r['mediana_cutins_fundo_vazio'])} (n={r['n_fundo_vazio']})\n"
            f"aprovado {r['cut_aprovado_ORN149']}\nK3.2: A {r['A']} · B {r['B']}\nJ: A {rJ[(y, x)]['A']} · B {rJ[(y, x)]['B']}\nexperimental {r['experimental']}", [zoom_px(p, y, x) for p in SX])
           for ((y, x), _, _), r in zip(SEIS, rows)]
    s = med["comparacao_AB_seis_px"]["soma_dif_abs_alfa"]; sJ = mJ["comparacao_AB_seis_px"]["soma_dif_abs_alfa"]
    salva(["camada limpa (A)", "cut aprovado (lote)", "J (formalizado, A)", "K3.2 A", "K3.2 B"], lin,
          "ORN149 PODRE — os 6 px de sombra do Pegou a 24× (alfa escrito no px, contorno azul)", "ORN149_PODRE_K3.2_deriv_6b_seis_px_03dez.png",
          [f"Soma |Δα| dos 6 px — ao cut aprovado: A {s['ao_cut_aprovado']['A']} × B {s['ao_cut_aprovado']['B']}; à mediana dos cut-ins com fundo vazio: "
           f"A {f1(s['a_mediana']['A'])} × B {f1(s['a_mediana']['B'])}; à camada limpa: A {f1(s['a_camada_limpa']['A'])} × B {f1(s['a_camada_limpa']['B'])}.",
           f"Iguais aos da J (ao aprovado {sJ['ao_cut_aprovado']['A']}/{sJ['ao_cut_aprovado']['B']}; mediana {f1(sJ['a_mediana']['A'])}/{f1(sJ['a_mediana']['B'])}; "
           f"camada {f1(sJ['a_camada_limpa']['A'])}/{f1(sJ['a_camada_limpa']['B'])}): os 6 px ficam fora das letras e a sombra é a mesma camada.",
           "A fica mais perto nas três réguas. B = só alternativa experimental documentada."])
    # 7 detalhes
    Z = [("lettering 12× preto\ny 0–79, x 44–127", 12, LET12, (0, 0, 0)), ("lettering 12× xadrez", 12, LET12, "xadrez"),
         ("P–O–D 24× preto\ny 0–47, x 44–91", 24, MEIA1, (0, 0, 0)), ("D–R–E 24× preto\ny 14–79, x 76–127", 24, MEIA2, (0, 0, 0)),
         ("rosto 12×\ny 8–39, x 14–45", 12, (14, 8, 46, 40), "xadrez"), ("auréola e fumaça 12×\ny 0–31, x 0–31", 12, (0, 0, 32, 32), "xadrez"),
         ("braço e fumaça lateral 12×\ny 64–95, x 0–31", 12, (0, 64, 32, 96), "xadrez"), ("pé do P 24×\ny 30–45, x 48–63", 24, (48, 30, 64, 46), "xadrez"),
         ("P × personagem 12× preto\ny 4–43, x 40–79", 12, (40, 4, 80, 44), (0, 0, 0)), ("junção cabeça–P 12×\ny 0–31, x 32–63", 12, (32, 0, 64, 32), "xadrez"),
         ("junção pescoço 12×\ny 36–67, x 36–67", 12, (36, 36, 68, 68), "xadrez"), ("mão e caveira 12×\ny 44–83, x 72–111", 12, (72, 44, 112, 84), "xadrez"),
         ("junção base 12×\ny 96–127, x 36–67", 12, (36, 96, 68, 128), "xadrez")]
    salva(cols, [(r, [cel(p, e, cx, fundo=fv) for p in qua("o")]) for r, e, cx, fv in Z], "ORN149 PODRE — K3.2: lettering, P × personagem, fumaça, junções, mão e caveira",
          "ORN149_PODRE_K3.2_deriv_7_detalhes_03dez.png", nota[:1] + ["Nada mudou na matriz aprovada; detalhes só para conferência."])
    # 8 derivados J × K3.2
    lin = []
    for nome, k, esc, fundos in (("ícone", "o", 3, ("preto", "xadrez")), ("pequeno", "m", 8, ("preto", "xadrez", "branco")), ("cut-in A", "c", 3, ("preto", "xadrez"))):
        mm, n = mapa_dif(JJ[k], PT[k], esc)
        for fn in fundos:
            lin.append((f"{nome} {esc}× {fn}" + (f"\n{n} px diferentes" if fn == fundos[0] else ""), [cel(JJ[k], esc, fundo=FUNDOS[fn]), cel(PT[k], esc, fundo=FUNDOS[fn]),
                                                                                                    mm if fn == fundos[0] else vazio()]))
    salva(["J (formalizada, 22NOV_ao)", "K3.2 (candidatos)", "diferença J × K3.2 (pré-mult., ganho 40→amarelo)"], lin,
          "ORN149 PODRE — derivados J × K3.2, lado a lado", "ORN149_PODRE_K3.2_deriv_8_J_x_K3.2_derivados_03dez.png",
          ["Mesmo método nos dois (podre_derivados_F1_03dez.py, sem alteração). O que muda vem só da matriz: D menor e reposicionado, O/R/E ajustados (família K), 5 px de canal."])
    # 9 espaçamento, miolo e canais
    cJ, cK = ANT / "CUT_ORN149.png", D / "A/CUT_ORN149.png"; LJ = dict(np.load(ANT / "camadas/J_letras_8x.npz")); LK = dict(np.load(DK / "letras_8x.npz"))
    c4 = ["J ícone", "K3.2 ícone", "J cut-in", "K3.2 cut-in A"]; Q4 = [JJ["o"], PT["o"], cJ, cK]
    lin = [(f"{par}\n24× preto", [cel(p, 24, cx, fundo=(0, 0, 0)) for p in Q4]) for par, cx in F31.PARES.items()]
    lin += [("máscaras + menor\nsegmento de cada par", [F31.segmentos("J", LJ, F31.LET), F31.segmentos("K3.2", LK, F31.LET), vazio(), vazio()])]
    lin += [("miolo 6×\n(ciano = caixa do miolo;\namarelo = letra;\nazul = mão; verde = caveira)", [F31.miolo("J", JJ["o"], LJ), F31.miolo("K3.2", PT["o"], LK),
                                                                                                F31.miolo("J", cJ, LJ), F31.miolo("K3.2", cK, LK)])]
    lin += [(f"canais 12× {fn}\n(ciano = os 5 px corrigidos)", [F32.marca(p, CORR if i % 2 else [], fundo=fv) for i, p in enumerate(Q4)]) for fn, fv in (("preto", (0, 0, 0)), ("branco", (255, 255, 255)))]
    lin += [(f"correções 16× {fn}\nK3.2 antes dos canais | K3.2", [F32.antes_depois(DK / "ORN149_ornament_K3.2_antes_dos_canais.png", PT["o"], CORR, fv), vazio(), vazio(), vazio()])
            for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [("correções 16× preto\nícone | cut-in A", [F32.antes_depois(PT["o"], cK, CORR, (0, 0, 0)), vazio(), vazio(), vazio()])]
    om = MK["ocupacao_miolo"]; vz = MK["vaos"]
    salva(c4, lin, "ORN149 PODRE — espaçamento, ocupação do miolo e canais vermelhos (ícone e cut-in A)", "ORN149_PODRE_K3.2_deriv_9_espacamento_miolo_canais_03dez.png",
          ["Menor/médio (px), K3.2: " + " · ".join(f"{p} {f2(x['menor'])}/{f2(x['vao_medio'])}" for p, x in vz.items()) + f". Miolo: massa {om['massa_de_letra_px2']} px², {om['px_brancos_no_icone']} px brancos.",
           "Canais: (23,70), (26,67), (26,68), (29,84), (36,82) — os 5 corrigidos na K3.2 (descontinuidade/furo). O cut-in A recompõe a matriz: as correções ficam (última linha: ícone | cut-in)."])
    # 10 pequeno J × K3.2
    Q = {"J — derivado formalizado (b29dd4ae)": JJ["m"], "K3.2 — derivado candidato": D / "ORN149_main.png"}
    mm, n = mapa_dif(JJ["m"], D / "ORN149_main.png", 8)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in Q.values()])] + [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in Q.values()]) for fn, fv in FUNDOS.items()]
    lin += [(f"letras 12× {fn}\ny 0–29, x 16–47", [cel(p, 12, LQ, fundo=fv) for p in Q.values()]) for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"), ("branco", (255, 255, 255)))]
    lin += [("letras 24× preto\ny 0–21, x 20–47", [cel(p, 24, (20, 0, 48, 22), fundo=(0, 0, 0)) for p in Q.values()])]
    lin += [(f"mapa J × K3.2 (8×)\n{n} px", [cel(np.array(mm), 1, fundo=None, grade=False), vazio()])]
    vJ = mJ["ORN149_main"]["vaos_entre_letras"]
    salva(list(Q), lin, "ORN149 PODRE — pequeno 64×48: J × K3.2", "ORN149_PODRE_K3.2_deriv_10_pequeno_J_x_K3.2_03dez.png",
          ["Brancura no vão (MAIOR = MAIS FECHADO; miolo das letras ≈ 185–211): K3.2 " + "; ".join(f"{k} {v[k]['novo']['brancura_no_vao']:.0f}" for k in v)
           + " · J " + "; ".join(f"{k} {vJ[k]['novo']['brancura_no_vao']:.0f}" for k in vJ) + ".",
           "D–R mais escuro na K3.2 = fase da grade (cai numa coluna de px), não vão mais largo: largura a meia profundidade 0,92 px (P–O 1,05, O–D 0,84, R–E 0,96). Perfis completos: "
           "podre_lettering_K3.2_conferencia_03dez/ (folhas 6/6b).",
           "O pequeno K3.2 é idêntico pixel a pixel à simulação apresentada na rodada K3.2."])
    # 11 tabela
    L = ["Arquivo               dim      cores  transp.  cor transparente     GIM   sha256 (16)        md5"]
    for nome, k, jj in (("ícone K3.2", "ORN149_ornament", "ORN149_ornament"), ("pequeno K3.2", "ORN149_main", "ORN149_main"),
                        ("cut-in A K3.2", "CUT_ORN149_A", "CUT_ORN149_A"), ("cut-in B K3.2", "CUT_ORN149_B", "CUT_ORN149_B")):
        x = med[k]; L.append(f"{nome:<21} {'×'.join(map(str, x['dimensoes'])):<8} {x['cores']:>5}  {x['transparentes']:>7}  {str(x['cor_transparente'][0]):<20} "
                             f"{x['ciclo_gim']['formato']}/{'ok' if x['ciclo_gim']['identico'] else 'FALHA'}  {x['sha256'][:16]}  {x['md5']}")
    for nome, k in (("ícone J", "ORN149_ornament"), ("pequeno J", "ORN149_main"), ("cut-in A J", "CUT_ORN149_A")):
        x = mJ[k]; L.append(f"{nome:<21} {'×'.join(map(str, x['dimensoes'])):<8} {x['cores']:>5}  {x['transparentes']:>7}  {str(x['cor_transparente'][0]):<20} "
                            f"{x['ciclo_gim']['formato']}/{'ok' if x['ciclo_gim']['identico'] else 'FALHA'}  {x['sha256'][:16]}  {x['md5']}")
    L += ["", "Pequeno            refinados  trocados  ≠ anterior   brancura no vão P–O / O–D / D–R / R–E"]
    for nome, x in (("K3.2", mq), ("J", mJ["ORN149_main"])):
        L.append(f"  {nome:<16} {x['px_miolo_refinado']:>9}  {x['px_trocados_pelo_refino']:>8}  {x['px_diferentes_do_pequeno_anterior']:>10}   "
                 + " / ".join(f"{x['vaos_entre_letras'][p]['novo']['brancura_no_vao']:.1f}" for p in ("P–O", "O–D", "D–R", "R–E")))
    L += ["", "Cut-in A           erro × composição (méd/máx)  erro paleta  fora da zona × matriz  verm. antigo  ≠ anterior  Pegou opaco = aprovado"]
    for nome, x in (("K3.2", ca), ("J", mJ["CUT_ORN149_A"])):
        L.append(f"  {nome:<16} {x['erro_quant_vs_composicao']['medio']:.2f} / {x['erro_quant_vs_composicao']['max']:.1f}{'':<17} {x['paleta']['erro_medio']:.2f}"
                 f"         {x['fora_da_zona_do_pegou_dif_a_matriz_max']:.1f}{'':<16} {x['vermelho_do_fundo_antigo_px']}            {x['px_diferentes_do_cut_anterior']}        {x['opacos_do_pegou_identicos_ao_cut_aprovado']}")
    L += ["", f"6 px (soma |Δα|) K3.2: ao aprovado A {s['ao_cut_aprovado']['A']} / B {s['ao_cut_aprovado']['B']} · à mediana A {s['a_mediana']['A']} / B {s['a_mediana']['B']}"
          f" · à camada A {s['a_camada_limpa']['A']} / B {s['a_camada_limpa']['B']}  (J: idêntico)",
          f"B × A: {cb['px_diferentes_de_A']} px; mesma paleta {cb['mesma_paleta_que_A']}",
          f"Comparação com as simulações da rodada K3.2: " + "; ".join(f"{k} {'idêntico' if v['identico_em_pixels'] else 'DIFERENTE'} ({v['px_diferentes']} px)"
                                                                         for k, v in med["comparacao_com_simulacoes_da_rodada_K3_2"].items()),
          "", "Matriz K3.2: " + f"letras D alt {MK['letras']['D']['alt']} / P {MK['letras']['P']['alt']} · miolo {om['massa_de_letra_px2']} px² · canais corrigidos {len(CORR)} · "
          f"depois: {MK['canais']['resumo_depois']}"]
    salva(["tabela"], [("derivados K3.2\n× J", [FDz.texto(L)])], "ORN149 PODRE — tabela técnica definitiva dos derivados", "ORN149_PODRE_K3.2_deriv_11_tabela_03dez.png", [])
    for p in saidas:
        dst = IF / "folhas" / p.name
        assert not dst.exists(), dst
        shutil.copy2(p, dst)


if __name__ == "__main__":
    main()
