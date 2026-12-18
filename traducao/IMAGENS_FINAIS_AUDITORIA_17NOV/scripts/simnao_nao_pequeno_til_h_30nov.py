#!/usr/bin/env python3
"""NÃO pequeno (64×48) — til H (30/11, pedido do Mike), a partir da G. Só o til:
* deslocado 1 px para a direita (colunas 22–26 → 23–27; mesmas linhas 15–16);
* onda refinada: cada coluna com ~0,95–1,05 de branco no total (na G a coluna do meio tinha só 0,6 → onda 'quebrada'), transição distribuída entre as
  duas linhas; acima do ápice do Ã (coluna 24) a linha de baixo fica em 0,10 (separação preservada);
* fundo da posição anterior restaurado ao verde da faixa (zona linhas 15–16, colunas 21–28 limpa antes de desenhar); alfa inalterado.
Nada fora da zona do til muda (conferido contra a G). Uso: simnao_nao_pequeno_til_h_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402

ZONA = (15, 17, 21, 29)
X0 = 23
ONDA = [(0.10, 0.75), (0.85, 0.10), (0.55, 0.40), (0.15, 0.85), (0.80, 0.15)]   # (linha 15, linha 16) por coluna


def main():
    sai = Path(sys.argv[1]); G = np.array(Image.open(sai / "ORN101_main_NAO_G_til.png").convert("RGBA"))
    y0, y1, x0, x1 = ZONA; out = G.copy(); out[y0:y1, x0:x1, :3] = M.VERDE.astype(np.uint8)
    til = {}
    for i, (a, b) in enumerate(ONDA):
        for y, c in ((15, a), (16, b)):
            til[(y, X0 + i)] = c
            out[y, X0 + i, :3] = np.clip(M.VERDE * (1 - c) + M.BRANCO * c + 0.5, 0, 255).astype(np.uint8)
    mud = (out != G).any(-1); fora = mud.copy(); fora[y0:y1, x0:x1] = False
    assert not fora.any() and (out[..., 3] == G[..., 3]).all() and len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
    F = np.array(Image.open(sai / "ORN101_main_NAO_F.png").convert("RGBA")); fz = (out != F).any(-1); fz2 = fz.copy(); fz2[y0:y1, x0:x1] = False
    assert not fz2.any()
    q = sai / "ORN101_main_NAO_H_til.png"; assert not q.exists(), q; Image.fromarray(out, "RGBA").save(q); q.chmod(0o444)
    m = sai / "mapa_H_til_main.npy"; assert not m.exists(); np.save(m, mud); m.chmod(0o444)
    med = dict(base="G", deslocamento_px=1, colunas=[X0, X0 + len(ONDA) - 1], pixels_alterados_vs_G=int(mud.sum()), pixels_alterados_vs_F=int(fz.sum()),
               fora_da_zona_do_til=0, alfa_inalterado=True, cores=int(len(np.unique(out.reshape(-1, 4), axis=0))),
               cobertura_til={f"{x},{y}": c for (y, x), c in til.items()}, soma_por_coluna=[round(a + b, 2) for a, b in ONDA])
    j = sai / "medidas_nao_H_til.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
