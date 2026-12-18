#!/usr/bin/env python3
"""ORN149 PODRE — derivados da MATRIZ K3.2, aprovada definitivamente pelo Mike em 03/12 como nova matriz artística (substitui a J):
ícone, pequeno 64×48, cut-in 128×128 (A e B). Matriz = podre_lettering_K3.2_03dez/K3.2/ORN149_ornament_K3.2.png
(sha256 ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855, md5 176641e30ca0b90020081c66e1f058a6).
Nada formalizado; pequeno e cut-in = derivados CANDIDATOS (nenhuma aprovação deles registrada).

Pipeline IDÊNTICO ao de podre_derivados_F1_03dez.py e podre_derivados_J_03dez.py (o mesmo código: main, pequeno, cut_A, cut_B,
comparacao_AB reusados sem alteração); só mudam as quatro constantes: matriz, máscaras das letras (K3.2), consolidação anterior (J) e
pasta de saída.
  Ícone   = cópia byte a byte da matriz (sem regerar, reamostrar, requantizar nem filtrar).
  Pequeno = método aprovado (METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md §2): base dos Records + paleta EN + refino em luz linear só no
            miolo dos traços (cobertura ≥ LIMIAR_MIOLO); a redução linear integral NÃO é usada.
  Cut-in  = camada LIMPA do "Pegou!" (3ea7cb81…) recomposta sobre a matriz; A = sem alteração; B = só os 6 px de sombra no alfa
            experimental, mesma paleta de A.
Extra: comparação do pequeno e do cut-in A com as SIMULAÇÕES da K3.2 apresentadas na rodada K3.2.
Saída: candidatas/d2/records/podre_derivados_K3.2_03dez/   (não sobrescreve nada)
  build/venv/bin/python podre_derivados_K3_2_03dez.py"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_F1_03dez as DV  # noqa: E402

REC = DV.REC
DK = REC / "podre_lettering_K3.2_03dez/K3.2"
DV.MATRIZ = DK / "ORN149_ornament_K3.2.png"
DV.SHA_MATRIZ = "ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855"
DV.MD5_MATRIZ = "176641e30ca0b90020081c66e1f058a6"
DV.ANT = REC / "ORN149_definitivos_J_03dez"           # consolidação anterior (matriz J, formalizada no 22NOV_ao)
DV.LETRAS = DK / "letras_8x.npz"                       # chaves P O D R E
DV.OUT = REC / "podre_derivados_K3.2_03dez"
SIM = {"ORN149_main.png": DK / "SIMULACAO_pequeno_64x48_K3.2_nao_e_derivado.png",
       "A/CUT_ORN149.png": DK / "SIMULACAO_cutin_pegou_limpo_K3.2_nao_e_derivado.png"}


def main():
    DV.main()
    OUT = DV.OUT; res = json.loads((OUT / "medidas.json").read_text(encoding="utf-8")); cmp_ = {}
    for nome, s in SIM.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); d = np.abs(DV.pm(a) - DV.pm(b)).max(-1)
        cmp_[nome] = dict(simulacao=str(s.relative_to(REC)), px_diferentes=int((a != b).any(-1).sum()), dif_max_premult=round(float(d.max()), 1),
                          identico_em_pixels=bool((a == b).all()))
    res["comparacao_com_simulacoes_da_rodada_K3_2"] = cmp_
    res["matriz_md5"] = DV.MD5_MATRIZ
    p = OUT / "medidas.json"; p.chmod(0o644); p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); p.chmod(0o444)
    print(json.dumps(cmp_, ensure_ascii=False))


if __name__ == "__main__":
    main()
