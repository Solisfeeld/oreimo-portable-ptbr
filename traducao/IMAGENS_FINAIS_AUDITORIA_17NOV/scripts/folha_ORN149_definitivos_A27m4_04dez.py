#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — consolidação da A27m4 = A27m3 + px (39,98) do canal D–R corrigido. Só leitura.
A27m4, pequeno e cut-in = CANDIDATOS (aguardam a aprovação final do Mike).
  m4_1   JP × EN × J × A27m4: ícone, pequeno e cut-in A a 1× (4 fundos) e 3× (cada fundo)
  m4_2   ícone 6× nos quatro fundos            m4_3   cut-in 6× nos quatro fundos
  m4_4   o px (39,98) antes (A27m3) e depois (A27m4) a 24× em preto, xadrez, branco e cinza (alfa escrito no px) + as alternativas avaliadas
  m4_5   canais × ROTTEN original: lettering 12× (A27m2, A27m3, A27m4, EN) e canal D–R a 24×
  m4_6   A27m2 × A27m3 × A27m4 lado a lado: ícone 3× e lettering 12× nos quatro fundos
  m4_7   mapa de diferenças: A27m4 × A27m3 (1 px) e A27m4 × A27m2 (6 px)
  m4_8   derivados anteriores (A27m3) × novos (A27m4): pequeno, cut-in A e B, com mapas
  m4_9   os 6 px de sombra do Pegou a 24× (A e B), reconfirmação
  m4_10  tabela completa da auditoria técnica e hashes
Saída: ORN149_definitivos_A27m4_04dez/folhas/ (+ cópia em IF/folhas, sem sobrescrever) e folhas/nativos/ (PNGs individuais 1×).
  build/venv/bin/python folha_ORN149_definitivos_A27m4_04dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, CUT_APROVADO, cel, folha, rgba  # noqa: E402
from podre_sombra_borda_03dez import SEIS  # noqa: E402
import folha_podre_lettering_desenho_03dez as FDz  # noqa: E402
import folha_podre_K3_1_03dez as F31  # noqa: E402
from folha_podre_derivados_K3_2_03dez import quatro, vazio, zoom_px, mapa_dif, ref, FUNDOS  # noqa: E402

D = C / "ORN149_definitivos_A27m4_04dez"; DER = C / "podre_derivados_A27m4_04dez"; M3C = C / "ORN149_definitivos_A27m3_04dez"
A2C = C / "ORN149_definitivos_A27m2_04dez"; FD = D / "folhas"; JD = C / "ORN149_definitivos_J_03dez"
CINCO = [(38, 98), (37, 98), (25, 72), (28, 69), (32, 84)]; NOVO = (39, 98); SEIS_CORR = CINCO + [NOVO]
LET = F31.LET; DR_CX = (92, 33, 105, 46)
f1 = lambda v: f"{v:.1f}".replace(".", ",")
f2 = lambda v: f"{v:.2f}".replace(".", ",")


def marca(img, esc, caixa, pxs, cor=(0, 255, 255), fundo=(0, 0, 0), larg=3):
    return F31.caixa_em(cel(img, esc, caixa, fundo=fundo), esc, caixa, [(x, y, x + 1, y + 1) for y, x in pxs], cor=cor, larg=larg)


def rotulo(im, txt):
    t = Image.new("RGB", (im.width, im.height + 18), (70, 70, 70)); t.paste(im, (0, 18)); ImageDraw.Draw(t).text((2, 2), txt, fill=(255, 255, 255)); return t


def main():
    FD.mkdir(exist_ok=True)
    au = json.loads((D / "conferencia_tecnica.json").read_text(encoding="utf-8"))
    m4 = json.loads((C / "podre_lettering_J_A27m4_04dez/A27m4/medidas.json").read_text(encoding="utf-8")); q = m4["correcao_canais"][0]
    PT = {"o": D / "ORN149_ornament.png", "m": D / "ORN149_main.png", "c": D / "CUT_ORN149.png"}
    A3 = {"o": M3C / "ORN149_ornament.png", "m": M3C / "ORN149_main.png", "c": M3C / "CUT_ORN149.png"}
    A2 = {"o": A2C / "ORN149_ornament.png", "m": A2C / "ORN149_main.png", "c": A2C / "CUT_ORN149.png"}
    JJ = {"o": JD / "ORN149_ornament.png", "m": JD / "ORN149_main.png", "c": JD / "CUT_ORN149.png"}
    cols = ["JP", "EN", "J (formalizada, 22NOV_ao)", "A27m4 (candidata)"]
    cin = lambda k: [ref("jp", k), ref("en", k), JJ[k], PT[k]]
    sha4 = au["ORN149_ornament.png"]["sha256"]; md54 = au["ORN149_ornament.png"]["md5"]
    nota = [f"A27m4 = A27m3 com o px (39,98) do canal D–R corrigido (autorização do Mike, 04/12): sha256 {sha4[:8]}…, md5 {md54[:8]}…. Nada além disso mudou.",
            "A27m4, pequeno e cut-in = CANDIDATOS (aguardam a aprovação final do Mike). Nada formalizado. Xadrez = transparência."]
    saidas = []

    def salva(colunas, linhas, titulo, nome, notas):
        p = FD / nome
        assert not p.exists(), p
        folha(colunas, linhas, titulo, p, notas); saidas.append(p)

    # 1
    lin = [(f"{n} 1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in cin(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c"))]
    lin += [(f"{n} 3× {fn}", [cel(p, 3, fundo=fv) for p in cin(k)]) for n, k in (("ícone", "o"), ("pequeno", "m"), ("cut-in", "c")) for fn, fv in FUNDOS.items()]
    salva(cols, lin, "ORN149 PODRE — JP × EN × J × A27m4, nos três formatos (1× e 3×) — 04/12", "ORN149_PODRE_A27m4_m4_1_JP_EN_J_A27m4_1x_3x_04dez.png", nota)
    # 2, 3
    salva(cols, [(f"ícone 6× {fn}", [cel(p, 6, fundo=fv) for p in cin("o")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — ícone 128×128 a 6×", "ORN149_PODRE_A27m4_m4_2_icone_6x_04dez.png", nota[:1])
    salva(cols, [(f"cut-in 6× {fn}", [cel(p, 6, fundo=fv) for p in cin("c")]) for fn, fv in FUNDOS.items()],
          "ORN149 PODRE — cut-in 128×128 a 6× (A, candidato principal)", "ORN149_PODRE_A27m4_m4_3_cutin_6x_04dez.png", nota)
    # 4 o px (39,98)
    a3, a4 = rgba(A3["o"]), rgba(PT["o"]); y, x = NOVO
    alt = {}
    for nome, c in (("J 228", q["alternativas"]["alfa da J transladada"]["rgba"]), ("opaco 255", q["alternativas"]["opaco (239,0,0,255)"]["rgba"])):
        t = a3.copy(); t[y, x] = c; alt[nome] = t
    c4 = ["A27m3 (antes)", "A27m4 (depois)", "alternativa: α 228 (J)", "alternativa: α 255"]
    lin = [(f"(39,98) 24× {fn}", [zoom_px(a3, y, x, esc=24, r=5, fundo=fv), zoom_px(a4, y, x, esc=24, r=5, fundo=fv),
                                   zoom_px(alt["J 228"], y, x, esc=24, r=5, fundo=fv), zoom_px(alt["opaco 255"], y, x, esc=24, r=5, fundo=fv)]) for fn, fv in FUNDOS.items()]
    rot = q["ROTTEN_canais_mesma_largura"]["alfa_percentis"]
    salva(c4, lin, "ORN149 PODRE — px (39,98), canal D–R: antes (A27m3) e depois (A27m4) a 24× (contorno azul = px; número = alfa)",
          "ORN149_PODRE_A27m4_m4_4_px_39_98_24x_04dez.png",
          [f"Antes {','.join(map(str, q['A27m3']))} → depois {','.join(map(str, q['A27m4']))}. Mesmo critério dos 5 px da A27m3:",
           f"média dos {len(q['vizinhos_de_contorno_vermelho_usados'])} vizinhos de contorno vermelho puro = α {f1(q['alvo_media_vizinhos'][3])}; cor já existente mais próxima "
           f"(erro {f1(q['erro_paleta'])}). Nenhuma cor nova.",
           "Vizinhança: à esquerda α 238 (natural), acima 252, abaixo 255.",
           f"ROTTEN original, canais de 3 a 3,5 px: mediana α {int(rot['50'])}, quartil inferior {int(rot['25'])}.",
           "O 228 (J) ficaria abaixo do vizinho 238 (afundamento); o 255 seria núcleo duro, sem gradação.",
           "As duas alternativas são só ilustração (não gravadas na matriz)."])
    # 5 canais × ROTTEN
    cn = au["canais_vermelhos"]; en = ref("en", "o")
    lin = [(f"lettering 12× {fn}\nciano = 6 px de canal\n(5 da A27m3 + (39,98))", [marca(A2["o"], 12, LET, SEIS_CORR, fundo=fv), marca(A3["o"], 12, LET, SEIS_CORR, fundo=fv),
                                                                                    marca(PT["o"], 12, LET, SEIS_CORR, fundo=fv), cel(en, 12, LET, fundo=fv)])
           for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"), ("branco", (255, 255, 255)))]
    lin += [(f"canal D–R 24× {fn}", [marca(A2["o"], 24, DR_CX, SEIS_CORR, fundo=fv), marca(A3["o"], 24, DR_CX, SEIS_CORR, fundo=fv), marca(PT["o"], 24, DR_CX, SEIS_CORR, fundo=fv), vazio()])
            for fn, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    iso = cn["px_isolados_alfa_lt_200"]
    salva(["A27m2", "A27m3", "A27m4", "EN — ROTTEN original (referência dos canais)"], lin,
          "ORN149 PODRE — canais vermelhos entre letras: A27m2 × A27m3 × A27m4 × ROTTEN original", "ORN149_PODRE_A27m4_m4_5_canais_ROTTEN_04dez.png",
          [f"A27m3: {cn['A27m3']['resumo']} · A27m4: {cn['A27m4']['resumo']} (0 descontinuidade, 0 furo). Ocorrências naturais (fios do vórtice): "
           f"{cn['ocorrencias_naturais_da_A27m3']['n']}, byte a byte iguais à A27m3.",
           "Px de canal isolados (α < 200 cercado de α ≥ 200): A27m3 " + ", ".join(f"({i['px'][0]},{i['px'][1]}) α {i['alfa']}" for i in iso["A27m3"])
           + " · A27m4 " + ", ".join(f"({i['px'][0]},{i['px'][1]}) α {i['alfa']}" for i in iso["A27m4"]) + " (os dois vêm da J; não alterados).",
           "No ROTTEN, os canais estreitos entre letras são vermelho contínuo, com gradação leve (canais de 3–3,5 px: mediana α 247)."])
    # 6 A27m2 × A27m3 × A27m4
    lin = [(f"ícone 3× {fn}", [cel(A2["o"], 3, fundo=fv), cel(A3["o"], 3, fundo=fv), cel(PT["o"], 3, fundo=fv)]) for fn, fv in FUNDOS.items()]
    lin += [(f"lettering 12× {fn}", [cel(A2["o"], 12, LET, fundo=fv), cel(A3["o"], 12, LET, fundo=fv), cel(PT["o"], 12, LET, fundo=fv)]) for fn, fv in FUNDOS.items()]
    salva(["A27m2 (aprovada artisticamente)", "A27m3 (+ 5 px de canal)", "A27m4 (+ px (39,98))"], lin, "ORN149 PODRE — A27m2 × A27m3 × A27m4",
          "ORN149_PODRE_A27m4_m4_6_A27m2_A27m3_A27m4_04dez.png", nota[:1])
    # 7 mapa de diferenças
    def mapa(pxs, novo):
        mp = np.zeros((128, 128, 3), np.uint8); mp[...] = (25, 25, 25)
        for yy, xx in pxs:
            mp[yy, xx] = (255, 170, 0) if (yy, xx) == novo else (0, 170, 255)
        big = Image.fromarray(np.kron(mp, np.ones((4, 4, 1), np.uint8))); d = ImageDraw.Draw(big)
        for yy, xx in pxs:
            d.rectangle((xx * 4 - 6, yy * 4 - 6, xx * 4 + 9, yy * 4 + 9), outline=(0, 220, 255), width=2)
        d.text((NOVO[1] * 4 + 12, NOVO[0] * 4 - 4), "(39,98)", fill=(255, 255, 255)); return big
    m3_, n3 = mapa_dif(A3["o"], PT["o"], 4); m2_, n2 = mapa_dif(A2["o"], PT["o"], 4)
    lin = [("A27m4 × A27m3\n(laranja = px alterado)", [mapa([NOVO], NOVO), rotulo(m3_, f"dif. pre-mult.: {n3} px"), marca(PT["o"], 12, LET, [NOVO])]),
           ("A27m4 × A27m2\n(azul = 5 px da A27m3;\nlaranja = (39,98))", [mapa(SEIS_CORR, NOVO), rotulo(m2_, f"dif. pre-mult.: {n2} px"), marca(PT["o"], 12, LET, SEIS_CORR)])]
    salva(["mapa dos px alterados (4×)", "diferença (ganho 40)", "lettering 12× preto"], lin, "ORN149 PODRE — mapa de diferenças da A27m4",
          "ORN149_PODRE_A27m4_m4_7_mapa_diferencas_04dez.png",
          ["A27m4 × A27m3: exatamente (39,98). A27m4 × A27m2: exatamente (25,72), (28,69), (32,84), (37,98), (38,98), (39,98). 0 px fora deles."])
    # 8 derivados anteriores × novos
    lin = []
    for nome, a_, b_, esc, fundos in (("pequeno", A3["m"], PT["m"], 8, ("preto", "xadrez", "branco", "cinza")), ("cut-in A", A3["c"], PT["c"], 3, ("preto", "xadrez", "branco", "cinza")),
                                      ("cut-in B", M3C / "alternativa_B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png", 3, ("preto", "xadrez"))):
        mm, n = mapa_dif(a_, b_, esc)
        for i, fn in enumerate(fundos):
            lin.append((f"{nome} {esc}× {fn}" + (f"\n{n} px diferentes" if i == 0 else ""), [cel(a_, esc, fundo=FUNDOS[fn]), cel(b_, esc, fundo=FUNDOS[fn]), mm if i == 0 else vazio()]))
    lin.append(("pequeno 1× e cut-in 1×\n(4 fundos)", [quatro(A3["m"], 1), quatro(PT["m"], 1), vazio()]))
    lin.append(("", [quatro(A3["c"], 1), quatro(PT["c"], 1), vazio()]))
    dv = au["derivados_x_A27m3"]
    salva(["derivados da A27m3", "derivados da A27m4", "diferença (pré-mult., ganho 40→amarelo)"], lin, "ORN149 PODRE — derivados anteriores (A27m3) × novos (A27m4)",
          "ORN149_PODRE_A27m4_m4_8_derivados_A27m3_x_A27m4_04dez.png",
          [f"Mesmo pipeline (podre_derivados_F1_03dez.py). Cut-in A e B: só o (39,98). Pequeno: {len(dv['ORN149_main.png']['px'])} px, todos a ≤ "
           f"{f2(dv['ORN149_main.png']['distancia_max_ao_px_corrigido_mais_proximo_em_px_do_icone'])} px (do ícone) do (39,98) (redução 128→48 + refino no miolo).",
           "Pequeno e cut-in A da A27m4 idênticos byte a byte às simulações da rodada A27m4."])
    # 9 seis px
    LA = DER / "camadas/pegou_isolado_A.png"
    SX = [LA, CUT_APROVADO, A3["c"], PT["c"], D / "alternativa_B/CUT_ORN149.png"]
    rows = au["seis_px_A_x_B"]["linhas"]; s = au["seis_px_A_x_B"]["soma_dif_abs_alfa"]
    lin = [(f"({yy},{xx}) 24×\ncamada {f1(r['camada_limpa'])}\nmediana {f1(r['mediana_cutins_fundo_vazio'])}\naprovado {r['cut_aprovado_ORN149']}\n"
            f"A {r['A']} · B {r['B']}\nexperimental {r['experimental']}", [zoom_px(p, yy, xx) for p in SX]) for ((yy, xx), _, _), r in zip(SEIS, rows)]
    salva(["camada limpa (A)", "cut aprovado (lote)", "A27m3 A", "A27m4 A", "A27m4 B"], lin, "ORN149 PODRE — os 6 px de sombra do Pegou a 24× — reconfirmação A × B",
          "ORN149_PODRE_A27m4_m4_9_seis_px_04dez.png",
          [f"Soma |Δα| — ao cut aprovado: A {s['ao_cut_aprovado']['A']} × B {s['ao_cut_aprovado']['B']}; à mediana: A {f1(s['a_mediana']['A'])} × B {f1(s['a_mediana']['B'])}; "
           f"à camada limpa: A {f1(s['a_camada_limpa']['A'])} × B {f1(s['a_camada_limpa']['B'])}. Iguais aos da A27m3, da A27m2, da K3.2 e da J. A candidata principal; B experimental."])
    # 10 tabela
    L = ["Arquivo                       dim      cores  transp.  cor transparente      GIM    sha256                                                            md5"]
    for nome in ("ORN149_ornament.png", "ORN149_main.png", "CUT_ORN149.png", "alternativa_B/CUT_ORN149.png"):
        z = au[nome]; L.append(f"{nome:<29} {'×'.join(map(str, z['dimensoes'])):<8} {z['cores']:>5}  {z['transparentes']:>7}  {str(z['cor_transparente'][0]):<21} "
                               f"{z['ciclo_gim']['formato']}/{'ok' if z['ciclo_gim']['identico'] else 'FALHA'}  {z['sha256']}  {z['md5']}")
    L += ["", "As 20 verificações da auditoria (as mesmas da A27m2/A27m3)            resultado"]
    for k, v in au["verificacoes"].items():
        L.append(f"  {k:<68} {'ok' if v else 'FALHA'}")
    L += ["", "As 9 verificações da correção (adaptadas à A27m4)                                                          resultado"]
    for k, v in au["verificacoes_da_correcao"].items():
        L.append(f"  {k:<104} {'ok' if v else 'FALHA'}")
    L += ["", "Px corrigido   canal (largura)   classe pela régua   mín.ROTTEN  A27m3 (RGBA)     A27m4 (RGBA)   média dos vizinhos"]
    L.append(f"  (39,98)      {q['onde']} ({f2(q['largura_canal_px'])})   {q['classe_pela_regua']:<18}  {q['alfa_minimo_ROTTEN']:>6}      "
             f"{','.join(map(str, q['A27m3'])):<16} {','.join(map(str, q['A27m4'])):<14} {', '.join(f1(t) for t in q['alvo_media_vizinhos'])}")
    L += ["", f"Resultado: {sum(au['verificacoes'].values())}/{len(au['verificacoes'])} + {sum(au['verificacoes_da_correcao'].values())}/{len(au['verificacoes_da_correcao'])}; "
          f"defeitos concretos: {', '.join(au['defeitos_concretos']) or 'nenhum'}.",
          "A27m4, pequeno e cut-in: CANDIDATOS (nenhuma aprovação registrada). Nada formalizado; 22NOV_ao, A3, ISOs e builds intocados."]
    salva(["tabela"], [("auditoria técnica\nA27m4", [FDz.texto(L)])], "ORN149 PODRE — tabela completa da auditoria técnica (A27m4 e derivados)", "ORN149_PODRE_A27m4_m4_10_tabela_04dez.png", [])
    for p in saidas:
        dst = IF / "folhas" / p.name
        assert not dst.exists(), dst
        shutil.copy2(p, dst)
    # PNGs individuais em resolução nativa
    nat = FD / "nativos"; nat.mkdir(exist_ok=False)
    for src, n in ((PT["o"], "ORN149_ornament_A27m4_1x.png"), (PT["m"], "ORN149_main_A27m4_1x.png"), (PT["c"], "CUT_ORN149_A_A27m4_1x.png"),
                   (D / "alternativa_B/CUT_ORN149.png", "CUT_ORN149_B_A27m4_1x.png"), (A3["o"], "ORN149_ornament_A27m3_1x.png"),
                   (A3["m"], "ORN149_main_A27m3_1x.png"), (A3["c"], "CUT_ORN149_A_A27m3_1x.png")):
        shutil.copy2(src, nat / n); (nat / n).chmod(0o444)


if __name__ == "__main__":
    main()
