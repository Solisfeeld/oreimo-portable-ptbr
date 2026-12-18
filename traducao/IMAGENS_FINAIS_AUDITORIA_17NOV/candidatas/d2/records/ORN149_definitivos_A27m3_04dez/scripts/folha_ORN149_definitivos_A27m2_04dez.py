#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — consolidação da MATRIZ A27m2 (aprovada definitivamente pelo Mike em 04/12; substitui a J e a K3.2). Só leitura.
Pequeno e cut-in = derivados CANDIDATOS (nenhuma aprovação registrada). J = formalizada no 22NOV_ao; K3.2 = aprovada em 03/12 e superada artisticamente.
  def_1   JP × EN × J × K3.2 × A27m2: ícone, pequeno e cut-in A a 1× (4 fundos) e 3× (cada fundo)
  def_2   ícone 6× nos quatro fundos            def_3   cut-in 6× nos quatro fundos
  def_4   pequeno: JP × EN × J × K3.2 × base dos Records × A27m2 — 1×, 6×, letras 12×/24×, mapas
  def_5   cut-in: cut aprovado do lote × J × K3.2 × A27m2 A × A27m2 B — 1×, 3×, 6×, Pegou 12×, mapas
  def_6   os 6 px de sombra a 24× (camada limpa, aprovado, J, A, B)
  def_7   detalhes 16×/24×: junção P–cabeça, pé do P, O e D, fundo e fumaça acima do P, caveira — J × K3.2 × A27m2
  def_8   posição da caveira e das letras (J × A27m2 sobrepostas) e espaçamento (pares 24×, menor segmento)
  def_9   canais vermelhos pela régua do ROTTEN — o DEFEITO CONCRETO encontrado na auditoria (origem: render da A27)
  def_10  mapas de diferença: A27m2 × J, × K3.2, × A27m, × A27_peP (ícone, pequeno, cut-in A)
  def_11  tabela de validação técnica (conferencia_tecnica.json)
Saída: ORN149_definitivos_A27m2_04dez/folhas/ (+ cópia em IF/folhas, sem sobrescrever).
  build/venv/bin/python folha_ORN149_definitivos_A27m2_04dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, CUT_APROVADO, cel, folha, rgba  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402
import folha_podre_lettering_desenho_03dez as FDz  # noqa: E402
import folha_podre_K3_1_03dez as F31  # noqa: E402
from folha_podre_derivados_K3_2_03dez import quatro, vazio, zoom_px, mapa_dif, ref, FUNDOS  # noqa: E402

D = C / "ORN149_definitivos_A27m2_04dez"; DER = C / "podre_derivados_A27m2_04dez"; FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"; K32 = C / "ORN149_definitivos_K3.2_03dez"
DM = C / "podre_lettering_J_A27m_04dez/A27m"; DP = C / "podre_lettering_J_A27_peP_04dez/A27_peP"; DA27 = C / "podre_lettering_J_anexo27_04dez/A27"
f2 = lambda v: f"{v:.2f}".replace(".", ",")
f1 = lambda v: f"{v:.1f}".replace(".", ",")
K = 8


def move(m, dy, dx):
    o = np.zeros_like(m); H, W = m.shape[:2]
    o[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = m[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]; return o


def marca(img, esc, caixa, pxs, cor=(0, 255, 255), fundo=(0, 0, 0), larg=3):
    return F31.caixa_em(cel(img, esc, caixa, fundo=fundo), esc, caixa, [(x, y, x + 1, y + 1) for y, x in pxs], cor=cor, larg=larg)


def contorno(m):
    return m & ~ndi.binary_erosion(m)


def main():
    FD.mkdir(exist_ok=True)
    au = json.loads((D / "conferencia_tecnica.json").read_text(encoding="utf-8"))
    med = json.loads((DER / "medidas.json").read_text(encoding="utf-8")); mq = med["ORN149_main"]; ca, cb = med["CUT_ORN149_A"], med["CUT_ORN149_B"]
    PT = {"o": D / "ORN149_ornament.png", "m": D / "ORN149_main.png", "c": D / "CUT_ORN149.png"}
    JJ = {"o": JD / "ORN149_ornament.png", "m": JD / "ORN149_main.png", "c": JD / "CUT_ORN149.png"}
    KK = {"o": K32 / "ORN149_ornament.png", "m": K32 / "ORN149_main.png", "c": K32 / "CUT_ORN149.png"}
    cols = ["JP", "EN", "J (formalizada, 22NOV_ao)", "K3.2 (superada)", "A27m2 (matriz aprovada)"]; cin = lambda k: [ref("jp", k), ref("en", k), JJ[k], KK[k], PT[k]]
    nota = ["Ícone = matriz A27m2 aprovada definitivamente pelo Mike em 04/12 (sha256 cbe8a72b…, md5 af4c623f…), cópia byte a byte. Pequeno e cut-in = derivados CANDIDATOS.",
            "J = derivados formalizados no 22NOV_ao; K3.2 = aprovada em 03/12, superada artisticamente (não entra no manifesto). Xadrez = transparência. Nada formalizado."]
    saidas = []

    def salva(colunas, linhas, titulo, nome, notas):
        p = FD / nome
        assert not p.exists(), p
        folha(colunas, linhas, titulo, p, notas); saidas.append(p)

    # 1
    lin = [(f"{n} 1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in cin(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c"))]
    lin += [(f"{n} 3× {fn}", [cel(p, 3, fundo=fv) for p in cin(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c")) for fn, fv in FUNDOS.items()]
    salva(cols, lin, "ORN149 PODRE — A27m2 e derivados: JP × EN × J × K3.2 × A27m2 (1× e 3×) — 04/12", "ORN149_PODRE_A27m2_def_1_JP_EN_J_K3.2_A27m2_1x_3x_04dez.png", nota)
    # 2, 3
    salva(cols, [(f"ícone 6× {fn}", [cel(p, 6, fundo=fv) for p in cin("o")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — ícone 128×128 a 6× (A27m2 = matriz aprovada)", "ORN149_PODRE_A27m2_def_2_icone_6x_04dez.png", nota[:1])
    salva(cols, [(f"cut-in 6× {fn}", [cel(p, 6, fundo=fv) for p in cin("c")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — cut-in 128×128 a 6× (A, candidato principal)", "ORN149_PODRE_A27m2_def_3_cutin_6x_04dez.png", nota)
    # 4 pequeno
    PQ = [ref("jp", "m"), ref("en", "m"), JJ["m"], KK["m"], DER / "ORN149_main_base_records.png", PT["m"]]
    cq = ["JP", "EN", "J (formalizado)", "K3.2 (superado)", "A27m2 base dos Records (sem refino)", "A27m2 (refino localizado)"]
    LQ = (16, 0, 48, 30)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in PQ])] + [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in PQ]) for fn, fv in FUNDOS.items()]
    lin += [(f"letras 12× {fn}\ny 0–29, x 16–47", [cel(p, 12, LQ, fundo=fv) for p in PQ]) for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"), ("branco", (255, 255, 255)))]
    lin += [("P–O–D 24× preto\ny 0–21, x 18–41", [cel(p, 24, (18, 0, 42, 22), fundo=(0, 0, 0)) for p in PQ])]
    mp = lambda n: np.array(Image.open(D / "mapas" / n).convert("RGB"))
    mJm, nJm = mapa_dif(JJ["m"], PT["m"], 8); mKm, nKm = mapa_dif(KK["m"], PT["m"], 8)
    lin += [("mapas 8×\nA27m2 × J | A27m2 × K3.2 |\nrefino × base", [vazio(), vazio(), mJm, mKm, vazio(), cel(mp("mapa_pequeno_refino_x_base.png"), 1, fundo=None, grade=False)])]
    lg = au["ORN149_main.png"]["legibilidade"]
    salva(cq, lin, "ORN149 PODRE — pequeno 64×48: J × K3.2 × A27m2 (método do refino localizado)", "ORN149_PODRE_A27m2_def_4_pequeno_04dez.png",
          [f"Refino: {mq['px_miolo_refinado']} px no miolo (cobertura ≥ 0,65); {mq['px_trocados_pelo_refino']} trocam em relação à base. {mq['cores']} cores, paleta do pequeno EN; colunas 48–63 transparentes.",
           "Brancura no vão (G·α/255; MAIOR = MAIS FECHADO; miolo das letras ≈ 184–208): A27m2 " + "; ".join(f"{k} {v:.0f}" for k, v in lg["A27m2_brancura_nos_vaos"].items())
           + " · J " + "; ".join(f"{k} {v:.0f}" for k, v in lg["J_brancura_nos_vaos"].items()) + " · K3.2 " + "; ".join(f"{k} {v:.0f}" for k, v in lg["K3_2_brancura_nos_vaos"].items())
           + f" · ROTTEN pior {lg['EN_pior_vao']:.0f}.",
           f"Pequeno A27m2 idêntico byte a byte à simulação da rodada A27m2. Mapas: A27m2 × J {nJm} px; × K3.2 {nKm} px."])
    # 5 cut-ins
    CT = [CUT_APROVADO, JJ["c"], KK["c"], PT["c"], D / "alternativa_B/CUT_ORN149.png"]
    cc = ["cut aprovado do lote (fundo antigo)", "J (formalizado)", "K3.2 A (superado)", "A27m2 A — camada limpa (principal)", "A27m2 B — 6 px experimentais"]
    peg = np.load(C / "podre_pegou_limpo_02dez/camada_pegou.npz")["L"][..., 3] > 2; ys, xs = np.nonzero(peg)
    PG = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    lin = [("1× (4 fundos)", [quatro(p, 1) for p in CT])] + [(f"3× {fn}", [cel(p, 3, fundo=fv) for p in CT]) for fn, fv in FUNDOS.items()]
    lin += [(f"6× {fn}", [cel(p, 6, fundo=fv) for p in CT]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    lin += [(f"Pegou {fn}\ny {PG[1]}–{PG[3] - 1}, x {PG[0]}–{PG[2] - 1}", [cel(p, 12 if PG[2] - PG[0] < 70 else 8, PG, fundo=fv) for p in CT]) for fn, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    m4 = lambda n: cel(mp(n), 1, fundo=None, grade=False)
    lin += [("mapas 4×\n(ícone A27m2 × J | A × J | B × A)", [m4("mapa_icone_novo_x_anterior.png"), vazio(), vazio(), m4("mapa_cut_A_x_anterior.png"), m4("mapa_cut_B_x_A.png")])]
    ra = au["CUT_ORN149.png"]
    salva(cc, lin, "ORN149 PODRE — cut-in: cut aprovado × J × K3.2 × A27m2 A × A27m2 B (04/12)", "ORN149_PODRE_A27m2_def_5_cutin_A_B_04dez.png",
          [f"A e B: opacos do Pegou idênticos ao cut aprovado; {ca['cores']} cores; transparente (221,0,0,0); erro × composição exata médio {f2(ca['erro_quant_vs_composicao']['medio'])} "
           f"(máx. {f1(ca['erro_quant_vs_composicao']['max'])}); vermelho do fundo antigo: {ca['vermelho_do_fundo_antigo_px']} px. B difere de A em {cb['px_diferentes_de_A']} px.",
           f"Camada do Pegou: {ra['camada_pegou']['componentes_visiveis']} componente, {ra['camada_pegou']['px_soltos_fora_do_componente_principal']} px soltos, "
           f"{ra['camada_pegou']['rosados_ou_vermelhos']} rosados (R−GB máx. {f2(ra['camada_pegou']['tom_R_menos_GB_max'])}). Cut-in A idêntico byte a byte à simulação da rodada A27m2.",
           "Mapas: col. 1 = ícone A27m2 × ícone J (o que a matriz mudou); col. 4 = A × J; col. 5 = B × A (só os px da sombra)."])
    # 6 seis px
    LA = DER / "camadas/pegou_isolado_A.png"
    SX = [LA, CUT_APROVADO, JJ["c"], PT["c"], D / "alternativa_B/CUT_ORN149.png"]
    rows = au["seis_px_A_x_B"]["linhas"]; s = au["seis_px_A_x_B"]["soma_dif_abs_alfa"]
    lin = [(f"({y},{x}) 24×\ncamada {f1(r['camada_limpa'])}\nmediana {f1(r['mediana_cutins_fundo_vazio'])}\naprovado {r['cut_aprovado_ORN149']}\n"
            f"A {r['A']} · B {r['B']}\nexperimental {r['experimental']}", [zoom_px(p, y, x) for p in SX]) for ((y, x), _, _), r in zip(SEIS, rows)]
    salva(["camada limpa (A)", "cut aprovado (lote)", "J (formalizado, A)", "A27m2 A", "A27m2 B"], lin,
          "ORN149 PODRE — os 6 px de sombra do Pegou a 24× (alfa escrito no px, contorno azul) — reconfirmação A × B", "ORN149_PODRE_A27m2_def_6_seis_px_04dez.png",
          [f"Soma |Δα| dos 6 px — ao cut aprovado: A {s['ao_cut_aprovado']['A']} × B {s['ao_cut_aprovado']['B']}; à mediana dos cut-ins com fundo vazio: "
           f"A {f1(s['a_mediana']['A'])} × B {f1(s['a_mediana']['B'])}; à camada limpa: A {f1(s['a_camada_limpa']['A'])} × B {f1(s['a_camada_limpa']['B'])}.",
           "Idênticas às da J e da K3.2 (os 6 px ficam fora das letras; a sombra é a mesma camada). A mais perto nas três réguas; B = só alternativa experimental documentada."])
    # 7 detalhes
    J3 = [JJ["o"], KK["o"], PT["o"]]; c3 = ["J (formalizada)", "K3.2 (superada)", "A27m2 (aprovada)"]
    Z = [("junção P–cabeça 16× preto\ny 4–43, x 40–67", 16, (40, 4, 68, 44), (0, 0, 0)), ("junção P–cabeça 16× xadrez", 16, (40, 4, 68, 44), "xadrez"),
         ("pé do P 24× preto\ny 32–47, x 48–65", 24, (48, 32, 66, 48), (0, 0, 0)), ("pé do P 24× xadrez", 24, (48, 32, 66, 48), "xadrez"),
         ("O e D 16× preto\ny 12–49, x 64–105", 16, (64, 12, 106, 50), (0, 0, 0)), ("O e D 16× xadrez", 16, (64, 12, 106, 50), "xadrez"),
         ("fundo e fumaça acima do P\n16× preto · y 0–17, x 44–83", 16, (44, 0, 84, 18), (0, 0, 0)), ("fundo acima do P 16× xadrez", 16, (44, 0, 84, 18), "xadrez"),
         ("caveira 12× preto\ny 40–71, x 58–89", 12, (58, 40, 90, 72), (0, 0, 0)), ("caveira 12× xadrez", 12, (58, 40, 90, 72), "xadrez")]
    lin = [(r, [cel(p, e, cx, fundo=fv) for p in J3]) for r, e, cx, fv in Z]
    cd = au["cadeia"]
    salva(c3, lin, "ORN149 PODRE — detalhes: junção P–cabeça, pé do P, O e D, fundo acima do P, caveira (mesmas coordenadas)", "ORN149_PODRE_A27m2_def_7_detalhes_04dez.png",
          ["Mesmas coordenadas nas três colunas: a A27m2 tem as letras da J 3 px abaixo / 1 px à direita e a caveira 1 px abaixo / 1 px à esquerda (posição do anexo 27).",
           f"Junção: borda vermelha contínua em {au['borda_vermelha_cabeca_P']['linhas_verificadas']} linhas; 0 px escuros encostando no P (A27_peP tinha "
           f"{au['juncao_P_cabeca']['escuros_A27_peP_antes']}). Haste x 54 (19 px do Mike) idêntica à A27m. Pé = A27_peP. O = A27r + 3 px da base (Paint).",
           f"Fundo acima do P: 0 px com alfa 0 na faixa de 3 px; emenda da área refeita: salto máx. {f1(au['fundo_acima_do_P']['emenda_area_refeita']['salto_max_na_borda'])} "
           f"≤ variação natural do vórtice (p99 {f1(au['fundo_acima_do_P']['emenda_area_refeita']['vortice_natural_p99'])})."])
    # 8 posição e espaçamento
    import podre_lettering_rodada_final_03dez as RF
    jp, en_, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); LK = dict(np.load(K32 / "camadas/K3.2_letras_8x.npz")); LA2 = dict(np.load(DM / "letras_8x.npz"))
    um = lambda m: np.array(Image.fromarray((m * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 128
    a = np.array(cel(PT["o"], 1, fundo=(0, 0, 0))).astype(float) * 0.45
    for m, c in ((np.logical_or.reduce([um(LJ[k]) for k in "PODRE"]), (255, 220, 0)), (np.logical_or.reduce([um(LA2[k]) for k in "PODRE"]), (0, 255, 255)),
                 (cranH, (255, 120, 0)), (move(cranH, 1, -1), (0, 255, 90))):
        a[contorno(m)] = c
    sob = Image.fromarray(a.astype(np.uint8)).resize((768, 768), Image.NEAREST)
    cv = cd["caveira"]["posicao"]
    lin = [("sobreposição 6×\namarelo = letras J\nciano = letras A27m2\nlaranja = caveira J\nverde = caveira A27m2", [sob, vazio(), vazio()])]
    lin += [(f"{par}\n24× preto", [cel(p, 24, cx, fundo=(0, 0, 0)) for p in J3]) for par, cx in F31.PARES.items()]
    lin += [("máscaras + menor\nsegmento de cada par", [F31.segmentos("J", LJ, F31.LET), F31.segmentos("K3.2", LK, F31.LET), F31.segmentos("A27m2", LA2, F31.LET)])]
    ea = au["espacamentos"]
    linha = lambda kk: " · ".join(f"{p} {f2(x['menor'])}/{f2(x['vao_medio'])}" for p, x in kk.items())
    salva(c3, lin, "ORN149 PODRE — posição (caveira e letras) e espaçamento óptico", "ORN149_PODRE_A27m2_def_8_posicao_espacamento_04dez.png",
          ["Menor / vão médio (px) — A27m2: " + linha(ea["A27m2"]) + ".", "J: " + linha(ea["J"]) + " · K3.2: " + linha(ea["K3_2"]) + ".",
           "ROTTEN (EN): " + linha(ea["ROTTEN"]) + ". Alvo do vão médio 3,55. A27m2 = J nos pares D–R e R–E; P–O e O–D mudam pelo O da A27r.",
           "Caveira: " + json.dumps(cv, ensure_ascii=False)[:230]])
    # 9 canais — defeito concreto
    cn = au["canais_vermelhos"]; orig = cn["origem_dos_px_sinalizados"]
    A27 = DA27 / "ORN149_ornament_J_A27.png"; Jt = move(rgba(JJ["o"]), 3, 1)
    dA = [(d["y"], d["x"]) for d in cn["A27m2"]["defeitos"]]; dJ = [(d["y"], d["x"]) for d in cn["J"]["defeitos"]]
    LET = F31.LET
    lin = [(f"lettering 12× {fn}\nciano = descontinuidade\nou furo (régua\ndo ROTTEN)", [marca(JJ["o"], 12, LET, dJ, fundo=fv), marca(KK["o"], 12, LET, [], fundo=fv),
                                                                                         marca(PT["o"], 12, LET, dA, fundo=fv)]) for fn, fv in (("preto", (0, 0, 0)), ("branco", (255, 255, 255)))]
    for o in orig:
        y, x = o["px"]; cx = (x - 4, y - 4, x + 5, y + 5)
        al = o["alfa"]
        rot = (f"({y},{x}) {o['classe_A27m2']}\ncanal {f2(o['largura_canal_px'])} px\nmín. ROTTEN {o['alfa_minimo_ROTTEN'] or '—'}\n"
               f"α J {al['J_transladada_(3,1)']} · A27 {al['A27']}\nα A27m {al['A27m']} · A27m2 {al['A27m2']}\n" + o["origem"].replace(" (classe natural)", "\n(classe natural)"))
        lin.append((rot, [F31.caixa_em(zoom_px(Jt, y, x, esc=20, r=4, fundo=(0, 0, 0)), 1, None, []), zoom_px(rgba(A27), y, x, esc=20, r=4, fundo=(0, 0, 0)),
                          zoom_px(rgba(PT["o"]), y, x, esc=20, r=4, fundo=(0, 0, 0))]))
    lin.append(("cut-in A 12× preto\n(o defeito passa\nao cut-in)", [marca(JJ["c"], 12, LET, dJ), marca(KK["c"], 12, LET, []), marca(PT["c"], 12, LET, dA)]))
    salva(["J (col. 1 dos zooms: J transladada 3,1)", "K3.2 (col. 2 dos zooms: A27, anexo 27)", "A27m2"], lin,
          "ORN149 PODRE — DEFEITO CONCRETO: canais vermelhos entre letras (régua do ROTTEN) — matriz NÃO alterada", "ORN149_PODRE_A27m2_def_9_canais_DEFEITO_04dez.png",
          ["Régua do ROTTEN (rodada K): canal < 3 px → alfa ≥ 191; 3–4 px → alfa ≥ 104. A27m2: " + ", ".join(f"{k} {v}" for k, v in cn["A27m2"]["resumo"].items())
           + f". J: {cn['J']['resumo']}. K3.2: {cn['K3.2']['resumo']} (sem defeitos: corrigidos na K3.2).",
           "Pior caso: (38,98) no canal D–R, alfa 11 (furo), entre (37,98) α 111 e (39,98) α 112 → risco escuro de 3 px entre D e R sobre fundo escuro. Na J (mesmo px transladado) era 202/190/228.",
           "P–O: (25,72) α 109 e (28,69) α 111 (J: 202 e 193). Os quatro surgiram no render da A27 (anexo 27) e seguiram sem mudança até a A27m2. (32,84) α 162 já vem da J (149).",
           "Nada foi corrigido: a matriz aprovada fica byte a byte. Decisão do Mike."])
    # 10 mapas
    Am = DM / "ORN149_ornament_J_A27m.png"; AP = DP / "ORN149_ornament_J_A27_peP.png"
    lin = []
    for nome, p_ref in (("× J (formalizada)", JJ), ("× K3.2", KK)):
        cel3 = []
        for k, esc in (("o", 3), ("m", 6), ("c", 3)):
            mm, n = mapa_dif(p_ref[k], PT[k], esc); t = Image.new("RGB", (mm.width, mm.height + 18), (70, 70, 70)); t.paste(mm, (0, 18))
            ImageDraw.Draw(t).text((2, 2), f"{n} px diferentes", fill=(255, 255, 255)); cel3.append(t)
        lin.append((f"A27m2 {nome}", cel3))
    for nome, p_ref in (("× A27m (só os 4 px)", Am), ("× A27_peP (áreas da A27m)", AP)):
        mm, n = mapa_dif(p_ref, PT["o"], 3); t = Image.new("RGB", (mm.width, mm.height + 18), (70, 70, 70)); t.paste(mm, (0, 18))
        ImageDraw.Draw(t).text((2, 2), f"{n} px diferentes", fill=(255, 255, 255)); lin.append((f"ícone A27m2 {nome}", [t, vazio(), vazio()]))
    salva(["ícone 3×", "pequeno 6×", "cut-in A 3×"], lin, "ORN149 PODRE — mapas de diferença (pré-multiplicado; vermelho→amarelo, ganho 40)",
          "ORN149_PODRE_A27m2_def_10_mapas_04dez.png", ["A27m2 × A27m = exatamente os 4 px do último retoque do Mike. A27m2 × A27_peP = só dentro das áreas de correção da A27m + os 4 px."])
    # 11 tabela
    L = ["Arquivo                       dim      cores  transp.  cor transparente      GIM    sha256                                                            md5"]
    for nome in ("ORN149_ornament.png", "ORN149_main.png", "CUT_ORN149.png", "alternativa_B/CUT_ORN149.png"):
        x = au[nome]; L.append(f"{nome:<29} {'×'.join(map(str, x['dimensoes'])):<8} {x['cores']:>5}  {x['transparentes']:>7}  {str(x['cor_transparente'][0]):<21} "
                               f"{x['ciclo_gim']['formato']}/{'ok' if x['ciclo_gim']['identico'] else 'FALHA'}  {x['sha256']}  {x['md5']}")
    L += ["", "Verificação                                                         resultado"]
    for k, v in au["verificacoes"].items():
        L.append(f"  {k:<66} {'ok' if v else 'DEFEITO — ver def_9 / conferencia_tecnica.json'}")
    L += ["", f"Defeitos concretos: {', '.join(au['defeitos_concretos']) or 'nenhum'}", "Matriz preservada byte a byte: " + str(au["ORN149_ornament.png"]["matriz_A27m2_preservada_byte_a_byte"]),
          "Pequeno e cut-in: derivados CANDIDATOS (nenhuma aprovação registrada). Nada formalizado; 22NOV_ao, A3, ISOs e builds intocados."]
    salva(["tabela"], [("validação técnica\nA27m2", [FDz.texto(L)])], "ORN149 PODRE — tabela de validação técnica (A27m2 e derivados)", "ORN149_PODRE_A27m2_def_11_tabela_04dez.png", [])
    for p in saidas:
        dst = IF / "folhas" / p.name
        assert not dst.exists(), dst
        shutil.copy2(p, dst)


if __name__ == "__main__":
    main()
