#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — ajuste do lettering pelo anexo 25 (D maior e inclinado, O deslocado, espaçamentos reequilibrados).
Só leitura. Reaproveita as funções de folha_podre_lettering_anexo24_03dez (retoque, linha, máscaras, sobre_anexo…), trocando os
globais do módulo para o anexo 25 antes de chamá-las.
Colunas: JP original | EN (ROTTEN) | PT atual (matriz aprovada, anexo 24) | retoque do Mike (anexo 25, cut-in ≈2×) | PT novo.
  1  ícones 1× (quatro fundos) e 3×      2  6× nos quatro fundos      3  lettering 12×      4  lettering 24× (duas metades)
  5  letras/efeitos isolados, máscaras, sobreposição no anexo, mapas      6  tabela (desloc., rotação, escala, espaçamentos)
  build/venv/bin/python folha_podre_lettering_anexo25_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import folha_podre_lettering_anexo24_03dez as F  # noqa: E402
from folha_podre_derivados_definitivos_02dez import IF, C, cel, folha, rgba  # noqa: E402

D = C / "podre_lettering_anexo25_03dez"
med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); RG = med["registro_anexo"]
F.D, F.med = D, med
F.ANEXO = IF / "referencias_mike/ORN149_ref_lettering_anexo25_03dez.png"
F.ATUAL = C / "podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png"; F.NOVA = D / "ORN149_ornament_anexo25.png"
F.SX, F.SY, F.TX, F.TY = RG["sx"], RG["sy"], RG["tx"], RG["ty"]
F.AN = np.array(Image.open(F.ANEXO).convert("RGB")).astype(float); F.HA, F.WA = F.AN.shape[:2]
F.L = np.load(D / "letras_8x.npz")
COL = ["JP original", "EN (ROTTEN)", "PT atual (matriz anexo 24)", "retoque do Mike (anexo 25)", "PT novo"]
FUNDOS = F.FUNDOS; LET12, MEIA1, MEIA2, CAM = F.LET12, F.MEIA1, F.MEIA2, F.CAM
fx = lambda v: f"{v:.2f}".replace(".", ",")


def tabela():
    rel, ap, E, G = med["medida_relativa_a_matriz"], med["aplicado"], med["espacos"], med["geometria"]
    L_ = ["1) medido no anexo 25 em relação à matriz aprovada (θ > 0 = anti-horário; em torno do centroide):",
          "letra   dx (px)  dy (px)   ângulo   erro: sem mudar → ajustado   escala livre   mexida no retoque?",
          "-----   -------  -------   ------   -------------------------   ------------   ------------------"]
    for k in "PODRE":
        m = rel[k]
        L_.append(f"{k:<5}   {m['dx']:+7.3f}  {m['dy']:+7.3f}  {m['theta']:+6.2f}°   {m['erro_sem_mudar']:.4f} → {m['erro']:.4f}          "
                  f"{m['escala_livre']['escala']:.3f}          {'sim' if med['letra_mexida_no_retoque'][k] else 'não (ruído)'}")
    L_ += [f"   viés da escala livre (média de P, O, R, E, que não mudam de tamanho) = {med['vies_escala_livre']:.3f} → escala do D = "
           f"{rel['D']['escala_livre']['escala']:.3f} / {med['vies_escala_livre']:.3f} = {ap['D']['escala']:.3f}", "",
           "2) APLICADO (retoque + reequilíbrio), deslocamentos em relação à matriz atual; feito a partir das máscaras 8× aprovadas — no máx. 1 reamostragem por letra:",
           "letra  modo                                                        dx (px)  dy (px)  ângulo   escala",
           "-----  ----------------------------------------------------------  -------  -------  -------  ------"]
    for k in "PODRE":
        a = ap[k]; L_.append(f"{k:<5}  {a['modo']:<58}  {a['dx']:+7.3f}  {a['dy']:+7.3f}  {a['theta']:+6.2f}°  {a['escala']:.3f}")
    o = med["equilibrio"]["offsets_8x_sobre_o_retoque"]
    L_ += [f"   reequilíbrio sobre a posição do retoque (passos de 1/8 px): O dy {o['O'][0]}/8, dx {o['O'][1]}/8; D dy {o['D'][0]}/8, dx {o['D'][1]}/8; "
           f"E dy {o['E'][0]}/8, dx {o['E'][1]}/8", "",
           "3) espaçamento — menor distância entre máscaras / folga horizontal mín. / mediana (px):  ATUAL | só o retoque | NOVO"]
    for par in E["novo"]:
        t = []
        for q in ("antes", "so_retoque", "novo"):
            a = E[q][par]; fa = a["folga_horizontal_px"] or {}
            t.append(f"{a['menor_distancia_px']:4.2f} / {fa.get('min', float('nan')):4.2f} / {fa.get('mediana', float('nan')):5.2f}")
        L_.append(f"  {par}:  " + "   |   ".join(t))
    L_ += ["", "4) centro (y, x), eixo principal e área (px):   ATUAL | NOVO"]
    for k in "PODRE":
        t = [f"({G[q][k]['centro'][0]:5.2f}, {G[q][k]['centro'][1]:6.2f}) {G[q][k]['eixo_principal_graus']:5.1f}°  {G[q][k]['area_px']:6.1f}" for q in ("antes", "novo")]
        L_.append(f"  {k}: " + "   |   ".join(t))
    bd = med["letra_ate_borda_direita_px"]["E"]
    L_ += ["", f"E até a borda direita: {bd[0]:.2f} → {bd[1]:.2f} px"]
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
    im = Image.new("RGB", (1560, 22 * len(L_) + 16), (30, 30, 30)); d = ImageDraw.Draw(im)
    for i, t in enumerate(L_):
        d.text((10, 8 + 22 * i), t.replace(".", ","), font=f, fill=(235, 235, 235))
    return im


def sobre_anexo4(caixa):
    im = F.sobre_anexo(caixa); return im.resize((im.width * 4, im.height * 4), Image.NEAREST)


def main():
    m = med; e0, e1 = m["espacos"]["antes"], m["espacos"]["novo"]; ap = m["aplicado"]
    nota = [f"Base = PT atual = matriz aprovada (anexo 24, sha256 96185d67…). Anexo 25 = cut-in ≈2× retocado; registro rms {fx(m['registro_anexo']['rms_vermelhidao'])}. "
            "No retoque só O e D mudam; P, R, E e o resto da arte ficam.",
            f"Aplicado: O {fx(ap['O']['dx'])} / {fx(ap['O']['dy'])} px (só translação); D ×{fx(ap['D']['escala'])}, {fx(ap['D']['theta'])}°, "
            f"{fx(ap['D']['dx'])} / {fx(ap['D']['dy'])} px (1 reamostragem); E {fx(ap['E']['dx'])} / {fx(ap['E']['dy'])} px (compensação mínima); P e R intactos.",
            "Menor distância entre letras (atual → só retoque → novo): " + ", ".join(
                f"{p} {fx(e0[p]['menor_distancia_px'])}→{fx(m['espacos']['so_retoque'][p]['menor_distancia_px'])}→{fx(e1[p]['menor_distancia_px'])}" for p in e0) +
            f" px. px alterados {m['px_alterados']}; pé do P, fumaça do P, personagem, caveira, cópia do EN e junção intactos."]
    ic1 = [F.quatro([cel(p, 1, fundo=fv) for fv in FUNDOS.values()]) for p in (F.JP, F.EN, F.ATUAL)]
    ic1 += [F.quatro([cel(D / "anexo25_na_grade_128.png", 1, fundo=fv) for fv in FUNDOS.values()]), F.quatro([cel(F.NOVA, 1, fundo=fv) for fv in FUNDOS.values()])]
    saidas = []

    def salva(col, lin, tit, nome, notas):
        p = D / nome; folha(col, lin, tit, p, notas); saidas.append(p)
    salva(COL, [("1×\nxadrez / preto /\nbranco / cinza", ic1)] + [(f"3× {n}", F.linha((0, 0, 128, 128), 3, fv)) for n, fv in FUNDOS.items()],
          "ORN149 PODRE — lettering pelo anexo 25 (03/12) — candidata, não formalizada", "ORN149_PODRE_anexo25_1_icones_03dez.png", nota)
    salva(COL, [(f"6× {n}", F.linha((0, 0, 128, 128), 6, fv)) for n, fv in FUNDOS.items()], "ORN149 PODRE — anexo 25 — 6×",
          "ORN149_PODRE_anexo25_2_6x_03dez.png", nota)
    salva(COL, [(f"lettering 12× {n}\ny 0–71, x 44–127", F.linha(LET12, 12, fv)) for n, fv in FUNDOS.items()],
          "ORN149 PODRE — anexo 25: lettering a 12×", "ORN149_PODRE_anexo25_3_lettering_12x_03dez.png", nota)
    lin = [(f"24× {n}\nP–O–D\ny 0–47, x 44–91", F.linha(MEIA1, 24, fv)) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [(f"24× {n}\nD–R–E\ny 18–69, x 80–127", F.linha(MEIA2, 24, fv)) for n, fv in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    salva(COL, lin, "ORN149 PODRE — anexo 25: lettering a 24× (duas metades)", "ORN149_PODRE_anexo25_4_lettering_24x_03dez.png", nota)
    preto = (0, 0, 0); c4 = lambda p: cel(p, 6, CAM, fundo=preto, grade=False)
    diff_l = np.abs(rgba(D / "lettering_novo.png")[..., 3] - rgba(D / "lettering_antes.png")[..., 3])
    dimg = np.zeros((128, 128, 4)); dimg[..., 0] = 255; dimg[..., 1] = 150; dimg[..., 3] = diff_l
    col = ["PT atual", "PT novo", "retoque do Mike", "diferença / referência"]
    lin = [("letras brancas\nisoladas (6×)", [c4(D / "lettering_antes.png"), c4(D / "lettering_novo.png"), F.branco_anexo(CAM, 6), cel(dimg, 6, CAM, fundo=preto, grade=False)]),
           ("contorno vermelho\ne fumaça isolados\n(6×, sobre preto)", [c4(D / "contorno_fumaca_antes.png"), c4(D / "contorno_fumaca_novo.png"), F.vermelho_anexo(CAM, 6), c4(F.NOVA)]),
           ("máscaras 8×\ncol. 1: atual\ncol. 2: cinza = atual,\nclaro + contorno = novo", [F.mascaras(CAM, so_antes=True), F.mascaras(CAM), sobre_anexo4(CAM), F.retoque(CAM, 8, preto, grade=False)]),
           ("mapas (6×)\npx alterados (laranja) /\nregião aplicada (branco)", [c4(F.ATUAL), c4(D / "px_alterados.png"), c4(D / "anexo25_na_grade_128.png"), c4(D / "mascara_regiao.png")])]
    salva(col, lin, "ORN149 PODRE — anexo 25: letras e efeitos isolados, máscaras, sobreposição no retoque e mapas (y 0–71, x 44–127)",
          "ORN149_PODRE_anexo25_5_camadas_03dez.png",
          nota[:1] + ["Linha 1: retoque = brancura do anexo (inclui as bordas brancas da seleção do Paint, que não são desenho); diferença = cobertura branca que mudou.",
                      "Linha 3, col. 3: anexo nativo (≈2×, ampliado 4×) com os contornos: cinza = posição atual, cor = posição nova (P ciano, O amarelo, D verde, R magenta, E azul).",
                      "O anexo é um recorte do cut-in: não cobre as 3 linhas do topo nem as colunas da direita (x ≥ 126)."])
    salva(["medidas"], [("transformações\ne espaçamentos", [tabela()])], "ORN149 PODRE — anexo 25: tabela por letra",
          "ORN149_PODRE_anexo25_6_tabela_03dez.png", [])
    for q in saidas:
        q.chmod(0o444); dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)


if __name__ == "__main__":
    main()
