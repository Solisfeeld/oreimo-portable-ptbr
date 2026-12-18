#!/usr/bin/env python3
"""Folhas (04/12): ORN149 PODRE — A27m (A27_peP + O da A27r + retoque do Mike + limpeza local). Só leitura; EXPERIMENTAL.
  Am_1  O antes/depois (14×, preto e xadrez; desenho 8×)
  Am_2  P perto da cabeça antes/depois (16×), com o EN e a referência pintada pelo Mike
  Am_3  fundo acima do P antes/depois (14×: preto, xadrez, alfa)
  Am_4  cabeça da personagem junto do P antes/depois (12×)
  Am_5  ícone 3×/6×/1× + SIMULAÇÕES de pequeno e cut-in
  Am_6  mapa do que mudou × A27_peP e as áreas de correção
A referência do Mike é uma captura sobre preto: aparece reduzida à grade do ícone (média do miolo de cada bloco 6×6), sem transparência.
  build/venv/bin/python folha_podre_J_A27m_04dez.py      (OREIMO_SAIDA=<pasta> = a mesma usada em podre_lettering_J_A27m_04dez.py)"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import C, cel, folha, rgba  # noqa: E402
from folha_podre_derivados_K3_2_03dez import ref, quatro, mapa_dif  # noqa: E402

D = Path(os.environ.get("OREIMO_SAIDA", C / "podre_lettering_J_A27m_04dez")); FD = D / "folhas"
JD = C / "ORN149_definitivos_J_03dez"; DP = C / "podre_lettering_J_A27_peP_04dez"; DR = C / "podre_lettering_J_A27r_04dez"
K = 8
EN = ref("en", "o"); J = JD / "ORN149_ornament.png"; PEP = DP / "A27_peP/ORN149_ornament_J_A27_peP.png"; A27R = DR / "A27r/ORN149_ornament_J_A27r.png"
NOVO = D / "A27m/ORN149_ornament_J_A27m.png"
Jt = np.pad(rgba(J), ((3, 0), (1, 0), (0, 0)))[:128, :128]          # J transladada (3 ↓, 1 →) = posição do lettering da A27
CX_O, CXM_O = (58, 13, 94, 55), (57, 10, 93, 52)
CX_P = (42, 6, 62, 46); CX_T = (44, 0, 80, 20); CX_C = (30, 4, 58, 46)


def ref_mike():
    r = np.load(D / "A27m/referencia_Mike_1x_rgb_sobre_preto.npy"); a = np.dstack([np.nan_to_num(r, nan=70.0), np.full((128, 128), 255.0)])
    return a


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
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8"))["variante"]; c = med["correcoes"]; RM = ref_mike()
    z = np.load(DR / "A27r/O_P_8x_posicao_J.npz")
    nota = ["A27m = A27_peP (base) + O da A27r + retoque pintado pelo Mike + limpeza local. Lettering, caveira, personagem, mão e vórtice: como na A27_peP.",
            "EXPERIMENTAL: nada formalizado; PPSSPP não testado."]
    # 1. O
    cO = ["antes (A27_peP)", "fonte do O (A27r)", "depois (A27m)"]
    folha(cO, [("px 14× preto", [cel(p, 14, CX_O, fundo=(0, 0, 0)) for p in (PEP, A27R, NOVO)]),
               ("px 14× xadrez", [cel(p, 14, CX_O) for p in (PEP, A27R, NOVO)]),
               ("desenho\n(máscara 8×, ×2)\nazul = acrescentado,\ncinza = removido", [mascara(z["O_J"], CXM_O), mascara(z["O_novo"], CXM_O, outra=z["O_J"]), mascara(z["O_novo"], CXM_O, outra=z["O_J"])])],
          "ORN149 PODRE — O antes/depois", FD / "Am_1_O_antes_depois.png",
          [f"O da A27r copiado byte a byte ({c['O']['area_px']} px em volta do O; {c['O']['px_mudados']} mudaram): contorno mais regular, mesma área, ângulo e posição;",
           "sem a ponta sobre a caveira, o calombo e o afundamento."] + nota)
    # 2. P perto da cabeça
    cP = ["EN (R original)", "antes (A27_peP)", "referência pintada (Mike)", "depois (A27m)"]
    folha(cP, [("16× preto", [cel(EN, 16, CX_P, fundo=(0, 0, 0)), cel(PEP, 16, CX_P, fundo=(0, 0, 0)), cel(RM, 16, CX_P, fundo=(0, 0, 0)), cel(NOVO, 16, CX_P, fundo=(0, 0, 0))]),
               ("16× xadrez\n(a referência é\nsobre preto)", [cel(EN, 16, CX_P), cel(PEP, 16, CX_P), cel(RM, 16, CX_P), cel(NOVO, 16, CX_P)])],
          "ORN149 PODRE — lado da haste do P junto da cabeça, antes/depois", FD / "Am_2_P_perto_da_cabeca.png",
          ["Haste: os 19 px pintados pelo Mike, literais (coluna x 54, linhas 29–41: o branco-claro contínuo, haste reta sem a mordida; topo do P alinhado).",
           f"Junção: entre a cabeça e o P, os riscos escuros do vórtice encostavam no P e quebravam o contorno vermelho; piso de vermelho até 2,5 px do P",
           f"({c['contorno_cabeca_P']['px_mudados']} px), como no EN. Pé do P: o da A27_peP, intocado."] + nota)
    # 3. fundo acima do P
    cT = ["J transladada (referência)", "antes (A27_peP)", "referência pintada (Mike)", "depois (A27m)"]
    ps = [Jt, PEP, RM, NOVO]
    folha(cT, [("14× preto", [cel(p, 14, CX_T, fundo=(0, 0, 0)) for p in ps]), ("14× xadrez", [cel(p, 14, CX_T) for p in ps]),
               ("alfa 14×\n(branco = opaco)", [alfa(p, 14, CX_T) if i != 2 else Image.new("RGB", ((CX_T[2] - CX_T[0]) * 14, (CX_T[3] - CX_T[1]) * 14), (70, 70, 70)) for i, p in enumerate(ps)])],
          "ORN149 PODRE — fundo acima do P antes/depois", FD / "Am_3_fundo_acima_do_P.png",
          ["O retoque de fumaça do anexo 22, que desceu com as letras, ficou desencontrado do vórtice da nova posição (mancha / textura remendada).",
           f"Ele e 1 px em volta ({c['acima_do_P']['area_px']} px; {c['acima_do_P']['px_mudados']} mudaram) passam a ser o composto sobre o FUNDO LIMPO (vórtice sem letras)",
           "com as letras desta versão: halo do P e vórtice contínuos. Cores só da paleta existente."] + nota)
    # 4. cabeça
    cC = ["EN", "antes (A27_peP)", "referência pintada (Mike)", "depois (A27m)"]
    folha(cC, [("12× preto", [cel(EN, 12, CX_C, fundo=(0, 0, 0)), cel(PEP, 12, CX_C, fundo=(0, 0, 0)), cel(RM, 12, CX_C, fundo=(0, 0, 0)), cel(NOVO, 12, CX_C, fundo=(0, 0, 0))]),
               ("12× xadrez", [cel(EN, 12, CX_C), cel(PEP, 12, CX_C), cel(RM, 12, CX_C), cel(NOVO, 12, CX_C)])],
          "ORN149 PODRE — cabeça da personagem junto do P, antes/depois", FD / "Am_4_cabeca.png",
          [f"Contorno vermelho contínuo entre a cabeça e o P (sem riscos escuros encostando na letra) e {c['borda_cabeca']['px_mudados']} px da borda da cabeça junto da haste",
           "com o brilho vermelho do EN. O resto da cabeça e da personagem: idêntico."] + nota)
    # 5. ícone
    c5 = ["J (vigente)", "referência pintada (Mike)", "antes (A27_peP)", "depois (A27m)"]
    sim = lambda k: [JD / {"m": "ORN149_main.png", "c": "CUT_ORN149.png"}[k], None,
                     DP / "A27_peP" / f"SIMULACAO_{ {'m': 'pequeno_64x48', 'c': 'cutin_pegou_limpo'}[k]}_J_A27_peP_nao_e_derivado.png",
                     D / "A27m" / f"SIMULACAO_{ {'m': 'pequeno_64x48', 'c': 'cutin_pegou_limpo'}[k]}_J_A27m_nao_e_derivado.png"]
    vazio = lambda w, h: Image.new("RGB", (w, h), (70, 70, 70))
    folha(c5, [("3× xadrez", [cel(J, 3), cel(RM, 3), cel(PEP, 3), cel(NOVO, 3)]),
               ("6× preto", [cel(J, 6, fundo=(0, 0, 0)), cel(RM, 6), cel(PEP, 6, fundo=(0, 0, 0)), cel(NOVO, 6, fundo=(0, 0, 0))]),
               ("1× (4 fundos)", [quatro(J, 1), vazio(530, 128), quatro(PEP, 1), quatro(NOVO, 1)]),
               ("pequeno 4× (simulação)", [cel(p, 4) if p else vazio(256, 192) for p in sim("m")]),
               ("cut-in 3× (simulação)", [cel(p, 3) if p else vazio(384, 384) for p in sim("c")])],
          "ORN149 PODRE — ícone, pequeno e cut-in", FD / "Am_5_icone_pequeno_cutin.png",
          nota + ["Referência: captura do Mike sobre preto (cinza = fora da captura). Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (não são derivados)."])
    # 6. mapa
    im, n = mapa_dif(NOVO, PEP, 6); v = med["vs_A27_peP"]
    zonas = Image.fromarray(np.kron(rgba(D / "A27m/areas_de_correcao.png")[..., :3], np.ones((6, 6, 1))).astype(np.uint8))
    folha(["A27m × A27_peP", "áreas de correção"], [(f"px ≠ A27_peP: {n}\n(6×; claro = maior)", [im, zonas])],
          "ORN149 PODRE — o que mudou em relação à A27_peP", FD / "Am_6_mapa_vs_A27_peP.png",
          [f"Px diferentes da A27_peP: {v['px_diferentes']}; fora das áreas de correção: {v['fora_das_areas_de_correcao']}; na personagem: {v['personagem_px_mudados']}; na caveira: {v['caveira_px_mudados']}.",
           "Áreas: azul = O (da A27r); amarelo = acima do P (fundo limpo); vermelho = contorno entre a cabeça e o P; verde = borda da cabeça; branco = os 19 px do Mike."])


if __name__ == "__main__":
    main()
