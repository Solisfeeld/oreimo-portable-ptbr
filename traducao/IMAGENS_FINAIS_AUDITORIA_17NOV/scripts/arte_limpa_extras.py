#!/usr/bin/env python3
"""ARTE LIMPA dos Extras (20/11) — SEM preenchimento por aproximação, SEM faixa rosa e SEM texto (nada é composto por cima; as
candidatas finais NÃO são tocadas). D1 image_title/et_bg.gim.gz, D2 image_title/et_bg2.gim.gz.
Toda a faixa (linhas 161–173, da ponta esquerda à ponta direita, coração incluído) é retirada; cada pixel dela recebe:
  ORIGINAL (outra textura do jogo) — D1: a mesma ilustração (Meruru e varinha) aparece descoberta no D2 et_bg2, deslocada
      (−51, −15). Uma coluna é aceita só se a arte das linhas 135–157 for a mesma nas duas texturas (95 % dos pixels ≤ 24 níveis e nenhum > 64 — as paletas P8 diferem)
      e, pixel a pixel, se o pixel do D2 for compatível com o JP do D1 pela camada medida (|α·S + (1−α)·D2 − JP| ≤ 30) nas linhas em
      que o JP não tem letra — senão é recusado (o D2 tem outros elementos na frente). D2: nenhuma textura dos dois discos mostra
      essas linhas descobertas (busca local multiescala, normal e espelhada) → 0 px;
  MATEMÁTICO (aproximado, erro medido) — inversão da camada rosa A = (P − α·S)/(1 − α) onde o JP não tem letra/contorno nem borda
      opaca: linhas 161–162 e 173 em toda a faixa e linhas 164–172 depois do fim do texto JP (8 px de cada ponta arredondada ficam de fora); medido no D1 contra a arte verdadeira
      (D2): erro mediano 8–10 níveis, p90 28–37, máximo 67–146 — a camada deixa passar só 24 % da arte e o erro de quantização
      P8 é ampliado ~4×. Por isso esses pixels ficam numa versão SEPARADA (B2), nunca na versão só-original (B1);
  NÃO RECUPERADO — o resto (linhas 164–172 sob o texto JP, linha 163 = borda quase opaca, coração, pontas arredondadas): fica
      TRANSPARENTE (alfa 0) — não é preenchido.
Saídas (candidatas/_testes_ETBG/): d{1,2}_B1_arte_so_original.png, d{1,2}_B2_arte_com_matematica.png, d{1,2}_MAPA_origem.png,
  medidas_arte_limpa.json
  build/venv/bin/python arte_limpa_extras.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_testes_ETBG"
B = ROOT / "build/imagens"
D2JP = B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png"
ALVOS = [("1", "et_bg.gim.gz", B / "jp/image_title__image_title__et_bg.gim.gz.png"), ("2", "et_bg2.gim.gz", D2JP)]
S = np.array([251, 195, 220.]); ALFA = {161: .75, 162: .75}; ALFA.update({y: .76 for y in range(164, 174)})
DESL = (-51, -15)
CORES = {1: (150, 150, 150), 2: (0, 170, 0), 3: (0, 90, 255), 4: (230, 0, 0)}   # original JP / outra textura / matemático / não recuperado


def faixa_x(j):
    r = j[163, :480, :3].astype(int); m = np.abs(r - np.array([241, 158, 194])).max(-1) <= 14
    xs = np.where(m)[0]; return int(xs.min()), int(xs.max())


def fim_texto_jp(j, x0, x1):
    lum = j[164:173, x0:x1 + 1, :3].mean(-1); xs = np.where((lum < 140).any(0))[0]; return x0 + int(xs.max())


def main():
    SAI.mkdir(parents=True, exist_ok=True); med = {}
    d2 = np.array(Image.open(D2JP).convert("RGB")).astype(float)
    for d, nome, jp in ALVOS:
        j = np.array(Image.open(jp).convert("RGBA")).astype(float); jf = j[..., :3]
        fx0, fx1 = faixa_x(j); xt = fim_texto_jp(j, fx0 + 8, fx1)
        origem = np.ones(j.shape[:2], np.uint8)                     # 1 = JP original
        Y = list(range(161, 174))
        origem[161:174, fx0 - 2:fx1 + 3] = 4                           # toda a faixa (com as pontas arredondadas) começa como não recuperada
        B1 = j.copy(); B1[origem == 4] = 0
        mat = np.zeros_like(jf); tem_mat = np.zeros(j.shape[:2], bool)
        # matemático: linhas sem letra (161, 162, 173 em toda a faixa, exceto as pontas; 164–172 depois do texto JP)
        for y in Y:
            if y == 163:
                continue
            xa = fx0 + 8; xb = fx1 - 8                                  # pontas arredondadas: outra opacidade → fora
            if 164 <= y <= 172:
                xa = xt + 3
            if xa > xb:
                continue
            mat[y, xa:xb + 1] = (jf[y, xa:xb + 1] - ALFA[y] * S) / (1 - ALFA[y]); tem_mat[y, xa:xb + 1] = True
        # outra textura (só D1)
        de_d2 = np.zeros(j.shape[:2], bool)
        if d == "1":
            dx, dy = DESL
            for x in range(fx0 - 2, fx1 + 3):
                if not (0 <= x + dx < 480):
                    continue
                dc = np.abs(jf[135:158, x] - d2[135 + dy:158 + dy, x + dx]).max(-1)     # mesma arte acima da faixa (paletas P8 diferentes)
                if np.percentile(dc, 95) > 24 or dc.max() > 64:
                    continue
                for y in Y:
                    v = d2[y + dy, x + dx]
                    # compatível com o JP do D1 pela camada, onde dá para conferir (linhas sem letra e fora da borda opaca)
                    if y in ALFA and (y in (161, 162, 173) or x > xt + 2):
                        if np.abs(ALFA[y] * S + (1 - ALFA[y]) * v - jf[y, x]).max() > 30:
                            continue
                    de_d2[y, x] = True
        for y, x in zip(*np.where(de_d2)):
            B1[y, x, :3] = d2[y + DESL[1], x + DESL[0]]; B1[y, x, 3] = 255; origem[y, x] = 2
        B2 = B1.copy()
        sel = tem_mat & (origem == 4)
        B2[sel, :3] = np.clip(np.round(mat[sel]), 0, 255); B2[sel, 3] = 255
        origem_b2 = origem.copy(); origem_b2[sel] = 3
        cortados = int(((mat[sel] < 0) | (mat[sel] > 255)).any(-1).sum())
        mapa = np.full(j.shape[:2] + (3,), 255, np.uint8)
        cinza = (jf.mean(-1) * 0.35 + 255 * 0.65).astype(np.uint8)
        mapa[...] = cinza[..., None]
        for k, c in CORES.items():
            if k == 1:
                continue
            mapa[origem_b2 == k] = c
        for nm, arr in (("B1_arte_so_original", B1), ("B2_arte_com_matematica", B2)):
            Image.fromarray(np.clip(np.round(arr), 0, 255).astype(np.uint8), "RGBA").save(SAI / f"d{d}_{nm}.png")
        Image.fromarray(mapa).save(SAI / f"d{d}_MAPA_origem.png")
        regiao = np.zeros(j.shape[:2], bool); regiao[161:174, fx0 - 2:fx1 + 3] = True
        med[f"d{d}/{nome}"] = dict(faixa_x=[fx0, fx1], fim_texto_jp_x=xt, regiao_da_faixa_px=int(regiao.sum()),
                                   outra_textura_D2_px=int((origem == 2).sum()), matematico_aproximado_px=int(sel.sum()),
                                   matematico_cortados_fora_0_255=cortados, nao_recuperado_B1_px=int((origem == 4).sum()),
                                   nao_recuperado_B2_px=int((origem_b2 == 4).sum()))
        print(d, nome, json.dumps(med[f"d{d}/{nome}"], ensure_ascii=False))
    json.dump(med, open(SAI / "medidas_arte_limpa.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
