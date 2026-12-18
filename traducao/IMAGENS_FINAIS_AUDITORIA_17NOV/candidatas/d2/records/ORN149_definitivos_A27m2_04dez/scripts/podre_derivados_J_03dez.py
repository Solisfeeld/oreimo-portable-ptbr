#!/usr/bin/env python3
"""ORN149 PODRE — derivados da MATRIZ FINAL J ("família condensada"), aprovada definitivamente pelo Mike em 03/12: ícone, pequeno 64×48,
cut-in 128×128 (A e B). Matriz = podre_lettering_desenho_03dez/J/ORN149_ornament_J.png (sha256 cb832959…, md5 8582ff11…).
Nada formalizado; derivados = CANDIDATOS.

Pipeline IDÊNTICO ao de podre_derivados_F1_03dez.py (o mesmo código: main, pequeno, cut_A, cut_B, comparacao_AB são reusados sem
alteração); só mudam as quatro constantes: matriz, máscaras das letras (J), consolidação anterior (F1) e pasta de saída.
  Ícone   = cópia byte a byte da matriz.
  Pequeno = método aprovado (METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md §2): base dos Records + paleta EN + refino em luz linear só no
            miolo dos traços (cobertura ≥ LIMIAR_MIOLO); a redução linear integral NÃO é usada.
  Cut-in  = camada LIMPA do "Pegou!" (3ea7cb81…) recomposta sobre a matriz; A = sem alteração; B = só os 6 px de sombra no alfa
            experimental, mesma paleta de A.
Extra desta rodada: comparação do pequeno e do cut-in A com as SIMULAÇÕES da J apresentadas na rodada de desenho.
Saída: candidatas/d2/records/podre_derivados_J_03dez/   (não sobrescreve nada)
  build/venv/bin/python podre_derivados_J_03dez.py"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_F1_03dez as DV  # noqa: E402

REC = DV.REC
DJ = REC / "podre_lettering_desenho_03dez/J"
DV.MATRIZ = DJ / "ORN149_ornament_J.png"
DV.SHA_MATRIZ = "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40"
DV.MD5_MATRIZ = "8582ff1100e9c6888ec4dfb19e163815"
DV.ANT = REC / "ORN149_definitivos_F1_03dez"          # consolidação anterior (matriz F1)
DV.LETRAS = DJ / "letras_8x.npz"                       # chaves P O D R E
DV.OUT = REC / "podre_derivados_J_03dez"
SIM = {"ORN149_main.png": DJ / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", "A/CUT_ORN149.png": DJ / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png"}


def main():
    DV.main()
    OUT = DV.OUT; res = json.loads((OUT / "medidas.json").read_text(encoding="utf-8")); cmp_ = {}
    for nome, s in SIM.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); d = np.abs(DV.pm(a) - DV.pm(b)).max(-1)
        cmp_[nome] = dict(simulacao=str(s.relative_to(REC)), px_diferentes=int((a != b).any(-1).sum()), dif_max_premult=round(float(d.max()), 1),
                          identico_em_pixels=bool((a == b).all()))
    res["comparacao_com_simulacoes_da_rodada_de_desenho"] = cmp_
    p = OUT / "medidas.json"; p.chmod(0o644); p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); p.chmod(0o444)
    print(json.dumps(cmp_, ensure_ascii=False))


if __name__ == "__main__":
    main()
