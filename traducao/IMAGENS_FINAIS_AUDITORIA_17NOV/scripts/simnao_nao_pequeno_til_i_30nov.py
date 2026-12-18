#!/usr/bin/env python3
"""NÃO pequeno (64×48) — til I (30/11, pedido do Mike), a partir da H (referência principal). Só reforço discreto da cobertura do branco nos pixels JÁ
existentes do til: núcleos +0,05; coluna do meio 0,55/0,40 → 0,65/0,50; pontas 0,10/0,15 → 0,15/0,20; coluna 26 em cima 0,15 → 0,22. Mesmos 10 pixels,
mesma largura, mesma posição; acima do ápice do Ã (coluna 24, linha 16) MANTIDO 0,10. Nada fora do til muda. Uso: simnao_nao_pequeno_til_i_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402

X0 = 23
H_ONDA = [(0.10, 0.75), (0.85, 0.10), (0.55, 0.40), (0.15, 0.85), (0.80, 0.15)]
I_ONDA = [(0.15, 0.80), (0.90, 0.10), (0.65, 0.50), (0.22, 0.90), (0.85, 0.20)]


def main():
    sai = Path(sys.argv[1]); Hm = np.array(Image.open(sai / "ORN101_main_NAO_H_til.png").convert("RGBA")); out = Hm.copy()
    for i, (a, b) in enumerate(I_ONDA):
        for y, c in ((15, a), (16, b)):
            out[y, X0 + i, :3] = np.clip(M.VERDE * (1 - c) + M.BRANCO * c + 0.5, 0, 255).astype(np.uint8)
    mud = (out != Hm).any(-1); zona = np.zeros(mud.shape, bool); zona[15:17, X0:X0 + 5] = True
    assert not (mud & ~zona).any() and (out[..., 3] == Hm[..., 3]).all() and len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
    q = sai / "ORN101_main_NAO_I_til.png"; assert not q.exists(), q; Image.fromarray(out, "RGBA").save(q); q.chmod(0o444)
    med = dict(base="H", pixels_alterados=int(mud.sum()), fora_do_til=0, alfa_inalterado=True, H=H_ONDA, I=I_ONDA,
               soma_por_coluna_H=[round(a + b, 2) for a, b in H_ONDA], soma_por_coluna_I=[round(a + b, 2) for a, b in I_ONDA],
               cores=int(len(np.unique(out.reshape(-1, 4), axis=0))))
    j = sai / "medidas_nao_I_til.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
