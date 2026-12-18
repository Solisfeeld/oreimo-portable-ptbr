#!/usr/bin/env python3
"""Ajuste fino 17/11 (pedido do Mike, item 1): LUTAR / DEFENDER do MESMO tamanho visual do kana JP (たたかう / ぼうぎょ).
Medido: kana JP = 14 px de altura, y 57–70 (ORN153 e ORN154); PT v2 = 16 px, y 55–70 (a v2 repetia uma linha de haste).
Candidata: a MESMA fonte de pixel (emblema_d2.G, módulo de 2 px), 7 linhas = 14 px, na MESMA faixa do kana (y 57–70), mesmo
centro horizontal (63,5), mesma sombra, moldura e transparência do JP — usa as funções de RETOMADA…/scripts/emblema_d2.py sem
alteração (glifo/mascara com LINHAS = 7, na_paleta, ornamentos.pequeno); só o y0 do texto é o do kana (57) em vez de 63 − h//2.
Saída: ajuste_final/emblema/d2_ORN15x_{ornament,main}_14px.png (o ícone 128×128 é também a BASE do cut-in).
  build/venv/bin/python emblema_14px.py
"""
import contextlib, io, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(RC / "scripts"))
import emblema_d2 as e  # noqa: E402

Y_KANA = 57


def emblema_14(jp, texto):
    """= emblema_d2.emblema, com y0 = topo do kana JP (57) — o resto idêntico"""
    a = np.array(jp)
    m = e.mascara(texto)
    h, w = m.shape
    x0, y0 = int(round(63.5 - (w - 1) / 2)), Y_KANA
    assert h == 14 and x0 >= 22 and x0 + w <= 106, (texto, h, x0, w)
    a[50:80, 20:108] = (255, 255, 255, 0)
    let = np.zeros(a.shape[:2], bool)
    let[y0:y0 + h, x0:x0 + w] = m
    s = cv2.dilate(let.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    s = np.clip(1.14 * cv2.GaussianBlur(np.roll(s, 1, 0), (0, 0), 2.5), 0, 1)
    s[:44] = 0; s[84:] = 0; s[:, :14] = 0; s[:, 114:] = 0
    al = a[..., 3].astype(np.float32) / 255
    preto = a[..., :3].max(-1) < 40
    novo = 1 - (1 - np.where(preto | (a[..., 3] == 0), al, 0)) * (1 - s)
    upd = (s > 0.002) & (preto | (a[..., 3] == 0))
    a[upd, :3] = 0
    a[upd, 3] = np.round(novo[upd] * 255).astype(np.uint8)
    a[a[..., 3] == 0] = (255, 255, 255, 0)
    a[let] = (255, 255, 255, 255)
    return Image.fromarray(a, "RGBA"), (x0, x0 + w - 1)


def main():
    e.LINHAS = 7
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens  # noqa: F401
        import ornamentos as o
    from textura_jp import textura
    sai = PG / "ajuste_final/emblema"; sai.mkdir(parents=True, exist_ok=True)
    for k, texto in ((153, "LUTAR"), (154, "DEFENDER")):
        jp = textura(2, f"image_ornament/ORN{k}.gim")
        g, cx = emblema_14(jp, texto)
        g = e.na_paleta(g, jp)
        g.save(sai / f"d2_ORN{k}_ornament_14px.png")
        with contextlib.redirect_stdout(io.StringIO()):
            p = o.pequeno(k, g, base=k)
        p = e.na_paleta(p, textura(2, f"image_main/ORN{k}.gim"))
        p.save(sai / f"d2_ORN{k}_main_14px.png")
        a = np.array(g).astype(int)
        w = (a[..., :3].min(-1) > 200) & (a[..., 3] > 200); w[:48] = 0; w[82:] = 0; w[:, :22] = 0; w[:, 106:] = 0
        ys, xs = np.where(w)
        v2 = np.array(Image.open(RC / f"recursos/emblema/d2_ORN{k}_ornament_v2.png").convert("RGBA")).astype(int)
        dif = np.abs(a - v2).max(-1) > 0; yy, xx = np.where(dif)
        print(f"ORN{k} {texto}: texto x {xs.min()}–{xs.max()} y {ys.min()}–{ys.max()} (alt {ys.max() - ys.min() + 1}) | "
              f"≠ v2 só em x {xx.min()}–{xx.max()} y {yy.min()}–{yy.max()} ({dif.sum()} px)")


if __name__ == "__main__":
    main()
