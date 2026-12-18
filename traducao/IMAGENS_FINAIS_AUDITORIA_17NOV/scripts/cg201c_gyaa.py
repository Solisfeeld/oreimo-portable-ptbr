#!/usr/bin/env python3
"""D2 CG201C — onomatopeia 「ギャ〜」 → "GYAA" (decisão do Mike, 17/11: "GYAA", não outra). Pedido: tamanho DECRESCENTE da esquerda
para a direita (G maior, as seguintes diminuindo), espírito do balão JP e dinamismo do EN ("GYA~" em diagonal descendente).
Método = o da Fase 14 (imagens_f14.cg201c, já aprovado na geral): mesma limpeza do JP (laranja/amarelo da área, mediana local do
branco do balão), mesma fonte (M PLUS Rounded 1c Black), mesmo degradê vertical por letra do JP (laranja 242,95,67 → amarelo
247,211,114), sem contorno (o JP não tem; nada de borda verde), giro −8°; só muda o texto e a progressão dos tamanhos.
  build/venv/bin/python cg201c_gyaa.py [--tams 40,33,27,22] [--incl 0.20]
"""
import argparse, contextlib, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "build/fase14/raiz/ferramentas"))
JP2 = ROOT / "build/imagens/disco2/jp"
K = 8
FONTE = str(ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf")


def limpar(a):
    """= imagens_f14.cg201c (remoção do ギャ〜)"""
    import arte_texto as at
    ai = a.astype(int)
    m = (ai[..., 0] > 200) & (ai[..., 0] - ai[..., 2] > 90)
    zona = np.zeros(m.shape, bool); zona[55:110, 45:142] = True; zona[50:84, 98:150] = False
    m &= zona
    md = at.dilatar_mask(m, 2)
    out = a.astype(float)
    claro = (ai[..., :3].mean(2) > 215) & ~md
    for y, x in zip(*np.where(md)):
        win = (slice(max(0, y - 7), y + 8), slice(max(0, x - 7), x + 8))
        sel = claro[win]
        if sel.sum() >= 5:
            out[y, x, :3] = np.median(ai[win][sel][:, :3], axis=0)
    return out, int(m.sum())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--tams", default="40,33,27,22"); ap.add_argument("--incl", type=float, default=0.20)
    ap.add_argument("--x0", type=float, default=50); ap.add_argument("--y0", type=float, default=94)
    a_ = ap.parse_args()
    txt = "GYAA"; tams = [int(v) for v in a_.tams.split(",")]
    a = np.array(Image.open(JP2 / "image_event__CG201C.gim.png").convert("RGBA"))
    out, mpx = limpar(a)
    topo, base_c = np.array([242, 95, 67.]), np.array([247, 211, 114.])
    xs_, x = [], a_.x0
    for ch, tam in zip(txt, tams):
        xs_.append(x); x += ImageFont.truetype(FONTE, tam).getlength(ch) - 1
    assert x <= 141, f"passa da borda direita do balão: {x}"
    pos = []
    cob_total = np.zeros(out.shape[:2])
    for ch, tam, xx in zip(txt, tams, xs_):
        yb = int(round(a_.y0 + (xx - a_.x0) * a_.incl))
        f = ImageFont.truetype(FONTE, tam * K)
        im = Image.new("L", (64 * K, 64 * K), 0)
        ImageDraw.Draw(im).text((4 * K, 52 * K), ch, font=f, anchor="ls", fill=255)
        im = im.rotate(-8, resample=Image.BICUBIC, center=(4 * K, 52 * K))
        cob = np.array(im.resize((64, 64), Image.BOX)) / 255.0
        ys = np.where(cob.max(1) > 0.05)[0]; y0, y1 = ys.min(), ys.max()
        t = np.clip((np.arange(64) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
        cor = topo * (1 - t) + base_c * t
        X, Y = int(round(xx)) - 4, yb - 52
        out[Y:Y + 64, X:X + 64, :3] = out[Y:Y + 64, X:X + 64, :3] * (1 - cob[:, :, None]) + cor * cob[:, :, None]
        cob_total[Y:Y + 64, X:X + 64] = np.maximum(cob_total[Y:Y + 64, X:X + 64], cob)
        pos.append(dict(letra=ch, corpo=tam, x=round(xx, 1), linha_base=yb, altura_px=int(y1 - y0 + 1)))
    # 2ª passada: sobra avermelhada do ギ (tom intermediário que o critério da F14 não pegou) fora das letras novas → branco do balão
    oi = out.astype(int); zona = np.zeros(cob_total.shape, bool); zona[55:110, 45:142] = True; zona[50:84, 98:150] = False
    resto = zona & (cob_total < 0.05) & (oi[..., 0] - oi[..., 2] > 40) & (oi[..., 0] > 150)
    claro = (oi[..., :3].mean(2) > 215) & ~resto
    for y, x in zip(*np.where(resto)):
        win = (slice(max(0, y - 7), y + 8), slice(max(0, x - 7), x + 8)); sel = claro[win]
        if sel.sum() >= 5:
            out[y, x, :3] = np.median(oi[win][sel][:, :3], axis=0)
    res = Image.fromarray(np.clip(np.round(out), 0, 255).astype(np.uint8), "RGBA")
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens as d2
        res = d2._na_paleta("image_event__CG201C.gim.png", res)
    sai = OUT / "candidatas/d2"; sai.mkdir(parents=True, exist_ok=True)
    res.save(sai / "CG201C.gim.png")
    r = np.array(res).astype(int)
    alt = np.abs(r - a.astype(int)).sum(-1) > 0; fora = alt.copy(); fora[45:115, 40:150] = False
    verde = int(((r[..., 1] > r[..., 0] + 25) & (r[..., 1] > r[..., 2] + 25) & (r[..., 3] > 60))[45:115, 40:150].sum())
    info = dict(pt=txt, letras=pos, mascara_px=mpx, sobras_removidas=int(resto.sum()), pixels_alterados=int(alt.sum()), alterados_fora_da_area=int(fora.sum()), px_verdes=verde,
                cores=len(np.unique(r.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_CG201C.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
