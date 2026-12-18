#!/usr/bin/env python3
"""ORN149 — última conferência técnica antes da formalização (03/12), SÓ LEITURA: nenhum PNG aprovado é aberto para escrita.
Pedido do Mike (aprovação definitiva dos três formatos da J, cut-in A):
  1. os 593 px do cut-in A × cut da F1 fora da região que a matriz mudou — classificação por região e causa;
  2. os 72 px com diferença > 8 e os casos de maior diferença (sobre preto, branco e cinza, e contra a composição exata);
  3. ausência de deterioração na personagem, no vórtice e no "Pegou!" (erro contra a composição exata, por região);
  4. continuidade da borda vermelha entre a cabeça e o P (ícone e cut-in);
  5. legibilidade de O–D e R–E no pequeno, com o pequeno EN como régua (mesma medida nos pares do ROTTEN);
  6. hashes, transparência canônica, paletas ≤ 256, ciclo GIM formato 5;
  7. glossário das métricas (alfa, pré-multiplicado, erro de paleta, erro × composição, diferença visível) e coerência dos números
     dos relatórios com os JSON.
Saída: candidatas/d2/records/ORN149_definitivos_J_03dez/conferencia_final/ (pasta nova; não sobrescreve nada)
  build/venv/bin/python conferencia_final_ORN149_J_03dez.py"""
import hashlib, json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_F1_03dez as DV  # noqa: E402
import podre_lettering_rodada_final_03dez as RF  # noqa: E402

DF = DV.DF; pm = DF.pm; REC = DF.REC; B = DF.B
D = REC / "ORN149_definitivos_J_03dez"; F1D = REC / "ORN149_definitivos_F1_03dez"; OUT = D / "conferencia_final"
APROVADOS = {"ORN149_ornament.png": ("cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40", "8582ff1100e9c6888ec4dfb19e163815", (128, 128), (255, 255, 255, 0), "image_ornament/ORN149.gim"),
             "ORN149_main.png": ("b29dd4ae75d28205fbe68a0dbcfb4433a2e4d3c81517303a4c0652dbcad64739", "f033d37106bf91d52a93c9bdf23d1ef1", (64, 48), (238, 0, 0, 0), "image_main/ORN149.gim"),
             "CUT_ORN149.png": ("9bc76ba4729568f31a99e9fe59fc4f715abf838e015f5119a9bf30da8eabb04a", "ea513fb45f0d530cb6281b604c6bfa51", (128, 128), (221, 0, 0, 0), "image_cutin/CUT_ORN149.gim")}
FUNDOS = {"preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}


def ld(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def sobre(a, f):
    """composição sobre fundo chapado (0–255): o que se vê"""
    return a[..., :3] * a[..., 3:] / 255 + np.array(f, float) * (1 - a[..., 3:] / 255)


def visivel(a, b):
    return np.max([np.abs(sobre(a, f) - sobre(b, f)).max(-1) for f in FUNDOS.values()], 0)


def main():
    assert not OUT.exists(); r = {}
    # ---- 6. integridade
    integ = {}
    for n, (s, m, dim, tc, chave) in APROVADOS.items():
        p = D / n; b = p.read_bytes(); im = Image.open(p); a = np.array(im.convert("RGBA")); tr = np.unique(a[a[..., 3] == 0], axis=0).tolist()
        integ[n] = dict(sha256_ok=hashlib.sha256(b).hexdigest() == s, md5_ok=hashlib.md5(b).hexdigest() == m, dimensoes=list(im.size),
                        dimensoes_ok=tuple(im.size) == dim, modo_png=im.mode, cores=int(len(np.unique(a.reshape(-1, 4), axis=0))),
                        cor_transparente=tr, transparente_canonico=tr == [list(tc)], ciclo_gim=DF.ciclo_gim(p, chave))
        integ[n]["ok"] = bool(integ[n]["sha256_ok"] and integ[n]["md5_ok"] and integ[n]["dimensoes_ok"] and integ[n]["cores"] <= 256
                              and integ[n]["transparente_canonico"] and integ[n]["ciclo_gim"]["identico"] and integ[n]["ciclo_gim"]["formato"] == "5")
    integ["SHA256SUMS_da_consolidacao"] = all(hashlib.sha256((D / q).read_bytes()).hexdigest() == h
                                              for h, q in (l.split("  ", 1) for l in (D / "SHA256SUMS").read_text().splitlines()))
    r["integridade"] = integ
    # ---- bases
    icJ, icF = ld(D / "ORN149_ornament.png"), ld(F1D / "ORN149_ornament.png"); cJ, cF = ld(D / "CUT_ORN149.png"), ld(F1D / "CUT_ORN149.png")
    cam = np.load(DV.CAMADA); L, op = cam["L"], cam["op"]
    recJ, recF = DV.compoe(L, icJ), DV.compoe(L, icF)                      # composições exatas (pré-mult., float)
    eJ, eF = np.abs(pm(cJ) - recJ).max(-1), np.abs(pm(cF) - recF).max(-1)  # erro de quantização × composição exata
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    z = np.load(DF.CAMADAS); zona = ndi.binary_dilation((z["forma"] > 0.002) | (z["letra"] > 0.002), iterations=5)
    mud = (icJ != icF).any(-1)                                              # região que a matriz mudou (letras)
    dif = (cJ != cF).any(-1); fora = dif & ~mud
    dpm = np.abs(pm(cJ) - pm(cF)).max(-1); dvis = visivel(cJ, cF)
    regiao = np.full((128, 128), "vórtice/fundo", object); regiao[pers] = "personagem"; regiao[cranH] = "caveira"; regiao[zona] = "zona do Pegou"
    regiao[op] = "Pegou opaco"; regiao[icJ[..., 3] == 0] = "transparente na matriz"
    cont = {k: int((fora & (regiao == k)).sum()) for k in np.unique(regiao[fora])}
    # ---- 1/2. os 593 px e os 72 px > 8
    r["cut_A_x_cut_F1_fora_da_regiao_mudada"] = dict(
        px=int(fora.sum()), na_regiao_mudada=int((dif & mud).sum()), por_regiao=cont,
        matriz_igual_nesses_px=bool((icJ[fora] == icF[fora]).all()),
        erro_vs_composicao_exata=dict(J_medio=round(float(eJ[fora].mean()), 2), J_max=round(float(eJ[fora].max()), 1),
                                      F1_medio=round(float(eF[fora].mean()), 2), F1_max=round(float(eF[fora].max()), 1)),
        dif_premult_J_x_F1=dict(medio=round(float(dpm[fora].mean()), 2), max=round(float(dpm[fora].max()), 1), acima_de_8=int((fora & (dpm > 8)).sum())),
        dif_visivel_J_x_F1=dict(medio=round(float(dvis[fora].mean()), 2), max=round(float(dvis[fora].max()), 1), acima_de_8=int((fora & (dvis > 8)).sum()),
                                acima_de_16=int((fora & (dvis > 16)).sum())),
        ambos_dentro_de_18_4_do_exato=int((fora & (np.abs(pm(cJ) - recJ).max(-1) <= 18.4) & (np.abs(pm(cF) - recF).max(-1) <= 18.4)).sum()))
    a8 = fora & (dpm > 8); ys, xs = np.nonzero(a8); ordem = np.argsort(-dpm[a8])
    casos = []
    for i in ordem:
        y, x = int(ys[i]), int(xs[i])
        casos.append(dict(yx=[y, x], regiao=str(regiao[y, x]), J=cJ[y, x].astype(int).tolist(), F1=cF[y, x].astype(int).tolist(),
                          exato_pm=[round(float(v), 1) for v in recJ[y, x]], dif_alfa=int(abs(cJ[y, x, 3] - cF[y, x, 3])), dif_premult=round(float(dpm[y, x]), 1),
                          dif_visivel_max_preto_branco_cinza=round(float(dvis[y, x]), 1), erro_J_vs_exato=round(float(eJ[y, x]), 1), erro_F1_vs_exato=round(float(eF[y, x]), 1),
                          mais_perto_do_exato="J" if eJ[y, x] < eF[y, x] else ("F1" if eF[y, x] < eJ[y, x] else "empate")))
    r["px_acima_de_8"] = dict(total=len(casos), por_regiao={k: sum(c["regiao"] == k for c in casos) for k in sorted({c["regiao"] for c in casos})},
                              J_mais_perto_do_exato=sum(c["mais_perto_do_exato"] == "J" for c in casos), F1_mais_perto=sum(c["mais_perto_do_exato"] == "F1" for c in casos),
                              empates=sum(c["mais_perto_do_exato"] == "empate" for c in casos), maior_dif_visivel=round(max(c["dif_visivel_max_preto_branco_cinza"] for c in casos), 1),
                              alfa_medio_nesses_px_J=round(float(np.mean([c["J"][3] for c in casos])), 1), casos=casos)
    # ---- 3. deterioração por região: erro do cut-in A contra a composição exata; ícone = matriz (cópia)
    reg3 = {"personagem": pers & ~op, "vórtice/fundo (fora de letras, caveira, personagem e Pegou)": ~(pers | cranH | zona | mud | op) & (icJ[..., 3] > 0),
            "zona do Pegou (parcial)": zona & ~op, "Pegou opaco": op, "letras (região mudada)": mud & ~zona}
    r["cut_A_erro_vs_composicao_por_regiao"] = {k: dict(px=int(m.sum()), medio=round(float(eJ[m].mean()), 2), p99=round(float(np.percentile(eJ[m], 99)), 1),
                                                         max=round(float(eJ[m].max()), 1), F1_medio=round(float(eF[m].mean()), 2), F1_max=round(float(eF[m].max()), 1))
                                                for k, m in reg3.items()}
    r["cut_A_Pegou_opaco_identico_ao_cut_aprovado"] = bool((cJ[op] == ld(DF.CUT_APROVADO)[op]).all())
    r["icone_personagem_identica_a_F1"] = bool((icJ[pers] == icF[pers]).all())
    # ---- 4. borda vermelha cabeça–P
    L8 = np.load(REC / "podre_lettering_desenho_03dez/J/letras_8x.npz"); P1 = np.array(Image.fromarray((L8["P"] * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 128
    dpers = ndi.distance_transform_edt(~pers); vermelho = lambda a: (a[..., 0] - np.maximum(a[..., 1], a[..., 2]) > 120) & (a[..., 3] >= 200)
    linhas = []; falhas = {"icone": [], "cut_A": []}
    for y in range(128):
        xs_p = np.nonzero(P1[y])[0]
        if not len(xs_p) or dpers[y, xs_p].min() > 4:
            continue
        x_p = int(xs_p[np.argmin(dpers[y, xs_p])]); xs_c = np.nonzero(pers[y])[0]
        if not len(xs_c):
            continue
        x_c = int(xs_c[np.argmin(np.abs(xs_c - x_p))]); a_, b_ = sorted((x_c, x_p))
        seg = slice(a_ + 1, b_)
        okI, okC = bool(vermelho(icJ[y, seg]).any()), bool(vermelho(cJ[y, seg]).any())
        linhas.append(dict(y=y, x_personagem=x_c, x_P=x_p, px_entre=b_ - a_ - 1, vermelho_icone=okI, vermelho_cut_A=okC))
        if not okI:
            falhas["icone"].append(y)
        if not okC:
            falhas["cut_A"].append(y)
    r["borda_vermelha_cabeca_P"] = dict(linhas_verificadas=len(linhas), falhas=falhas, cut_A_byte_a_byte_igual_ao_icone_na_faixa_requantizado=bool(all((cJ[l["y"], l["x_personagem"]:l["x_P"] + 1] == icJ[l["y"], l["x_personagem"]:l["x_P"] + 1]).all() for l in linhas)),
                                        linhas=linhas, criterio="R − max(G,B) > 120 e alfa ≥ 200 em ao menos 1 px entre a personagem e o branco do P, nas linhas em que o P fica a ≤ 4 px da personagem")
    # ---- 5. pequeno: O–D e R–E, com a régua do EN
    pq = ld(D / "ORN149_main.png"); pqEN = ld(B / "en/image_main__ORN149.gim.png"); RS = RF.Restricoes()
    vJ = {f"{a}–{b}": DV.vale_entre(L8, a, b, pq)["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")}
    vEN = {f"{a}–{b}": DV.vale_entre(RS.EN, a, b, pqEN)["brancura_no_vao"] for a, b in (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))}
    miolo = lambda Lk, img: float(ndi.map_coordinates(img[..., 1] * img[..., 3] / 255, np.array(np.nonzero(np.array(Image.fromarray((Lk * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 250)) * 48 / 128, order=1).mean())
    r["pequeno_legibilidade"] = dict(J_brancura_nos_vaos=vJ, EN_brancura_nos_vaos=vEN, J_brancura_no_miolo_das_letras={k: round(miolo(L8[k], pq), 1) for k in "PODRE"},
                                     EN_pior_vao=max(vEN.values()), J_pior_vao=max(vJ.values()),
                                     leitura="brancura G·α no ponto médio do menor segmento entre letras vizinhas; miolo das letras ~230–250. Um vão só 'fecha' quando a brancura se aproxima da do miolo")
    # ---- 7. glossário + coerência
    dJ = json.loads((REC / "podre_derivados_J_03dez/medidas.json").read_text(encoding="utf-8")); conf = json.loads((D / "conferencia_tecnica.json").read_text(encoding="utf-8"))
    rel = (D / "RELATORIO_TECNICO.md").read_text(encoding="utf-8")
    coer = {"cores 256/235/256/256": [conf[k]["cores"] for k in ("ORN149_ornament.png", "ORN149_main.png", "CUT_ORN149.png", "alternativa_B/CUT_ORN149.png")] == [256, 235, 256, 256],
            "transparentes 2892/1094/2200/2200": [conf[k]["transparentes"] for k in ("ORN149_ornament.png", "ORN149_main.png", "CUT_ORN149.png", "alternativa_B/CUT_ORN149.png")] == [2892, 1094, 2200, 2200],
            "erro × composição 0,74 / 18,4": (dJ["CUT_ORN149_A"]["erro_quant_vs_composicao"] == {"medio": 0.74, "max": 18.4}) and "médio 0,74, máximo 18,4" in rel,
            "erro de paleta 0,73": dJ["CUT_ORN149_A"]["paleta"]["erro_medio"] == 0.73 and "erro médio 0,73" in rel,
            "fora da zona × matriz 17,0": dJ["CUT_ORN149_A"]["fora_da_zona_do_pegou_dif_a_matriz_max"] == 17.0 and "17,0" in rel,
            "cut A × F1: 1995 = 1402 + 593": dJ["CUT_ORN149_A"]["px_diferentes_do_cut_anterior"] == 1995 == r["cut_A_x_cut_F1_fora_da_regiao_mudada"]["px"] + r["cut_A_x_cut_F1_fora_da_regiao_mudada"]["na_regiao_mudada"]
                                             and r["cut_A_x_cut_F1_fora_da_regiao_mudada"]["px"] == 593,
            "72 px > 8 (pré-mult.)": r["cut_A_x_cut_F1_fora_da_regiao_mudada"]["dif_premult_J_x_F1"]["acima_de_8"] == 72,
            "pequeno 145/107/323": (dJ["ORN149_main"]["px_miolo_refinado"], dJ["ORN149_main"]["px_trocados_pelo_refino"], dJ["ORN149_main"]["px_diferentes_do_pequeno_anterior"]) == (145, 107, 323),
            "6 px: 21/79, 26,5/65,5, 27,4/83,6": dJ["comparacao_AB_seis_px"]["soma_dif_abs_alfa"] == {"ao_cut_aprovado": {"A": 21, "B": 79}, "a_mediana": {"A": 26.5, "B": 65.5}, "a_camada_limpa": {"A": 27.4, "B": 83.6}},
            "hashes do relatório = arquivos": all(APROVADOS[n][0] in rel and APROVADOS[n][1] in rel for n in APROVADOS)}
    r["coerencia_relatorios_x_json"] = coer
    r["glossario_metricas"] = {
        "alfa": "diferença no canal de opacidade, 0–255. Mede só cobertura; não diz a cor.",
        "pré-multiplicado (dif_premult)": "maior diferença entre (R·α/255, G·α/255, B·α/255, α). É a cor que o pixel contribui de fato; um px quase transparente com cor reta muito diferente tem diferença pré-multiplicada pequena. É a métrica dos mapas e do 'fora da zona × matriz 17,0'.",
        "erro de paleta (paleta_refinada, 0,73)": "média, sobre os px quantizados (não opacos do Pegou), da distância pré-multiplicada máxima entre a cor-alvo ARREDONDADA a 8 bits e a cor da paleta escolhida.",
        "erro × composição exata (0,74 / 18,4)": "a mesma distância, mas contra a composição exata em ponto flutuante (Pegou_pm + (1 − α)·ícone_pm), sem arredondar; por isso fica 0,01 acima do erro de paleta.",
        "diferença visível (dif_visivel)": "maior diferença de cor depois de compor sobre preto, branco e cinza chapados: o que o olho vê no pior dos três fundos.",
        "cor reta (straight)": "RGB sem multiplicar pelo alfa; em px de alfa baixo pode diferir muito sem efeito visível. Não é usada como critério.",
        "erro médio da paleta do ícone (1,63)": "mesma distância pré-multiplicada, na quantização do render do ícone (RF.render), não do cut-in.",
        "32,2 (relatório)": "maior dif_premult entre o cut A da J e o da F1 fora da região mudada: dois cuts que erram em sentidos opostos (cada um ≤ 18,4 do exato)."}
    r["ok"] = bool(all(v["ok"] for k, v in integ.items() if isinstance(v, dict)) and integ["SHA256SUMS_da_consolidacao"]
                   and r["cut_A_x_cut_F1_fora_da_regiao_mudada"]["matriz_igual_nesses_px"] and r["cut_A_x_cut_F1_fora_da_regiao_mudada"]["erro_vs_composicao_exata"]["J_max"] <= 18.4
                   and r["cut_A_Pegou_opaco_identico_ao_cut_aprovado"] and r["icone_personagem_identica_a_F1"]
                   and not falhas["icone"] and not falhas["cut_A"] and all(coer.values()))
    OUT.mkdir()
    (OUT / "conferencia_final.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    # ---- folha: os 72 px (mapa) e os 12 maiores a 24×
    esc = 4; base = np.kron(sobre(cJ, (128, 128, 128)), np.ones((esc, esc, 1))).clip(0, 255).astype(np.uint8); im = Image.fromarray(base); d = ImageDraw.Draw(im)
    for y, x in np.argwhere(fora):
        d.rectangle([x * esc, y * esc, x * esc + esc - 1, y * esc + esc - 1], outline=(0, 255, 255) if dpm[y, x] <= 8 else (255, 255, 0))
    cel = 11 * 16; W = Image.new("RGB", (512 + 20 + 4 * (2 * cel + 30), max(512, 3 * (cel + 40)) + 40), (50, 50, 50)); W.paste(im, (0, 30))
    dd = ImageDraw.Draw(W); dd.text((0, 4), "cut A (J) sobre cinza 4x - ciano: px fora da regiao mudada (<=8); amarelo: > 8", fill=(255, 255, 255))
    for k, c in enumerate(casos[:12]):
        y, x = c["yx"]; x0, y0 = max(0, x - 5), max(0, y - 5)
        for j, a in enumerate((cJ, cF)):
            t = np.kron(sobre(a[y0:y0 + 11, x0:x0 + 11], (128, 128, 128)), np.ones((16, 16, 1))).clip(0, 255).astype(np.uint8); ti = Image.fromarray(t)
            ImageDraw.Draw(ti).rectangle([(x - x0) * 16, (y - y0) * 16, (x - x0) * 16 + 15, (y - y0) * 16 + 15], outline=(255, 255, 0), width=2)
            px_, py_ = 532 + (k % 4) * (2 * cel + 30) + j * cel, 30 + (k // 4) * (cel + 40); W.paste(ti, (px_, py_))
        dd.text((532 + (k % 4) * (2 * cel + 30), 30 + (k // 4) * (cel + 40) + cel + 2), f"({y},{x}) J|F1 premult {c['dif_premult']} vis {c['dif_visivel_max_preto_branco_cinza']} a {c['J'][3]}", fill=(255, 230, 120))
    W.save(OUT / "ORN149_PODRE_J_conferencia_final_cut_593px_03dez.png")
    for f in OUT.iterdir():
        f.chmod(0o444)
    print(json.dumps({k: v for k, v in r.items() if k not in ("px_acima_de_8", "borda_vermelha_cabeca_P")}, ensure_ascii=False, indent=1, default=float))
    print("acima_de_8:", json.dumps({k: v for k, v in r["px_acima_de_8"].items() if k != "casos"}, ensure_ascii=False), r["px_acima_de_8"]["casos"][:5])
    print("borda:", r["borda_vermelha_cabeca_P"]["linhas_verificadas"], r["borda_vermelha_cabeca_P"]["falhas"], r["borda_vermelha_cabeca_P"]["cut_A_igual_ao_icone_na_faixa"])


if __name__ == "__main__":
    main()
