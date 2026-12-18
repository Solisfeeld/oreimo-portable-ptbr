#!/usr/bin/env python3
"""ORN149 PODRE — derivados da MATRIZ A27m2, aprovada definitivamente pelo Mike em 04/12 como matriz artística final (substitui a J e a
K3.2): ícone, pequeno 64×48, cut-in 128×128 (A e B). Matriz = podre_lettering_J_A27m2_04dez/A27m2/ORN149_ornament_J_A27m2.png
(sha256 cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca, md5 af4c623f9fef0055314d02c35f377d48).
Nada formalizado; pequeno e cut-in = derivados CANDIDATOS (nenhuma aprovação deles registrada).

Pipeline IDÊNTICO ao de podre_derivados_F1_03dez.py / _J_03dez.py / _K3_2_03dez.py (o mesmo código: main, pequeno, cut_A, cut_B,
comparacao_AB reusados sem alteração); só mudam as constantes: matriz, máscaras das letras (A27m = A27m2), consolidação anterior
(J, a formalizada no 22NOV_ao) e pasta de saída.
  Ícone   = cópia byte a byte da matriz (sem regerar, reamostrar, requantizar nem filtrar).
  Pequeno = método aprovado (METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md §2): base dos Records + paleta EN + refino em luz linear só no
            miolo dos traços (cobertura ≥ LIMIAR_MIOLO); a redução linear integral NÃO é usada.
  Cut-in  = camada LIMPA do "Pegou!" (3ea7cb81…) recomposta sobre a matriz; A = sem alteração; B = só os 6 px de sombra no alfa
            experimental, mesma paleta de A.
Extra: comparação do pequeno e do cut-in A com as SIMULAÇÕES da A27m2 (rodada de 04/12) e com os derivados candidatos da K3.2.
Saída: candidatas/d2/records/podre_derivados_A27m2_04dez/   (não sobrescreve nada)
  build/venv/bin/python podre_derivados_A27m2_04dez.py"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_F1_03dez as DV  # noqa: E402

REC = DV.REC
DM2 = REC / "podre_lettering_J_A27m2_04dez/A27m2"
DV.MATRIZ = DM2 / "ORN149_ornament_J_A27m2.png"
DV.SHA_MATRIZ = "cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca"
DV.MD5_MATRIZ = "af4c623f9fef0055314d02c35f377d48"
DV.ANT = REC / "ORN149_definitivos_J_03dez"           # consolidação formalizada no 22NOV_ao (matriz J)
DV.LETRAS = REC / "podre_lettering_J_A27m_04dez/A27m/letras_8x.npz"   # máscaras 8× da A27m (= A27m2: os retoques do Mike são de px)
DV.OUT = REC / "podre_derivados_A27m2_04dez"
K32 = REC / "ORN149_definitivos_K3.2_03dez"
SIM = {"ORN149_main.png": DM2 / "SIMULACAO_pequeno_64x48_J_A27m2_nao_e_derivado.png",
       "A/CUT_ORN149.png": DM2 / "SIMULACAO_cutin_pegou_limpo_J_A27m2_nao_e_derivado.png"}
VS_K32 = {"ORN149_main.png": K32 / "ORN149_main.png", "A/CUT_ORN149.png": K32 / "CUT_ORN149.png", "B/CUT_ORN149.png": K32 / "alternativa_B/CUT_ORN149.png",
          "ORN149_ornament.png": K32 / "ORN149_ornament.png"}


def main():
    DV.main()
    OUT = DV.OUT; res = json.loads((OUT / "medidas.json").read_text(encoding="utf-8")); cmp_, k32 = {}, {}
    for nome, s in SIM.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); d = np.abs(DV.pm(a) - DV.pm(b)).max(-1)
        cmp_[nome] = dict(simulacao=str(s.relative_to(REC)), px_diferentes=int((a != b).any(-1).sum()), dif_max_premult=round(float(d.max()), 1),
                          identico_em_pixels=bool((a == b).all()), identico_byte_a_byte=(OUT / nome).read_bytes() == s.read_bytes())
    for nome, s in VS_K32.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); k32[nome] = dict(px_diferentes=int((a != b).any(-1).sum()))
    res["comparacao_com_simulacoes_da_A27m2"] = cmp_; res["comparacao_com_derivados_K3_2"] = k32
    res["matriz_md5"] = DV.MD5_MATRIZ
    p = OUT / "medidas.json"; p.chmod(0o644); p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); p.chmod(0o444)
    print(json.dumps(dict(simulacoes=cmp_, K32=k32), ensure_ascii=False))


if __name__ == "__main__":
    main()
