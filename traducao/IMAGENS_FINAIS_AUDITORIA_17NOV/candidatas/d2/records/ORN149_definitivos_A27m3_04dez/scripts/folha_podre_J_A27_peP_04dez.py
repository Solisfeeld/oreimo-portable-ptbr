#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — pé do P refeito pelo pé do R do EN (A27_peP). Só leitura; EXPERIMENTAL.
  PeP_1  pé do R original (EN) × pé do P atual (A27) × pé do P corrigido: px 24× (preto e xadrez) e máscaras 8× (desenho)
  PeP_2  contexto 12×: EN × J × A27 × A27_peP (P × cabeça/ombro)
  PeP_3  ícone 3× e 6× + 1× (4 fundos): J × referência × A27 × A27_peP; simulações de pequeno e cut-in
  PeP_4  mapa: o que mudou em relação à A27 (deve ser só o pé do P)
  build/venv/bin/python folha_podre_J_A27_peP_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma usada em podre_lettering_J_A27_peP_04dez.py)"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, cel, folha  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref, quatro, mapa_dif  # noqa: E402
import folha_podre_J_anexo27_04dez as FA  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_A27_peP_04dez")); FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"; DA = C / "podre_lettering_J_anexo27_04dez"
K = 8
EN = ref("en", "o"); J = JD / "ORN149_ornament.png"; A27 = DA / "A27/ORN149_ornament_J_A27.png"; NOVO = D / "A27_peP/ORN149_ornament_J_A27_peP.png"
CX_R, CX_P = (51, 28, 63, 44), (53, 29, 65, 45)          # pé do R no EN; pé do P na posição da A27 (J + (3, 1))
CXM_P = (52, 26, 64, 42)                                  # máscaras do P na posição da J


def mascara(m, caixa, f=3, cor=(255, 255, 255), outra=None):
    x0, y0, x1, y1 = caixa; a = m[y0 * K:y1 * K, x0 * K:x1 * K]
    im = np.zeros(a.shape + (3,), np.uint8); im[a] = cor
    if outra is not None:
        b = outra[y0 * K:y1 * K, x0 * K:x1 * K]; im[b & ~a] = (110, 110, 110); im[a & ~b] = (0, 200, 255)
    im = np.kron(im, np.ones((f, f, 1), np.uint8)); im[::K * f] = (70, 70, 70); im[:, ::K * f] = (70, 70, 70)
    return Image.fromarray(im)


def main():
    FD.mkdir(exist_ok=False)
    z = np.load(D / "A27_peP/P_pe_novo_8x_posicao_J.npz"); Pn, PJ, R8 = z["P_novo"], z["P_J"], z["R_EN"]
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8"))["variante"]; pe = med["pe_do_P"]
    cols = ["pé do R original (EN)", "pé do P atual (A27)", "pé do P corrigido (A27_peP)"]
    nota = [f"Pé novo = bordas do pé do R do EN, linha a linha, levadas à haste do P pela razão das cinturas (×{pe['escala_horizontal']:.2f} na horizontal, 1:1 na vertical;",
            "cintura a 4 px do fundo nas duas letras). Acima da cintura e todo o resto do lettering: idênticos à A27. Grade = 1 px. EXPERIMENTAL: nada formalizado."]
    folha(cols, [("px 24× preto", [cel(EN, 24, CX_R, fundo=(0, 0, 0)), cel(A27, 24, CX_P, fundo=(0, 0, 0)), cel(NOVO, 24, CX_P, fundo=(0, 0, 0))]),
                 ("px 24× xadrez", [cel(EN, 24, CX_R), cel(A27, 24, CX_P), cel(NOVO, 24, CX_P)]),
                 ("desenho (máscara 8×)\nbranco = letra;\nno corrigido: azul =\nacrescentado, cinza =\nremovido (a cunha)",
                  [mascara(R8, CX_R), mascara(PJ, CXM_P), mascara(Pn, CXM_P, outra=PJ)])],
          "ORN149 PODRE — pé do P: R original × P atual × P corrigido", FD / "PeP_1_pe_R_x_P_24x.png", nota)
    cx = (42, 0, 74, 56)
    c2 = ["EN (R original)", "J (vigente)", "A27 (P atual)", "A27_peP (P corrigido)"]
    folha(c2, [("P × cabeça/ombro\n12× preto\n(x 42–74, y 0–56)", [cel(p, 12, cx, fundo=(0, 0, 0)) for p in (EN, J, A27, NOVO)]),
               ("12× xadrez", [cel(p, 12, cx) for p in (EN, J, A27, NOVO)])],
          "ORN149 PODRE — pé do P no contexto (12×)", FD / "PeP_2_contexto_12x.png", nota)
    c3 = ["J (vigente)", "REFERÊNCIA (anexo 27)", "A27 (P atual)", "A27_peP (P corrigido)"]
    sim = lambda k: [JD / {"m": "ORN149_main.png", "c": "CUT_ORN149.png"}[k], None, DA / "A27" / f"SIMULACAO_{ {'m': 'pequeno_64x48', 'c': 'cutin_pegou_limpo'}[k]}_J_A27_nao_e_derivado.png",
                     D / "A27_peP" / f"SIMULACAO_{ {'m': 'pequeno_64x48', 'c': 'cutin_pegou_limpo'}[k]}_J_A27_peP_nao_e_derivado.png"]
    vazio = lambda w, h: Image.new("RGB", (w, h), (70, 70, 70))
    folha(c3, [("3× xadrez", [cel(J, 3), FA.ref_img(1), cel(A27, 3), cel(NOVO, 3)]),
               ("6× preto", [cel(J, 6, fundo=(0, 0, 0)), FA.ref_img(2), cel(A27, 6, fundo=(0, 0, 0)), cel(NOVO, 6, fundo=(0, 0, 0))]),
               ("1× (4 fundos)", [quatro(J, 1), vazio(530, 128), quatro(A27, 1), quatro(NOVO, 1)]),
               ("pequeno 4× (simulação)", [cel(p, 4) if p else vazio(256, 192) for p in sim("m")]),
               ("cut-in 3× (simulação)", [cel(p, 3) if p else vazio(384, 384) for p in sim("c")])],
          "ORN149 PODRE — ícone, pequeno e cut-in", FD / "PeP_3_icone_pequeno_cutin.png", nota + ["Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (não são derivados)."])
    im, n = mapa_dif(NOVO, A27, 6)
    folha(["A27_peP × A27"], [(f"px ≠ A27: {n}\n(6×; claro = maior)", [im])], "ORN149 PODRE — o que mudou em relação à A27", FD / "PeP_4_mapa_vs_A27.png",
          [f"Px diferentes da A27: {med['vs_A27']['px_diferentes']}; fora da zona do pé do P: {med['vs_A27']['px_diferentes_fora_da_zona_do_pe']}."])


if __name__ == "__main__":
    main()
