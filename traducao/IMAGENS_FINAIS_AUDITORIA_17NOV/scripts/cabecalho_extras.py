#!/usr/bin/env python3
"""Cabeçalho dos Extras = "igual ao inglês" (decisão do Mike, 17/11). O EN romanizou o título no cabeçalho:
"ore no imouto ga konna ni kawaii wake ga nai portable ga tsuzuku wake ga nai omake" — existe no D1 (et_bg; o D1 não tem et_bg2)
e no D2 (et_bg2, e o mesmo cabeçalho em et_bg). Candidata = a textura JP com SÓ a faixa do cabeçalho copiada do EN (a componente
em que o EN difere do JP nessa faixa, + 2 px); o resto fica JP — inclusive no D1, onde o EN também acrescentou o link
"http://tiny.cc/buyoreimopsp" no rodapé (NÃO copiado). Pixels copiados vão para a cor mais próxima da paleta JP (só eles).
  build/venv/bin/python cabecalho_extras.py
"""
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
# 18/11: D1 et_bg e D2 et_bg2 passaram para et_bg_cabecalho_exato.py (faixa = pixels EXATOS do EN); aqui só fica o D2 et_bg.
ALVOS_ANTIGOS = [("1", "et_bg.gim.gz", "build/imagens/jp/image_title__image_title__et_bg.gim.gz.png", "build/imagens/en/image_title__image_title__et_bg.gim.gz.png"),
         ("2", "et_bg2.gim.gz", "build/imagens/disco2/jp/image_title__image_title__et_bg2.gim.gz.png", "build/imagens/disco2/en/image_title__image_title__et_bg2.gim.gz.png"),
         ("2", "et_bg.gim.gz", "build/imagens/disco2/jp/image_title__image_title__et_bg.gim.gz.png", "build/imagens/disco2/en/image_title__image_title__et_bg.gim.gz.png")]
ALVOS = [a for a in ALVOS_ANTIGOS if (a[0], a[1]) == ("2", "et_bg.gim.gz")]


def na_paleta_jp(im, jp):
    """só os pixels que diferem do JP vão para a cor mais próxima (pré-multiplicada) da paleta JP desta imagem"""
    a, j = np.array(im).astype(float), np.array(jp)
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    m = (a.astype(int) != j.astype(int)).any(-1)
    idx = ((pre(a[m])[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    out = j.copy(); out[m] = pal[idx].astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def main():
    med = {}
    for d, nome, jp, en in ALVOS:
        j = np.array(Image.open(ROOT / jp).convert("RGBA")); e = np.array(Image.open(ROOT / en).convert("RGBA"))
        dif = np.abs(j.astype(int) - e.astype(int)).max(-1) > 48
        dif[:, 478:] = False                                     # x ≥ 478: fora da tela (preenchimento da textura)
        faixa = np.zeros_like(dif); faixa[150:185, :] = True       # só o cabeçalho (o rodapé do D1 tem o link do EN)
        n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate((dif & faixa).astype(np.uint8), np.ones((5, 5), np.uint8)), 8)
        i = max(range(1, n), key=lambda k: st[k][4])
        x, y, w, h = (int(v) for v in st[i][:4])
        x0, y0, x1, y1 = max(0, x - 2), max(0, y - 2), min(478, x + w + 2), y + h + 2
        out = j.copy(); out[y0:y1, x0:x1] = e[y0:y1, x0:x1]
        im = na_paleta_jp(Image.fromarray(out, "RGBA"), Image.fromarray(j, "RGBA"))
        sai = OUT / f"candidatas/d{d}"; sai.mkdir(parents=True, exist_ok=True)
        im.save(sai / f"{nome}.png")
        r = np.array(im).astype(int)
        fora = (np.abs(r - j.astype(int)).max(-1) > 0); fora[y0:y1, x0:x1] = False
        med[f"d{d}/{nome}"] = dict(faixa_copiada_do_EN=[x0, y0, x1, y1], px_diferentes_do_JP=int((np.abs(r - j.astype(int)).max(-1) > 0).sum()),
                                   px_alterados_fora_da_faixa=int(fora.sum()), cores=len(np.unique(r.reshape(-1, 4), axis=0)),
                                   faixa_igual_EN_px=int((np.abs(r[y0:y1, x0:x1] - e[y0:y1, x0:x1].astype(int)).max(-1) <= 12).sum()),
                                   faixa_total_px=(x1 - x0) * (y1 - y0))
        print(d, nome, med[f"d{d}/{nome}"])
    json.dump(med, open(OUT / "candidatas/medidas_cabecalho_extras_D2_et_bg.json", "w"), indent=1)


if __name__ == "__main__":
    main()
