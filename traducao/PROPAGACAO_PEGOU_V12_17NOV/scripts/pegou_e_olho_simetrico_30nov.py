#!/usr/bin/env python3
"""Olho do 'e' — simetria do topo do miolo (30/11, pedido do Mike): o pixel BRANCO imediatamente à esquerda do pixel cinza superior do miolo
recebe exatamente o RGBA desse pixel cinza (mesmo tom e alfa). Só esse pixel muda; base = e_largo_30nov/u_miolo/e_olho/final.
Pixel cinza superior = o retocado (pegou_e_olho_30nov) de menor linha; o da esquerda tem de ser contorno branco (letra 0) e não retocado.
Uso: pegou_e_olho_simetrico_30nov.py DIR_E_OLHO DIR_GEOM DISCO K[,K…] → DIR_E_OLHO/simetrico/final/D{n}/CUT_ORNk.png (0444) + medidas."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image


def main():
    EO, GEO, d, ks = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], [int(v) for v in sys.argv[4].split(",")]
    out = EO / "simetrico" / "final" / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    m_ant = json.loads((EO / "final" / f"medidas_d{d}.json").read_text())
    for k in ks:
        base = np.array(Image.open(EO / "final" / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA"))
        cl = np.load(GEO / f"camadas_d{d}" / f"camadas_polidas_{k}.npz")["letra"]
        pts = [tuple(p) for p in m_ant[str(k)]["pixels"]]; ytop = min(p[0] for p in pts)
        topo = [p for p in pts if p[0] == ytop]; assert len(topo) == 1, topo
        y, x = topo[0]; alvo = (y, x - 1)
        assert alvo not in pts and cl[alvo] <= 0.005 and base[alvo][:3].min() >= 230, ("pixel à esquerda inesperado", base[alvo], cl[alvo])
        nova = base.copy(); nova[alvo] = base[y, x]
        assert ((nova != base).any(-1)).sum() == 1 and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova, "RGBA").save(arq); arq.chmod(0o444)
        med[k] = dict(pixel_cinza_superior=[y, x], pixel_alterado=list(alvo), antes=base[alvo].tolist(), depois=nova[alvo].tolist(), px_mudados=1)
        print(k, med[k])
    j = EO / "simetrico" / "final" / f"medidas_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=int))


if __name__ == "__main__":
    main()
