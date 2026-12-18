#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — A27r, refino localizado (O, pé do P, fundo acima do P). Só leitura; EXPERIMENTAL.
  Ar_1  O antes/depois: px 14× (preto e xadrez) e desenho (máscara 8×)
  Ar_2  pé do P antes/depois: px 24× ao lado do pé do R do EN + desenho (máscara 8×)
  Ar_3  fundo acima do P antes/depois: 14× preto, xadrez e alfa (J transladada como referência; EN para a região do cabelo)
  Ar_4  ícone 3×/6×/1× (4 fundos) + SIMULAÇÕES de pequeno e cut-in
  Ar_5  mapa: o que mudou em relação à A27_peP (deve ficar só no O, no pé do P e acima do P)
  build/venv/bin/python folha_podre_J_A27r_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma usada em podre_lettering_J_A27r_04dez.py)"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, cel, folha, rgba  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref, quatro, mapa_dif  # noqa: E402
import folha_podre_J_anexo27_04dez as FA  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_A27r_04dez")); FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"; DA = C / "podre_lettering_J_anexo27_04dez"; DP = C / "podre_lettering_J_A27_peP_04dez"
K = 8
EN = ref("en", "o"); J = JD / "ORN149_ornament.png"; PEP = DP / "A27_peP/ORN149_ornament_J_A27_peP.png"
NOVO = D / "A27r/ORN149_ornament_J_A27r.png"; ETAPA = D / "A27r/etapa_sem_faixa.png"
Jt = np.pad(rgba(J), ((3, 0), (1, 0), (0, 0)))[:128, :128]          # J transladada (3 ↓, 1 →) = mesma posição do lettering da A27
CX_O = (58, 13, 94, 55); CXM_O = (57, 10, 93, 52)                  # O na posição A27 (px) / na posição da J (máscaras)
CX_R, CX_P, CXM_P = (51, 28, 63, 44), (53, 29, 65, 45), (52, 26, 64, 42)
CX_T = (44, 0, 78, 18)                                             # acima do P (posição A27)


def mascara(m, caixa, f=2, outra=None):
    x0, y0, x1, y1 = caixa; a = m[y0 * K:y1 * K, x0 * K:x1 * K]
    im = np.zeros(a.shape + (3,), np.uint8); im[a] = (255, 255, 255)
    if outra is not None:
        b = outra[y0 * K:y1 * K, x0 * K:x1 * K]; im[b & ~a] = (110, 110, 110); im[a & ~b] = (0, 200, 255)
    im = np.kron(im, np.ones((f, f, 1), np.uint8)); im[::K * f] = (70, 70, 70); im[:, ::K * f] = (70, 70, 70)
    return Image.fromarray(im)


def alfa(img, esc, caixa):
    a = rgba(img) if isinstance(img, Path) else img.astype(float); x0, y0, x1, y1 = caixa; a = a[y0:y1, x0:x1, 3]
    a = np.kron(a, np.ones((esc, esc))); a[::esc] *= 0.8; a[:, ::esc] *= 0.8
    return Image.fromarray(np.dstack([a] * 3).clip(0, 255).astype(np.uint8))


def main():
    FD.mkdir(exist_ok=False)
    z = np.load(D / "A27r/O_P_8x_posicao_J.npz"); med = json.loads((D / "medidas.json").read_text(encoding="utf-8"))["variante"]
    Ro, pe, tc = med["O_refino"], med["pe_do_P"], med["faixa_acima_do_P"]
    nota = ["A27r = A27_peP com três retoques locais; posição do lettering e da caveira, personagem, mão e vórtice: como na A27_peP. EXPERIMENTAL: nada formalizado."]
    # 1. O
    nO = [f"O: contorno externo aproximado da elipse ajustada ao próprio O (60 %), contraforma 40 %; área mantida (traço {Ro['area_traco_px2'][0]:.1f} → {Ro['area_traco_px2'][1]:.1f} px²);",
          f"centro, eixos e ângulo da elipse: os mesmos (ângulo {Ro['elipse_externa']['angulo']:.1f}° → {Ro['elipse_externa_depois']['angulo']:.1f}°). Sai a ponta sobre a caveira, o calombo do alto à",
          f"esquerda e o afundamento à direita. Folga O–caveira: {Ro['folga_a_caveira_px']} px. Desenho: azul = acrescentado, cinza = removido."]
    cO = ["J transladada (referência)", "antes (A27_peP)", "depois (A27r)"]
    folha(cO, [("px 14× preto", [cel(Jt, 14, CX_O, fundo=(0, 0, 0)), cel(PEP, 14, CX_O, fundo=(0, 0, 0)), cel(NOVO, 14, CX_O, fundo=(0, 0, 0))]),
               ("px 14× xadrez", [cel(Jt, 14, CX_O), cel(PEP, 14, CX_O), cel(NOVO, 14, CX_O)]),
               ("desenho\n(máscara 8×, ×2)", [mascara(z["O_J"], CXM_O), mascara(z["O_J"], CXM_O), mascara(z["O_novo"], CXM_O, outra=z["O_J"])])],
          "ORN149 PODRE — O antes/depois", FD / "Ar_1_O_antes_depois.png", nO + nota)
    # 2. pé do P
    nP = ["Pé do P (só abaixo da cintura, 4 px do fundo): haste reta, alargamento suave como no R (0,2 px à esq., 0,35 px à dir.) e fundo em \"U\";",
          "sem bico, cunha, degrau nem esporão. Acima da cintura: a J. Desenho: azul = acrescentado, cinza = removido (em relação ao pé da A27_peP)."]
    cP = ["pé do R original (EN)", "antes (A27_peP)", "depois (A27r)"]
    folha(cP, [("px 24× preto", [cel(EN, 24, CX_R, fundo=(0, 0, 0)), cel(PEP, 24, CX_P, fundo=(0, 0, 0)), cel(NOVO, 24, CX_P, fundo=(0, 0, 0))]),
               ("px 24× xadrez", [cel(EN, 24, CX_R), cel(PEP, 24, CX_P), cel(NOVO, 24, CX_P)]),
               ("desenho\n(máscara 8×, ×3)", [mascara(z["R_EN"], CX_R, 3), mascara(z["P_A27_peP"], CXM_P, 3), mascara(z["P_novo"], CXM_P, 3, outra=z["P_A27_peP"])])],
          "ORN149 PODRE — pé do P antes/depois", FD / "Ar_2_pe_do_P_antes_depois.png", nP + nota)
    # 3. fundo acima do P
    nT = ["Acima do P: o fundo que ficou à mostra quando o lettering desceu (buracos de alfa e faixas escuras soltas) recebe a própria J transladada,",
          f"com o brilho vermelho colado ao topo do P e as chamas do vórtice: peso 1 até 2 px do P, caindo a 0 em 5 px. {tc['px_mudados']} px mudados, todos",
          "com cores que já estavam na paleta. Personagem, cópia EN do cabelo e junção protegida: intocadas."]
    cT = ["EN (cabelo, referência)", "J transladada (referência)", "antes (A27_peP)", "depois, sem a faixa", "depois (A27r)"]
    ps = [EN, Jt, PEP, ETAPA, NOVO]
    folha(cT, [("14× preto", [cel(p, 14, CX_T, fundo=(0, 0, 0)) for p in ps]), ("14× xadrez", [cel(p, 14, CX_T) for p in ps]),
               ("alfa 14×\n(branco = opaco)", [alfa(p, 14, CX_T) for p in ps])],
          "ORN149 PODRE — fundo acima do P antes/depois", FD / "Ar_3_fundo_acima_do_P.png", nT + nota)
    # 4. ícone, pequeno, cut-in
    c4 = ["J (vigente)", "REFERÊNCIA (anexo 27)", "antes (A27_peP)", "depois (A27r)"]
    sim = lambda k: [JD / {"m": "ORN149_main.png", "c": "CUT_ORN149.png"}[k], None,
                     DP / "A27_peP" / f"SIMULACAO_{ {'m': 'pequeno_64x48', 'c': 'cutin_pegou_limpo'}[k]}_J_A27_peP_nao_e_derivado.png",
                     D / "A27r" / f"SIMULACAO_{ {'m': 'pequeno_64x48', 'c': 'cutin_pegou_limpo'}[k]}_J_A27r_nao_e_derivado.png"]
    vazio = lambda w, h: Image.new("RGB", (w, h), (70, 70, 70))
    folha(c4, [("3× xadrez", [cel(J, 3), FA.ref_img(1), cel(PEP, 3), cel(NOVO, 3)]),
               ("6× preto", [cel(J, 6, fundo=(0, 0, 0)), FA.ref_img(2), cel(PEP, 6, fundo=(0, 0, 0)), cel(NOVO, 6, fundo=(0, 0, 0))]),
               ("1× (4 fundos)", [quatro(J, 1), vazio(530, 128), quatro(PEP, 1), quatro(NOVO, 1)]),
               ("pequeno 4× (simulação)", [cel(p, 4) if p else vazio(256, 192) for p in sim("m")]),
               ("cut-in 3× (simulação)", [cel(p, 3) if p else vazio(384, 384) for p in sim("c")])],
          "ORN149 PODRE — ícone, pequeno e cut-in", FD / "Ar_4_icone_pequeno_cutin.png", nota + ["Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (não são derivados)."])
    # 5. mapa
    im, n = mapa_dif(NOVO, PEP, 6)
    v = med["vs_A27_peP"]
    folha(["A27r × A27_peP"], [(f"px ≠ A27_peP: {n}\n(6×; claro = maior)", [im])], "ORN149 PODRE — o que mudou em relação à A27_peP", FD / "Ar_5_mapa_vs_A27_peP.png",
          [f"Px diferentes da A27_peP: {v['px_diferentes']}; fora da área local (O, pé do P, faixa acima do P): {v['fora_da_area_local']}.",
           "Fora da área local os px são os da A27_peP byte a byte (o render só é aceito no O e no pé do P)."])


if __name__ == "__main__":
    main()
