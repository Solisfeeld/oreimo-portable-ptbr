#!/usr/bin/env python3
"""NÃO — versão B (30/11, pedido do Mike): = a candidata A (desenho do Figma, ORN101_*_NAO_figma.png) com o BLOCO inteiro do lettering deslocado para o
centro do NO original (63,0 × 59,0). Deslocamento inteiro (−3, +2) → centro 62,5 × 58,5 (A: 65,5 × 56,5); glifos, til, proporções, espaçamento e traço
idênticos (só transladados; onde o til estava sobre a borda semitransparente da faixa, a mistura agora é com o verde opaco).
Uso: simnao_nao_b_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402
import records_pequenos as RP  # noqa: E402

DX, DY = -3, 2


def main():
    sai = Path(sys.argv[1]); cov, _ = M.nao_figma(); p = M.FIGMA_NAO
    til = M.desenhar([M.bez((p[18], p[19]), (p[20], p[21]), (p[22], p[23]), (p[24], p[25]), 32)], p[32])
    cB = np.roll(np.roll(cov, DY, 0), DX, 1); tB = np.roll(np.roll(til, DY, 0), DX, 1)
    assert cov[:, :abs(DX) + 1].max() == 0 and cov[-DY - 1:].max() == 0
    outB, m = M.compor_v3(101, cB)
    en = np.array(Image.open(M.B / "en/image_ornament__ORN101.gim.png").convert("RGBA")); a = en[..., 3]
    A = np.array(Image.open(sai / "ORN101_ornament_NAO_figma.png").convert("RGBA"))
    As = np.roll(np.roll(A, DY, 0), DX, 1); aS = np.roll(np.roll(a, DY, 0), DX, 1)
    letra = cB > 0.002; mesma = letra & (a == 255) & (aS == 255)        # pixels de letra sobre faixa opaca nas duas posições
    outB[mesma] = As[mesma]                                                # cores EXATAS da A (só transladadas)
    assert len(np.unique(outB.reshape(-1, 4), axis=0)) <= 256
    d128 = ndi.distance_transform_edt(a >= 128); resto = cB * (tB < 0.002)
    ys, xs = np.where(cB > 0.5)
    med = dict(deslocamento=[DX, DY], centro=[(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2], centro_A=[65.5, 56.5], centro_NO=[63.0, 59.0],
               til=dict(dist_min_ate_transparente=dict(A=0.0, B=round(float(d128[tB > 0.05].min()), 2)),
                        cobertura_sobre_borda_semitransparente=dict(A=17.08, B=round(float((tB * (a < 250)).sum()), 2))),
               base_N_A_O=dict(px_abaixo_da_margem_do_EN=dict(A=0, B=int((((resto > 0.05) & (d128 < 2)) | ((resto > 0.5) & (d128 < 3))).sum())),
                               margem_min_claro_cheio=dict(A=[2.0, 3.0], B=[round(float(d128[resto > 0.05].min()), 2), round(float(d128[resto > 0.5].min()), 2)]),
                               onde="pé direito do A e base do O"),
               px_letra_copiados_da_A=int(mesma.sum()), px_letra_recompostos=int((letra & ~mesma).sum()), cores=int(len(np.unique(outB.reshape(-1, 4), axis=0))))
    pB = sai / "ORN101_ornament_NAO_B_centro_NO.png"; assert not pB.exists(), pB; Image.fromarray(outB, "RGBA").save(pB)
    b128 = Image.open(M.B / "en/image_ornament__ORN101.gim.png").convert("RGBA"); bpq = Image.open(M.B / "en/image_main__ORN101.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(b128, bpq, Image.fromarray(outB, "RGBA")), bpq)
    pp = sai / "ORN101_main_NAO_B_centro_NO.png"; assert not pp.exists(), pp; pq.save(pp)
    for q in (pB, pp): q.chmod(0o444)
    j = sai / "medidas_nao_B.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=float)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
