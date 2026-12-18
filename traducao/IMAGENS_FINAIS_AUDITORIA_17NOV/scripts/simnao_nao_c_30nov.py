#!/usr/bin/env python3
"""NÃO — candidata C (30/11, pedido do Mike), a partir da versão B (bloco no centro do NO):
1) Ã 1 px mais baixo no 128: escala UNIFORME do A (fator (h−1)/h, h = 23,2 px de esqueleto) ancorada no meio da altura (desce o ápice 0,5 e sobe os pés 0,5 —
   o único âncora que melhora as duas margens), x no centro dos pés; traço, inclinação e proporção preservados; o til acompanha o ápice (mesmo desenho e traço).
2) Resíduos: pixels claros que sobraram das letras do EN ('NO') onde o lettering novo não tem cobertura → voltam ao verde da faixa (alfa original).
   Critério: cobertura do EN > 0,1 (128: cobertura bruta, sem filtro de componentes) ∧ cobertura nova < 0,02 (64×48: < 0,05) ∧ pixel ainda claro (> 0,08).
   O antisserrilhado das letras novas não entra (tem cobertura nova).
N, O e todo o resto: byte a byte iguais à B (só são recompostos os pixels cuja cobertura muda com o Ã/til). 64×48 = redução 0,375 do 128 (records_pequenos) +
a mesma limpeza de resíduos. Uso: simnao_nao_c_30nov.py SAIDA_DIR"""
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
    sai = Path(sys.argv[1]); p = list(M.FIGMA_NAO)
    sh = lambda pts: [(x + DX, y + DY) for x, y in pts]
    t = np.linspace(0, 2 * np.pi, 96); ca, sa = np.cos(p[30]), np.sin(p[30])
    N = [sh([(p[0], p[1]), (p[2], p[3]), (p[4], p[5]), (p[6], p[7])])]
    O = [sh([(p[26] + p[28] * np.cos(q) * ca - p[29] * np.sin(q) * sa, p[27] + p[28] * np.cos(q) * sa + p[29] * np.sin(q) * ca) for q in t])]
    A = [sh([(p[8], p[9]), (p[10], p[11]), (p[12], p[13])]), sh([(p[14], p[15]), (p[16], p[17])])]
    T = sh(M.bez((p[18], p[19]), (p[20], p[21]), (p[22], p[23]), (p[24], p[25]), 32))
    yb = max(A[0][0][1], A[0][2][1]); ya = A[0][1][1]; h = yb - ya; k = (h - 1) / h; xc = (A[0][0][0] + A[0][2][0]) / 2; ay = (ya + yb) / 2
    f = lambda q: (xc + k * (q[0] - xc), ay + k * (q[1] - ay))
    A2 = [[f(q) for q in pl] for pl in A]; d_ap = (A2[0][1][0] - A[0][1][0], A2[0][1][1] - A[0][1][1]); T2 = [(x + d_ap[0], y + d_ap[1]) for x, y in T]
    cNO = M.desenhar(N + O, p[31])
    velho = np.maximum(np.maximum(cNO, M.desenhar(A, p[31])), M.desenhar([T], p[32]))
    novo = np.maximum(np.maximum(cNO, M.desenhar(A2, p[31])), M.desenhar([T2], p[32]))
    Bimg = np.array(Image.open(sai / "ORN101_ornament_NAO_B_centro_NO.png").convert("RGBA"))
    cheia, m = M.compor_v3(101, novo)
    muda = np.abs(novo - velho) > 1e-3
    out = Bimg.copy(); out[muda] = cheia[muda]
    # resíduos do EN no 128
    en = np.array(Image.open(M.B / "en/image_ornament__ORN101.gim.png").convert("RGBA")).astype(int)
    c_en = np.clip((en[..., 2] - 86) / (253 - 86), 0, 1) * (en[..., 3] >= 128)
    co = np.clip((out[..., 2].astype(int) - 86) / (253 - 86), 0, 1) * (out[..., 3] >= 128)
    res128 = (c_en > 0.1) & (novo < 0.02) & (co > 0.08)
    out[res128, :3] = M.VERDE.astype(np.uint8)
    assert len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
    nN_O = (cNO > 0.002) & ~muda & ~res128; assert (out[nN_O] == Bimg[nN_O]).all()
    # pequeno + resíduos
    b128 = Image.open(M.B / "en/image_ornament__ORN101.gim.png").convert("RGBA"); bpq = Image.open(M.B / "en/image_main__ORN101.gim.png").convert("RGBA")
    pq = np.array(RP.na_paleta(RP.pequeno(b128, bpq, Image.fromarray(out, "RGBA")), bpq))
    enp = np.array(bpq).astype(int); cenp = np.clip((enp[..., 2] - 86) / (253 - 86), 0, 1) * (enp[..., 3] >= 200)
    r = np.array(Image.fromarray((novo * 255).astype(np.uint8)).resize((48, 48), Image.LANCZOS), float) / 255; cn = np.zeros((48, 64)); cn[:, :48] = r
    cs = np.clip((pq[..., 2].astype(int) - 86) / (253 - 86), 0, 1) * (pq[..., 3] >= 200)
    res64 = (cenp > 0.1) & (cn < 0.05) & (cs > 0.08)
    pq[res64, :3] = M.VERDE.astype(np.uint8)
    dist = ndi.distance_transform_edt(en[..., 3] >= 128)
    cA2 = M.desenhar(A2, p[31]); cT2 = M.desenhar([T2], p[32]); dA = ndi.distance_transform_edt(~(cA2 > 0.5))
    med = dict(A_altura_esqueleto=[round(h, 2), round(h - 1, 2)], fator=round(k, 4), ancora="meio da altura", til_deslocado=[round(v, 2) for v in d_ap],
               til_ate_transparente=dict(B=1.0, C=round(float(dist[cT2 > 0.05].min()), 2)),
               A_px_abaixo_da_margem_EN=dict(B=5, C=int((((cA2 > 0.05) & (dist < 2)) | ((cA2 > 0.5) & (dist < 3))).sum())),
               vao_til_A=round(float(dA[cT2 > 0.5].min()) - 1, 2), px_recompostos_A_til=int(muda.sum()),
               residuos_removidos_128=[[int(x), int(y)] for y, x in zip(*np.where(res128))], residuos_removidos_64=[[int(x), int(y)] for y, x in zip(*np.where(res64))],
               N_O_identicos_a_B=True, cores_128=int(len(np.unique(out.reshape(-1, 4), axis=0))), cores_64=int(len(np.unique(pq.reshape(-1, 4), axis=0))))
    for nome, im in (("ornament", out), ("main", pq)):
        q = sai / f"ORN101_{nome}_NAO_C.png"; assert not q.exists(), q; Image.fromarray(im.astype(np.uint8), "RGBA").save(q); q.chmod(0o444)
    j = sai / "medidas_nao_C.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=float)); j.chmod(0o444)
    np.save(sai / "residuos_C_128.npy", res128); np.save(sai / "residuos_C_64.npy", res64); np.save(sai / "mudanca_A_til_C_128.npy", muda)
    print(json.dumps(med, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
