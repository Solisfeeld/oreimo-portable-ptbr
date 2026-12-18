#!/usr/bin/env python3
"""SIM (30/11, complemento do Mike): sobre a versão ESCOLHIDA (v3, I −2 px, centralizada +2/−1), corrige SÓ a perna direita do M, que estava
fechada (inclinação +0,145: a base do M, 14,5 px, mais estreita que o topo, 15,0). Nova inclinação = a da perna direita do M do Figma, medida na
captura (ajuste do esqueleto: −0,061, levemente para fora): topo da perna, V e perna esquerda no lugar; o pé desliza para fora (+3,7 px) e sobe
1 px AO LONGO da própria perna (termina 1,5 px acima do pé esquerdo — base subindo como na escrita do EN), para manter a margem do EN até a borda
de baixo da faixa (que ali sobe). Base do M 14,5 → 18,2 px. S, I (−2 px, centralizado pela aproximação mais próxima: 9,66/9,66 px) e posição da
palavra (+2, −1) = os da versão escolhida. Pequeno 64×48 = redução 0,375 (records_pequenos.pequeno, base EN).
Uso: simnao_sim_m_perna_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402
import records_pequenos as RP  # noqa: E402

K_FIGMA = -0.061; SOBE = 1.0; DX, DY = 2, -1


def main():
    sai = Path(sys.argv[1])
    S2, I2, M2 = M._sim_v2_letras(); bl, tl, vv, tr, br = M2[0]
    _, g3 = M.sim_v3(2.0); dxI = g3["dx_I"]
    (xt, yt), (xb, yb) = I2[0]; L = np.hypot(xb - xt, yb - yt); f = 2.0 / L; I3 = [[(xt + f * (xb - xt), yt + f * (yb - yt)), (xb, yb)]]
    Iq = M.encaixar(M.mover(I3, dxI, 0), M.caixa(I3)[0] + dxI)
    y = br[1] - SOBE; br2 = (tr[0] - K_FIGMA * (y - tr[1]), y); M4 = [[bl, tl, vv, tr, br2]]
    vaos = M.vaos_min_geom(S2, Iq, M4)
    cov = np.maximum(np.maximum(M.desenhar(S2), M.desenhar(Iq)), M.desenhar(M4))
    c2 = np.roll(np.roll(cov, DY, 0), DX, 1)
    out_cheia, m = M.compor_v3(100, c2)
    ant = np.array(Image.open(sai / "ORN100_ornament_SIM_v3_I-2px_centrado.png").convert("RGBA")).astype(int)
    perna_ant = np.roll(np.roll(M.desenhar([[tr, br]]), DY, 0), DX, 1) > 0.002; perna_nova = np.roll(np.roll(M.desenhar([[tr, br2]]), DY, 0), DX, 1) > 0.002
    zona = ndi.binary_dilation(perna_ant | perna_nova, iterations=1)
    out = ant.copy(); out[zona] = out_cheia.astype(int)[zona]; out = out.astype(np.uint8)   # SÓ a zona da perna; o resto = a versão escolhida, byte a byte
    mud = (ant != out.astype(int)).any(-1); fora = mud & ~zona
    assert not fora.any(), f"mudou fora da perna direita do M: {int(fora.sum())} px"
    m["cores"] = int(len(np.unique(out.reshape(-1, 4), axis=0))); assert m["cores"] <= 256; m["alfa_igual_EN"] = bool((out[..., 3] == np.array(Image.open(M.B / "en/image_ornament__ORN100.gim.png").convert("RGBA"))[..., 3]).all())
    en = np.array(Image.open(M.B / "en/image_ornament__ORN100.gim.png").convert("RGBA")); dist = ndi.distance_transform_edt(en[..., 3] >= 128)
    ys, xs = np.where(c2 > 0.5)
    med = dict(perna_dir_inclinacao=dict(antes=round((tr[0] - br[0]) / (br[1] - tr[1]), 3), depois=K_FIGMA, figma=K_FIGMA),
               pe_direito=dict(antes=[round(br[0], 2), round(br[1], 2)], depois=[round(br2[0], 2), round(br2[1], 2)]),
               base_M=dict(antes=round(br[0] - bl[0], 2), depois=round(br2[0] - bl[0], 2), topo=round(tr[0] - tl[0], 2)),
               vaos_min_SI_IM=vaos, deslocamento=[DX, DY], centro_caixa=[(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2], centro_YES=[58.0, 61.5],
               margem_min_claro=round(float(dist[c2 > 0.05].min()), 2), margem_min_cheio=round(float(dist[c2 > 0.5].min()), 2),
               px_mudados_vs_escolhida=int(mud.sum()), px_fora_da_perna=0, grande=m)
    p = sai / "ORN100_ornament_SIM_v4_M_perna.png"; assert not p.exists(), p; Image.fromarray(out, "RGBA").save(p)
    b128 = Image.open(M.B / "en/image_ornament__ORN100.gim.png").convert("RGBA"); bpq = Image.open(M.B / "en/image_main__ORN100.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(b128, bpq, Image.fromarray(out, "RGBA")), bpq)
    pp = sai / "ORN100_main_SIM_v4_M_perna.png"; assert not pp.exists(), pp; pq.save(pp)
    for q in (p, pp): q.chmod(0o444)
    j = sai / "medidas_sim_v4_M_perna.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=float)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
