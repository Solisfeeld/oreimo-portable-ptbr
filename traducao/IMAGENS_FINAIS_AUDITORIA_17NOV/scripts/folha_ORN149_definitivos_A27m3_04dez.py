#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — consolidação da A27m3 = A27m2 (aprovada artisticamente) + 5 px de canal vermelho corrigidos. Só leitura.
A27m3, pequeno e cut-in = CANDIDATOS (aguardam a aprovação final do Mike).
  m3_1   JP × EN × J × A27m2 × A27m3: ícone, pequeno e cut-in A a 1× (4 fundos) e 3× (cada fundo)
  m3_2   ícone 6× nos quatro fundos            m3_3   cut-in 6× nos quatro fundos
  m3_4   os 5 px antes (A27m2) e depois (A27m3), individualmente a 24×, em preto, xadrez, branco e cinza (alfa escrito no px)
  m3_5   canais × ROTTEN original: lettering 12× (A27m2 com os defeitos, A27m3 com os px corrigidos, EN), a observação (39,98)
  m3_6   mapa exato dos 5 px alterados (ícone inteiro 4× e lettering 12×)
  m3_7   A27m2 × A27m3 lado a lado: ícone 3×/6× e lettering 12× nos quatro fundos
  m3_8   derivados anteriores (A27m2) × novos (A27m3): pequeno, cut-in A e B, com mapas
  m3_9   os 6 px de sombra do Pegou a 24× (A e B), reconfirmação
  m3_10  tabela completa da auditoria técnica
Saída: ORN149_definitivos_A27m3_04dez/folhas/ (+ cópia em IF/folhas, sem sobrescrever) e folhas/nativos/ (PNGs individuais 1×).
  build/venv/bin/python folha_ORN149_definitivos_A27m3_04dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, CUT_APROVADO, cel, folha, rgba  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402
import folha_podre_lettering_desenho_03dez as FDz  # noqa: E402
import folha_podre_K3_1_03dez as F31  # noqa: E402
from folha_podre_derivados_K3_2_03dez import quatro, vazio, zoom_px, mapa_dif, ref, FUNDOS  # noqa: E402

D = C / "ORN149_definitivos_A27m3_04dez"; DER = C / "podre_derivados_A27m3_04dez"; A2C = C / "ORN149_definitivos_A27m2_04dez"; FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"
CINCO = [(38, 98), (37, 98), (25, 72), (28, 69), (32, 84)]
LET = F31.LET
f1 = lambda v: f"{v:.1f}".replace(".", ",")
f2 = lambda v: f"{v:.2f}".replace(".", ",")


def marca(img, esc, caixa, pxs, cor=(0, 255, 255), fundo=(0, 0, 0), larg=3):
    return F31.caixa_em(cel(img, esc, caixa, fundo=fundo), esc, caixa, [(x, y, x + 1, y + 1) for y, x in pxs], cor=cor, larg=larg)


def rotulo(im, txt):
    t = Image.new("RGB", (im.width, im.height + 18), (70, 70, 70)); t.paste(im, (0, 18)); ImageDraw.Draw(t).text((2, 2), txt, fill=(255, 255, 255)); return t


def main():
    FD.mkdir(exist_ok=True)
    au = json.loads((D / "conferencia_tecnica.json").read_text(encoding="utf-8"))
    med = json.loads((DER / "medidas.json").read_text(encoding="utf-8")); m3 = json.loads((C / "podre_lettering_J_A27m3_04dez/A27m3/medidas.json").read_text(encoding="utf-8"))
    PT = {"o": D / "ORN149_ornament.png", "m": D / "ORN149_main.png", "c": D / "CUT_ORN149.png"}
    A2 = {"o": A2C / "ORN149_ornament.png", "m": A2C / "ORN149_main.png", "c": A2C / "CUT_ORN149.png"}
    JJ = {"o": JD / "ORN149_ornament.png", "m": JD / "ORN149_main.png", "c": JD / "CUT_ORN149.png"}
    cols = ["JP", "EN", "J (formalizada, 22NOV_ao)", "A27m2 (aprovada artisticamente)", "A27m3 (5 px de canal corrigidos)"]
    cin = lambda k: [ref("jp", k), ref("en", k), JJ[k], A2[k], PT[k]]
    nota = ["A27m3 = A27m2 com os 5 px de canal vermelho corrigidos (opção B autorizada pelo Mike, 04/12): sha256 84d36b9c…, md5 871a5a95…. Nada além disso mudou.",
            "A27m3, pequeno e cut-in = CANDIDATOS (aguardam a aprovação final do Mike). Nada formalizado. Xadrez = transparência."]
    saidas = []

    def salva(colunas, linhas, titulo, nome, notas):
        p = FD / nome
        assert not p.exists(), p
        folha(colunas, linhas, titulo, p, notas); saidas.append(p)

    # 1
    lin = [(f"{n} 1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in cin(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c"))]
    lin += [(f"{n} 3× {fn}", [cel(p, 3, fundo=fv) for p in cin(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c")) for fn, fv in FUNDOS.items()]
    salva(cols, lin, "ORN149 PODRE — JP × EN × J × A27m2 × A27m3 (1× e 3×) — 04/12", "ORN149_PODRE_A27m3_m3_1_JP_EN_J_A27m2_A27m3_1x_3x_04dez.png", nota)
    # 2, 3
    salva(cols, [(f"ícone 6× {fn}", [cel(p, 6, fundo=fv) for p in cin("o")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — ícone 128×128 a 6×", "ORN149_PODRE_A27m3_m3_2_icone_6x_04dez.png", nota[:1])
    salva(cols, [(f"cut-in 6× {fn}", [cel(p, 6, fundo=fv) for p in cin("c")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — cut-in 128×128 a 6× (A, candidato principal)", "ORN149_PODRE_A27m3_m3_3_cutin_6x_04dez.png", nota)
    # 4 os 5 px
    a2, a3 = rgba(A2["o"]), rgba(PT["o"]); cc = {tuple(q["px"]): q for q in m3["correcao_canais"]}
    c4 = []
    for fn, fv in FUNDOS.items():
        c4 += [f"A27m2 {fn}", f"A27m3 {fn}"]
    lin = []
    for y, x in CINCO:
        q = cc[(y, x)]
        rot = (f"({y},{x}) {q['onde']}\n{q['classe_antes']}, canal {f2(q['largura_canal_px'])} px\nmín. ROTTEN {q['alfa_minimo_ROTTEN']}\n"
               f"antes {','.join(map(str, q['A27m2']))}\ndepois {','.join(map(str, q['A27m3']))}\nJ transl. α {q['J_transladada'][3]}")
        cel8 = []
        for fn, fv in FUNDOS.items():
            cel8 += [zoom_px(a2, y, x, esc=24, r=5, fundo=fv), zoom_px(a3, y, x, esc=24, r=5, fundo=fv)]
        lin.append((rot, cel8))
    salva(c4, lin, "ORN149 PODRE — os 5 px corrigidos, antes (A27m2) e depois (A27m3), a 24× (contorno azul = px; número = alfa)",
          "ORN149_PODRE_A27m3_m3_4_cinco_px_24x_04dez.png",
          ["Critério da K3.2 (canais_podre_03dez.corrige, sem alteração): média ponderada por alfa dos vizinhos 8-conexos de contorno vermelho puro "
           "(R ≥ 200, G e B ≤ 16, α ≥ 128), fora das letras e dos outros defeitos; cor já existente mais próxima (erro ≤ 3).",
           "Régua do ROTTEN original: canal < 3 px → alfa ≥ 191; 3–4 px → ≥ 104. Depois da correção os 5 px ficam acima do mínimo; nenhum outro px mudou."])
    # 5 canais × ROTTEN
    cn = au["canais_vermelhos"]; dA2 = [(d["y"], d["x"]) for d in cn["A27m2"]["defeitos"]]
    en = ref("en", "o")
    lin = [(f"lettering 12× {fn}\nciano = px de canal\n(defeito na A27m2;\ncorrigido na A27m3)", [marca(A2["o"], 12, LET, dA2, fundo=fv), marca(PT["o"], 12, LET, CINCO, fundo=fv),
                                                                                                  cel(en, 12, LET, fundo=fv)]) for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"), ("branco", (255, 255, 255)))]
    iso = cn["px_isolados_alfa_lt_200"]["A27m3"]
    lin.append(("observação (39,98)\nα 112, transição de\ncontorno (canal 3,13 px,\nmín. 104); fora dos 5\nautorizados: NÃO alterado",
                [zoom_px(a2, 39, 98, esc=24, r=5, fundo=(0, 0, 0)), zoom_px(a3, 39, 98, esc=24, r=5, fundo=(0, 0, 0)), zoom_px(a3, 39, 98, esc=24, r=5, fundo="xadrez")]))
    salva(["A27m2 (antes)", "A27m3 (depois)", "EN — ROTTEN original (referência dos canais)"], lin,
          "ORN149 PODRE — canais vermelhos entre letras: A27m2 × A27m3 × ROTTEN original", "ORN149_PODRE_A27m3_m3_5_canais_ROTTEN_04dez.png",
          [f"A27m2: {cn['A27m2']['resumo']} · A27m3: {cn['A27m3']['resumo']} (0 descontinuidade, 0 furo). Ocorrências naturais (fios do vórtice): "
           f"{cn['ocorrencias_naturais_da_A27m2']['n']}, byte a byte iguais à A27m2.",
           "No ROTTEN, os canais estreitos entre letras são vermelho contínuo (régua: < 3 px → α ≥ 191). Na A27m3 os 5 px passam a seguir a régua.",
           "Px de canal isolados (α < 200 cercado de α ≥ 200) na A27m3: " + ", ".join(f"({i['px'][0]},{i['px'][1]}) α {i['alfa']}" for i in iso)
           + ". (39,98) era a ponta de baixo do risco 111/11/112 do D–R; (52,108) e (59,105) vêm da J (196 e 162). Decisão do Mike (última linha)."])
    # 6 mapa exato
    mp = np.zeros((128, 128, 3), np.uint8); mp[...] = (25, 25, 25)
    for y, x in CINCO:
        mp[y, x] = (255, 170, 0)
    big = Image.fromarray(np.kron(mp, np.ones((4, 4, 1), np.uint8))); d = ImageDraw.Draw(big)
    for y, x in CINCO:
        d.rectangle((x * 4 - 6, y * 4 - 6, x * 4 + 9, y * 4 + 9), outline=(0, 220, 255), width=2); d.text((x * 4 + 12, y * 4 - 4), f"({y},{x})", fill=(255, 255, 255))
    mc, n = mapa_dif(A2["o"], PT["o"], 4)
    lin = [("mapa exato 4×\n(laranja = px alterado)", [big, rotulo(mc, f"diferença pré-mult. A27m2 × A27m3: {n} px"), cel(rgba(PT["o"]) * np.array([1, 1, 1, 1.0]), 4, fundo=(0, 0, 0))]),
           ("lettering 12× preto\n(ciano = os 5 px)", [marca(PT["o"], 12, LET, CINCO), vazio(), vazio()])]
    salva(["mapa dos px alterados", "diferença (ganho 40)", "A27m3 4× preto"], lin, "ORN149 PODRE — mapa exato dos 5 px alterados (A27m3 × A27m2)",
          "ORN149_PODRE_A27m3_m3_6_mapa_cinco_px_04dez.png", ["A27m3 × A27m2: exatamente (25,72), (28,69), (32,84), (37,98), (38,98). 0 px fora deles."])
    # 7 A27m2 × A27m3 lado a lado
    lin = [(f"ícone 3× {fn}", [cel(A2["o"], 3, fundo=fv), cel(PT["o"], 3, fundo=fv)]) for fn, fv in FUNDOS.items()]
    lin += [(f"lettering 12× {fn}", [cel(A2["o"], 12, LET, fundo=fv), cel(PT["o"], 12, LET, fundo=fv)]) for fn, fv in FUNDOS.items()]
    salva(["A27m2 (aprovada artisticamente)", "A27m3"], lin, "ORN149 PODRE — A27m2 × A27m3 (só os 5 px de canal mudam)", "ORN149_PODRE_A27m3_m3_7_A27m2_x_A27m3_04dez.png", nota[:1])
    # 8 derivados anteriores × novos
    lin = []
    for nome, a_, b_, esc, fundos in (("pequeno", A2["m"], PT["m"], 8, ("preto", "xadrez", "branco", "cinza")), ("cut-in A", A2["c"], PT["c"], 3, ("preto", "xadrez", "branco", "cinza")),
                                      ("cut-in B", A2C / "alternativa_B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png", 3, ("preto", "xadrez"))):
        mm, n = mapa_dif(a_, b_, esc)
        for i, fn in enumerate(fundos):
            lin.append((f"{nome} {esc}× {fn}" + (f"\n{n} px diferentes" if i == 0 else ""), [cel(a_, esc, fundo=FUNDOS[fn]), cel(b_, esc, fundo=FUNDOS[fn]), mm if i == 0 else vazio()]))
    lin.append(("pequeno 1× e cut-in 1×\n(4 fundos)", [quatro(A2["m"], 1), quatro(PT["m"], 1), vazio()]))
    lin.append(("", [quatro(A2["c"], 1), quatro(PT["c"], 1), vazio()]))
    dv = au["derivados_x_A27m2"]
    salva(["derivados da A27m2", "derivados da A27m3", "diferença (pré-mult., ganho 40→amarelo)"], lin, "ORN149 PODRE — derivados anteriores (A27m2) × novos (A27m3)",
          "ORN149_PODRE_A27m3_m3_8_derivados_A27m2_x_A27m3_04dez.png",
          [f"Mesmo pipeline (podre_derivados_F1_03dez.py). Cut-in A e B: só os 5 px. Pequeno: {len(dv['ORN149_main.png']['px'])} px, todos a ≤ "
           f"{f2(dv['ORN149_main.png']['distancia_max_ao_px_corrigido_mais_proximo_em_px_do_icone'])} px (do ícone) de um px corrigido (redução 128→48 + refino no miolo).",
           f"Pequeno e cut-in A da A27m3 idênticos byte a byte às simulações da rodada A27m3."])
    # 9 seis px
    LA = DER / "camadas/pegou_isolado_A.png"
    SX = [LA, CUT_APROVADO, A2["c"], PT["c"], D / "alternativa_B/CUT_ORN149.png"]
    rows = au["seis_px_A_x_B"]["linhas"]; s = au["seis_px_A_x_B"]["soma_dif_abs_alfa"]
    lin = [(f"({y},{x}) 24×\ncamada {f1(r['camada_limpa'])}\nmediana {f1(r['mediana_cutins_fundo_vazio'])}\naprovado {r['cut_aprovado_ORN149']}\n"
            f"A {r['A']} · B {r['B']}\nexperimental {r['experimental']}", [zoom_px(p, y, x) for p in SX]) for ((y, x), _, _), r in zip(SEIS, rows)]
    salva(["camada limpa (A)", "cut aprovado (lote)", "A27m2 A", "A27m3 A", "A27m3 B"], lin, "ORN149 PODRE — os 6 px de sombra do Pegou a 24× — reconfirmação A × B",
          "ORN149_PODRE_A27m3_m3_9_seis_px_04dez.png",
          [f"Soma |Δα| — ao cut aprovado: A {s['ao_cut_aprovado']['A']} × B {s['ao_cut_aprovado']['B']}; à mediana: A {f1(s['a_mediana']['A'])} × B {f1(s['a_mediana']['B'])}; "
           f"à camada limpa: A {f1(s['a_camada_limpa']['A'])} × B {f1(s['a_camada_limpa']['B'])}. Iguais aos da A27m2, da K3.2 e da J. A candidata principal; B experimental."])
    # 10 tabela
    L = ["Arquivo                       dim      cores  transp.  cor transparente      GIM    sha256                                                            md5"]
    for nome in ("ORN149_ornament.png", "ORN149_main.png", "CUT_ORN149.png", "alternativa_B/CUT_ORN149.png"):
        x = au[nome]; L.append(f"{nome:<29} {'×'.join(map(str, x['dimensoes'])):<8} {x['cores']:>5}  {x['transparentes']:>7}  {str(x['cor_transparente'][0]):<21} "
                               f"{x['ciclo_gim']['formato']}/{'ok' if x['ciclo_gim']['identico'] else 'FALHA'}  {x['sha256']}  {x['md5']}")
    L += ["", "As 20 verificações da auditoria (as mesmas da A27m2)                  resultado"]
    for k, v in au["verificacoes"].items():
        L.append(f"  {k:<68} {'ok' if v else 'FALHA'}")
    L += ["", "Verificações da correção                                              resultado"]
    for k, v in au["verificacoes_da_correcao"].items():
        L.append(f"  {k[:68]:<68} {'ok' if v else 'FALHA'}")
    L += ["", "Px corrigido   canal (largura)   classe            mín.ROTTEN  A27m2 (RGBA)       A27m3 (RGBA)"]
    for q in m3["correcao_canais"]:
        L.append(f"  ({q['px'][0]},{q['px'][1]})      {q['onde']} ({f2(q['largura_canal_px'])})   {q['classe_antes']:<16}  {q['alfa_minimo_ROTTEN']:>6}      "
                 f"{','.join(map(str, q['A27m2'])):<18} {','.join(map(str, q['A27m3']))}")
    L += ["", f"Resultado: {sum(au['verificacoes'].values())}/{len(au['verificacoes'])} + {sum(au['verificacoes_da_correcao'].values())}/{len(au['verificacoes_da_correcao'])}; "
          f"defeitos concretos: {', '.join(au['defeitos_concretos']) or 'nenhum'}.",
          "A27m3, pequeno e cut-in: CANDIDATOS (nenhuma aprovação registrada). Nada formalizado; 22NOV_ao, A3, ISOs e builds intocados."]
    salva(["tabela"], [("auditoria técnica\nA27m3", [FDz.texto(L)])], "ORN149 PODRE — tabela completa da auditoria técnica (A27m3 e derivados)", "ORN149_PODRE_A27m3_m3_10_tabela_04dez.png", [])
    for p in saidas:
        dst = IF / "folhas" / p.name
        assert not dst.exists(), dst
        shutil.copy2(p, dst)
    # PNGs individuais em resolução nativa
    nat = FD / "nativos"; nat.mkdir(exist_ok=False)
    for src, n in ((PT["o"], "ORN149_ornament_A27m3_1x.png"), (PT["m"], "ORN149_main_A27m3_1x.png"), (PT["c"], "CUT_ORN149_A_A27m3_1x.png"),
                   (D / "alternativa_B/CUT_ORN149.png", "CUT_ORN149_B_A27m3_1x.png"), (A2["o"], "ORN149_ornament_A27m2_1x.png"),
                   (A2["m"], "ORN149_main_A27m2_1x.png"), (A2["c"], "CUT_ORN149_A_A27m2_1x.png")):
        shutil.copy2(src, nat / n); (nat / n).chmod(0o444)


if __name__ == "__main__":
    main()
