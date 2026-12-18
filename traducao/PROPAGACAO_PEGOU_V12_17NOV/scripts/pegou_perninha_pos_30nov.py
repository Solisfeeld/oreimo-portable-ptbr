#!/usr/bin/env python3
"""Perninha do "e" (30/11): imagem = POLIDA do lote (final_b) com SÓ os pixels da perninha trocados (máscara 'plano' da polida_e menos a da
polida: furo de 1 px × 4 linhas + borda branca à direita). Cor de cada pixel = a do compositor (pré-paleta da polida_e), na cor mais próxima da
paleta da polida (+ vagas livres, maior erro primeiro). Nada mais muda (conferido).
Uso: pegou_perninha_pos_30nov.py DIR_POLIDA_E DIR_LOTE_POLIDA DISCO K[,K…]  → DIR_POLIDA_E/final_e/D{n}/CUT_ORNk.png (0444) + medidas."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402


def main():
    E, LOTE, d, ks = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], [int(v) for v in sys.argv[4].split(",")]
    out = E / "final_e" / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        base = np.array(Image.open(LOTE / "final_b" / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
        pq = np.array(Image.open(E / f"camadas_d{d}" / f"pre_quant_{k}.png").convert("RGBA")).astype(int)
        ze = np.load(E / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); zp = np.load(LOTE / f"camadas_d{d}" / f"camadas_polidas_{k}.npz")
        assert (ze["letra"] == zp["letra"]).all(), "a letra não pode mudar"
        perna = ze["plano"] & ~zp["plano"]; mud_cf = ze["forma"] != zp["forma"]
        assert not (mud_cf & ~perna).any() and perna.sum() == 8, (k, int(perna.sum()))
        fixas = np.unique(base[~perna].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        alvo = pq[perna].astype(float); PA = Q.pm(alvo); pal = fixas.astype(float)
        dist = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).min(1); extras = []
        for _ in range(max(vagas, 0)):
            i = int(np.argmax(dist))
            if dist[i] < 1: break
            extras.append(alvo[i]); dist = np.minimum(dist, np.sqrt(((PA - Q.pm(alvo[i][None])) ** 2).sum(-1)))
        pal = np.unique(np.vstack([pal, np.round(np.array(extras))]) if extras else pal, axis=0).astype(int)
        idx = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).argmin(1)
        nova = base.copy(); nova[perna] = pal[idx]
        err = np.abs(Q.pm(nova[perna]) - Q.pm(pq[perna])).max(-1)
        mud = (nova != base).any(-1); assert not (mud & ~perna).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        med[k] = dict(px_perninha=int(perna.sum()), px_mudados=int(mud.sum()), px_mudados_fora_da_perninha=0, erro_paleta_max=round(float(err.max()), 1),
                      cores=int(len(np.unique(nova.reshape(-1, 4), axis=0))), furo=[nova[y, x].tolist() for y, x in np.argwhere(perna & (ze["forma"] == 0))])
        print(k, json.dumps(med[k], ensure_ascii=False))
    j = E / "final_e" / f"medidas_perninha_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
