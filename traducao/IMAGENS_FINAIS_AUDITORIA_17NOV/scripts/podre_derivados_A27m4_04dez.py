#!/usr/bin/env python3
"""ORN149 PODRE — derivados da MATRIZ A27m4 = A27m3 (A27m2 aprovada artisticamente pelo Mike em 04/12 + 5 px de canal corrigidos) com o
px (39,98) do canal D–R corrigido (autorizado pelo Mike em 04/12): ícone, pequeno 64×48, cut-in 128×128 (A e B). Matriz = podre_lettering_J_A27m4_04dez/A27m4/
ORN149_ornament_J_A27m4.png (sha256 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6, md5 cf1c4e668e03bc4a5ce8369c4915a6d1).
Nada formalizado; A27m4, pequeno e cut-in = CANDIDATOS (nenhuma aprovação registrada).

Pipeline IDÊNTICO ao de podre_derivados_F1_03dez.py / _J_03dez.py / _K3_2_03dez.py (o mesmo código: main, pequeno, cut_A, cut_B,
comparacao_AB reusados sem alteração); só mudam as constantes: matriz, máscaras das letras (A27m = A27m2 = A27m3 = A27m4), consolidação anterior
(J, a formalizada no 22NOV_ao) e pasta de saída.
  Ícone   = cópia byte a byte da matriz (sem regerar, reamostrar, requantizar nem filtrar).
  Pequeno = método aprovado (METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md §2): base dos Records + paleta EN + refino em luz linear só no
            miolo dos traços (cobertura ≥ LIMIAR_MIOLO); a redução linear integral NÃO é usada.
  Cut-in  = camada LIMPA do "Pegou!" (3ea7cb81…) recomposta sobre a matriz; A = sem alteração; B = só os 6 px de sombra no alfa
            experimental, mesma paleta de A.
Extra: comparação do pequeno e do cut-in A com as SIMULAÇÕES da A27m4 e com os derivados candidatos da A27m3 e da A27m2 (consolidações de 04/12).
Saída: candidatas/d2/records/podre_derivados_A27m4_04dez/   (não sobrescreve nada)
  build/venv/bin/python podre_derivados_A27m4_04dez.py"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_F1_03dez as DV  # noqa: E402

REC = DV.REC
DM3 = REC / "podre_lettering_J_A27m4_04dez/A27m4"
DV.MATRIZ = DM3 / "ORN149_ornament_J_A27m4.png"
DV.SHA_MATRIZ = "4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6"
DV.MD5_MATRIZ = "cf1c4e668e03bc4a5ce8369c4915a6d1"
DV.ANT = REC / "ORN149_definitivos_J_03dez"           # consolidação formalizada no 22NOV_ao (matriz J)
DV.LETRAS = REC / "podre_lettering_J_A27m_04dez/A27m/letras_8x.npz"   # máscaras 8× da A27m (= A27m2 = A27m3 = A27m4: retoques e correções de px)
DV.OUT = REC / "podre_derivados_A27m4_04dez"
K32 = REC / "ORN149_definitivos_A27m2_04dez"   # comparação com os derivados da A27m2
SIM = {"ORN149_main.png": DM3 / "SIMULACAO_pequeno_64x48_J_A27m4_nao_e_derivado.png",
       "A/CUT_ORN149.png": DM3 / "SIMULACAO_cutin_pegou_limpo_J_A27m4_nao_e_derivado.png"}
VS_K32 = {"ORN149_main.png": K32 / "ORN149_main.png", "A/CUT_ORN149.png": K32 / "CUT_ORN149.png", "B/CUT_ORN149.png": K32 / "alternativa_B/CUT_ORN149.png",
          "ORN149_ornament.png": K32 / "ORN149_ornament.png"}
M3C = REC / "ORN149_definitivos_A27m3_04dez"   # comparação com os derivados da A27m3
VS_M3 = {"ORN149_main.png": M3C / "ORN149_main.png", "A/CUT_ORN149.png": M3C / "CUT_ORN149.png", "B/CUT_ORN149.png": M3C / "alternativa_B/CUT_ORN149.png",
         "ORN149_ornament.png": M3C / "ORN149_ornament.png"}


def main():
    DV.main()
    OUT = DV.OUT; res = json.loads((OUT / "medidas.json").read_text(encoding="utf-8")); cmp_, k32 = {}, {}
    for nome, s in SIM.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); d = np.abs(DV.pm(a) - DV.pm(b)).max(-1)
        cmp_[nome] = dict(simulacao=str(s.relative_to(REC)), px_diferentes=int((a != b).any(-1).sum()), dif_max_premult=round(float(d.max()), 1),
                          identico_em_pixels=bool((a == b).all()), identico_byte_a_byte=(OUT / nome).read_bytes() == s.read_bytes())
    for nome, s in VS_K32.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); k32[nome] = dict(px_diferentes=int((a != b).any(-1).sum()))
    m3 = {}
    for nome, s in VS_M3.items():
        a, b = DV.ld(OUT / nome), DV.ld(s); d = (a != b).any(-1)
        m3[nome] = dict(px_diferentes=int(d.sum()), onde=np.argwhere(d).tolist())
    res["comparacao_com_simulacoes_da_A27m4"] = cmp_; res["comparacao_com_derivados_A27m2"] = k32; res["comparacao_com_derivados_A27m3"] = m3
    res["matriz_md5"] = DV.MD5_MATRIZ
    p = OUT / "medidas.json"; p.chmod(0o644); p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); p.chmod(0o444)
    print(json.dumps(dict(simulacoes=cmp_, A27m2=k32, A27m3=m3), ensure_ascii=False))


if __name__ == "__main__":
    main()
