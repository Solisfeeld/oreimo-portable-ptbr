#!/usr/bin/env python3
"""D2 Records — cópias EN e ícones pequenos (image_main/ORNk.gim, 64×48).

* 123 「うふ〜ん」, 124 「あは〜ん」, 146 「ロリコン」: decisão do Mike = COPIAR o EN ("Ufuu~n", "Ahaa~n", "LOLICON"): ícone 128 e
  pequeno 64×48 = as texturas EN decodificadas, byte a byte (o cut-in leva o "Pegou!" sobre o ícone EN).
* Pequenos dos ícones refeitos (102, 103, 120, 126, 149; o 155 sai de records_155.py): o MESMO algoritmo de
  ferramentas/ornamentos.pequeno (redução LANCZOS 128→48 do ícone PT − redução do ícone-base, somada ao pequeno-base onde a
  mudança é ≥ 2; onde é ≥ 8, a redução PT direto), com a base certa: JP para 126 (o ícone PT parte do JP) e EN para
  102/103 (versão aprovada em 18/11, feita sobre as camadas do EN) e 120/149 (o ícone PT parte do EN — o EN redesenhou a composição, então o pequeno-base também é o EN). Cores → paleta do
  pequeno-base.
  build/venv/bin/python records_pequenos.py
"""
import json, shutil
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
B = ROOT / "build/imagens/disco2"
SAI = OUT / "candidatas/d2/records"
BASE = {102: "en", 103: "en", 126: "jp", 120: "en"}   # 102/103: EN desde 18/11 (versão aprovada parte das camadas do EN)
# 149 (PODRE, aprovado): o pequeno e o cut-in vêm de podre_derivados_alfa_letras.py — NÃO regerar aqui (18/11: este script
# sobrescreveu o pequeno aprovado por engano; restaurado pelo script próprio, sha256 conferido com SHA256SUMS)


def _pm(img):
    return np.array(img.convert("RGBa")).astype(float)


def _de_pm(p):
    al = p[..., 3:4]
    rgb = np.where(al > 0, p[..., :3] * 255 / np.maximum(al, 1e-6), 0)
    return np.clip(np.concatenate([rgb, al], -1) + 0.5, 0, 255).astype(np.uint8)


def pequeno(base128, base_peq, pt128):
    """= ornamentos.pequeno, com a base explícita"""
    jb = np.array(base128.convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    pb = np.array(pt128.convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    d = pb - jb
    ps = _pm(base_peq)
    reg = ps[:48, :48] + d
    reg[..., 3] = np.clip(reg[..., 3], 0, 255)
    reg[..., :3] = np.clip(reg[..., :3], 0, reg[..., 3:4])
    muda = np.abs(d).max(-1) >= 2
    forte = np.abs(d).max(-1) >= 8
    reg[forte] = pb[forte]
    ps[:48, :48][muda] = reg[muda]
    out = np.array(base_peq)
    out[:48, :48][muda] = _de_pm(ps[:48, :48])[muda]
    return Image.fromarray(out, "RGBA")


def na_paleta(im, ref):
    o = np.array(im).astype(float); pal = np.unique(np.array(ref).reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    un, inv = np.unique(o.reshape(-1, 4), axis=0, return_inverse=True)
    r = pal[((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)][inv.ravel()].reshape(o.shape).astype(np.uint8)
    return Image.fromarray(r, "RGBA")


def main():
    SAI.mkdir(parents=True, exist_ok=True); med = {}
    for k in (123, 124, 146):
        for tipo, pref in (("ornament", "image_ornament"), ("main", "image_main")):
            src = B / f"en/{pref}__ORN{k}.gim.png"
            shutil.copyfile(src, SAI / f"ORN{k}_{tipo}.png")
        med[k] = "cópia EN (ícone e pequeno)"
    for k, lg in BASE.items():
        b128 = Image.open(B / f"{lg}/image_ornament__ORN{k}.gim.png").convert("RGBA")
        bpq = Image.open(B / f"{lg}/image_main__ORN{k}.gim.png").convert("RGBA")
        pt = Image.open(SAI / f"ORN{k}_ornament.png").convert("RGBA")
        p = na_paleta(pequeno(b128, bpq, pt), bpq)
        p.save(SAI / f"ORN{k}_main.png")
        a = np.array(p)
        med[k] = dict(base=lg.upper(), tamanho=list(p.size), cores=len(np.unique(a.reshape(-1, 4), axis=0)),
                      px_diferentes_da_base=int((a.astype(int) != np.array(bpq).astype(int)).any(-1).sum()))
    json.dump(med, open(SAI / "medidas_pequenos.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
