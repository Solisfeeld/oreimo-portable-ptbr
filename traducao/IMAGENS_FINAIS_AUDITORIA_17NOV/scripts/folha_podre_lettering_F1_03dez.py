#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — conferência final da F e a F1 (P com folga da personagem). Só leitura.
  1  sobreposição P × personagem: JP, EN, C, F, F1, G a 12×; contornos das máscaras; máscara de oclusão; mapas de diferença
  2  haste, pé e borda da fumaça do anexo 22 a 24× (C, F, F1), preto e xadrez; os 4 px do anel da fumaça
  3  ícones 1× (4 fundos), 3× e lettering 6×: JP, EN, C, F, F1, G
  4  pequeno 64×48 (simulação) + tabela de validação
  build/venv/bin/python folha_podre_lettering_F1_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C as REC, B, cel, folha  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

D = REC / "podre_lettering_F1_03dez"; DR = REC / "podre_lettering_revisao_total_03dez"; K = 8
SRC = {"JP": B / "jp/image_ornament__ORN149.gim.png", "EN": B / "en/image_ornament__ORN149.gim.png", "C": DR / "C/ORN149_ornament_C.png",
       "F": DR / "F/ORN149_ornament_F.png", "F1": D / "ORN149_ornament_F1.png", "G": DR / "G/ORN149_ornament_G.png"}
FUNDOS = {"preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128), "xadrez": "xadrez"}
CP = (40, 4, 80, 44)
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
FOLHAS = []


def F(nome):
    p = D / f"ORN149_PODRE_F1_{nome}_03dez.png"; FOLHAS.append(p); return p


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def contornos(p, Pm, cor_p, esc=12, caixa=CP):
    """ícone a 12× sobre preto + contornos: personagem ciano, cópia EN+junção azul, fumaça anexo 22 magenta, pé amarelo, P (8×) na cor dada"""
    oc = ld(D / "mascara_oclusao_regioes_protegidas.png"); x0, y0, x1, y1 = caixa
    im = np.array(cel(p, esc, caixa, fundo=(0, 0, 0)), float)
    masks = [((oc[..., :3] == (0, 160, 160)).all(-1), (0, 255, 255)), ((oc[..., :3] == (0, 90, 200)).all(-1), (60, 120, 255)),
             ((oc[..., :3] == (200, 0, 200)).all(-1), (255, 0, 255)), ((oc[..., :3] == (200, 200, 0)).all(-1), (255, 255, 0))]
    for m, cor in masks:
        mm = np.kron(m[y0:y1, x0:x1], np.ones((esc, esc), bool)); im[mm & ~ndi.binary_erosion(mm, iterations=2)] = cor
    if Pm is not None:
        f = esc / K; mm = np.array(Image.fromarray((Pm[y0 * K:y1 * K, x0 * K:x1 * K] * 255).astype(np.uint8)).resize(((x1 - x0) * esc, (y1 - y0) * esc), Image.NEAREST)) > 127
        im[mm & ~ndi.binary_erosion(mm, iterations=2)] = cor_p
    return Image.fromarray(im.clip(0, 255).astype(np.uint8))


def mapa(a, b, esc=12, caixa=CP, ganho=4.0):
    x0, y0, x1, y1 = caixa; pm = lambda I: I[..., :3].astype(float) * I[..., 3:] / 255
    d = np.abs(pm(ld(a)) - pm(ld(b))).max(-1)[y0:y1, x0:x1]; v = np.clip(d * ganho, 0, 255)
    rgb = np.dstack([v, v * 0.66, np.zeros_like(v)]); rgb[d > 0] = np.maximum(rgb[d > 0], (60, 40, 0))
    return Image.fromarray(np.kron(rgb, np.ones((esc, esc, 1))).astype(np.uint8))


def texto(linhas):
    W = max(int(FM.getlength(s)) for s in linhas) + 30; img = Image.new("RGB", (W, 22 * len(linhas) + 20), (30, 30, 30)); d = ImageDraw.Draw(img)
    for i, s in enumerate(linhas):
        d.text((14, 10 + 22 * i), s, font=FM, fill=(255, 230, 120) if s[:1].isalpha() else (235, 235, 235))
    return img


def main():
    m = json.loads((D / "medidas.json").read_text(encoding="utf-8")); zP = np.load(D / "P_8x.npz")
    folha(list(SRC), [("12× preto", [cel(p, 12, CP, fundo=(0, 0, 0)) for p in SRC.values()]),
                      ("12× xadrez", [cel(p, 12, CP) for p in SRC.values()])],
          "ORN149 PODRE — P × personagem (x 40–80, y 4–44)", F("1a_P_personagem"),
          ["A personagem (cópia do EN) é protegida e fica por cima; a P passa atrás dela. Na F a haste entrava 3,1 px² na silhueta (y 33–38) e perdia a borda vermelha."])
    folha(["C", "F", "F1"], [("contornos\nciano personagem\nazul cópia EN+junção\nmagenta fumaça a.22\namarelo pé\nverde/vermelho/branco P",
                             [contornos(SRC["C"], zP["cc4b"], (255, 255, 255)), contornos(SRC["F"], zP["F"], (255, 60, 60)), contornos(SRC["F1"], zP["F1"], (0, 255, 0))]),
                            ("máscara de oclusão\n(regiões protegidas)", [cel(D / "mascara_oclusao_regioes_protegidas.png", 12, CP)] * 3),
                            ("diferença × C\n(ganho 4)", [mapa(SRC["C"], SRC["C"]), mapa(SRC["F"], SRC["C"]), mapa(SRC["F1"], SRC["C"])]),
                            ("diferença F1 × F\n(ganho 4)", [mapa(SRC["F1"], SRC["F"])] * 1 + [Image.new("RGB", (10, 10), (70, 70, 70))] * 2)],
          "ORN149 PODRE — P × personagem: máscaras e mapas (12×)", F("1b_P_mascaras_mapas"),
          [f"Folga P→personagem: C {m['P']['C']['folga_personagem_px']} · F {m['P']['F']['folga_personagem_px']} (sobreposição {m['P']['F']['sobreposicao_personagem_px2']} px²) · "
           f"F1 {m['P']['F1']['folga_personagem_px']}. Personagem: {m['personagem_px_iguais_a_C'][0]}/{m['personagem_px_iguais_a_C'][1]} px iguais à C em F1."])
    zonas = {"haste e pé (x 46–64, y 22–44)": (46, 22, 64, 44), "borda da fumaça a.22 (x 56–78, y 0–16)": (56, 0, 78, 16)}
    lin = [(f"{z}\n24× {f}", [cel(SRC[n], 24, c, fundo=FUNDOS[f]) for n in ("C", "F", "F1")]) for z, c in zonas.items() for f in ("preto", "xadrez")]
    anel = ["Anel de 2 px em volta da fumaça do anexo 22: px com diferença > 20 (alfa da fumaça translúcida, cor 239,0,0)"] + [
        f"  (y {a['yx'][0]:>2}, x {a['yx'][1]:>2})  C α {a['C'][3]:>3}  →  F1 α {a['F1'][3]:>3}   vizinhos α {a['vizinhos_alfa_F1']}" for a in m["anel_fumaca_anexo22"]["acima_de_20"]]
    lin.append(("os 4 px", [texto(anel), Image.new("RGB", (10, 10), (70, 70, 70)), Image.new("RGB", (10, 10), (70, 70, 70))]))
    folha(["C", "F", "F1"], lin, "ORN149 PODRE — haste, pé e fumaça do anexo 22 (24×)", F("2_haste_pe_fumaca_24x"), [])
    l3 = [(f"1× {f}", [cel(p, 1, fundo=v) for p in SRC.values()]) for f, v in FUNDOS.items()]
    l3 += [("3× preto", [cel(p, 3, fundo=(0, 0, 0)) for p in SRC.values()]), ("6× preto", [cel(p, 6, (44, 0, 128, 72), fundo=(0, 0, 0)) for p in SRC.values()])]
    folha(list(SRC), l3, "ORN149 PODRE — JP × EN × C × F × F1 × G", F("3_icones"), [])
    sims = {"JP": B / "jp/image_main__ORN149.gim.png", "EN": B / "en/image_main__ORN149.gim.png",
            **{f"SIM. {n}": DR / n / "SIMULACAO_pequeno_64x48_nao_e_derivado.png" for n in "CFG"}, "SIM. F1": D / "SIMULACAO_pequeno_64x48_nao_e_derivado.png"}
    aud = {n: defeitos(ld(SRC[n]), np.array(Image.open((D if n == "F1" else DR / n) / "mascara_regiao.png").convert("L")) > 0) for n in ("C", "F", "F1", "G")}
    (D / "auditoria_defeitos.json").write_text(json.dumps(aud, ensure_ascii=False, indent=1), encoding="utf-8"); (D / "auditoria_defeitos.json").chmod(0o444)
    t = ["F1 — validação", f"  128×128 · cores {m['paleta']['cores']} · transparente {m['cor_transparente']} · GIM formato {m['ciclo_gim']['formato']} idêntico {m['ciclo_gim']['identico']}",
         f"  regiões protegidas: {m['regioes_protegidas_intactas']}", f"  fora da região = matriz: {m['fora_da_regiao_identico']} · px F1≠F {m['px_F1_diferentes_de_F']} · O D R E iguais à F {m['O_D_R_E_iguais_a_F']}",
         f"  brilho r36 {m['brilho_vermelho_forte_r36']} · vermelho 239 {m['vermelho_239']}", f"  vãos {', '.join(f'{k} {v['menor']:.2f}/{v['vao_medio']:.2f}' for k, v in m['vaos'].items())} · E→borda {m['borda_dir_E']} px",
         "", "defeitos (brancos soltos / buracos 1 px / componentes < 6 px / alfa parcial fora do miolo)"] + [
        f"  {n:<3} {a['brancos_soltos']} / {a['buracos_1px']} / {len(a['componentes_brancos_menores_que_6px'])} / {len(a['alfa_parcial_cercado_de_opacos']['outros'])}" for n, a in aud.items()]
    folha(list(sims), [(f"1× {f}", [cel(p, 1, fundo=v) for p in sims.values()]) for f, v in FUNDOS.items()]
          + [("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in sims.values()])], "ORN149 PODRE — pequeno 64×48 (simulação, nada consolidado)", F("4a_pequeno"), [])
    folha(["validação"], [("", [texto(t)])], "ORN149 PODRE — F1: validação", F("4b_validacao"), [])
    for p in FOLHAS:
        if not (IF / "folhas" / p.name).exists():
            shutil.copy2(p, IF / "folhas" / p.name)
    print(json.dumps(aud, ensure_ascii=False))


if __name__ == "__main__":
    main()
