#!/usr/bin/env python3
"""Retomada 16/11 — folhas da CG312A v5 (lettering do Figma do Mike):
  H30a: resolução nativa (480×272 visível): JP · EN · Figma do Mike no enquadramento do jogo · candidata v5;
  H30b: sobreposição de alinhamento (vermelho = posição do Figma, azul = v5, roxo = os dois) + caixas JP/EN, 2×;
  H30c: traços ampliados: Figma (alta resolução reduzida a 4×) × v5 (1× ampliada 4×) — SALA, VIDA, cabeçalho;
  medidas das caixas (antes = Figma convertido; depois = v5) em _intermediarias/cg312a_v5/medidas_caixas.tsv."""
import glob, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import cg312a_v5 as c  # noqa: E402
I = N / "_intermediarias/cg312a_v5"
jp = Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0]).convert("RGB").crop((0, 0, 480, 272))
en = Image.open(glob.glob(str(E / "_trabalho/png/d2/en/*__CG312A.gim.png"))[0]).convert("RGB").crop((0, 0, 480, 272))
v5 = Image.open(I / "d2_CG312A_v5.png").convert("RGB").crop((0, 0, 480, 272))
ref = Image.open(c.REF).convert("RGB")
# Figma no enquadramento do jogo (escala e deslocamento do registro do papel), sobre a arte EN onde o quadro não cobre
rs = ref.resize((round(ref.width * c.S), round(ref.height * c.S)), Image.BOX)
fig = en.copy(); fig.paste(rs, (round(c.TX), round(c.TY)))

cel = [("1 · JP original", jp), ("2 · EN original", en), ("3 · seu Figma (no enquadramento do jogo)", fig), ("4 · CANDIDATA v5", v5)]
folha("H30a_CG312A_v5_nativo.png", "CG312A — resolução nativa (área visível 480 × 272)",
      ["v5 = seu lettering no tamanho do Figma (escala do papel 0,2585), sobre o papel original;",
       "posição: conjunto +8 px →, −2 px ↑; cabeçalho +6 px de recuo; falhas de pincel seco nas pontas."], cel, 480, 272, ncol=2)

# sobreposição de alinhamento
c0 = np.load(I / "sem_ajuste.cobertura.npy")[:, :480]; c1 = np.load(I / "d2_CG312A_v5.cobertura.npy")[:, :480]
base = np.array(Image.fromarray(np.array(c.papel_limpo(np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0]).convert("RGBA")),
                                                     np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/en/*__CG312A.gim.png"))[0]).convert("RGBA")))[0][:, :480].clip(0, 255).astype(np.uint8)))).astype(np.float32)
ov = base * 0.35 + 165
r = np.array([220, 30, 30], np.float32); b = np.array([30, 60, 230], np.float32); p = np.array([120, 20, 140], np.float32)
a0, a1 = (c0 > 0.5), (c1 > 0.5)
ov[a0 & ~a1] = r; ov[a1 & ~a0] = b; ov[a0 & a1] = p
im = Image.fromarray(ov.clip(0, 255).astype(np.uint8)).resize((960, 544), Image.NEAREST)
d = ImageDraw.Draw(im)
cx = json.load(open(I / "d2_CG312A_v5.json")); c0j = json.load(open(I / "sem_ajuste.json"))
for nome in cx["linhas"]:
    x0, x1, y0, y1 = c0j["linhas"][nome]["jogo"]; d.rectangle((x0 * 2, y0 * 2, x1 * 2 - 1, y1 * 2 - 1), outline=(220, 30, 30), width=1)
    x0, x1, y0, y1 = cx["linhas"][nome]["jogo"]; d.rectangle((x0 * 2, y0 * 2, x1 * 2 - 1, y1 * 2 - 1), outline=(30, 60, 230), width=2)
for (x0, y0, x1, y1), cor in (((16, 99, 457, 195), (0, 150, 0)), ((38, 70, 310, 97), (0, 150, 0)),
                              ((43, 50, 320, 85), (230, 140, 0)), ((35, 95, 443, 157), (230, 140, 0)), ((35, 155, 187, 221), (230, 140, 0))):
    for k in range(0, (x1 - x0) * 2, 8):
        d.line((x0 * 2 + k, y0 * 2, min(x1 * 2, x0 * 2 + k + 4), y0 * 2), fill=cor); d.line((x0 * 2 + k, y1 * 2, min(x1 * 2, x0 * 2 + k + 4), y1 * 2), fill=cor)
    for k in range(0, (y1 - y0) * 2, 8):
        d.line((x0 * 2, y0 * 2 + k, x0 * 2, min(y1 * 2, y0 * 2 + k + 4)), fill=cor); d.line((x1 * 2, y0 * 2 + k, x1 * 2, min(y1 * 2, y0 * 2 + k + 4)), fill=cor)
d.line((480, 0, 480, 544), fill=(150, 150, 150)); d.line((0, 272, 960, 272), fill=(150, 150, 150))
folha("H30b_CG312A_v5_alinhamento.png", "CG312A — alinhamento: seu Figma (vermelho) × v5 (azul); roxo = os dois",
      ["Caixas: vermelho = linhas do Figma, azul = v5; tracejado verde = JP, laranja = EN; cinza = centro do quadro.",
       "Só translação: conjunto +8 →, −2 ↑; cabeçalho +14 → (inclui o recuo de 6). Nenhuma escala."], [("2×", im)], 960, 544, ncol=1)

# medidas das caixas (corpo = manchas grandes, sem respingos soltos) antes/depois
ahr, G = c.tinta_ref()
linhas = ["linha\tref_tudo_px(LxA)\tref×0,2585\tfigma_no_jogo_xy\tv5_no_jogo_xy\tv5_LxA_medido\tdesloc"]
for nome in cx["linhas"]:
    v = cx["linhas"][nome]; v0 = c0j["linhas"][nome]
    linhas.append(f"{nome}\t{v['ref_larg']}×{v['ref_alt']}\t{v['previsto_larg']}×{v['previsto_alt']}\tx {v0['jogo'][0]}–{v0['jogo'][1]} y {v0['jogo'][2]}–{v0['jogo'][3]}"
                  f"\tx {v['jogo'][0]}–{v['jogo'][1]} y {v['jogo'][2]}–{v['jogo'][3]}\t{v['jogo_larg']}×{v['jogo_alt']} (Figma {v0['jogo_larg']}×{v0['jogo_alt']})\t{v['desloc']}")
(I / "medidas_caixas.tsv").write_text("\n".join(linhas) + "\n")
print("\n".join(linhas))

# traços ampliados: Figma (alta resolução → 4× do jogo) × v5 (1× → 4×), nas mesmas regiões (coordenadas do Figma sem ajuste)
cel = []
for rot, (gx0, gy0, gx1, gy1), dx in (("SALA", (28, 64, 128, 146), 8), ("VIDA", (90, 145, 210, 232), 8), ("cabeçalho", (28, 42, 200, 66), 14)):
    rx0, ry0 = (gx0 - c.TX) / c.S, (gy0 - c.TY) / c.S; rx1, ry1 = (gx1 - c.TX) / c.S, (gy1 - c.TY) / c.S
    fz = ref.crop((int(rx0), int(ry0), int(rx1), int(ry1))).resize(((gx1 - gx0) * 4, (gy1 - gy0) * 4), Image.LANCZOS)
    vz = v5.crop((gx0 + dx, gy0 - 2, gx1 + dx, gy1 - 2)).resize(((gx1 - gx0) * 4, (gy1 - gy0) * 4), Image.NEAREST)
    cel += [(f"{rot} — seu Figma (alta resolução, 4×)", fz), (f"{rot} — v5 no recurso (1× ampliado 4×)", vz)]
folha("H30c_CG312A_v5_tracos.png", "CG312A — traços ampliados: seu Figma × v5", "", cel,
      max(x[1].width for x in cel), max(x[1].height for x in cel), ncol=2)
print("ok")
