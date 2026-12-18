#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — K3.1 (EXPERIMENTAL; nada formalizado). Só leitura. JP × EN × J (aprovada) × K3.1.
  1 ícone 1× e 3× nos quatro fundos, 6× (lettering)       5 espaçamentos: pares 24× (J × K3.1) e menores segmentos
  2 pequeno 64×48 (J = main aprovado; K3.1 = SIMULAÇÃO)    6 pixel (23,70): K3 × K3.1 (e J) 24× nos quatro fundos
  3 cut-in com o "Pegou!" limpo (J = CUT aprovado; K3.1 = SIMULAÇÃO)   7 canais entre letras com alfa < 128 (J × K3.1), marcados
  4 ocupação do centro J × K3.1 (caixa do miolo, mão, caveira)        8 mapas de diferença     9 tabela
  build/venv/bin/python folha_podre_K3_1_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, B, cel, folha  # noqa: E402
import folha_podre_lettering_F1_03dez as FL  # noqa: E402
import folha_podre_lettering_desenho_03dez as FD  # noqa: E402
import podre_lettering_K3_1_03dez as K31  # noqa: E402
import podre_lettering_rodada_final_03dez as RF  # noqa: E402

D = K31.OUT; KD = K31.KD; JD = K31.JD; K = 8; FOLHAS = []
IC = {"JP": B / "jp/image_ornament__ORN149.gim.png", "EN": B / "en/image_ornament__ORN149.gim.png",
      "J (aprovada)": JD / "ORN149_ornament.png", "K3.1": D / "ORN149_ornament_K3.1.png"}
PQ = {"JP": B / "jp/image_main__ORN149.gim.png", "EN": B / "en/image_main__ORN149.gim.png",
      "J (main aprovado)": JD / "ORN149_main.png", "K3.1 (SIMULAÇÃO)": D / "SIMULACAO_pequeno_64x48_K3.1_nao_e_derivado.png"}
CT = {"JP": B / "jp/image_cutin__CUT_ORN149.gim.png", "EN": B / "en/image_cutin__CUT_ORN149.gim.png",
      "J (CUT aprovado)": JD / "CUT_ORN149.png", "K3.1 (SIMULAÇÃO)": D / "SIMULACAO_cutin_pegou_limpo_K3.1_nao_e_derivado.png"}
FUNDOS = {"preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128), "xadrez": "xadrez"}
LET = (44, 0, 128, 80)
PARES = {"P–O": (52, 4, 84, 40), "O–D": (68, 10, 102, 50), "D–R": (84, 20, 112, 60), "R–E": (96, 34, 126, 80)}
M = json.loads((D / "medidas.json").read_text(encoding="utf-8")); AC = json.loads((D / "auditoria_canais.json").read_text(encoding="utf-8"))


def F(nome):
    p = D / f"ORN149_PODRE_K3.1_{nome}_03dez.png"; FOLHAS.append(p); return p


def caixa_em(img, esc, caixa_img, caixas, cor=(0, 255, 255), larg=2):
    """desenha retângulos (x0,y0,x1,y1 em px do ícone) sobre uma célula já ampliada (recorte caixa_img)"""
    d = ImageDraw.Draw(img); ox, oy = (caixa_img[0], caixa_img[1]) if caixa_img else (0, 0)
    for x0, y0, x1, y1 in caixas:
        d.rectangle(((x0 - ox) * esc, (y0 - oy) * esc, (x1 - ox) * esc - 1, (y1 - oy) * esc - 1), outline=cor, width=larg)
    return img


def miolo(n, p, L):
    """6×: ícone esmaecido + massa de letra dentro do miolo em cor + caixa do miolo (ciano) + personagem/caveira (contorno)"""
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    a = np.array(cel(p, 1, fundo=(0, 0, 0))).astype(float); u = np.array(Image.fromarray((np.logical_or.reduce(list(L.values())) * 255).astype(np.uint8))
                                                                  .resize((128, 128), Image.BOX)) >= 128
    mi = np.zeros((128, 128), bool); mi[K31.MIOLO] = True
    a[u & mi] = a[u & mi] * 0.3 + np.array((255, 200, 0)) * 0.7
    for m, c in ((pers, (120, 120, 255)), (cranH, (0, 255, 120))):
        e = m & ~ndi.binary_erosion(m); a[e] = c
    im = Image.fromarray(a.astype(np.uint8)).resize((768, 768), Image.NEAREST)
    return caixa_em(im, 6, None, [(82, 42, 114, 77)])


def segmentos(n, L, caixa):
    """máscaras 8× (cores por letra) com o menor segmento de cada par desenhado em branco"""
    x0, y0, x1, y1 = caixa; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K)); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3), np.uint8)
    for k, m in L.items():
        o[m[s]] = FD.CORES[k]
    im = Image.fromarray(o); d = ImageDraw.Draw(im)
    for a, b in ("PO", "OD", "DR", "RE"):
        dist, ind = ndi.distance_transform_edt(~L[a], return_indices=True); dd = np.where(L[b], dist, np.inf)
        by, bx = np.unravel_index(np.argmin(dd), dd.shape); ay, ax = ind[0][by, bx], ind[1][by, bx]
        d.line((ax - x0 * K, ay - y0 * K, bx - x0 * K, by - y0 * K), fill=(255, 255, 255), width=3)
    return im.resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.LANCZOS)


def marca_canais(p, itens, esc=12, caixa=LET, fundo=(0, 0, 0)):
    im = cel(p, esc, caixa, fundo=fundo)
    return caixa_em(im, esc, caixa, [(i["x"], i["y"], i["x"] + 1, i["y"] + 1) for i in itens], cor=(0, 255, 255), larg=3)


def tabela():
    g = M; L = []
    let, lj, le = g["letras"]["K3_1"], g["letras"]["J"], g["letras"]["EN"]
    L.append("Letras (px do ícone): alt · larg · larg÷alt · incl.° · traço p50 · topo/base · esquerda · raio/ângulo no vórtice")
    for nome, dd in (("J", lj), ("K3.1", let), ("EN (ROTTEN)", le)):
        L.append(nome)
        for k, v in dd.items():
            L.append(f"  {k:<3} {v['alt']:5.1f} {v['larg']:5.1f} {v['larg'] / v['alt']:4.2f} {v['inclinacao_graus']:6.1f} {v['traco_p50']:5.2f}  "
                     f"{v['topo']:5.1f}/{v['base']:5.1f}  esq {v['esquerda']:5.1f}  r {v['raio']:4.1f} / {v['angulo']:5.1f}°")
    L.append("")
    L.append("Vãos (menor distância / vão médio por linha, px)")
    for nome, k in (("J", "J"), ("K3.1", "K3_1"), ("EN (ROTTEN)", "EN_ROTTEN")):
        L.append(f"  {nome:<12} " + "   ".join(f"{p} {v['menor']:.2f}/{v['vao_medio']:.2f}" for p, v in g["vaos"][k].items()))
    L.append("Contraformas (px²)")
    for k in ("J", "K3_1"):
        L.append(f"  {k:<12} " + "  ".join(f"{a} {v}" for a, v in g["contraformas_px2"][k].items()))
    L.append("Menor distância à personagem (mão) / caveira (px)")
    for k in ("J", "K3_1"):
        L.append(f"  {k:<12} " + "  ".join(f"{a} {v['personagem']:.1f}/{v['caveira']:.1f}" for a, v in g["proximidade_mao_e_caveira_px"][k].items()))
    om = g["ocupacao_miolo"]
    L.append(f"Miolo (y 42–77, x 82–114): massa de letra J {om['massa_de_letra_px2']['J']} × K3.1 {om['massa_de_letra_px2']['K3_1']} px² · px brancos no ícone "
             f"J {om['px_brancos_no_icone']['J']} × K3.1 {om['px_brancos_no_icone']['K3_1']} (EN {om['px_brancos_no_icone']['EN']}) · no cut-in J {om['px_brancos_no_cutin']['J']} × K3.1 {om['px_brancos_no_cutin']['K3_1']}")
    L.append("")
    pq = g["pequeno"]
    L.append("Pequeno 64×48 — brancura no vão (G·α/255, 0–255; MAIOR = MAIS FECHADO; o vão some quando chega à brancura do miolo das letras, linha abaixo)")
    for nome, k in (("J (main aprovado)", "J"), ("K3 (simulação)", "K3"), ("K3.1 (simulação)", "K3_1"), ("EN ROTTEN", "EN_ROTTEN")):
        L.append(f"  {nome:<18} " + "  ".join(f"{p} {v:5.1f}" for p, v in pq["brancura_nos_vaos"][k].items()))
    L.append("  miolo das letras: J " + " ".join(f"{a} {v:.0f}" for a, v in pq["brancura_no_miolo_das_letras"]["J"].items())
             + " · K3.1 " + " ".join(f"{a} {v:.0f}" for a, v in pq["brancura_no_miolo_das_letras"]["K3_1"].items()))
    L.append("")
    c = g["correcao"]
    L.append(f"Correção (23,70): {tuple(c['antes'])} → {tuple(c['depois'])} (cor já existente; alvo = média dos vizinhos do canal {c['alvo_media_ponderada']})")
    L.append(f"  px ≠ K3: ícone {g['px_diferentes_de_K3']} · pequeno {pq['px_diferentes_de_K3_sim']} · cut-in {g['cut_in']['px_diferentes_de_K3_sim']} "
             f"(requantização; só 1 px com dif. > 8: o próprio (23,70))")
    d = g["defeitos"]["K3_1"]
    L.append(f"  defeitos K3.1: brancos soltos {d['brancos_soltos']} · buracos 1 px {d['buracos_1px']} · picos de luminância {len(d['picos_luminancia'])} · "
             f"componentes < 6 px {len(d['componentes_brancos_menores_que_6px'])}")
    r = AC["resumo"]
    L.append(f"  canais entre letras com alfa < 128 (α < 32): J {r['J']['px']} ({r['J']['alfa_abaixo_de_32']}) · K3.1 {r['K3_1']['px']} ({r['K3_1']['alfa_abaixo_de_32']}) · "
             f"EN {r['EN']['px']} ({r['EN']['alfa_abaixo_de_32']}) — não corrigidos (fora do escopo)")
    L.append(f"  ícone: cores {g['paleta']['cores']} (novas 0) · transp. {g['cor_transparente']} · GIM 5 idêntico {g['ciclo_gim']['identico']} · "
             f"protegidas = J {all(g['regioes_protegidas_identicas_a_J'].values())} · fora das regiões = J {g['fora_das_regioes_identico_a_J']} · P = J {g['P_identico_a_J']}")
    L.append(f"  pequeno: cores {pq['cores']} · transp. {pq['cor_transparente']} · GIM 5 idêntico {pq['ciclo_gim']['identico']}   cut-in: cores {g['cut_in']['cores']} · "
             f"transp. {g['cut_in']['cor_transparente']} · GIM 5 idêntico {g['cut_in']['ciclo_gim']['identico']} · Pegou opaco = CUT J {g['cut_in']['pegou_opaco_identico_ao_CUT_J']}")
    L.append(f"  sha256 K3.1 {g['hashes']['sha256']}")
    return FD.texto(L)


def main():
    L = dict(np.load(D / "letras_8x.npz")); LJ = dict(np.load(KD / "J/letras_8x.npz"))
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in IC.values()]) for f, v in FUNDOS.items()]
    lin += [(f"3× {f}", [cel(p, 3, fundo=v) for p in IC.values()]) for f, v in FUNDOS.items()]
    lin += [("6× preto\n(lettering)", [cel(p, 6, LET, fundo=(0, 0, 0)) for p in IC.values()])]
    folha(list(IC), lin, "ORN149 PODRE — K3.1 (experimental): ícone", F("1_icone"), ["Nada formalizado; a J continua aprovada e vigente."])
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in PQ.values()]) for f, v in FUNDOS.items()]
    lin += [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in PQ.values()]), ("6× xadrez", [cel(p, 6) for p in PQ.values()]),
            ("letras 12× preto\ny 0–34, x 16–48", [cel(p, 12, (16, 0, 48, 34), fundo=(0, 0, 0)) for p in PQ.values()])]
    folha(list(PQ), lin, "ORN149 PODRE — K3.1: pequeno 64×48 (refino localizado aprovado; o mesmo método reproduz o main J byte a byte)", F("2_pequeno"), [])
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in CT.values()]) for f, v in FUNDOS.items()]
    lin += [("3× xadrez", [cel(p, 3) for p in CT.values()]), ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in CT.values()])]
    folha(list(CT), lin, "ORN149 PODRE — K3.1: cut-in com o \"Pegou!\" limpo (cut-in A; o mesmo método reproduz o CUT J byte a byte)", F("3_cutin"), [])
    om = M["ocupacao_miolo"]
    folha(["J (aprovada)", "K3.1"], [("6× preto", [miolo("J", IC["J (aprovada)"], LJ), miolo("K3.1", IC["K3.1"], L)])],
          "ORN149 PODRE — ocupação do centro J × K3.1", F("4_centro"),
          [f"Caixa ciano = miolo (y 42–77, x 82–114); amarelo = letra dentro do miolo; azul = personagem (mão), verde = caveira.",
           f"Massa de letra no miolo: J {om['massa_de_letra_px2']['J']} × K3.1 {om['massa_de_letra_px2']['K3_1']} px²; px brancos: J {om['px_brancos_no_icone']['J']} × K3.1 "
           f"{om['px_brancos_no_icone']['K3_1']} (EN {om['px_brancos_no_icone']['EN']})."])
    lin = [(f"{par}\n24× preto", [cel(IC["J (aprovada)"], 24, c, fundo=(0, 0, 0)), cel(IC["K3.1"], 24, c, fundo=(0, 0, 0))]) for par, c in PARES.items()]
    lin += [("máscaras + menor\nsegmento de cada par", [segmentos("J", LJ, LET), segmentos("K3.1", L, LET)])]
    v = M["vaos"]
    folha(["J (aprovada)", "K3.1"], lin, "ORN149 PODRE — espaçamentos J × K3.1", F("5_espacamentos"),
          ["Vãos menor/médio (px): J " + "  ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in v["J"].items()),
           "K3.1 " + "  ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in v["K3_1"].items()),
           "ROTTEN " + "  ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in v["EN_ROTTEN"].items())])
    cx = (62, 15, 80, 33); src6 = {"J (aprovada)": IC["J (aprovada)"], "K3 (antes)": KD / "K3/ORN149_ornament_K3.png", "K3.1 (depois)": IC["K3.1"]}
    lin = [(f"24× {f}", [caixa_em(cel(p, 24, cx, fundo=fv), 24, cx, [(70, 23, 71, 24)], cor=(0, 255, 255), larg=2) for p in src6.values()]) for f, fv in FUNDOS.items()]
    lin += [("1× preto", [cel(p, 1, fundo=(0, 0, 0)) for p in src6.values()]), ("6× preto", [cel(p, 6, (52, 4, 84, 40), fundo=(0, 0, 0)) for p in src6.values()])]
    c = M["correcao"]
    folha(list(src6), lin, "ORN149 PODRE — pixel (y=23, x=70), junção P–O: antes × depois", F("6_pixel_23_70"),
          [f"Antes {tuple(c['antes'])} → depois {tuple(c['depois'])}: média ponderada dos vizinhos do canal (22,71) {tuple(c['vizinhos_do_canal']['(22, 71)'])} e "
           f"(24,69) {tuple(c['vizinhos_do_canal']['(24, 69)'])}, cor mais próxima já existente na paleta. Só esse pixel muda (caixa ciano)."])
    ca = AC["canais"]
    lin = [(f"12× {f}", [marca_canais(IC["J (aprovada)"], ca["J"], fundo=fv), marca_canais(IC["K3.1"], ca["K3_1"], fundo=fv)]) for f, fv in
           (("preto", (0, 0, 0)), ("branco", (255, 255, 255)), ("xadrez", "xadrez"))]
    folha(["J (aprovada)", "K3.1"], lin, "ORN149 PODRE — canais vermelhos entre letras com alfa < 128 (marcados em ciano; NÃO corrigidos)", F("7_canais"),
          [f"J {AC['resumo']['J']['px']} px ({AC['resumo']['J']['alfa_abaixo_de_32']} com α < 32) · K3.1 {AC['resumo']['K3_1']['px']} px ({AC['resumo']['K3_1']['alfa_abaixo_de_32']}) · "
           f"EN {AC['resumo']['EN']['px']} px (0). São faixas transparentes do vórtice cruzando o contorno; já existem na J aprovada."])
    lin = [("ícone (4×)\nganho 4", [FL.mapa(IC["K3.1"], KD / "K3/ORN149_ornament_K3.png", esc=4, caixa=(0, 0, 128, 128)), FL.mapa(IC["K3.1"], IC["J (aprovada)"], esc=4, caixa=(0, 0, 128, 128))]),
           ("pequeno (8×)", [FL.mapa(PQ["K3.1 (SIMULAÇÃO)"], KD / "K3/SIMULACAO_pequeno_64x48_nao_e_derivado.png", esc=8, caixa=(0, 0, 64, 48)),
                             FL.mapa(PQ["K3.1 (SIMULAÇÃO)"], PQ["J (main aprovado)"], esc=8, caixa=(0, 0, 64, 48))]),
           ("cut-in (4×)", [FL.mapa(CT["K3.1 (SIMULAÇÃO)"], KD / "K3/SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png", esc=4, caixa=(0, 0, 128, 128)),
                            FL.mapa(CT["K3.1 (SIMULAÇÃO)"], CT["J (CUT aprovado)"], esc=4, caixa=(0, 0, 128, 128))]),
           ("px alterados (4×)", [cel(D / "px_alterados_vs_K3.png", 4), cel(D / "px_alterados_vs_J.png", 4)])]
    folha(["K3.1 × K3", "K3.1 × J"], lin, "ORN149 PODRE — mapas de diferença (pré-multiplicado, máx. dos canais)", F("8_mapas"), [])
    folha(["medidas"], [("J × K3.1 × EN", [tabela()])], "ORN149 PODRE — K3.1: tabela", F("9_tabela"), [])
    for p in FOLHAS:
        if not (IF / "folhas" / p.name).exists():
            shutil.copy2(p, IF / "folhas" / p.name)


if __name__ == "__main__":
    main()
