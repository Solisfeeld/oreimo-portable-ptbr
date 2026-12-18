#!/usr/bin/env python3
"""Folhas e medidas dos cards 102/103 — rodada 4 (18/11): peso intermediário (texto 636; marcas = média das densidades das rodadas 2 e 3).
  folhas/ORN102_103_aluna_en_1x.png            — EN | anterior (rodada 2, grossa) | atual (rodada 3, fina) | nova (meio-termo), 1×, claro e escuro
  folhas/ORN102_103_aluna_en_comparacao.png    — o mesmo ampliado 4× (vizinho mais próximo)
  folhas/ORN102_103_aluna_en_zoom.png          — só a área do texto, 6×
  folhas/ORN102_103_aluna_en_fumaca.png        — SÓ a fumaça + marca d'água (sem texto, sem brilho), EN × rodada 2 × nova, 3×, com medidas
  folhas/ORN102_103_aluna_en_marca_mascaras.png — máscaras das marcas (EN medida nos pixels; PT) na mesma escala, 4×
  folhas/ORN102_103_aluna_en_guias.png         — topo/base das letras, contorno da camada de spray
  candidatas/d2/records/aluna_en/medidas_comparativas.json/.tsv
  build/venv/bin/python folhas_aluna_en.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M

OUT = Path(__file__).resolve().parent.parent
R = OUT / "candidatas/d2/records"; N = R / "aluna_en"; R1 = N / "_rodada1_peso672_marcaAB"; R2 = N / "_rodada2_peso600_marca839"; R3 = N / "_rodada3_peso600_marcaHIGH"; F = OUT / "folhas"
EN = M.EN
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
CARDS = {k: [("EN", EN / f"image_ornament__ORN{k}.gim.png"), ("anterior (rodada 2, grossa)", R2 / f"ORN{k}_ornament.png"),
             ("atual (rodada 3, fina)", R3 / f"ORN{k}_ornament.png"), ("NOVA (meio-termo)", N / f"ORN{k}_ornament.png")] for k in (102, 103)}
LINHAS_PT = {102: ("ALUNA DO", "FUNDAMENTAL"), 103: ("ALUNA DO", "ENSINO MÉDIO")}


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def sobre(x, bg):
    a = x[..., 3:] / 255
    return np.clip(x[..., :3] * a + np.array(bg, float) * (1 - a), 0, 255).astype(np.uint8)


def amp(a, s):
    return np.array(Image.fromarray(a).resize((a.shape[1] * s, a.shape[0] * s), Image.NEAREST))


def rot(img, t, pad=20):
    o = np.full((img.shape[0] + pad, max(img.shape[1], 8 * len(t)), 3), 255, np.uint8); o[pad:, :img.shape[1]] = img
    im = Image.fromarray(o); ImageDraw.Draw(im).text((3, 2), t, fill=(0, 0, 0), font=FT); return np.array(im)


def lin(imgs, gap=8):
    h = max(i.shape[0] for i in imgs); r = []
    for i in imgs:
        r += [np.pad(i, ((0, h - i.shape[0]), (0, 0), (0, 0)), constant_values=255), np.full((h, gap, 3), 255, np.uint8)]
    return np.hstack(r[:-1])


def col(rows, gap=10):
    w = max(r.shape[1] for r in rows); o = []
    for r in rows:
        o += [np.pad(r, ((0, 0), (0, w - r.shape[1]), (0, 0)), constant_values=255), np.full((gap, w, 3), 255, np.uint8)]
    return np.vstack(o[:-1])


def cinza(c):
    return np.dstack([np.clip(c * 255, 0, 255)] * 3).astype(np.uint8)


# ---------------------------------------------------------------- medidas do branco das letras
def tracos(c, eixo):
    A = c if eixo == 1 else c.T; out = []
    for row in A:
        m = row > 0.5; i = 0; n = len(row)
        while i < n:
            if m[i]:
                j = i
                while j < n and m[j]:
                    j += 1
                out.append(float(row[max(0, i - 1):min(n, j + 1)].sum())); i = j
            else:
                i += 1
    return np.array(out)


def espessura(c, y0, y1):
    """mediana da espessura (soma da cobertura) das hastes verticais e das barras horizontais; densidade de tinta da linha"""
    s = c[y0:y1]; h = tracos(s, 1); v = tracos(s, 0)
    h = h[(h > 1.0) & (h < 5.5)]; v = v[(v > 1.0) & (v < 5.5)]
    cols = np.where((s > 0.5).any(0))[0]
    return dict(haste_vertical=round(float(np.median(h)), 2), barra_horizontal=round(float(np.median(v)), 2),
                densidade=round(float(s.sum() / ((cols.max() - cols.min() + 1) * M.CAP)), 3))


def branco_en(k, d):
    """branco real das letras do EN, tirado dos pixels (fundo = cor do brilho sob o texto); tende a superestimar um pouco"""
    m = d["a"][..., :3].min(-1); m0 = float(np.median(m[d["valido"] & (d["ag"] > 0.3)]))
    return np.clip((m - m0) / (255 - m0), 0, 1)


def branco_r1(k):
    """camada de texto da rodada 1 (peso 672, largura 77,99) — refeita pelo mesmo código"""
    T = np.zeros((128 * M.K, 128 * M.K), np.float32)
    for txt, yt in zip(LINHAS_PT[k], (42.12, 72.25)):
        T2, _, _ = M.cobre(txt, 77.99, 672.0, M.CAP, -0.8, yt, x_centro=64.0); T = np.maximum(T, T2)
    return M.reduz(T)


def medir(x):
    branco = (x[..., :3].min(-1) >= 170) & (x[..., 3] >= 200)
    proj = branco.sum(1); ys = np.where(proj > 0)[0]
    faixas = []; a = b = ys[0]
    for y in ys[1:]:
        if y > b + 1:
            faixas.append((a, b)); a = y
        b = y
    faixas.append((a, b))
    linhas = []
    for a, b in faixas:
        if b - a < 6:
            continue
        rows = proj[a:b + 1]; corpo = np.where(rows >= 0.25 * rows.max())[0]
        y0, y1 = a + corpo.min(), a + corpo.max()
        cols = np.where(branco[a:b + 1].any(0))[0]
        linhas.append(dict(topo=int(y0), base=int(y1), altura_letra=int(y1 - y0 + 1), x=[int(cols.min()), int(cols.max())], largura=int(cols.max() - cols.min() + 1)))
    linhas = [l for l in linhas if l["altura_letra"] >= 10]
    caixa = dict(x=[min(l["x"][0] for l in linhas), max(l["x"][1] for l in linhas)], y=[min(l["topo"] for l in linhas), max(l["base"] for l in linhas)])
    caixa["largura"] = caixa["x"][1] - caixa["x"][0] + 1; caixa["altura"] = caixa["y"][1] - caixa["y"][0] + 1
    return dict(linhas=linhas, distancia_entre_linhas=int(linhas[1]["topo"] - linhas[0]["base"] - 1), caixa_texto=caixa)


def main():
    D = {k: M.decompor(k) for k in (102, 103)}
    med = {}
    for k, itens in CARDS.items():
        Fen = np.clip(np.load(N / f"spray_EN{k}.npy"), 0, 1)
        brancos = {"EN": branco_en(k, D[k]), itens[1][0]: np.load(R2 / f"camada_texto_{k}.npy"), itens[2][0]: np.load(R3 / f"camada_texto_{k}.npy"),
                   itens[3][0]: np.load(N / f"camada_texto_{k}.npy")}
        for nome, p in itens:
            m = medir(rgba(p))
            c = brancos[nome]
            m["branco_das_letras"] = dict(linha1=espessura(c, 40, 60), linha2=espessura(c, 70, 90))
            o = dict(pico_alfa=int(round(Fen.max() * 255)))
            for fr in (0.5, 0.25):
                ys, xs = np.where(Fen >= fr * Fen.max())
                o[f"{int(fr * 100)}% do pico"] = dict(largura=int(xs.max() - xs.min() + 1), altura=int(ys.max() - ys.min() + 1))
            m["spray_camada"] = o
            med[f"{k} {nome}"] = m
        cs = np.load(N / f"camada_texto_EN{k}_saira.npy")
        med[f"{k} EN"]["branco_das_letras_saira_equivalente"] = dict(linha1=espessura(cs, 40, 60), linha2=espessura(cs, 70, 90))
    json.dump(med, open(N / "medidas_comparativas.json", "w"), indent=1, ensure_ascii=False)
    with open(N / "medidas_comparativas.tsv", "w", encoding="utf-8") as fh:
        fh.write("card\taltura letra L1/L2\tdistância entre linhas\tlargura L1/L2\tcaixa do texto\thaste vertical L1/L2\tbarra horizontal L1/L2\t"
                 "densidade de tinta L1/L2\tspray 50%/25% do pico\n")
        for n, m in med.items():
            L = m["linhas"]; b = m["branco_das_letras"]; c = m["spray_camada"]
            fh.write(f"{n}\t{L[0]['altura_letra']}/{L[1]['altura_letra']}\t{m['distancia_entre_linhas']}\t{L[0]['largura']}/{L[1]['largura']}\t"
                     f"{m['caixa_texto']['largura']}×{m['caixa_texto']['altura']}\t{b['linha1']['haste_vertical']}/{b['linha2']['haste_vertical']}\t"
                     f"{b['linha1']['barra_horizontal']}/{b['linha2']['barra_horizontal']}\t{b['linha1']['densidade']}/{b['linha2']['densidade']}\t"
                     f"{c['50% do pico']['largura']}×{c['50% do pico']['altura']} / {c['25% do pico']['largura']}×{c['25% do pico']['altura']}\n")
            if "branco_das_letras_saira_equivalente" in m:
                b = m["branco_das_letras_saira_equivalente"]
                fh.write(f"{n} (mesma régua: Saira ajustada ao EN)\t\t\t\t\t{b['linha1']['haste_vertical']}/{b['linha2']['haste_vertical']}\t"
                         f"{b['linha1']['barra_horizontal']}/{b['linha2']['barra_horizontal']}\t{b['linha1']['densidade']}/{b['linha2']['densidade']}\t\n")
    # ---- 1× e ampliado
    for nome_f, s in (("1x", 1), ("comparacao", 4)):
        rows = []
        for k, itens in CARDS.items():
            for bg, nb in (((255, 255, 255), "branco"), ((24, 24, 24), "escuro")):
                rows.append(lin([rot(amp(sobre(rgba(p), bg), s), f"{k} {n}" + (f" — {nb}" if s > 1 else "")) for n, p in itens]))
        Image.fromarray(col(rows)).save(F / f"ORN102_103_aluna_en_{nome_f}.png")
    rows = []
    for k, itens in CARDS.items():
        for n, p in itens:
            rows.append(rot(amp(sobre(rgba(p), (255, 255, 255))[34:96], 6), f"{k} {n} (6×)"))
    Image.fromarray(col(rows)).save(F / "ORN102_103_aluna_en_zoom.png")
    # ---- só a fumaça + marca (camada do spray, sem texto e sem brilho)
    v = json.load(open(N / "validacao_EN.json")); mp = json.load(open(N / "medidas.json")); mp2 = json.load(open(R2 / "medidas.json"))
    def fumaca(k, mw, vazada):
        Fen = np.load(N / f"spray_EN{k}.npy"); f = v[str(k)]["marca_EN"]["alfa_constante_letras"] / 255
        letra = np.minimum(f, 0.5 * np.clip(Fen, 0, 1)) if vazada else f
        Ab = np.clip(Fen * (1 - mw) + letra * mw, 0, 1)
        return np.dstack([np.broadcast_to(D[k]["C"], (128, 128, 3)), Ab[..., None] * 255])
    rows = []; masc = []
    for k in (102, 103):
        d = D[k]
        en = np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), np.clip(d["Ab"], 0, 1)[..., None] * 255]).astype(float)
        en_img = sobre(en, (255, 255, 255)); en_img[~d["valido"]] = (150, 150, 150)
        r = [rot(amp(en_img, 3), f"{k} EN — fumaça + marca (cinza = texto/brilho)"),
             rot(amp(sobre(fumaca(k, np.load(R2 / f"camada_marca_{k}.npy"), k == 103), (255, 255, 255)), 3), f"{k} anterior (rodada 2)"),
             rot(amp(sobre(fumaca(k, np.load(R3 / f"camada_marca_{k}.npy"), k == 103), (255, 255, 255)), 3), f"{k} atual (rodada 3)"),
             rot(amp(sobre(fumaca(k, np.load(N / f"camada_marca_{k}.npy"), k == 103), (255, 255, 255)), 3), f"{k} NOVA (meio-termo)")]
        rows.append(lin(r))
        # máscaras: EN = letras da marca medidas nos pixels (alfa ≈ 64 constante); PT = camada da marca
        mEN = ((np.abs(d["Ab"] * 255 - v[str(k)]["marca_EN"]["alfa_constante_letras"]) < 8) & d["valido"]).astype(float)
        masc.append(lin([rot(amp(cinza(mEN), 4), f"{k} EN — letras da marca medidas (só as partes visíveis)"),
                         rot(amp(cinza(np.load(R2 / f"camada_marca_{k}.npy")), 4), f"{k} rodada 2"),
                         rot(amp(cinza(np.load(R3 / f"camada_marca_{k}.npy")), 4), f"{k} rodada 3"),
                         rot(amp(cinza(np.load(N / f"camada_marca_{k}.npy")), 4), f"{k} NOVA")]))
    t = []
    ref = mp["103"]["marca_dagua"]["referencia_HIGH"]
    t.append(f"HIGH do EN (medido): versal ≈ 30 px, haste 7 px → densidade {ref['densidade']} (= rodada 3); rodada 2: {ref['densidade_rodada2']}; NOVA: alvo {ref['densidade_alvo_meio_termo']} (média)")
    for k in ("102", "103"):
        a = mp[k]["marca_dagua"]
        t.append(f"{k} NOVA: " + " / ".join(l["palavra"] for l in a["linhas"]) + f" — versal {a['versal_px']} px, haste {a['haste_px']} px, densidade {a['densidade']}, "
                 + "x " + "; ".join(f"{l['x'][0]}–{l['x'][1]}" for l in a["linhas"]))
    t.append(f"texto principal: rodada 2 e 3 = peso 600; NOVA = peso {M.PESO_PT:.0f} (entre 600 e o 672 da rodada 1)")
    im = Image.new("RGB", (1300, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i_, tt in enumerate(t):
        dr.text((4, 4 + 22 * i_), tt, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "ORN102_103_aluna_en_fumaca.png")
    Image.fromarray(col(masc)).save(F / "ORN102_103_aluna_en_marca_mascaras.png")
    # ---- guias
    rows = []
    for k, itens in CARDS.items():
        r = []
        Fen = np.clip(np.load(N / f"spray_EN{k}.npy"), 0, 1)
        for n, p in itens:
            x = rgba(p); m = med[f"{k} {n}"]
            im = Image.fromarray(amp(sobre(x, (255, 255, 255)), 4)); dr = ImageDraw.Draw(im)
            for L in m["linhas"]:
                for y in (L["topo"], L["base"] + 1):
                    dr.line([(0, y * 4), (511, y * 4)], fill=(220, 0, 160), width=1)
            for fr, cor in ((0.5, (0, 90, 255)), (0.25, (0, 170, 0))):
                cs, _ = cv2.findContours((Fen >= fr * Fen.max()).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                for c_ in cs:
                    pts = [(int(q[0][0]) * 4 + 2, int(q[0][1]) * 4 + 2) for q in c_]
                    if len(pts) > 1:
                        dr.line(pts + [pts[0]], fill=cor, width=2)
            L = m["linhas"]
            dr.text((4, 4), f"letra {L[0]['altura_letra']}/{L[1]['altura_letra']} px · entre linhas {m['distancia_entre_linhas']} px", fill=(0, 0, 0), font=FT)
            r.append(rot(np.array(im), f"{k} {n}"))
        rows.append(lin(r))
    Image.fromarray(col(rows)).save(F / "ORN102_103_aluna_en_guias.png")
    # ---- o que NÃO podia mudar: texto principal e spray idênticos à rodada 2
    for k in (102, 103):
        print(k, "spray igual (camada única spray_EN), texto principal mudou só no peso")
    print(open(N / "medidas_comparativas.tsv", encoding="utf-8").read())


if __name__ == "__main__":
    main()
