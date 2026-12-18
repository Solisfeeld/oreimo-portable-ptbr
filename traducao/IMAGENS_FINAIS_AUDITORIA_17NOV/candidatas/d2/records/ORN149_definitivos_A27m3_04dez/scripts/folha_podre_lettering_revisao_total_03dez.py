#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — revisão total do lettering (C × F × G, com JP e EN). Só leitura das candidatas.
  1  ícones 1× (preto, branco, cinza, xadrez) e 3× (xadrez, preto)        4  letras isoladas, máscaras 8×, mapas × C, P cc4b × redesenhada
  2  lettering 6× e 12× (preto, xadrez)                                    5  pequeno 64×48 (simulação) 1×/3×/6×
  3  detalhes 24×: P, O–D, D–R, R–E                                        6  tabela (medidas, pesos, vãos, auditoria de defeitos)
  build/venv/bin/python folha_podre_lettering_revisao_total_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C as REC, B, cel, folha  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

D = REC / "podre_lettering_revisao_total_03dez"; K = 8
JP, EN = B / "jp/image_ornament__ORN149.gim.png", B / "en/image_ornament__ORN149.gim.png"
CAND = {n: D / n / f"ORN149_ornament_{n}.png" for n in "CFG"}
ROT = {"C": "C (pré-aprovada)", "F": "F — C + P nova", "G": "G — família unificada"}
FUNDOS = {"preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128), "xadrez": "xadrez"}
LET = (44, 0, 128, 72)
DET = {"P (x 48–78, y 0–42)": (48, 0, 78, 42), "O–D (x 72–96, y 18–48)": (72, 18, 96, 48),
       "D–R (x 84–108, y 30–60)": (84, 30, 108, 60), "R–E (x 96–128, y 40–70)": (96, 40, 128, 70)}
CORES = {"P": (0, 255, 255), "O": (255, 255, 0), "D": (0, 255, 0), "R": (255, 0, 255), "E": (0, 140, 255)}
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
FOLHAS = []


def F(nome):
    p = D / f"ORN149_PODRE_revisao_total_{nome}_03dez.png"; FOLHAS.append(p); return p


def mascaras(n, caixa=LET):
    x0, y0, x1, y1 = caixa; s = (slice(y0 * K, y1 * K), slice(x0 * K, x1 * K))
    LC, LN = np.load(D / "C/letras_8x.npz"), np.load(D / n / "letras_8x.npz"); o = np.zeros(((y1 - y0) * K, (x1 - x0) * K, 3))
    for k in "PODRE":
        o[LC[k][s]] = (110, 110, 110)
    for k in "PODRE":
        m = LN[k][s]; o[m] = o[m] * 0.4 + 150
    for k in "PODRE":
        m = LN[k][s]; o[ndi.binary_dilation(m & ~ndi.binary_erosion(m), iterations=1)] = CORES[k]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8)).resize(((x1 - x0) * 4, (y1 - y0) * 4), Image.LANCZOS)


def letra_p(M):
    c = M[0:344, 400:600].astype(float); h, w = c.shape
    g = Image.fromarray((c * 255).astype(np.uint8)).resize((w // 2, h // 2), Image.LANCZOS).convert("RGB")
    u = Image.fromarray((c.reshape(h // 8, 8, w // 8, 8).mean((1, 3)) * 255).astype(np.uint8)).resize((w // 8 * 4, h // 8 * 4), Image.NEAREST).convert("RGB")
    o = Image.new("RGB", (g.width + u.width + 8, max(g.height, u.height)), (40, 40, 40)); o.paste(g, (0, 0)); o.paste(u, (g.width + 8, 0)); return o


def tabela(aud):
    g = json.loads((D / "medidas.json").read_text(encoding="utf-8"))
    L = ["peso = traço p10/p50 px · mancha = área ÷ caixa · contraforma px² · vão = menor distância / vão médio (alvo 3,55; ROTTEN 2,36–3,74)", ""]
    for n in "CFG":
        r = json.loads((D / n / "medidas.json").read_text(encoding="utf-8"))
        L += [f"{n} — {r['candidata']}", "  letra   alt   larg  incl.  peso p10/p50  mancha  contraf.  base   folga caveira  borda dir."]
        for k, v in r["letras"].items():
            fo = v.get("folgas") or {}; cf = v["contraformas"][0]["area"] if v["contraformas"] else float("nan")
            L.append(f"  {k:<5} {v['alt']:5.1f} {v['larg']:5.1f} {v['inclinacao_graus']:5.1f}   {v['traco_p10']:4.2f}/{v['traco_p50']:4.2f}   {v['mancha']:5.3f}  {cf:6.1f}  {v['base']:5.1f}"
                     f"     {fo.get('caveira', float('nan')):5.2f}       {fo.get('borda_dir', float('nan')):5.2f}")
        a = aud[n]
        L.append("  vãos: " + "   ".join(f"{k} {v['menor']:.2f}/{v['vao_medio']:.2f}" for k, v in r["vaos"].items()))
        L.append(f"  px × C {r['px_alterados_vs_C']} · cores {r['paleta']['cores']} · GIM idêntico {r['ciclo_gim']['identico']} · regiões protegidas "
                 f"{all(r['regioes_protegidas_intactas'].values())} · brancos soltos {a['brancos_soltos']} · buracos 1 px {a['buracos_1px']} · "
                 f"alfa parcial fora do miolo {len(a['alfa_parcial_cercado_de_opacos']['outros'])}")
        L.append("")
    W = max(int(FM.getlength(s)) for s in L) + 30; img = Image.new("RGB", (W, 22 * len(L) + 20), (30, 30, 30)); d = ImageDraw.Draw(img)
    for i, s in enumerate(L):
        d.text((14, 10 + 22 * i), s, font=FM, fill=(255, 230, 120) if s[:1].isalpha() else (235, 235, 235))
    return img


def main():
    src = {"JP": JP, "EN": EN, **{ROT[n]: p for n, p in CAND.items()}}
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in src.values()]) for f, v in FUNDOS.items()]
    lin += [(f"3× {f}", [cel(p, 3, fundo=FUNDOS[f]) for p in src.values()]) for f in ("xadrez", "preto")]
    folha(list(src), lin, "ORN149 PODRE — revisão total do lettering: ícones", F("1_icones"),
          ["Nada formalizado. Fora das letras e de seus efeitos, F e G são byte a byte a matriz; personagem, caveira, pé do P e fumaça do anexo 22 intactos."])
    s2 = {"EN": EN, **{ROT[n]: p for n, p in CAND.items()}}
    folha(list(s2), [(f"6× {f}", [cel(p, 6, LET, fundo=FUNDOS[f]) for p in s2.values()]) for f in ("preto", "xadrez")]
          + [(f"12× {f}", [cel(p, 12, LET, fundo=FUNDOS[f]) if p != EN else cel(p, 6, LET, fundo=FUNDOS[f]) for p in s2.values()]) for f in ("preto",)],
          "ORN149 PODRE — revisão total: lettering 6× e 12× (EN a 6× na linha de 12×)", F("2_lettering_6x_12x"), [])
    folha([ROT[n] for n in "CFG"], [(f"{z}\n24× {f}", [cel(CAND[n], 24, c, fundo=FUNDOS[f]) for n in "CFG"]) for z, c in DET.items() for f in ("preto", "xadrez")],
          "ORN149 PODRE — revisão total: detalhes 24×", F("3_detalhes_24x"), [])
    lin4 = [("letras brancas", [cel(D / n / "lettering_letras_brancas.png", 4, LET, fundo=(0, 0, 0)) for n in "CFG"]),
            ("contorno + fumaça", [cel(D / n / "contorno_fumaca.png", 4, LET, fundo=(0, 0, 0)) for n in "CFG"]),
            ("contorno + fumaça\n(xadrez)", [cel(D / n / "contorno_fumaca.png", 4, LET, fundo="xadrez") for n in "CFG"]),
            ("máscaras 8×\ncinza = C", [mascaras(n) for n in "CFG"]),
            ("px alterados × C", [cel(D / n / "px_alterados_vs_C.png", 4, LET) for n in "CFG"])]
    folha([ROT[n] for n in "CFG"], lin4, "ORN149 PODRE — revisão total: letras isoladas e mapas (4×)", F("4_camadas"),
          ["P ciano, O amarelo, D verde, R magenta, E azul."])
    zP = np.load(D / "P_8x.npz")
    folha(["P cc4b (C)", "P redesenhada (F, G)"], [("máscara 8× a 4× |\ncaixa 1× a 4×", [letra_p(zP["cc4b"]), letra_p(zP["redesenhada"])])],
          "ORN149 PODRE — revisão total: a P", F("4b_P"), ["Topo (fumaça do anexo 22) e pé (região do pé) idênticos; redesenho só em y 11–34 px, com transição de 1,4 px."])
    sims = {"JP": B / "jp/image_main__ORN149.gim.png", "EN": B / "en/image_main__ORN149.gim.png",
            **{f"SIMULAÇÃO {n}": D / n / "SIMULACAO_pequeno_64x48_nao_e_derivado.png" for n in "CFG"}}
    lin5 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in sims.values()]) for f, v in FUNDOS.items()]
    lin5 += [("3× xadrez", [cel(p, 3) for p in sims.values()]), ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in sims.values()])]
    folha(list(sims), lin5, "ORN149 PODRE — revisão total: pequeno 64×48 (simulação, nada consolidado)", F("5_pequeno"), [])
    aud = {}
    for n in "CFG":
        o = np.array(Image.open(CAND[n]).convert("RGBA")); reg = np.array(Image.open(D / n / "mascara_regiao.png").convert("L")) > 0
        aud[n] = defeitos(o, reg)
    (D / "auditoria_defeitos.json").write_text(json.dumps(aud, ensure_ascii=False, indent=1), encoding="utf-8"); (D / "auditoria_defeitos.json").chmod(0o444)
    folha(["medidas"], [("letras, pesos,\nvãos, defeitos", [tabela(aud)])], "ORN149 PODRE — revisão total: tabela", F("6_tabela"), [])
    for p in FOLHAS:
        if not (IF / "folhas" / p.name).exists():
            shutil.copy2(p, IF / "folhas" / p.name)
    print(json.dumps(aud, ensure_ascii=False))


if __name__ == "__main__":
    main()
