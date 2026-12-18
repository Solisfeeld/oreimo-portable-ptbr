#!/usr/bin/env python3
"""Ajuste fino 17/11 (pedido do Mike, item 3): D2 ORN118 — cartão com os dois abraçados; 大好き (vermelho) e 大すき (rosa)
escritos à mão sobre a foto. Base = a solução da versão INGLESA ("Love" vermelho / "LOVE" rosa): mesma caneta, cor, aro claro,
lugar, inclinação e ocupação; só as letras mudam para o PT: "Amor" / "AMOR" (4 letras, como "Love"/"LOVE").
Geometria do cartão (inclinação, recorte, bordas, transparência) = a do JP (idêntica à do EN: minAreaRect −82,57° nos dois).

Fundo: pixels JP preservados fora da área do texto; sob o kana JP usa-se o pixel EN (lá o EN está limpo), e só onde o kana JP e
o "Love" EN se sobrepõem há reconstrução (OpenCV inpaint TELEA, raio 2) — o texto PT cobre quase toda essa área.
Texto: traço de caneta redonda (largura = a do EN, medida 2,5–2,7 px), desenhado a 8× e reduzido (cobertura), cor = mediana
do núcleo EN (vermelho 253,40,39; rosa 243,124,227), aro claro de ~1 px (medido no JP e no EN: luminância ~160 sobre fundo ~80).
Cada palavra: letras ao longo da linha de base inclinada medida nas letras EN (vermelho ~15,6°, rosa ~30,4° para baixo à direita),
centroide da palavra PT = centroide da palavra EN. Paleta: cores da textura JP (na_paleta), como o emblema.
Saída: ajuste_final/orn118/d2_ORN118_{ornament,main}_amor.png (+ máscaras/medidas).
  build/venv/bin/python orn118_amor.py [--vermelho Amor] [--rosa AMOR]
"""
import argparse, contextlib, io, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"; RC = E / "RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(RC / "scripts"))
import emblema_d2 as emb  # noqa: E402  (na_paleta)
EN_PNG = E / "_trabalho/png/d2/en/image_ornament__ORN118.gim.png"
SS = 8

# glifos: traços (polilinhas, unidades px de 1×, y para CIMA a partir da linha de base) e largura; "elipse" = (cx, cy, rx, ry)
MINUSC = {  # caligrafia do "Love" vermelho: maiúscula 13 px, minúscula ~8 px
    "A": ([[(0, 0), (3.6, 12.5), (7.2, 0)], [(1.6, 4.6), (5.6, 4.6)]], 7.2),
    "m": ([[(0, 0), (0, 7.6)], [(0, 5.4), (1.3, 7.4), (2.6, 7.7), (3.9, 6.4), (3.9, 0)], [(3.9, 5.6), (5.2, 7.4), (6.5, 7.7), (7.8, 6.4), (7.8, 0)]], 7.8),
    "o": ([("elipse", 2.9, 3.8, 2.9, 3.8)], 5.8),
    "r": ([[(0, 0), (0, 7.6)], [(0, 4.8), (1.6, 7.2), (4.2, 7.8)]], 4.2),
}
MAIUSC = {  # caixa alta do "LOVE" rosa: ~12,5 px
    "A": ([[(0, 0), (4.2, 12.5), (8.4, 0)], [(1.9, 4.8), (6.5, 4.8)]], 8.4),
    "M": ([[(0, 0), (0.6, 12.5), (4.6, 4.2), (8.6, 12.5), (9.2, 0)]], 9.2),
    "O": ([("elipse", 4.4, 6.0, 4.4, 6.0)], 8.8),
    "R": ([[(0, 0), (0, 12.5), (4.6, 12.5), (6.8, 11.0), (6.8, 8.0), (4.6, 6.4), (0, 6.4)], [(3.6, 6.4), (7.4, 0)]], 7.4),
}


def palavra(txt, glifos, ang_base, ang_letra, vao, pen):
    """cobertura (SS×) da palavra: letras ao longo da linha de base inclinada; cada letra girada ang_letra (graus, horário)"""
    W = 200 * SS
    im = Image.new("L", (W, W), 0); dr = ImageDraw.Draw(im)
    org = np.array([40.0, 120.0])
    tb = np.radians(ang_base); dirb = np.array([np.cos(tb), np.sin(tb)])
    tl = np.radians(ang_letra); R = np.array([[np.cos(tl), -np.sin(tl)], [np.sin(tl), np.cos(tl)]])
    s = 0.0
    for ch in txt:
        tracos, larg = glifos[ch]
        o = org + dirb * s
        def P(x, y):
            v = R @ np.array([x, -y])               # y para cima → para baixo na imagem; giro horário
            return tuple(((o + v) * SS).tolist())
        for t in tracos:
            if t[0] == "elipse":
                _, cx, cy, rx, ry = t
                pts = [P(cx + rx * np.cos(a), cy + ry * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 49)]
            else:
                pts = []
                for (x0, y0), (x1, y1) in zip(t[:-1], t[1:]):
                    for u in np.linspace(0, 1, 9)[:-1]:
                        pts.append(P(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
                pts.append(P(*t[-1]))
            dr.line(pts, fill=255, width=int(round(pen * SS)), joint="curve")
            r = pen * SS / 2
            for q in (pts[0], pts[-1]):
                dr.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=255)
        s += larg + vao
    a = np.array(im, np.float32) / 255
    return a


def reduz(a):
    h, w = a.shape
    return cv2.resize(a, (w // SS, h // SS), interpolation=cv2.INTER_AREA)


def mascaras(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r > 180) & (g < 110) & (b < 110) & (a[..., 3] > 100)
    pink = (r > 180) & (b > 160) & (g < 160) & (a[..., 3] > 100) & (r - g > 60)
    zr = np.zeros(red.shape, bool); zr[38:66, 78:122] = True
    zp = np.zeros(red.shape, bool); zp[52:96, 5:72] = True
    return red & zr, pink & zp


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--vermelho", default="Amor"); ap.add_argument("--rosa", default="AMOR")
    ap.add_argument("--canetas", default="1.9,2.3"); ap.add_argument("--escalas", default="1.0,0.95"); ap.add_argument("--aro", type=float, default=0.25)
    ap.add_argument("--nitidez", type=float, default=0.5, help="borda da caneta: cobertura c → smoothstep((c − n/2)/(1 − n))")
    a_ = ap.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens  # noqa: F401
        import ornamentos as o
    from textura_jp import textura
    sai = PG / "ajuste_final/orn118"; sai.mkdir(parents=True, exist_ok=True)
    jp_im = textura(2, "image_ornament/ORN118.gim")
    jp = np.array(jp_im).astype(np.float32); en = np.array(Image.open(EN_PNG).convert("RGBA")).astype(np.float32)
    rj, pj = mascaras(jp.astype(int)); re_, pe = mascaras(en.astype(int))
    k3 = np.ones((3, 3), np.uint8)
    Rj = cv2.dilate((rj | pj).astype(np.uint8), k3, iterations=2).astype(bool)
    Re = cv2.dilate((re_ | pe).astype(np.uint8), k3, iterations=2).astype(bool)
    C = jp.copy()
    usa_en = Rj & ~Re
    C[usa_en, :3] = en[usa_en, :3]               # só a cor: a transparência (borda/recorte do cartão) é sempre a do JP
    buraco = Rj & Re
    rgb = cv2.inpaint(np.clip(C[..., :3], 0, 255).astype(np.uint8), buraco.astype(np.uint8), 2, cv2.INPAINT_TELEA).astype(np.float32)
    C[buraco, :3] = rgb[buraco]
    # ---- texto PT
    info = {}
    camadas = []
    pens = [float(v) for v in a_.canetas.split(",")]; escs = [float(v) for v in a_.escalas.split(",")]
    for txt, glifos, m_en, cor, pen, esc, ang_l in ((a_.vermelho, MINUSC, re_, (253, 40, 39), pens[0], escs[0], 6.0),
                                                     (a_.rosa, MAIUSC, pe, (242, 118, 230), pens[1], escs[1], 10.0)):
        glifos = {c: ([[(x * esc, y * esc) for x, y in t] if t[0] != "elipse" else ("elipse",) + tuple(v * esc for v in t[1:]) for t in tr], w * esc)
                  for c, (tr, w) in glifos.items()}
        ys, xs = np.where(m_en)
        if txt == a_.vermelho:
            ang_b = 15.6
        else:
            ang_b = 30.4
        cob = palavra(txt, glifos, ang_b, ang_l, 1.7 if txt == a_.vermelho else 1.2, pen)
        aro = cv2.dilate((cob > 0.02).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(1.6 * SS) | 1, int(1.6 * SS) | 1))).astype(np.float32)
        aro = cv2.GaussianBlur(aro, (0, 0), SS * 0.35)
        c1, a1 = reduz(cob), reduz(aro)
        n = a_.nitidez
        if n > 0:                                     # núcleo sólido e borda de ~1 px, como a caneta do EN/JP
            t = np.clip((c1 - n / 2) / (1 - n), 0, 1); c1 = t * t * (3 - 2 * t)
        # alinhar o centroide da palavra PT (cobertura ≥ 0,5) ao da palavra EN
        yy, xx = np.where(c1 >= 0.5)
        dx, dy = xs.mean() - xx.mean(), ys.mean() - yy.mean()
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        c1 = cv2.warpAffine(c1, M, (128, 128), flags=cv2.INTER_LINEAR)
        a1 = cv2.warpAffine(a1, M, (128, 128), flags=cv2.INTER_LINEAR)
        yy, xx = np.where(c1 >= 0.5)
        info[txt] = dict(angulo_base=ang_b, angulo_letra=ang_l, caneta=pen, escala=esc, caixa_pt=[int(xx.min()), int(xx.max()), int(yy.min()), int(yy.max())],
                         caixa_en=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())], px_pt=int((c1 >= 0.5).sum()), px_en=int(m_en.sum()))
        camadas.append((c1, a1, cor))
    for c1, a1, cor in camadas:
        h = np.clip(a1 * a_.aro, 0, 1)[..., None] * (C[..., 3:4] > 0)
        C[..., :3] = C[..., :3] * (1 - h) + 255 * h
    for c1, a1, cor in camadas:
        c = np.clip(c1, 0, 1)[..., None] * (C[..., 3:4] > 0)
        C[..., :3] = C[..., :3] * (1 - c) + np.array(cor, np.float32) * c
    g = Image.fromarray(np.clip(C + 0.5, 0, 255).astype(np.uint8), "RGBA")
    g = emb.na_paleta(g, jp_im)
    # borda do cartão: alfa = JP em todos os pixels; pixel de borda (alfa < 255) sem tinta PT = pixel JP exato
    ga_ = np.array(g); ja_ = np.array(jp_im)
    tinta = np.zeros((128, 128), np.float32)
    for c1, a1, cor in camadas:
        tinta = np.maximum(tinta, np.maximum(c1, a1 * a_.aro))
    borda = (ja_[..., 3] < 255) & (tinta < 0.05)
    ga_[borda] = ja_[borda]
    ga_[..., 3] = ja_[..., 3]
    g = Image.fromarray(ga_, "RGBA")
    nome = f"{a_.vermelho}_{a_.rosa}".lower() if (a_.vermelho, a_.rosa) != ("Amor", "AMOR") else "amor"
    g.save(sai / f"d2_ORN118_ornament_{nome}.png")
    with contextlib.redirect_stdout(io.StringIO()):
        p = o.pequeno(118, g, base=118)
    p = emb.na_paleta(p, textura(2, "image_main/ORN118.gim"))
    p.save(sai / f"d2_ORN118_main_{nome}.png")
    ga = np.array(g).astype(int); ja = np.array(jp_im).astype(int)
    dif = np.abs(ga - ja).max(-1) > 0; yy, xx = np.where(dif)
    info["diferenca_vs_jp"] = dict(px=int(dif.sum()), caixa=[int(xx.min()), int(xx.max()), int(yy.min()), int(yy.max())],
                                   fora_da_area_do_texto=int((dif & ~cv2.dilate((Rj | Re).astype(np.uint8), k3, iterations=3).astype(bool)).sum()),
                                   alfa_alterado=int((ga[..., 3] != ja[..., 3]).sum()))
    info["reconstrucao"] = dict(pixels_do_en=int(usa_en.sum()), inpaint=int(buraco.sum()))
    json.dump(info, open(sai / f"medidas_{nome}.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
