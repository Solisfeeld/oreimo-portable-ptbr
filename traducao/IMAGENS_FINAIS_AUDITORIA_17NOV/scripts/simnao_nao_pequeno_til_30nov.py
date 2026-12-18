#!/usr/bin/env python3
"""NÃO pequeno (image_main/ORN101.gim, 64×48) — proposta de til (30/11, pedido do Mike). Base: NÃO F pequeno (aprovado). Só o til muda.
O til atual era um bloco 6×2 (linhas 15–16, colunas 22–27) de intensidades misturadas, com a linha de baixo encostada no ápice do Ã (linha 17, coluna 24).
Novo til: onda desenhada pixel a pixel nas mesmas 2 linhas (acima da 15 a faixa é transparente), 5 px (colunas 22–26) centrada no ápice; padrão baixo → alto →
baixo → alto = a forma do til do Figma/128 nesta escala; o ponto baixo fica fora da coluna do ápice. Níveis de cobertura no padrão do NO/SIM V4 pequenos
(núcleo 0,8–0,9; bordas 0,1–0,5). Cor = mistura verde/branco da faixa; alfa da faixa inalterado. N, Ã, O e faixa: byte a byte.
Uso: simnao_nao_pequeno_til_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402

ZONA = (15, 17, 21, 29)                                  # linhas 15–16, colunas 21–28: só o til
TIL = {(15, 22): 0.10, (15, 23): 0.80, (15, 24): 0.50, (15, 25): 0.10, (15, 26): 0.80,
       (16, 22): 0.70, (16, 23): 0.30, (16, 24): 0.10, (16, 25): 0.85, (16, 26): 0.30}


def main():
    sai = Path(sys.argv[1]); F = np.array(Image.open(sai / "ORN101_main_NAO_F.png").convert("RGBA"))
    y0, y1, x0, x1 = ZONA; out = F.copy()
    out[y0:y1, x0:x1, :3] = M.VERDE.astype(np.uint8)        # limpa o til antigo (a zona só tem o til: o Ã começa na linha 17)
    for (y, x), c in TIL.items():
        out[y, x, :3] = np.clip(M.VERDE * (1 - c) + M.BRANCO * c + 0.5, 0, 255).astype(np.uint8)
    mud = (out != F).any(-1); fora = mud.copy(); fora[y0:y1, x0:x1] = False
    assert not fora.any() and (out[..., 3] == F[..., 3]).all() and len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
    q = sai / "ORN101_main_NAO_G_til.png"; assert not q.exists(), q; Image.fromarray(out, "RGBA").save(q); q.chmod(0o444)
    m = sai / "mapa_G_til_main.npy"; assert not m.exists(); np.save(m, mud); m.chmod(0o444)
    med = dict(pixels_alterados=[[int(x), int(y)] for y, x in zip(*np.where(mud))], n=int(mud.sum()), fora_da_zona_do_til=0, alfa_inalterado=True,
               cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), cobertura_til={f"{x},{y}": c for (y, x), c in TIL.items()})
    j = sai / "medidas_nao_G_til.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
