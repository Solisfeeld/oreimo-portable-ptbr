#!/usr/bin/env python3
"""PODRE (18/11) — leva a correção do alfa do lettering do ícone 128 para o ícone pequeno 64×48 e para o cut-in, SEM
requantizar o resto (preserva exatamente os pixels anteriores fora da área corrigida).
  * ORN149_main: redução 48×48 LANCZOS (pré-mult.) de antes e depois; troca só os px cuja redução mudou (> 1);
    cores novas quantizadas nas vagas da paleta; transparente → (221,0,0,0).
  * CUT_ORN149: o gerador congelado do "Pegou!" (propagar_pegou_v12) requantiza a imagem inteira; a área corrigida
    (y 7–65) fica acima do "Pegou!" (y 80–124) e ali o cut-in = ornamento 1:1 → troca só os px que mudaram no ornamento,
    com as cores da paleta existente + vagas escolhidas por ganho (erro pré-mult. mínimo).
Entradas anteriores: candidatas/_HISTORICO_PODRE_substituidas/{ORN149_ornament_antes_alfa_letras.png, antes_alfa_letras/}.
  build/venv/bin/python podre_derivados_alfa_letras.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent
R = OUT / "candidatas/d2/records"; H = OUT / "candidatas/_HISTORICO_PODRE_substituidas"


def pre(x):
    x = x.astype(float); return np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)


def rgba(p):
    return np.array(Image.open(p).convert("RGBA"))


def red(p):
    im = Image.open(p).convert("RGBa").resize((48, 48), Image.LANCZOS)
    can = Image.new("RGBa", (64, 48), (0, 0, 0, 0)); can.paste(im, (0, 0))
    return np.array(can).astype(float), np.array(can.convert("RGBA"))


def paleta_gulosa(fixas, px, vagas):
    cores, inv, cnt = np.unique(px, axis=0, return_inverse=True, return_counts=True)
    P = pre(cores); pal = fixas.copy()
    dist = lambda pl: np.abs(P[:, None] - pre(pl)[None]).max(-1)
    for _ in range(vagas):
        d = dist(pal).min(1)
        if d.max() <= 2:
            break
        ganho = [(cnt * np.maximum(d - np.abs(P - P[i]).max(-1), 0)).sum() for i in range(len(cores))]
        pal = np.vstack([pal, cores[int(np.argmax(ganho))]])
    D = dist(pal)
    return pal[D.argmin(1)][inv.ravel()], D.min(1)[inv.ravel()], len(pal) - len(fixas)


def main():
    res = {}
    # ---- ícone pequeno
    pa, _ = red(H / "ORN149_ornament_antes_alfa_letras.png"); pn, an = red(R / "ORN149_ornament.png")
    old = rgba(H / "antes_alfa_letras/ORN149_main.png")
    mud = np.abs(pn - pa).max(-1) > 1
    q, err, usadas = paleta_gulosa(np.unique(old[~mud].reshape(-1, 4), axis=0), an[mud], 256 - len(np.unique(old[~mud].reshape(-1, 4), axis=0)))
    out = old.copy(); out[mud] = q; out[out[..., 3] == 0] = (221, 0, 0, 0)
    Image.fromarray(out.astype(np.uint8), "RGBA").save(R / "ORN149_main.png")
    ys, xs = np.where(mud)
    res["ORN149_main"] = dict(px_alterados=int(mud.sum()), caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                              alfa_medio=[round(float(old[mud][:, 3].mean()), 1), round(float(out[mud][:, 3].mean()), 1)],
                              erro_pre_mult=dict(media=round(float(err.mean()), 2), max=round(float(err.max()), 1)), vagas_usadas=int(usadas),
                              cores=len(np.unique(out.reshape(-1, 4), axis=0)), fora_alterados=int(((out != old).any(-1) & ~mud).sum()))
    # ---- cut-in
    oa = rgba(H / "ORN149_ornament_antes_alfa_letras.png").astype(int); on = rgba(R / "ORN149_ornament.png")
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
    mud = (vis(on.astype(int)) != vis(oa)).any(-1)
    h = rgba(H / "antes_alfa_letras/CUT_ORN149.png")
    assert not mud[70:].any(), "área corrigida chega ao Pegou!"
    fixas = np.unique(h[~mud].reshape(-1, 4), axis=0)
    q, err, usadas = paleta_gulosa(fixas, on[mud], 256 - len(fixas))
    out = h.copy(); out[mud] = q; out[out[..., 3] == 0] = (221, 0, 0, 0)
    Image.fromarray(out.astype(np.uint8), "RGBA").save(R / "cutins/D2/CUT_ORN149.png")
    ys, xs = np.where(mud)
    res["CUT_ORN149"] = dict(px_alterados=int(mud.sum()), caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                             erro_pre_mult=dict(media=round(float(err.mean()), 2), max=round(float(err.max()), 1)), vagas_usadas=int(usadas),
                             cores=len(np.unique(out.reshape(-1, 4), axis=0)), fora_alterados=int(((out != h).any(-1) & ~mud).sum()),
                             pegou_intacto=bool((out[70:] == h[70:]).all()))
    json.dump(res, open(R / "correcao_alfa_letras_ORN149_derivados.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
