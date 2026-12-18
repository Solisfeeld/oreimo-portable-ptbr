#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — comparação final JP × EN × J × K3.1 × K3.2 (+ K3.1.1 nos canais e nos mapas). Só leitura. Nada formalizado.
  1 ícone   2 pequeno   3 cut-in   4 centro (miolo, mão, caveira)   5 hierarquia P × D   6 espaçamentos 24×
  7 canais: classes e correções (antes × depois)   8 mapas de diferença   9 tabela
  build/venv/bin/python folha_podre_K3_2_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, B, cel, folha  # noqa: E402
import folha_podre_lettering_F1_03dez as FL  # noqa: E402
import folha_podre_lettering_desenho_03dez as FD  # noqa: E402
import folha_podre_K3_1_03dez as F31  # noqa: E402
import podre_lettering_K3_2_03dez as K32  # noqa: E402

D = K32.OUT; K = 8; JD = F31.JD; D31 = F31.D; FOLHAS = []
M = json.loads((D / "medidas.json").read_text(encoding="utf-8"))
MM = {n: json.loads((D / n / "medidas.json").read_text(encoding="utf-8")) for n in ("K3.1.1", "K3.2")}
M31 = json.loads((D31 / "medidas.json").read_text(encoding="utf-8"))
IC = {"JP": F31.IC["JP"], "EN": F31.IC["EN"], "J (aprovada)": JD / "ORN149_ornament.png", "K3.1": D31 / "ORN149_ornament_K3.1.png",
      "K3.2": D / "K3.2/ORN149_ornament_K3.2.png"}
PQ = {"JP": F31.PQ["JP"], "EN": F31.PQ["EN"], "J (main aprovado)": JD / "ORN149_main.png",
      "K3.1 (sim.)": D31 / "SIMULACAO_pequeno_64x48_K3.1_nao_e_derivado.png", "K3.2 (sim.)": D / "K3.2/SIMULACAO_pequeno_64x48_K3.2_nao_e_derivado.png"}
CT = {"JP": F31.CT["JP"], "EN": F31.CT["EN"], "J (CUT aprovado)": JD / "CUT_ORN149.png",
      "K3.1 (sim.)": D31 / "SIMULACAO_cutin_pegou_limpo_K3.1_nao_e_derivado.png", "K3.2 (sim.)": D / "K3.2/SIMULACAO_cutin_pegou_limpo_K3.2_nao_e_derivado.png"}
LET = F31.LET; FUNDOS = F31.FUNDOS
LETRAS = {"J (aprovada)": dict(np.load(F31.KD / "J/letras_8x.npz")), "K3.1": dict(np.load(D31 / "letras_8x.npz")), "K3.2": dict(np.load(D / "K3.2/letras_8x.npz"))}
CLS_COR = {"descontinuidade": (0, 255, 255), "furo": (0, 255, 255), "quantizacao": (0, 255, 255), "boca_do_canal": (255, 220, 0), "fio_largo": (255, 140, 0),
           "transicao_contorno": (170, 255, 120), "antisserrilhado": (200, 120, 255)}


def F(nome):
    p = D / f"ORN149_PODRE_K3.2_{nome}_03dez.png"; FOLHAS.append(p); return p


def hierarquia(n):
    """8×: máscaras (P ciano, D verde, demais cinza) + linhas de topo/base do P (ciano) e do D (verde)"""
    L = LETRAS[n]; x0, y0, x1, y1 = (48, 2, 104, 54); s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K)); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3), np.uint8)
    for k, m in L.items():
        o[m[s]] = FD.CORES[k] if k in "PD" else (90, 90, 90)
    im = Image.fromarray(o); d = ImageDraw.Draw(im)
    for k, c in (("P", (0, 255, 255)), ("D", (0, 255, 0))):
        ys = np.nonzero(L[k].any(1))[0]
        for yy in (ys.min(), ys.max()):
            d.line((0, yy - y0 * K, im.width, yy - y0 * K), fill=c, width=2)
    return im.resize(((x1 - x0) * 5, (y1 - y0) * 5), Image.LANCZOS)


def marca(p, itens, esc=12, caixa=LET, fundo=(0, 0, 0)):
    im = cel(p, esc, caixa, fundo=fundo); d = ImageDraw.Draw(im); ox, oy = caixa[:2]
    for it in itens:
        c = CLS_COR[it["classe"]]; w = 3 if it["classe"] in ("descontinuidade", "furo", "quantizacao") else 1
        d.rectangle(((it["x"] - ox) * esc, (it["y"] - oy) * esc, (it["x"] - ox + 1) * esc - 1, (it["y"] - oy + 1) * esc - 1), outline=c, width=w)
    return im


def antes_depois(pa, pd, correcoes, fundo):
    """cada px corrigido: recorte 7×7 a 16× antes | depois"""
    cels = []
    for c in correcoes:
        cx = (c["x"] - 3, c["y"] - 3, c["x"] + 4, c["y"] + 4)
        a = F31.caixa_em(cel(pa, 16, cx, fundo=fundo), 16, cx, [(c["x"], c["y"], c["x"] + 1, c["y"] + 1)], cor=(0, 255, 255), larg=2)
        b = F31.caixa_em(cel(pd, 16, cx, fundo=fundo), 16, cx, [(c["x"], c["y"], c["x"] + 1, c["y"] + 1)], cor=(0, 255, 255), larg=2)
        t = Image.new("RGB", (a.width * 2 + 6, a.height + 18), (70, 70, 70)); t.paste(a, (0, 18)); t.paste(b, (a.width + 6, 18))
        ImageDraw.Draw(t).text((2, 2), f"({c['y']},{c['x']}) {c['classe']}: alfa {c['antes'][3]} -> {c['depois'][3]}", fill=(255, 255, 255)); cels.append(t)
    W = max(t.width for t in cels); out = Image.new("RGB", (W * 4 + 30, ((len(cels) + 3) // 4) * (cels[0].height + 10)), (70, 70, 70))
    for i, t in enumerate(cels):
        out.paste(t, ((i % 4) * (W + 10), (i // 4) * (cels[0].height + 10)))
    return out


def tabela():
    g = {"J": None, "K3.1": M31, "K3.1.1": MM["K3.1.1"], "K3.2": MM["K3.2"]}; L = []
    L.append("Letras (px): alt · larg · larg÷alt · incl.° · traço p50 · topo/base · raio/ângulo no vórtice")
    linhas = {"J": M31["letras"]["J"], "K3.1": M31["letras"]["K3_1"], "K3.2": MM["K3.2"]["letras"], "EN (ROTTEN)": M31["letras"]["EN"]}
    for nome, dd in linhas.items():
        L.append(nome)
        for k, v in dd.items():
            L.append(f"  {k:<3} {v['alt']:5.1f} {v['larg']:5.1f} {v['larg'] / v['alt']:4.2f} {v['inclinacao_graus']:6.1f} {v['traco_p50']:5.2f}  "
                     f"{v['topo']:5.1f}/{v['base']:5.1f}  r {v['raio']:4.1f} / {v['angulo']:5.1f}°")
    L.append("")
    hp = lambda dd: f"D/P altura {dd['D']['alt'] / dd['P']['alt']:.2f} · traço {dd['D']['traco_p50'] / dd['P']['traco_p50']:.2f}"
    L.append("Hierarquia P × D: J " + hp(linhas["J"]) + "   K3.1 " + hp(linhas["K3.1"]) + "   K3.2 " + hp(linhas["K3.2"]) + "   ROTTEN T1/R " +
             f"{linhas['EN (ROTTEN)']['T1']['alt'] / linhas['EN (ROTTEN)']['R']['alt']:.2f}")
    L.append("Vãos no ícone (menor / médio, px)")
    for nome, v in (("J", M31["vaos"]["J"]), ("K3.1", M31["vaos"]["K3_1"]), ("K3.2", MM["K3.2"]["vaos"]), ("ROTTEN", M31["vaos"]["EN_ROTTEN"])):
        L.append(f"  {nome:<7} " + "   ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in v.items()))
    L.append("Pequeno — brancura no vão (G·α/255; MAIOR = MAIS FECHADO; o vão some perto do miolo das letras ≈ 180–220)")
    for nome, v in (("J (main)", M31["pequeno"]["brancura_nos_vaos"]["J"]), ("K3.1", M31["pequeno"]["brancura_nos_vaos"]["K3_1"]),
                    ("K3.1.1", MM["K3.1.1"]["pequeno"]["brancura_nos_vaos"]), ("K3.2", MM["K3.2"]["pequeno"]["brancura_nos_vaos"]),
                    ("ROTTEN", M31["pequeno"]["brancura_nos_vaos"]["EN_ROTTEN"])):
        L.append(f"  {nome:<9} " + "  ".join(f"{p} {x:5.1f}" for p, x in v.items()) + f"   (pior {max(v.values()):.1f})")
    L.append("Proximidade (px): D–caveira · R–mão · E–mão")
    pr = {"J": M31["proximidade_mao_e_caveira_px"]["J"], "K3.1": M31["proximidade_mao_e_caveira_px"]["K3_1"], "K3.2": MM["K3.2"]["proximidade_px"]}
    for nome, v in pr.items():
        L.append(f"  {nome:<7} D {v['D']['caveira']:.2f} · R {v['R']['personagem']:.2f} · E {v['E']['personagem']:.2f} · O–caveira {v['O']['caveira']:.2f}")
    L.append("  ROTTEN: O–caveira 3,97 · R–caveira 4,55 · R–personagem 1,88 · E–personagem 2,43")
    om = M31["ocupacao_miolo"]
    L.append(f"Miolo (massa de letra px² / px brancos no ícone): J {om['massa_de_letra_px2']['J']} / {om['px_brancos_no_icone']['J']} · K3.1 {om['massa_de_letra_px2']['K3_1']} / "
             f"{om['px_brancos_no_icone']['K3_1']} · K3.2 {MM['K3.2']['ocupacao_miolo']['massa_de_letra_px2']} / {MM['K3.2']['ocupacao_miolo']['px_brancos_no_icone']}")
    L.append("")
    L.append("Canais (mesma régua do ROTTEN): classes antes → correções → depois")
    L.append(f"  J (só registro)  {M['J_canais_mesma_regra_so_registro']['resumo']}")
    for n in ("K3.1.1", "K3.2"):
        c = MM[n]["canais"]; L.append(f"  {n:<7} {c['resumo_antes']} → {len(c['correcoes'])} corrigidos → {c['resumo_depois']}")
    for n in ("K3.1.1", "K3.2"):
        x = MM[n]; df = x["defeitos"]
        L.append(f"{n}: cores {x['paleta']['cores']} · transp. {x['cor_transparente']} · GIM 5 ícone/pequeno/cut {x['ciclo_gim']['identico']}/{x['pequeno']['ciclo_gim']['identico']}/"
                 f"{x['cut_in']['ciclo_gim']['identico']} · Pegou = CUT J {x['cut_in']['pegou_opaco_identico_ao_CUT_J']} · protegidas = J {all(x['regioes_protegidas_identicas_a_J'].values())}"
                 f" · fora = J {x['fora_das_regioes_identico_a_J']}")
        L.append(f"  brancos soltos {df['brancos_soltos']} · buracos 1 px {df['buracos_1px']} · picos {len(df['picos_luminancia'])} · comp. < 6 px "
                 f"{len(df['componentes_brancos_menores_que_6px'])} · px ≠ K3.1 {x['px_diferentes']['K3_1']} · ≠ J {x['px_diferentes']['J']} · sha256 {x['hashes']['sha256'][:16]}…")
    return FD.texto(L)


def main():
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in IC.values()]) for f, v in FUNDOS.items()]
    lin += [(f"3× {f}", [cel(p, 3, fundo=v) for p in IC.values()]) for f, v in FUNDOS.items()]
    lin += [("6× preto\n(lettering)", [cel(p, 6, LET, fundo=(0, 0, 0)) for p in IC.values()])]
    folha(list(IC), lin, "ORN149 PODRE — comparação final: ícone (K3.1 e K3.2 experimentais)", F("1_icone"),
          ["Nada formalizado; a J continua aprovada e vigente. K3.2 = K3.2 com a correção localizada dos canais."])
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in PQ.values()]) for f, v in FUNDOS.items()]
    lin += [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in PQ.values()]), ("6× xadrez", [cel(p, 6) for p in PQ.values()]),
            ("letras 12× preto\ny 0–36, x 16–48", [cel(p, 12, (16, 0, 48, 36), fundo=(0, 0, 0)) for p in PQ.values()])]
    folha(list(PQ), lin, "ORN149 PODRE — pequeno 64×48 (refino localizado aprovado)", F("2_pequeno"),
          ["Brancura nos vãos P–O/O–D/D–R/R–E (maior = mais fechado): J " + " / ".join(f"{v:.0f}" for v in M31["pequeno"]["brancura_nos_vaos"]["J"].values())
           + " · K3.1 " + " / ".join(f"{v:.0f}" for v in M31["pequeno"]["brancura_nos_vaos"]["K3_1"].values())
           + " · K3.2 " + " / ".join(f"{v:.0f}" for v in MM["K3.2"]["pequeno"]["brancura_nos_vaos"].values())
           + " · ROTTEN " + " / ".join(f"{v:.0f}" for v in M31["pequeno"]["brancura_nos_vaos"]["EN_ROTTEN"].values())])
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in CT.values()]) for f, v in FUNDOS.items()]
    lin += [("3× xadrez", [cel(p, 3) for p in CT.values()]), ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in CT.values()])]
    folha(list(CT), lin, "ORN149 PODRE — cut-in com o \"Pegou!\" limpo (cut-in A)", F("3_cutin"), [])
    folha(["J (aprovada)", "K3.1", "K3.2"], [("6× preto", [F31.miolo(n, IC[n], LETRAS[n]) for n in ("J (aprovada)", "K3.1", "K3.2")])],
          "ORN149 PODRE — centro: miolo, mão e caveira", F("4_centro"),
          ["Caixa ciano = miolo (y 42–77, x 82–114); amarelo = letra no miolo; azul = personagem (mão); verde = caveira.",
           f"Massa no miolo J {M31['ocupacao_miolo']['massa_de_letra_px2']['J']} · K3.1 {M31['ocupacao_miolo']['massa_de_letra_px2']['K3_1']} · K3.2 "
           f"{MM['K3.2']['ocupacao_miolo']['massa_de_letra_px2']} px². D–caveira J 6,8 · K3.1 1,9 · K3.2 {MM['K3.2']['proximidade_px']['D']['caveira']:.1f} px."])
    folha(["J (aprovada)", "K3.1", "K3.2"], [("máscaras 5×\nP ciano, D verde\nlinhas = topo/base", [hierarquia(n) for n in ("J (aprovada)", "K3.1", "K3.2")]),
                                             ("ícone 8× preto", [cel(IC[n], 8, (48, 2, 104, 54), fundo=(0, 0, 0)) for n in ("J (aprovada)", "K3.1", "K3.2")])],
          "ORN149 PODRE — hierarquia P × D", F("5_hierarquia_P_D"),
          [f"D/P altura: J {M31['letras']['J']['D']['alt'] / M31['letras']['J']['P']['alt']:.2f} · K3.1 {MM['K3.1.1']['hierarquia_P_D']['alt_D_sobre_P']:.2f} · "
           f"K3.2 {MM['K3.2']['hierarquia_P_D']['alt_D_sobre_P']:.2f} (ROTTEN T/R 0,77). Traço D/P: K3.1 {MM['K3.1.1']['hierarquia_P_D']['traco_D_sobre_P']:.2f} · "
           f"K3.2 {MM['K3.2']['hierarquia_P_D']['traco_D_sobre_P']:.2f}."])
    cols = ("J (aprovada)", "K3.1", "K3.2")
    lin = [(f"{par}\n24× preto", [cel(IC[n], 24, c, fundo=(0, 0, 0)) for n in cols]) for par, c in F31.PARES.items()]
    lin += [("máscaras + menor\nsegmento de cada par", [F31.segmentos(n, LETRAS[n], LET) for n in cols])]
    folha(list(cols), lin, "ORN149 PODRE — espaçamentos (ícone)", F("6_espacamentos"),
          ["Menor/médio (px): " + " · ".join(f"{n} " + " ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in v.items())
                                            for n, v in (("J", M31["vaos"]["J"]), ("K3.1", M31["vaos"]["K3_1"]), ("K3.2", MM["K3.2"]["vaos"]))),
           "ROTTEN " + " ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in M31["vaos"]["EN_ROTTEN"].items())])
    it31 = MM["K3.1.1"]["canais"]["itens_antes"]; it32 = MM["K3.2"]["canais"]["itens_antes"]
    p32a = D / "K3.2/ORN149_ornament_K3.2_antes_dos_canais.png"; p311 = D / "K3.1.1/ORN149_ornament_K3.1.1.png"
    col7 = ["K3.1 (antes)", "K3.1.1 (depois)", "K3.2 antes dos canais", "K3.2 (depois)"]
    lin = [(f"12× {f}", [marca(IC["K3.1"], it31, fundo=fv), marca(p311, [], fundo=fv), marca(p32a, it32, fundo=fv), marca(IC["K3.2"], [], fundo=fv)])
           for f, fv in (("preto", (0, 0, 0)), ("branco", (255, 255, 255)), ("xadrez", "xadrez"))]
    folha(col7, lin, "ORN149 PODRE — canais entre letras: classificação pela régua do ROTTEN", F("7_canais"),
          ["Ciano grosso = corrigido (descontinuidade/furo). Preservados: amarelo = boca do canal (fio do vórtice), laranja = fio em canal largo (≥ 4 px), "
           "verde = transição de contorno na faixa do ROTTEN, roxo = antisserrilhado.",
           "ROTTEN: canal < 3 px → alfa ≥ 191; 3–4 px → ≥ 104; ≥ 4 px → fios transparentes naturais. Defeito só abaixo da faixa − 24."])
    for nome, pa, pd, corr in (("7b_canais_K3.1_antes_depois", IC["K3.1"], p311, MM["K3.1.1"]["canais"]["correcoes"]),
                               ("7c_canais_K3.2_antes_depois", p32a, IC["K3.2"], MM["K3.2"]["canais"]["correcoes"])):
        folha(["antes | depois (16×)"], [(f"{f}", [antes_depois(pa, pd, corr, fv)]) for f, fv in FUNDOS.items()],
              f"ORN149 PODRE — {nome.split('_', 2)[2].replace('_', ' ')}: cada px corrigido", F(nome), [])
    pares = [("K3.2 × K3.1", IC["K3.2"], IC["K3.1"], PQ["K3.2 (sim.)"], PQ["K3.1 (sim.)"], CT["K3.2 (sim.)"], CT["K3.1 (sim.)"]),
             ("K3.2 × J", IC["K3.2"], IC["J (aprovada)"], PQ["K3.2 (sim.)"], PQ["J (main aprovado)"], CT["K3.2 (sim.)"], CT["J (CUT aprovado)"]),
             ("K3.1.1 × K3.1", p311, IC["K3.1"], D / "K3.1.1/SIMULACAO_pequeno_64x48_K3.1.1_nao_e_derivado.png", PQ["K3.1 (sim.)"],
              D / "K3.1.1/SIMULACAO_cutin_pegou_limpo_K3.1.1_nao_e_derivado.png", CT["K3.1 (sim.)"]),
             ("K3.2 × K3.2 antes dos canais", IC["K3.2"], p32a, None, None, None, None)]
    lin = [("ícone (4×)", [FL.mapa(a, b, esc=4, caixa=(0, 0, 128, 128)) for _, a, b, *_ in pares]),
           ("pequeno (8×)", [FL.mapa(c, d, esc=8, caixa=(0, 0, 64, 48)) if c else Image.new("RGB", (512, 384), (40, 40, 40)) for _, _, _, c, d, _, _ in pares]),
           ("cut-in (4×)", [FL.mapa(e, f, esc=4, caixa=(0, 0, 128, 128)) if e else Image.new("RGB", (512, 512), (40, 40, 40)) for *_, e, f in pares])]
    folha([p[0] for p in pares], lin, "ORN149 PODRE — mapas de diferença (pré-multiplicado, ganho 4)", F("8_mapas"), [])
    folha(["medidas"], [("J × K3.1 × K3.1.1 × K3.2\n× ROTTEN", [tabela()])], "ORN149 PODRE — tabela final", F("9_tabela"), [])
    for p in FOLHAS:
        b = IF / "folhas" / p.name
        if b.exists():
            b.chmod(0o644)
        shutil.copy2(p, b)


if __name__ == "__main__":
    main()
