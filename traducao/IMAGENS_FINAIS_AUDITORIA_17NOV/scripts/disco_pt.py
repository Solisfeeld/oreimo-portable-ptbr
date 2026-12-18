#!/usr/bin/env python3
"""SELO "Disc 1/2" → "Disco 1/2" (image_title/sg_title_disc.gim.gz, D1 e D2; 22/11) — DUAS VARIANTES PARA DECISÃO (nada aprovado).
Medido: o selo é um círculo de cor LISA (D1 142,197,85; D2 228,132,37) com letras brancas antisserrilhadas, sem sombra; "Disc" ocupa
x 16–44 (29 px); com 1 px de margem o círculo deixa x 15–46 (32 px) na altura das letras. "Disco" no corpo e espaçamento originais
precisa de ~37 px → NÃO CABE sem decisão.
  V1 = "Disco" na Liberation Sans Bold (métrica da Arial; a fonte livre mais próxima do "Disc" original: correlação 0,946 no corpo ~13),
       no MAIOR corpo que cabe com 1 px de margem, centralizado no círculo, mesma linha de base do original;
  V2 = letras ORIGINAIS de "Disc" (cobertura do branco) + "o" = "c" espelhado (metade esquerda do c + espelho), espaçamento 1 px mais
       justo, palavra 1 linha abaixo — só se couber com 1 px de margem.
Fundo: dentro do círculo, a área do texto volta à cor lisa (exata); o número, o rabicho, a borda e o alfa ficam = JP byte a byte.
  build/venv/bin/python disco_pt.py
"""
import csv, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
A = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"; SAI = OUT / "candidatas/_DISCO"
FONTE = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
COR = {"1": np.array([142, 197, 85.]), "2": np.array([228, 132, 37.])}
Y_TXT = (6, 18)                     # linhas do texto "Disc" (o número começa na 19)


def jp(d):
    r = next(x for x in csv.DictReader(open(A / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t") if x["chave"] == "image_title/image_title/sg_title_disc.gim.gz")
    return np.array(Image.open(A / "png" / f"{r['px_jp']}.png").convert("RGBA")).astype(float), r["px_jp"]


def cobertura(a, cor):
    ch = int(np.argmax(255 - cor)); w = np.where(a[..., 3] == 255, np.clip((a[..., ch] - cor[ch]) / (255 - cor[ch]), 0, 1), 0)
    w[:Y_TXT[0]] = 0; w[Y_TXT[1]:] = 0; return w


def cabe(m, a, margem=1):
    """toda tinta (> 0,04) dentro do círculo opaco, com 'margem' px de α 255 em volta"""
    ys, xs = np.where(m > 0.04)
    for y, x in zip(ys, xs):
        if not (a[max(0, y - margem):y + margem + 1, max(0, x - margem):x + margem + 1, 3] == 255).all():
            return False
    return True


def limpar(a, w, cor):
    o = a.copy(); t = w > 0
    from scipy.ndimage import binary_dilation
    t = binary_dilation(t) & (a[..., 3] == 255); t[:Y_TXT[0]] = False; t[Y_TXT[1]:] = False
    o[t, :3] = cor; return o, t


def compor(base, m, cor):
    o = base.copy(); tx = m > 0; o[tx, :3] = (cor * (1 - m[..., None]) + 255 * m[..., None])[tx]; return o


def v1(a, cor, base_y, centro_x):
    for s10 in range(132, 80, -1):
        s = s10 / 10; f = ImageFont.truetype(FONTE, int(round(s * 4)))
        im = Image.new("L", (64 * 4, 48 * 4), 0); d = ImageDraw.Draw(im); d.text((0, 0), "Disco", font=f, fill=255)
        m = np.array(im.resize((64, 48), Image.BOX)).astype(float) / 255
        ys, xs = np.where(m > 0.3)
        # linha de base = fundo do 's'/'c'/'o' (último y com tinta forte) → base_y; centro horizontal da tinta → centro_x
        dy = base_y - ys.max(); dx = int(round(centro_x - (xs.min() + xs.max()) / 2))
        M = np.zeros_like(m); src = m[max(0, -dy):, max(0, -dx):]
        M[max(0, dy):max(0, dy) + src.shape[0], max(0, dx):max(0, dx) + src.shape[1]] = src[:48 - max(0, dy), :64 - max(0, dx)]
        if cabe(M, a):
            return M, s
    return None, None


def v2(a, w):
    """letras originais: D, i, s, c por colunas (fronteira = coluna de menor tinta entre núcleos) + o = c espelhado"""
    cortes = [15, 25, 28, 36, 45]                    # D 15–24 · i 25–27 · s 28–35 · c 36–44 (medido no perfil de colunas)
    L = [w[:, cortes[i]:cortes[i + 1]] for i in range(4)]
    c = L[3]; cols = np.where((c > 0.04).any(0))[0]; c0, c1 = cols.min(), cols.max(); meio = (c0 + c1) // 2
    o = np.zeros_like(c); esq = c[:, c0:meio + 1]; o[:, c0:meio + 1] = esq; o[:, meio + 1:meio + 1 + (meio - c0)] = esq[:, :meio - c0][:, ::-1]
    letras = L + [o]
    for desce in (1, 0, 2):
        M = np.zeros_like(w); x = None; pos = []
        for i, g in enumerate(letras):
            gc = np.where((g > 0.04).any(0))[0]
            if x is None:
                x0 = cortes[0] + gc.min()
            else:
                vao_orig = 0 if i == 4 else 0
                x0 = x + 1 + vao_orig - 1          # 1 px mais justo que o vão de antisserrilhado original (letras encostam pelo AA)
            sl = g[:, gc.min():gc.max() + 1]
            if desce:
                sl = np.vstack([np.zeros((desce, sl.shape[1])), sl[:-desce]])
            M[:, x0:x0 + sl.shape[1]] = 1 - (1 - M[:, x0:x0 + sl.shape[1]]) * (1 - sl); x = x0 + sl.shape[1] - 1; pos.append(int(x0))
        xs = np.where((M > 0.04).any(0))[0]; circ = np.where((a[10:17, :, 3] == 255).all(0))[0]
        dx = int(round((circ.min() + circ.max()) / 2 - (xs.min() + xs.max()) / 2)); M2 = np.roll(M, dx, 1)
        if cabe(M2, a):
            return M2, desce, [p + dx for p in pos]
    return None, None, None


def main():
    SAI.mkdir(parents=True, exist_ok=True); R = {}
    for d in "12":
        a, px = jp(d); cor = COR[d]; w = cobertura(a, cor)
        base, t = limpar(a, w, cor)
        ys, xs = np.where(w > 0.3); base_y = int(np.where((w[:, 28:44] > 0.3).any(1))[0].max())
        circ = np.where((a[10:17, :, 3] == 255).all(0))[0]; centro = (circ.min() + circ.max()) / 2
        R[d] = dict(jp_px=px, tinta_original_x=[int(xs.min()), int(xs.max())], circulo_util_x=[int(circ.min()) + 1, int(circ.max()) - 1], linha_de_base=base_y,
                    fundo_limpo_px=int(t.sum()))
        m1, s = v1(a, cor, base_y, centro)
        if m1 is not None:
            o = compor(base, m1, cor); p = SAI / f"D{d}_sg_title_disc_V1_fonte_corpo{s}.png"; Image.fromarray(o.astype(np.uint8), "RGBA").save(p)
            R[d]["V1"] = dict(arquivo=p.name, corpo=s, corpo_original_aprox=13.2, reducao_pct=round(100 * (1 - s / 13.2), 1), md5=hashlib.md5(p.read_bytes()).hexdigest(),
                              alfa_igual=bool((o[..., 3] == a[..., 3]).all()), fora_do_texto_alterados=int(((o != a).any(-1) & ~(t | (m1 > 0))).sum()))
        m2, desce, pos = v2(a, w)
        if m2 is not None:
            o = compor(base, m2, cor); p = SAI / f"D{d}_sg_title_disc_V2_glifos_originais.png"; Image.fromarray(o.astype(np.uint8), "RGBA").save(p)
            R[d]["V2"] = dict(arquivo=p.name, desce_linhas=desce, posicoes=pos, md5=hashlib.md5(p.read_bytes()).hexdigest(), alfa_igual=bool((o[..., 3] == a[..., 3]).all()))
        else:
            R[d]["V2"] = "NÃO CABE com 1 px de margem nem com o espaçamento 1 px mais justo (descendo 0–2 linhas)"
        Image.fromarray(base.astype(np.uint8), "RGBA").save(SAI / f"D{d}_sg_title_disc_fundo_limpo.png")
    json.dump(R, open(SAI / "variantes.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(R, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
