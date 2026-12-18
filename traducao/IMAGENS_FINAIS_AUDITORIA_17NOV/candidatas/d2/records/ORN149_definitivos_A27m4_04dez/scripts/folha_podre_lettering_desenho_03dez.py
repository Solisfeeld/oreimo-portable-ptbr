#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — exploração de desenho das letras (F1 × I × J, com JP, EN, C e H). Só leitura das candidatas.
  1  ícones 1× nos quatro fundos e 3× (preto, xadrez)          5  pequeno 64×48 (SIMULAÇÃO) 1× nos quatro fundos, 6×, letras 12×
  2  lettering 6× (preto, cinza, xadrez) e 12× (preto)         6  cut-in com o "Pegou!" limpo (SIMULAÇÃO) 1×, 3×, 6×
  3  detalhes 24×: P×O, O–D, D–R, R–E                          7  tabela: medidas das letras, raios no vórtice, vãos, validação
  4  máscaras 8× (cinza = F1), mapas × F1, P × personagem 12×
  build/venv/bin/python folha_podre_lettering_desenho_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C as REC, B, cel, folha  # noqa: E402
import folha_podre_lettering_F1_03dez as FL  # noqa: E402

D = REC / "podre_lettering_desenho_03dez"; K = 8
H = REC / "podre_lettering_composicao_03dez/H/ORN149_ornament_H.png"
JP, EN = B / "jp/image_ornament__ORN149.gim.png", B / "en/image_ornament__ORN149.gim.png"
C = REC / "podre_lettering_revisao_total_03dez/C/ORN149_ornament_C.png"
CAND = {n: D / n / f"ORN149_ornament_{n}.png" for n in ("F1", "I", "J")}
ROT = {"F1": "F1 (controle)", "I": "I — ritmo do ROTTEN", "J": "J — família condensada"}
FUNDOS = {"preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128), "xadrez": "xadrez"}
LET = (44, 0, 128, 72)
DET = {"P × O (x 50–82, y 4–44)": (50, 4, 82, 44), "O–D (x 64–100, y 10–46)": (64, 10, 100, 46),
       "D–R (x 80–112, y 12–60)": (80, 12, 112, 60), "R–E (x 92–128, y 30–68)": (92, 30, 128, 68)}
CORES = {"P": (0, 255, 255), "O": (255, 255, 0), "D": (0, 255, 0), "R": (255, 0, 255), "E": (0, 140, 255)}
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
FOLHAS = []


def F(nome):
    p = D / f"ORN149_PODRE_desenho_{nome}_03dez.png"; FOLHAS.append(p); return p


def mascaras(n, caixa=LET):
    x0, y0, x1, y1 = caixa; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K))
    LF, LN = np.load(D / "F1/letras_8x.npz"), np.load(D / n / "letras_8x.npz"); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3))
    for k in "PODRE":
        o[LF[k][s]] = (110, 110, 110)
    for k in "PODRE":
        m = LN[k][s]; o[m] = o[m] * 0.4 + 150
    for k in "PODRE":
        m = LN[k][s]; o[ndi.binary_dilation(m & ~ndi.binary_erosion(m), iterations=1)] = CORES[k]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8)).resize(((x1 - x0) * 4, (y1 - y0) * 4), Image.LANCZOS)


def texto(L):
    W = max(int(FM.getlength(s)) for s in L) + 30; img = Image.new("RGB", (W, 22 * len(L) + 20), (30, 30, 30)); d = ImageDraw.Draw(img)
    for i, s in enumerate(L):
        d.text((14, 10 + 22 * i), s, font=FM, fill=(255, 230, 120) if s[:1].isalpha() else (235, 235, 235))
    return img


def tabela():
    g = json.loads((D / "medidas.json").read_text(encoding="utf-8"))
    L = ["alt/larg px · larg÷alt · inclinação ° · traço p50 px · base px · raio/ângulo em volta do centro do vórtice (66,4; 63,7) · contraforma px²", ""]
    L.append("EN (ROTTEN)")
    for k, v in g["EN"]["letras"].items():
        L.append(f"  {k:<3} {v['alt']:5.1f} {v['larg']:5.1f} {v['larg'] / v['alt']:4.2f}  {v['inclinacao_graus']:5.1f}  {v['traco_p50']:4.2f}  {v['base']:5.1f}   r {v['raio']:4.1f} / {v['angulo']:5.1f}°")
    L.append("  vãos: " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in g["EN"]["vaos"].items())); L.append("")
    for n in ("F1", "I", "J"):
        r = json.loads((D / n / "medidas.json").read_text(encoding="utf-8")); L.append(f"{n} — {r['candidata']}")
        for k, v in r["letras"].items():
            cf = v["contraformas"][0]["area"] if v["contraformas"] else float("nan")
            L.append(f"  {k:<3} {v['alt']:5.1f} {v['larg']:5.1f} {v['larg'] / v['alt']:4.2f}  {v['inclinacao_graus']:5.1f}  {v['traco_p50']:4.2f}  {v['base']:5.1f}   r {v['raio']:4.1f} / {v['angulo']:5.1f}°"
                     f"   contraf. {cf:5.1f}   caveira {v['folgas']['caveira']:5.2f}   borda dir. {v['folgas']['borda_dir']:5.2f}")
        a = r["defeitos"]
        L.append("  vãos: " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in r["vaos"].items()))
        L.append(f"  P × personagem: sobreposição {r['P_personagem']['sobreposicao_px2']} px², folga {r['P_personagem']['folga_px']} · cores {r['paleta']['cores']} · "
                 f"transp. {r['cor_transparente']} · GIM 5 idêntico {r['ciclo_gim']['identico']} · regiões protegidas = F1 {all(r['regioes_protegidas_identicas_a_F1'].values())}")
        L.append("  pequeno (simulação), brancura nos vãos P–O/O–D/D–R/R–E: " + " / ".join(f"{v:.0f}" for v in g["pequeno_brancura_nos_vaos"][n].values()))
        L.append(f"  px ≠ F1 {r['px_diferentes_de_F1']} · fora das regiões = F1 {r['fora_das_regioes_identico_a_F1']} · brancos soltos {a['brancos_soltos']} · "
                 f"buracos 1 px {a['buracos_1px']} · componentes < 6 px {len(a['componentes_brancos_menores_que_6px'])}"); L.append("")
    L.append("J — furo de alfa tapado (único, entre P e O): " + "; ".join(f"({f['y']},{f['x']}) {f['antes']} → {f['depois']}" for f in g["furos_tapados"]["J"])); L.append("")
    L.append("P — deslocamentos inteiros testados (dy, dx): sobreposição px² / folga / topo / P–O menor")
    L.append("  " + "  ".join(f"({p['dy']:+d},{p['dx']:+d}) {p['sobreposicao_personagem_px2']}/{p['folga_personagem']}/{p['topo']}/{p['P_O_menor']}" for p in g["P_deslocamentos_inteiros"][:5]))
    L.append("  " + "  ".join(f"({p['dy']:+d},{p['dx']:+d}) {p['sobreposicao_personagem_px2']}/{p['folga_personagem']}/{p['topo']}/{p['P_O_menor']}" for p in g["P_deslocamentos_inteiros"][5:]))
    return texto(L)


def main():
    src = {"JP": JP, "EN": EN, "C": C, "H (rodada anterior)": H, **{ROT[n]: p for n, p in CAND.items()}}
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in src.values()]) for f, v in FUNDOS.items()]
    lin += [(f"3× {f}", [cel(p, 3, fundo=FUNDOS[f]) for p in src.values()]) for f in ("preto", "xadrez")]
    folha(list(src), lin, "ORN149 PODRE — desenho das letras: ícones", F("1_icones"),
          ["Nada formalizado. P idêntico em todas; personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22 byte a byte iguais à F1."])
    s2 = {"EN": EN, **{ROT[n]: p for n, p in CAND.items()}}
    folha(list(s2), [(f"6× {f}", [cel(p, 6, LET, fundo=FUNDOS[f]) for p in s2.values()]) for f in ("preto", "cinza", "xadrez")]
          + [("12× preto", [cel(p, 12, LET, fundo=(0, 0, 0)) for p in s2.values()])], "ORN149 PODRE — desenho: lettering 6× e 12×", F("2_lettering_6x_12x"), [])
    folha([ROT[n] for n in CAND], [(f"{z}\n24× {f}", [cel(CAND[n], 24, c, fundo=FUNDOS[f]) for n in CAND]) for z, c in DET.items() for f in ("preto",)],
          "ORN149 PODRE — desenho: detalhes 24×", F("3_detalhes_24x"), [])
    zP = np.load(REC / "podre_lettering_F1_03dez/P_8x.npz")
    lin4 = [("máscaras 8×\ncinza = F1", [mascaras(n) for n in CAND]),
            ("px alterados × F1", [cel(D / n / "px_alterados_vs_F1.png", 4, LET) for n in CAND]),
            ("diferença × F1\n(ganho 4, 4×)", [FL.mapa(p, CAND["F1"], esc=4, caixa=LET) for p in CAND.values()]),
            ("P × personagem 12×\n(contornos: ciano personagem,\nverde P)", [FL.contornos(p, zP["F1"], (0, 255, 0)) for p in CAND.values()])]
    folha([ROT[n] for n in CAND], lin4, "ORN149 PODRE — desenho: máscaras, mapas e P × personagem", F("4_mascaras_mapas"),
          ["P ciano, O amarelo, D verde, R magenta, E azul."])
    sims = {"JP": B / "jp/image_main__ORN149.gim.png", "EN": B / "en/image_main__ORN149.gim.png",
            **{f"SIM. {n}": D / n / "SIMULACAO_pequeno_64x48_nao_e_derivado.png" for n in CAND}}
    lin5 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in sims.values()]) for f, v in FUNDOS.items()]
    lin5 += [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in sims.values()]), ("letras 12× preto\ny 0–29, x 16–47", [cel(p, 12, (16, 0, 48, 30), fundo=(0, 0, 0)) for p in sims.values()])]
    folha(list(sims), lin5, "ORN149 PODRE — desenho: pequeno 64×48 (SIMULAÇÃO, mesmo método aprovado; nada derivado)", F("5_pequeno"), [])
    cuts = {"JP": B / "jp/image_cutin__CUT_ORN149.gim.png", "EN": B / "en/image_cutin__CUT_ORN149.gim.png",
            **{f"SIM. {n}": D / n / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png" for n in CAND}}
    lin6 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in cuts.values()]) for f, v in FUNDOS.items()]
    lin6 += [("3× xadrez", [cel(p, 3) for p in cuts.values()]), ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in cuts.values()])]
    folha(list(cuts), lin6, "ORN149 PODRE — desenho: cut-in com o \"Pegou!\" limpo (SIMULAÇÃO; camada 3ea7cb81 sem alteração)", F("6_cutin"), [])
    folha(["medidas"], [("letras, vórtice,\nvãos, validação", [tabela()])], "ORN149 PODRE — desenho: tabela", F("7_tabela"), [])
    for p in FOLHAS:
        if not (IF / "folhas" / p.name).exists():
            shutil.copy2(p, IF / "folhas" / p.name)


if __name__ == "__main__":
    main()
