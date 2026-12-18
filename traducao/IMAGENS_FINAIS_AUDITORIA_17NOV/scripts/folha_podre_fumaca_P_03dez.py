#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — fumaça acima do P, EN × A × B × C. Só leitura.
  1  ícones 1× (xadrez/preto/branco/cinza) e 3× nos quatro fundos
  2  ícones 6× (xadrez e cinza)
  3  fumaça acima do P a 12× (quatro fundos) e 24×; junção fumaça da personagem × fumaça do P a 12×
  4  camadas isoladas (pluma original do R isolada, fumaça, contorno, vórtice), mapas dos px alterados e máscaras da região
  build/venv/bin/python folha_podre_fumaca_P_03dez.py"""
import json, shutil, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha  # noqa: E402

D = C / "podre_fumaca_P_03dez"
V = {"EN (ROTTEN)": B / "en/image_ornament__ORN149.gim.png", "A — atual (intacta)": D / "A/ORN149_ornament_A.png",
     "B — pluma original do R": D / "B/ORN149_ornament_B.png", "C — discreta (cabinho do T)": D / "C/ORN149_ornament_C.png"}
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}
FUM12, FUM24, JUN12, CAM8 = (44, 0, 76, 16), (52, 0, 68, 10), (30, 0, 62, 24), (40, 0, 80, 20)


def quatro(p, esc):
    ims = [cel(p, esc, fundo=f) for f in FUNDOS.values()]; w = sum(i.width for i in ims) + 6 * 3
    o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def main():
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); b, c = med["B"], med["C"]
    nomes = list(V); ps = list(V.values())
    nota = [f"Só muda a fumaça acima do P (y ≤ 9, fora da cópia do EN, da junção e do branco das letras). B: {b['px_alterados']} px; C: {c['px_alterados']} px. "
            f"Fora da região: idêntico à base (sha256 60848853…).",
            f"Massa da fumaça acima do P: A {b['massa_fumaca_acima_do_P']['A']} → B {b['massa_fumaca_acima_do_P']['nova']} / C {c['massa_fumaca_acima_do_P']['nova']}; "
            f"largura (alfa > 0,15) A {b['largura_fumaca_acima_do_P_px']['A']} → B {b['largura_fumaca_acima_do_P_px']['nova']} / C {c['largura_fumaca_acima_do_P_px']['nova']} px."]
    lin = [("1×\nxadrez / preto /\nbranco / cinza", [quatro(p, 1) for p in ps])] + [(f"3× {f}", [cel(p, 3, fundo=fv) for p in ps]) for f, fv in FUNDOS.items()]
    folha(nomes, lin, "ORN149 PODRE — fumaça acima do P: EN × A × B × C (03/12) — candidatas, não formalizadas",
          D / "ORN149_PODRE_fumaca_P_1_icones_03dez.png", nota)
    folha(nomes, [(f"6× {f}", [cel(p, 6, fundo=fv) for p in ps]) for f, fv in (("xadrez", "xadrez"), ("cinza", (128, 128, 128)))],
          "ORN149 PODRE — fumaça acima do P — 6×", D / "ORN149_PODRE_fumaca_P_2_6x_03dez.png", nota)
    lin = [(f"fumaça do P 12×\n{f}\ny 0–15, x 44–75", [cel(p, 12, FUM12, fundo=fv) for p in ps]) for f, fv in FUNDOS.items()]
    lin += [(f"fumaça do P 24×\n{f}\ny 0–9, x 52–67", [cel(p, 24, FUM24, fundo=fv) for p in ps]) for f, fv in (("xadrez", "xadrez"), ("preto", (0, 0, 0)))]
    lin += [(f"junção personagem × P\n12× {f}\ny 0–23, x 30–61", [cel(p, 12, JUN12, fundo=fv) for p in ps]) for f, fv in (("xadrez", "xadrez"), ("cinza", (128, 128, 128)))]
    folha(nomes, lin, "ORN149 PODRE — fumaça acima do P (12× e 24×) e junção com a fumaça da personagem", D / "ORN149_PODRE_fumaca_P_3_detalhes_03dez.png",
          nota + ["Junção: a fumaça da personagem (cópia do EN, x < 48) é idêntica nas três; só a fumaça à direita, sobre o topo do P, muda."])
    preto = (0, 0, 0); cx = lambda p: cel(p, 8, CAM8, fundo=preto)
    col = ["EN / A", "B", "C", "referência"]
    lin = [("fumaça isolada\n(além de 1,5 px\nda letra)", [cx(D / "pluma_original_R_EN_isolada.png"), cx(D / "B/fumaca_B.png"), cx(D / "C/fumaca_C.png"), cx(D / "A/fumaca_A.png")]),
           ("contorno isolado\n(até 1,5 px)", [cx(D / "A/contorno_A.png"), cx(D / "B/contorno_B.png"), cx(D / "C/contorno_C.png"), cx(D / "vortice.png")]),
           ("px alterados", [cx(D / "A/ORN149_ornament_A.png"), cx(D / "B/px_alterados_B.png"), cx(D / "C/px_alterados_C.png"), cel(D / "B/px_alterados_B.png", 2, fundo=preto)]),
           ("máscara da região", [cx(D / "A/ORN149_ornament_A.png"), cx(D / "B/mascara_regiao_B.png"), cx(D / "C/mascara_regiao_C.png"), cel(D / "B/mascara_regiao_B.png", 2, fundo=preto)])]
    folha(col, lin, "ORN149 PODRE — camadas isoladas, mapas e máscaras (8×, y 0–19, x 40–79, sobre preto)", D / "ORN149_PODRE_fumaca_P_4_camadas_03dez.png",
          ["Linha 1: EN = pluma original do R isolada (camada vermelha do ROTTEN sem o branco e sem o vórtice); referência = fumaça de A.",
           "Linha 2: contorno de A, B, C; referência = vórtice (igual nas três). Linhas 3–4: A para orientação; laranja = px alterados;",
           "branco = região aplicada; vermelho = mudança da composição fora da região (não aplicada). Última coluna: ícone inteiro 2× (B)."])
    for n in ("1_icones", "2_6x", "3_detalhes", "4_camadas"):
        q = D / f"ORN149_PODRE_fumaca_P_{n}_03dez.png"; q.chmod(0o444); dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)


if __name__ == "__main__":
    main()
