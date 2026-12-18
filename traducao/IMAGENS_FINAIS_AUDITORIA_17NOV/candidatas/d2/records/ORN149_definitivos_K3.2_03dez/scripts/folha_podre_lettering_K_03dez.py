#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — rodada EXPERIMENTAL K (retoque do Mike + ocupação do miolo + espaçamento óptico pelo ROTTEN).
Só leitura das candidatas de candidatas/d2/records/podre_lettering_K_03dez/. Nada formalizado.
  1  ícones JP × EN × F1 × I × J × K… — 1× nos quatro fundos, 3× (preto, xadrez)
  2  retoque do Mike × interpretações (cut-in 3× no mesmo enquadramento; contornos das letras sobre o retoque)
  3  ícones 6× e 12× (lettering e miolo) nos quatro fundos
  4  detalhes das letras 24× (pares e miolo)
  5  máscaras: conjunto e cada letra (8×), mapas de diferença × J
  6  pequeno 64×48 (SIMULAÇÃO pelo refino localizado aprovado)
  7  cut-in com o "Pegou!" limpo (SIMULAÇÃO)
  8  tabela: alturas, larguras, proporções, pesos, inclinações, posições, contraformas, vãos, ocupação do miolo, validação
  build/venv/bin/python folha_podre_lettering_K_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C as REC, B, cel, folha  # noqa: E402
import folha_podre_lettering_F1_03dez as FL  # noqa: E402
import folha_podre_lettering_desenho_03dez as FD  # noqa: E402
import podre_lettering_K_03dez as PK  # noqa: E402

D = PK.OUT; K = 8; NOMES = PK.NOMES
JP, EN = B / "jp/image_ornament__ORN149.gim.png", B / "en/image_ornament__ORN149.gim.png"
F1 = REC / "podre_lettering_F1_03dez/ORN149_ornament_F1.png"; I_ = REC / "podre_lettering_composicao_03dez/I/ORN149_ornament_I.png"
CAND = {n: D / n / f"ORN149_ornament_{n}.png" for n in NOMES}
ROT = {"J": "J (aprovada; controle)", **{n: n for n in NOMES if n != "J"}}
FUNDOS = {"preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128), "xadrez": "xadrez"}
LET = (44, 0, 128, 80)
DET = {"P–O (x 50–84, y 4–48)": (50, 4, 84, 48), "O–D (x 64–104, y 12–56)": (64, 12, 104, 56),
       "D–R (x 80–114, y 14–72)": (80, 14, 114, 72), "R–E (x 92–128, y 30–78)": (92, 30, 128, 78),
       "miolo: caveira, mão (x 62–116, y 38–80)": (62, 38, 116, 80)}
CORES = FD.CORES; FOLHAS = []


def F(nome):
    p = D / f"ORN149_PODRE_K_{nome}_03dez.png"; FOLHAS.append(p); return p


def mascaras(n, caixa=LET):
    x0, y0, x1, y1 = caixa; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K))
    LJ, LN = np.load(D / "J/letras_8x.npz"), np.load(D / n / "letras_8x.npz"); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3))
    for k in "PODRE":
        o[LJ[k][s]] = (110, 110, 110)
    for k in "PODRE":
        m = LN[k][s]; o[m] = o[m] * 0.4 + 150
    for k in "PODRE":
        m = LN[k][s]; o[ndi.binary_dilation(m & ~ndi.binary_erosion(m), iterations=1)] = CORES[k]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8)).resize(((x1 - x0) * 4, (y1 - y0) * 4), Image.LANCZOS)


def letra(n, k):
    m = np.load(D / n / "letras_8x.npz")[k]; ys, xs = np.nonzero(m); y0, x0 = max(ys.min() - 16, 0), max(xs.min() - 16, 0)
    c = m[y0:y0 + 320, x0:x0 + 240]; o = np.zeros((320, 240, 3), np.uint8); o[:c.shape[0], :c.shape[1]][c] = 255
    return Image.fromarray(o).resize((180, 240), Image.LANCZOS)


def sobre_retoque(n):
    """retoque alinhado (3×) com os contornos das letras da candidata (cores por letra)"""
    r = np.array(Image.open(D / "retoque_Mike_alinhado_384.png").convert("RGB")).astype(float)
    L = np.load(D / n / "letras_8x.npz"); x0, y0, x1, y1 = (44, 0, 128, 84)
    o = r[y0 * 3:y1 * 3, x0 * 3:x1 * 3] * 0.7
    for k in "PODRE":
        m = np.array(Image.fromarray((L[k] * 255).astype(np.uint8)).resize((384, 384), Image.BILINEAR)) > 127
        e = (m & ~ndi.binary_erosion(m, iterations=2))[y0 * 3:y1 * 3, x0 * 3:x1 * 3]; o[e] = CORES[k]
    return Image.fromarray(o.astype(np.uint8)).resize(((x1 - x0) * 6, (y1 - y0) * 6), Image.NEAREST)


def cut3(p):
    """cut-in a 3× bilinear sobre cinza 128, no enquadramento do retoque (deslocamento (−2, −8)) — compara com o retoque"""
    c = Image.open(p).convert("RGBA").resize((384, 384), Image.BILINEAR); a = np.array(c).astype(float); al = a[..., 3:] / 255
    rgb = a[..., :3] * al + 128 * (1 - al); return Image.fromarray(rgb[2:367, 8:381].astype(np.uint8))


def texto(L):
    return FD.texto(L)


def tabela():
    g = json.loads((D / "medidas.json").read_text(encoding="utf-8")); ge = json.loads((REC / "podre_lettering_desenho_03dez/medidas.json").read_text(encoding="utf-8"))
    L = ["alt/larg px · larg÷alt · incl. ° · traço p50 px · topo/base px · esquerda px · raio/ângulo no vórtice (66,4; 63,7) · contraforma px² · folgas", ""]
    L.append("EN (ROTTEN)")
    for k, v in ge["EN"]["letras"].items():
        L.append(f"  {k:<3} {v['alt']:5.1f} {v['larg']:5.1f} {v['larg'] / v['alt']:4.2f}  {v['inclinacao_graus']:5.1f}  {v['traco_p50']:4.2f}  {v['topo']:5.1f}/{v['base']:5.1f}"
                 f"   r {v['raio']:4.1f} / {v['angulo']:5.1f}°")
    L.append("  vãos (menor/médio): " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in ge["EN"]["vaos"].items())); L.append("")
    for n in NOMES:
        r = json.loads((D / n / "medidas.json").read_text(encoding="utf-8")); L.append(f"{n} — {r['candidata']}")
        for k, v in r["letras"].items():
            L.append(f"  {k:<3} {v['alt']:5.1f} {v['larg']:5.1f} {v['larg'] / v['alt']:4.2f}  {v['inclinacao_graus']:5.1f}  {v['traco_p50']:4.2f}  {v['topo']:5.1f}/{v['base']:5.1f}"
                     f"  esq {v['esquerda']:5.1f}   r {v['raio']:4.1f} / {v['angulo']:5.1f}°   contraf. {r['contraformas_px2'][k]:5.1f}"
                     f"   caveira {v['folgas']['caveira']:5.2f}  personagem {v['folgas']['personagem']:5.2f}  borda dir. {v['folgas']['borda_dir']:5.2f}")
        a = r["defeitos"]
        L.append("  vãos (menor/médio): " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in r["vaos"].items()))
        L.append(f"  miolo (x 82–114, y 42–77): massa de letra {r.get('ocupacao_miolo_px2', float('nan'))} px² · massa branca total {a['massa_branca_px']} px")
        L.append("  pequeno (simulação), brancura nos vãos P–O/O–D/D–R/R–E: " + " / ".join(f"{v:.0f}" for v in g["pequeno_brancura_nos_vaos"][n].values()))
        L.append(f"  P × personagem {r['P_personagem']['sobreposicao_px2']} px² / folga {r['P_personagem']['folga_px']} · cores {r['paleta']['cores']} · transp. "
                 f"{r['cor_transparente']} · GIM 5 idêntico {r['ciclo_gim']['identico']} · regiões protegidas = J {all(r['regioes_protegidas_identicas_a_J'].values())}"
                 f" · fora das regiões = J {r['fora_das_regioes_identico_a_J']}")
        L.append(f"  px ≠ J {r['px_diferentes_de_J']} · brancos soltos {a['brancos_soltos']} · buracos 1 px {a['buracos_1px']} · componentes < 6 px "
                 f"{len(a['componentes_brancos_menores_que_6px'])} · furos tapados {len(r['furos_tapados'])} · sha256 {r['hashes']['sha256'][:16]}…"); L.append("")
    return texto(L)


def main():
    src = {"JP": JP, "EN": EN, "F1": F1, "I": I_, **{ROT[n]: p for n, p in CAND.items()}}
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in src.values()]) for f, v in FUNDOS.items()]
    lin += [(f"3× {f}", [cel(p, 3, fundo=FUNDOS[f]) for p in src.values()]) for f in ("preto", "xadrez")]
    folha(list(src), lin, "ORN149 PODRE — rodada K (experimental): ícones", F("1_icones"),
          ["Nada formalizado; a J continua aprovada. P idêntico em todas; personagem, caveira, cópia EN, junção, pé do P e fumaça byte a byte iguais à J."])
    ret = {"retoque do Mike (3×)": Image.open(PK.RETOQUE).convert("RGB"), **{f"{ROT[n]} — cut-in 3×": cut3(D / n / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png")
                                                                              for n in NOMES}}
    folha(list(ret), [("mesmo enquadramento", list(ret.values())),
                      ("contornos sobre o retoque\n(6×)", [sobre_retoque("J")] + [sobre_retoque(n) for n in NOMES])],
          "ORN149 PODRE — retoque do Mike × interpretações", F("2_retoque"),
          ["Retoque alinhado ao cut-in: 3× bilinear, deslocamento (−2, −8). Áreas brancas extras e o traço depois do E são auxiliares do esboço.",
           "Contornos: P ciano, O amarelo, D verde, R magenta, E azul (1ª coluna da 2ª linha = J)."])
    folha([ROT[n] for n in CAND], [(f"6× {f}", [cel(CAND[n], 6, LET, fundo=FUNDOS[f]) for n in CAND]) for f in FUNDOS]
          + [(f"12× {f}", [cel(CAND[n], 12, LET, fundo=FUNDOS[f]) for n in CAND]) for f in ("preto", "xadrez")],
          "ORN149 PODRE — rodada K: lettering e miolo 6× e 12×", F("3_6x_12x"), [])
    folha([ROT[n] for n in CAND], [(f"{z}\n24× preto", [cel(CAND[n], 24, c, fundo=(0, 0, 0)) for n in CAND]) for z, c in DET.items()],
          "ORN149 PODRE — rodada K: detalhes 24×", F("4_detalhes_24x"), [])
    lin5 = [("máscaras 8×\ncinza = J", [mascaras(n) for n in CAND])]
    lin5 += [(f"{k} (8×)", [letra(n, k) for n in CAND]) for k in "PODRE"]
    lin5 += [("px alterados × J", [cel(D / n / "px_alterados_vs_J.png", 4, LET) for n in CAND]),
             ("diferença × J\n(ganho 4, 4×)", [FL.mapa(p, CAND["J"], esc=4, caixa=LET) for p in CAND.values()])]
    folha([ROT[n] for n in CAND], lin5, "ORN149 PODRE — rodada K: máscaras e mapas × J", F("5_mascaras_mapas"), ["P ciano, O amarelo, D verde, R magenta, E azul."])
    sims = {"JP": B / "jp/image_main__ORN149.gim.png", "EN": B / "en/image_main__ORN149.gim.png",
            **{f"SIM. {n}": D / n / "SIMULACAO_pequeno_64x48_nao_e_derivado.png" for n in NOMES}}
    lin6 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in sims.values()]) for f, v in FUNDOS.items()]
    lin6 += [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in sims.values()]), ("letras 12× preto\ny 0–34, x 16–48", [cel(p, 12, (16, 0, 48, 34), fundo=(0, 0, 0)) for p in sims.values()])]
    folha(list(sims), lin6, "ORN149 PODRE — rodada K: pequeno 64×48 (SIMULAÇÃO pelo refino localizado aprovado; nada derivado)", F("6_pequeno"), [])
    cuts = {"JP": B / "jp/image_cutin__CUT_ORN149.gim.png", "EN": B / "en/image_cutin__CUT_ORN149.gim.png",
            **{f"SIM. {n}": D / n / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png" for n in NOMES}}
    lin7 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in cuts.values()]) for f, v in FUNDOS.items()]
    lin7 += [("3× xadrez", [cel(p, 3) for p in cuts.values()]), ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in cuts.values()])]
    folha(list(cuts), lin7, "ORN149 PODRE — rodada K: cut-in com o \"Pegou!\" limpo (SIMULAÇÃO; camada 3ea7cb81 sem alteração)", F("7_cutin"), [])
    folha(["medidas"], [("letras, vórtice,\nvãos, validação", [tabela()])], "ORN149 PODRE — rodada K: tabela", F("8_tabela"), [])
    for p in FOLHAS:
        if not (IF / "folhas" / p.name).exists():
            shutil.copy2(p, IF / "folhas" / p.name)


if __name__ == "__main__":
    main()
