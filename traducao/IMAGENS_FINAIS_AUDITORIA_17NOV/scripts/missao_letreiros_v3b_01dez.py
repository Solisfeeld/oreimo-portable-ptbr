#!/usr/bin/env python3
"""Letreiros de missão D1 — v3b (01/12): v3 com o acabamento do brilho junto das bordas de cima e de baixo corrigido. CANDIDATAS; nada
formalizado; v3 preservada.
Verificação: o brilho do JP também chega às bordas (o corte existe no original), mas lá ele chega FRACO — nas 8 linhas de cada borda o JP
tem um envelope de alfa (maior valor por linha entre os 4 letreiros JP: em cima 16/46/76/103/134/172/198/255, embaixo 34/69/99/134/181/196/
254/255 da borda para dentro). Na v3 o brilho chega mais forte (ex.: "Cumprida!" 105 na 2ª linha, 104 na penúltima) → excesso da PT.
Correção (só acabamento do brilho): nos pixels de BRILHO dessas 8 linhas, alfa = mín(alfa, envelope do JP na mesma linha); cor intacta;
pixels das letras (núcleo branco e seu antisserrilhado) intocados; depois a paleta do JP (na_paleta_jp), como no gerador. Tipografia,
proporções, "Missão", "!", posição e desenho das palavras: idênticos à v3.
Saída: candidatas/missao_01dez_v3b/d1/<rec>.png + medidas.json (0444). Recusa sobrescrever.
  build/venv/bin/python missao_letreiros_v3b_01dez.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402

V3 = M.IF / "candidatas/missao_01dez_v3/d1"; OUT = M.IF / "candidatas/missao_01dez_v3b"
FAIXA = 8


def envelopes():
    js = [np.array(M.it.jp(rec + ".gim"))[..., 3].astype(int) for rec, _ in M.RECS]
    topo = [max(int(j[r].max()) for j in js) for r in range(FAIXA)]
    base = [max(int(j[-1 - k].max()) for j in js) for k in range(FAIXA)]
    return topo, base


def main():
    assert not OUT.exists(), OUT
    topo, base = envelopes(); (OUT / "d1").mkdir(parents=True)
    med = dict(envelope_topo=topo, envelope_base=base)
    for rec, _ in M.RECS:
        v = np.array(Image.open(V3 / f"{rec}.png").convert("RGBA")); o = v.copy(); H = v.shape[0]
        letra = (v[..., :3].min(-1) > 200) & (v[..., 3] > 200)          # núcleo branco + antisserrilhado das letras (brancos sobre o brilho)
        lim = np.full(H, 255); lim[:FAIXA] = topo; lim[H - FAIXA:] = base[::-1]
        a = o[..., 3].astype(int); novo = np.minimum(a, lim[:, None]); novo[letra] = a[letra]
        o[..., 3] = novo.astype(np.uint8)
        # paleta do JP só nos pixels cujo alfa foi reduzido (cor mais próxima em RGBA pré-multiplicado, como na_paleta_jp)
        ch = novo != a; pal = np.unique(np.array(M.it.jp(rec + ".gim")).reshape(-1, 4), axis=0).astype(float)
        pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
        px = pre(o[ch].astype(float)); o[ch] = pal[((px[:, None, :] - pre(pal)[None]) ** 2).sum(2).argmin(1)].astype(np.uint8)
        assert (o[letra] == v[letra]).all()                              # letras idênticas à v3
        mud = (o != v).any(-1); ys = np.where(mud.any(1))[0]
        assert not mud[FAIXA:H - FAIXA].any()                             # nada muda fora das 8 linhas de cada borda
        p = OUT / f"d1/{rec}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        jp = np.array(M.it.jp(rec + ".gim"))[..., 3].astype(int)
        med[rec] = dict(px_alterados=int(mud.sum()), linhas=[int(ys.min()), int(ys.max())] if len(ys) else None,
                        topo_0a7=dict(JP=[int(jp[r].max()) for r in range(8)], v3=[int(v[r, :, 3].max()) for r in range(8)], v3b=[int(o[r, :, 3].max()) for r in range(8)]),
                        base_80a87=dict(JP=[int(jp[r].max()) for r in range(80, 88)], v3=[int(v[r, :, 3].max()) for r in range(80, 88)], v3b=[int(o[r, :, 3].max()) for r in range(80, 88)]))
    j = OUT / "medidas.json"; j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
