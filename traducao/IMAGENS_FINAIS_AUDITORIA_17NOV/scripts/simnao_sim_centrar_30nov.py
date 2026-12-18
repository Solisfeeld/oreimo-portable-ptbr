#!/usr/bin/env python3
"""SIM escolhido pelo Mike (30/11): v3 com o I −2 px. Só a CENTRALIZAÇÃO da palavra inteira sobre a faixa, tomando o YES como referência:
deslocamento INTEIRO (+2, −1) do bloco das três letras (pixels das letras no 128 idênticos, só transladados; desenho, alturas e espaçamento
inalterados). Centro da caixa: atual 55,0 × 62,0 → 57,0 × 61,0 (YES 58,0 × 61,5); margem mínima até a borda da faixa 2,8 / 3,6 px (regra do EN:
≥ 2 / ≥ 3). (+3, −2) centraria 100 % mas encostaria no limite da margem e subiria a palavra 1,5 px além do YES → não usado.
Pequeno 64×48 = redução 0,375 (records_pequenos.pequeno, base EN), como antes. Uso: simnao_sim_centrar_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402
import records_pequenos as RP  # noqa: E402

DX, DY = 2, -1


def main():
    sai = Path(sys.argv[1]); cov, geo = M.sim_v3(2.0)
    c2 = np.roll(np.roll(cov, DY, 0), DX, 1); assert c2[:abs(DY) + 1].max() == 0 and c2[:, :DX + 1].max() == 0
    out, m = M.compor_v3(100, c2)
    ant = np.array(Image.open(sai / "ORN100_ornament_SIM_v3_I-2px.png").convert("RGBA")).astype(int)
    letras_ant = cov > 0.002; letras_nov = c2 > 0.002
    assert (np.roll(np.roll(ant, DY, 0), DX, 1)[letras_nov] == out.astype(int)[letras_nov]).all(), "pixels das letras mudaram"
    en = np.array(Image.open(M.B / "en/image_ornament__ORN100.gim.png").convert("RGBA")); dist = ndi.distance_transform_edt(en[..., 3] >= 128)
    ys, xs = np.where(c2 > 0.5)
    med = dict(deslocamento=[DX, DY], centro_caixa=[(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2], centro_caixa_YES=[58.0, 61.5],
               margem_min_claro=round(float(dist[c2 > 0.05].min()), 2), margem_min_cheio=round(float(dist[c2 > 0.5].min()), 2), grande=m,
               letras_identicas_transladadas=True)
    p = sai / "ORN100_ornament_SIM_v3_I-2px_centrado.png"; assert not p.exists(), p; Image.fromarray(out, "RGBA").save(p)
    b128 = Image.open(M.B / "en/image_ornament__ORN100.gim.png").convert("RGBA"); bpq = Image.open(M.B / "en/image_main__ORN100.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(b128, bpq, Image.fromarray(out, "RGBA")), bpq)
    pp = sai / "ORN100_main_SIM_v3_I-2px_centrado.png"; assert not pp.exists(), pp; pq.save(pp)
    for q in (p, pp): q.chmod(0o444)
    j = sai / "medidas_sim_centrado.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=float)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
