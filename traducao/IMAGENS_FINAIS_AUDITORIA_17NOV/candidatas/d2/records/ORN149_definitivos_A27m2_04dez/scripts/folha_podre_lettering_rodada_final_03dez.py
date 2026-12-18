#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — rodada final de refinamento do lettering (propostas A–E). Só leitura das candidatas.
  1  ícones 1× nos quatro fundos e 3× (xadrez, preto): JP, EN, versões anteriores, A–D
  2  ícones 6× (preto e xadrez): EN, A–D
  3  lettering 12× (preto e xadrez): A–D
  4  lettering 24× (duas metades, preto): A–D
  5  camadas isoladas 4× (letras brancas, contorno+fumaça, máscaras 8× sobre A, px alterados × A)
  6  pequeno 64×48: JP, EN, derivado candidato do anexo 24 e SIMULAÇÕES (não derivados) de A–D, 1×/3×/6×
  7  tabela: medidas, ângulos, peso, contraformas e vãos por letra, EN × A–E
  8  anatomia das letras: cc4b × cc4b com peso corrigido × referência adaptada × referência original (anexo 26), 4× e 1×
Cópias em IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ só se ainda não existirem.
  build/venv/bin/python folha_podre_lettering_rodada_final_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha  # noqa: E402

D = C / "podre_lettering_rodada_final_03dez"; K = 8
JP, EN = B / "jp/image_ornament__ORN149.gim.png", B / "en/image_ornament__ORN149.gim.png"
PQ_JP, PQ_EN = B / "jp/image_main__ORN149.gim.png", B / "en/image_main__ORN149.gim.png"
PQ_24 = C / "ORN149_definitivos_anexo24_03dez/ORN149_main.png"
ANT = [("1ª versão\n(manifesto 22NOV_an)", C / "ORN149_ornament.png"), ("composição B\n(02/12)", C / "podre_composicao_02dez/B/ORN149_ornament_proposta_B.png"),
       ("pé do P / perna R\n(03/12)", C / "podre_pe_P_R_rotten_03dez/ORN149_ornament_pe_P_R.png"),
       ("matriz aprovada\nanexo 24", C / "podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png")]
PROP = {n: D / n / f"ORN149_ornament_{n}.png" for n in "ABCDE"}
ROT = {"A": "A — controle\n(anexo 25)", "B": "B — refinamento\nda atual", "C": "C — melhor\ncombinação", "D": "D — adaptação\nautoral", "E": "E — extra: C com\nletras da referência"}
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
LET, MEIA1, MEIA2 = (44, 0, 128, 72), (44, 0, 92, 48), (80, 18, 128, 70)
CORES = {"P": (0, 255, 255), "O": (255, 255, 0), "D": (0, 255, 0), "R": (255, 0, 255), "E": (0, 140, 255)}
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
FOLHAS = []


def F(nome):
    p = D / f"ORN149_PODRE_rodada_final_{nome}_03dez.png"; FOLHAS.append(p); return p


def mascaras(n, caixa=LET):
    """8×: letras de A em cinza; as da proposta em branco translúcido com borda na cor da letra"""
    x0, y0, x1, y1 = caixa; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K))
    LA, LN = np.load(D / "A/letras_8x.npz"), np.load(D / n / "letras_8x.npz"); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3))
    for k in "PODRE":
        o[LA[k][s]] = (110, 110, 110)
    for k in "PODRE":
        m = LN[k][s]; o[m] = o[m] * 0.4 + 150
    for k in "PODRE":
        m = LN[k][s]; o[ndi.binary_dilation(m & ~ndi.binary_erosion(m), iterations=1)] = CORES[k]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8)).resize(((x1 - x0) * 4, (y1 - y0) * 4), Image.LANCZOS)


def tabela():
    g = json.loads((D / "medidas.json").read_text(encoding="utf-8"))
    L0 = ["peso: traço p10/p50 (px); contraforma = área px² (largura máx.)", ""]
    dz = g["desenho"]
    for nome, chave in (("cc4b", "cc4b"), ("cc4b corrigida", "redesenho"), ("referência adaptada", "referencia_adaptada"), ("EN", "EN")):
        L0.append(f"{nome:<20}" + "  ".join(f"{k} {v['traco_p10']:.2f}/{v['traco_p50']:.2f}" + (f" [{v['contraformas'][0]['area']:.0f} ({v['contraformas'][0]['larg_max']:.1f})]" if v["contraformas"] else "")
                                         for k, v in dz[chave].items()))
    L = L0 + ["", "vão = (menor distância px / vão médio por linha px, limitado a 5); alvo do vão médio 3,55 = média do ROTTEN",
         "incl. = inclinação do eixo principal a partir da vertical (°, + = itálico para a direita); peso = espessura mediana do traço",
         "", "EN ROTTEN      alt   larg  área  incl.  peso  base   centro (y, x)"]
    for k, v in g["EN"]["geometria"].items():
        L.append(f"  {k:<3}        {v['alt']:5.1f} {v['larg']:5.1f} {v['area']:5.0f} {v['inclinacao_graus']:5.1f} {v['peso_traco']:5.2f} {v['base']:5.1f}   ({v['centro'][0]:.1f}, {v['centro'][1]:.1f})")
    L.append("  vãos: " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in g["EN"]["vaos"].items()))
    for n in "ABCDE":
        r = g["propostas"][n]; L += ["", f"{n} — {r['proposta']}  [letras: {r['letras_origem']}]", "  letra   alt   larg  área  incl.  peso  base   centro (y, x)    folga caveira  borda dir.  colocação"]
        for k, v in r["letras"].items():
            sp = "intacta" if (k == "P" or n == "A") else ", ".join(f"{a}={b}" for a, b in r["spec"][k].items())
            fo = v.get("folgas") or {}
            L.append(f"  {k:<5} {v['alt']:5.1f} {v['larg']:5.1f} {v['area']:5.0f} {v['inclinacao_graus']:5.1f} {v['peso_traco']:5.2f} {v['base']:5.1f}   "
                     f"({v['centro'][0]:5.1f}, {v['centro'][1]:5.1f})   {fo.get('caveira', float('nan')):5.2f}        {fo.get('borda_dir', float('nan')):5.2f}     {sp}")
        L.append("  vãos: " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in r["vaos"].items())
                 + f"    px alterados × A: {r['px_alterados_vs_A']}   cores: {r['paleta']['cores']}   GIM idêntico: {r['ciclo_gim']['identico']}")
    W = max(int(FM.getlength(s_)) for s_ in L) + 30; img = Image.new("RGB", (W, 22 * len(L) + 20), (30, 30, 30)); d = ImageDraw.Draw(img)
    for i, s in enumerate(L):
        d.text((14, 10 + 22 * i), s, font=FM, fill=(235, 235, 235) if not s[:1].isalpha() else (255, 230, 120))
    return img


def anatomia():
    z = np.load(D / "letras_redesenho_8x.npz"); lin = []

    def recorte(M):
        ys, xs = np.nonzero(M); y0, x0 = max(ys.min() // 8 * 8 - 16, 0), max(xs.min() // 8 * 8 - 16, 0)
        c = M[y0:ys.max() + 24, x0:xs.max() + 24].astype(float); h, w = c.shape; c = c[:h - h % 8, :w - w % 8]; h, w = c.shape
        grande = Image.fromarray((c * 255).astype(np.uint8)).resize((w // 2, h // 2), Image.LANCZOS)
        um = Image.fromarray((c.reshape(h // 8, 8, w // 8, 8).mean((1, 3)) * 255).astype(np.uint8)).resize((w // 8 * 4, h // 8 * 4), Image.NEAREST)
        o = Image.new("RGB", (grande.width + um.width + 10, max(grande.height, um.height)), (40, 40, 40)); o.paste(grande, (0, 0)); o.paste(um, (grande.width + 10, 0))
        return o
    for k in "PODRE":
        cel_ = [recorte(z[f"cc4b_{k}"]), recorte(z[f"redesenho_{k}"])]
        cel_.append(recorte(z[f"referencia_{k}"]) if f"referencia_{k}" in z else Image.new("RGB", (10, 10), (70, 70, 70)))
        lin.append((f"{k}", cel_))
    ref = [Image.open(IF / f"referencias_mike/ORN149_ref_tipografica_{v}_anexo26_03dez.png").convert("RGB").resize((142 * 3, 51 * 3), Image.LANCZOS) for v in ("limpa", "desgastada")]
    lin.append(("referências\n(anexo 26, 3×)", [ref[0], ref[1], Image.new("RGB", (10, 10), (70, 70, 70))]))
    return lin


def main():
    cols1 = ["JP original", "EN (ROTTEN)"] + [a[0].replace("\n", " ") for a in ANT] + [ROT[n].replace("\n", " ") for n in "ABCDE"]
    src1 = [JP, EN] + [a[1] for a in ANT] + [PROP[n] for n in "ABCDE"]
    linhas = [(f"1× {f}", [cel(p, 1, fundo=v) for p in src1]) for f, v in FUNDOS.items()]
    linhas += [(f"3× {f}", [cel(p, 3, fundo=FUNDOS[f]) for p in src1]) for f in ("xadrez", "preto")]
    folha(cols1, linhas, "ORN149 PODRE — rodada final: ícones (JP, EN, versões anteriores, propostas A–D)", F("1_icones"),
          ["Nenhuma proposta formalizada; derivados não gerados. P intacta em todas; fundo, personagem, caveira e vórtice da matriz preservados."])
    s2 = [EN] + [PROP[n] for n in "ABCDE"]; c2 = ["EN (ROTTEN)"] + [ROT[n].replace("\n", " ") for n in "ABCDE"]
    folha(c2, [(f"6× {f}", [cel(p, 6, LET, fundo=FUNDOS[f]) for p in s2]) for f in ("preto", "xadrez")],
          "ORN149 PODRE — rodada final: ícones 6× (recorte x 44–128, y 0–72)", F("2_6x"), [])
    c4 = [ROT[n].replace("\n", " ") for n in "ABCDE"]
    folha(c4, [(f"12× {f}", [cel(PROP[n], 12, LET, fundo=FUNDOS[f]) for n in "ABCDE"]) for f in ("preto", "xadrez")],
          "ORN149 PODRE — rodada final: lettering 12×", F("3_lettering_12x"), [])
    folha(c4, [("24× P-O-D\n(x 44–92, y 0–48)", [cel(PROP[n], 24, MEIA1, fundo=(0, 0, 0)) for n in "ABCDE"]),
               ("24× D-R-E\n(x 80–128, y 18–70)", [cel(PROP[n], 24, MEIA2, fundo=(0, 0, 0)) for n in "ABCDE"])],
          "ORN149 PODRE — rodada final: lettering 24×", F("4_lettering_24x"), [])
    lin5 = [("letras brancas\n(preto)", [cel(D / n / "lettering_letras_brancas.png", 4, LET, fundo=(0, 0, 0)) for n in "ABCDE"]),
            ("letras brancas\n(cinza)", [cel(D / n / "lettering_letras_brancas.png", 4, LET, fundo=(128, 128, 128)) for n in "ABCDE"]),
            ("contorno + fumaça\n(preto)", [cel(D / n / "contorno_fumaca.png", 4, LET, fundo=(0, 0, 0)) for n in "ABCDE"]),
            ("contorno + fumaça\n(xadrez)", [cel(D / n / "contorno_fumaca.png", 4, LET, fundo="xadrez") for n in "ABCDE"]),
            ("máscaras 8×\ncinza = A\nborda = proposta", [mascaras(n) for n in "ABCDE"]),
            ("px alterados × A", [cel(D / n / "px_alterados_vs_A.png", 4, LET) for n in "ABCDE"])]
    folha(c4, lin5, "ORN149 PODRE — rodada final: camadas isoladas e mapas (4×)", F("5_camadas"),
          ["P ciano, O amarelo, D verde, R magenta, E azul. Fora da região alterada a imagem é byte a byte a da candidata A."])
    s6 = [PQ_JP, PQ_EN, PQ_24] + [D / n / "SIMULACAO_pequeno_64x48_nao_e_derivado.png" for n in "ABCDE"]
    c6 = ["JP original", "EN", "derivado candidato\nanexo 24".replace("\n", " ")] + [f"SIMULAÇÃO {n}" for n in "ABCDE"]
    lin6 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in s6]) for f, v in FUNDOS.items()]
    lin6 += [("3× xadrez", [cel(p, 3) for p in s6]), ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in s6])]
    folha(c6, lin6, "ORN149 PODRE — rodada final: legibilidade no pequeno 64×48", F("6_pequeno"),
          ["SIMULAÇÃO = o método do derivado candidato do anexo 24 aplicado a cada proposta, só para avaliar a leitura. Nada consolidado."])
    folha(["medidas"], [("letras, ângulos\ne vãos", [tabela()])], "ORN149 PODRE — rodada final: tabela por letra", F("7_tabela"), [])
    folha(["cc4b (aprovada)", "cc4b com peso corrigido", "referência adaptada"], anatomia(),
          "ORN149 PODRE — rodada final: anatomia das letras (máscara 8× a 4× | caixa 1× a 4×)", F("8_anatomia"),
          ["P: a cc4b fica (âncora da junção, do pé e da fumaça). Referência: versão limpa do anexo 26, com itálico, rotação, deformação orgânica 0,22 px e peso ajustado."])
    dest = IF / "folhas"
    for p in FOLHAS:
        if not (dest / p.name).exists():
            shutil.copy2(p, dest / p.name)


if __name__ == "__main__":
    main()
