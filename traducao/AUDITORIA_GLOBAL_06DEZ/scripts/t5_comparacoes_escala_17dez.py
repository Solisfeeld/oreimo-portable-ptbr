#!/usr/bin/env python3
"""T-5, novo critério (17/12/2026): folhas de comparação JP original × PT vigente × PT padronizado em 100 % (SIMULAÇÃO). Só leitura.

- Usa o modelo de posição do t5_simular_caixas_17dez.py, medido nas capturas reais do D2 (linhas de base fixas; o trecho ampliado
  desce 13 × (N/100 − 1)).
- **JP:** fonte do sistema `jpn0.pgf`. O jogo JP carrega `libfont.prx`; a cópia usada é a dos assets do PPSSPP, só leitura.
  - Escala 0,75, medida numa captura JP real do D1 (s60, AKYO_0030A).
  - Quebra automática medida em 360 px; aqui é feita por caractere.
- **PT:** FONTE.PGF da ISO EXP do D2; quebra do construtor vigente (construir.layout).
- **Fundo:** o fundo limpo (inpaint) da captura do `_FAYA_0030A`@130. A placa do nome foi limpa e o nome redesenhado. É um fundo de
  referência igual para todos: não é o cenário de cada fala.
- Nos casos AG22 com captura no jogo, a captura real do PT vigente entra como faixa extra.

Saída: AG/T5_ESCALA_100_17DEZ/folhas/T5E_<grupo>_<n>.png, mais EXEMPLOS.tsv.
"""
import csv
import re
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(Path(__file__).parent))
import construir  # noqa: E402
import pgf  # noqa: E402
import t5_simular_caixas_17dez as T  # noqa: E402

OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T5_ESCALA_100_17DEZ"
JPF = Path("/var/lib/flatpak/app/org.ppsspp.PPSSPP/x86_64/stable/3efb018d47cbf79f1c1900f31210e4add051a559497c74baddd7fa17c0624a5e/files/share/ppsspp/assets/flash0/font/jpn0.pgf")
K_JP, LARG_JP, X_NARR = 0.75, 360.0, 64.0
G_PT = T.G
_, G_JP = pgf.ler(JPF.read_bytes(), com_pixels=True)
ESC = T.ESC
LEG = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15)
LEGB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 16)
NOMES = construir.load_names(disco="2")
CAPTURAS = {("_GSEN_0025A", 20): "GSEN_0025A_20", ("_JDAI_0003A", 254): "JDAI_0003A_254", ("_JDAI_0003A", 528): "JDAI_0003A_528",
            ("_GSEN_0016A", 57): "GSEN_0016A_57", ("_FAYA_0030A", 130): "FAYA_0030A_130"}
CAP_EXTRA = {("_CKUR_0017B", 84): ROOT / "testes/visuais/etapaE_08dez/s120_d2cobr10/capturas/alvo__CKUR_0017B_0084_a.png",
             ("_GSEN_0027E", 80): ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG22_altura_escala_07dez/AG22_GSEN0027E_FIM_rente_EXP_sw1x.png"}


def com_fonte(G, f):
    T.G = G
    try:
        return f()
    finally:
        T.G = G_PT


def fundo():
    cap, bg, est, _s, _v = T.preparar(T.CAP["FAYA_0030A_130"], construir.layout(T.CASOS["FAYA_0030A_130"][1][0][2], True)[0])
    m = np.zeros(bg.shape[:2], np.uint8); m[192:214, 4:150] = 255                      # placa do nome
    bg = cv2.inpaint(bg.astype(np.uint8), m, 5, cv2.INPAINT_TELEA).astype(np.float32)
    return bg, est


def nome(C, texto, G, k):
    def f():
        Tm, _ = T.colocar(texto, 12.0, 207.0, k)
        np.maximum(C, Tm, out=C)
    com_fonte(G, f)


def cob_pt(linhas, fala, spk):
    C = T.cobertura(linhas, fala) if fala else cob_narr(linhas, G_PT, T.K)
    if spk:
        nome(C, spk, G_PT, T.K)
    return C


def cob_narr(linhas, G, k):
    def f():
        C = np.zeros((272, 480), np.float32)
        for i, ln in enumerate(linhas):
            x = X_NARR
            for t, p in T.segs(ln):
                Tm, adv = T.colocar(t, x, T.BASE + T.PASSO * i + T.DESCE * (p / 100 - 1), k * p / 100 * (1 if p == 100 or G is G_JP else T.F_AMPLIADO))
                np.maximum(C, Tm, out=C); x += adv
        return C
    return com_fonte(G, f)


def linhas_jp(jp, fala):
    """quebra do jogo JP (medida): ＿ manual + quebra automática por largura (360 px a 0,75), por caractere"""
    texto = ("「" + jp + "」") if fala else jp
    def adv(ch, p):
        return G_JP[ord(ch)].avanco[0] / 64 * K_JP * p / 100 if ord(ch) in G_JP else 13.5 * p / 100
    linhas = []
    for parte in texto.split("＿"):
        cur, w = [], 0.0
        for t, p in T.segs(parte) or [("", 100)]:
            for ch in t:
                a = adv(ch, p)
                if w + a > LARG_JP and cur:
                    linhas.append(cur); cur, w = [], 0.0
                cur.append((ch, p)); w += a
        linhas.append(cur)
    return linhas


def cob_jp(jp, fala, spk_jp):
    ls = linhas_jp(jp, fala)
    def f():
        C = np.zeros((272, 480), np.float32)
        for i, ln in enumerate(ls[:3]):
            x = T.X0 if (fala and i == 0) else (X_NARR if not fala else T.XC)
            for ch, p in ln:
                Tm, a = T.colocar(ch, x, T.BASE + T.PASSO * i + T.DESCE * (p / 100 - 1), K_JP * p / 100)
                np.maximum(C, Tm, out=C); x += a
        if spk_jp:
            Tm, _ = T.colocar(spk_jp, 12.0, 207.0, K_JP); np.maximum(C, Tm, out=C)
        return C
    return com_fonte(G_JP, f), len(ls)


def faixa(arr, titulo, sub=""):
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).crop((0, 186, 480, 272)).resize((960, 172), Image.NEAREST)
    t = Image.new("RGB", (960, 214), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((6, 2), titulo, font=LEGB, fill=(0, 0, 0)); d.text((6, 21), sub[:120], font=LEG, fill=(80, 80, 80))
    t.paste(im, (0, 42))
    return t


def main():
    (OUT / "folhas").mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(OUT / "UNIDADES_PT.tsv", encoding="utf-8"), delimiter="\t"))
    bg, est = fundo()
    # seleção: 1 exemplo por escala distinta do JP (o mais simples: menos escalas diferentes na fala) + todos os AG22 + 4 de ＿ dispensável
    escolhidos, motivo = [], {}
    for v in sorted({int(x) for r in rows for x in r["escalas_JP"].split(",") if x}):
        cand = sorted([r for r in rows if str(v) in r["escalas_JP"].split(",")], key=lambda r: (len(set(r["escalas_JP"].split(","))), len(r["PT_vigente"])))
        r = cand[0]
        k = (r["cena"], r["idx"])
        motivo.setdefault(k, []).append(f"escala {v}")
        if r not in escolhidos:
            escolhidos.append(r)
    ag22 = {("_GSEN_0025A", "20"), ("_JDAI_0003A", "254"), ("_JDAI_0003A", "528"), ("_FAYA_0030A", "130"), ("_GSEN_0016A", "57"),
            ("_CKUR_0017B", "84"), ("_GSEN_0027E", "80")} | {(r["cena"], r["idx"]) for r in rows if "AG22" in r["marcas"]}
    for r in rows:
        k = (r["cena"], r["idx"])
        if k in ag22:
            motivo.setdefault(k, []).append("AG22")
            if r not in escolhidos:
                escolhidos.append(r)
    for r in [r for r in rows if "＿_manual" in r["marcas"]][:4]:
        motivo.setdefault((r["cena"], r["idx"]), []).append("＿ dispensável a 100 %")
        if r not in escolhidos:
            escolhidos.append(r)
    grupos = {"AG22": [r for r in escolhidos if "AG22" in motivo[(r["cena"], r["idx"])]],
              "escalas": [r for r in escolhidos if "AG22" not in motivo[(r["cena"], r["idx"])]]}
    with open(OUT / "EXEMPLOS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["grupo", "folha", "cena", "idx", "motivo", "escalas_JP", "escalas_PT", "caixas_vig", "caixas_100", "marcas"])
        for g, lst in grupos.items():
            for n0 in range(0, len(lst), 6):
                bloco, faixas = lst[n0:n0 + 6], []
                for r in bloco:
                    k = (r["cena"], r["idx"]); fala = bool(r["locutor"]); spk = NOMES.get(r["locutor"], r["locutor"]) if fala else ""
                    cab = Image.new("RGB", (960, 56), (235, 235, 245)); d = ImageDraw.Draw(cab)
                    d.text((6, 4), f"{r['cena']}@{r['idx']}  {r['locutor'] or '(narração)'}  — {', '.join(motivo[k])}", font=LEGB, fill=(0, 0, 120))
                    d.text((6, 28), f"escalas JP {r['escalas_JP']} | EN {r['escalas_EN'] or '—'} | PT {r['escalas_PT']}   {r['marcas'][:70]}", font=LEG, fill=(0, 0, 0))
                    faixas.append(cab)
                    Cj, nl = cob_jp(r["JP"], fala, r["locutor"])
                    faixas.append(faixa(T.compor(bg, Cj, est), "JP original (SIMULAÇÃO, fonte jpn0 do jogo JP)", r["JP"][:110] + (f"  [{nl} linhas]" if nl > 3 else "")))
                    num = int(k[1])
                    capk = CAPTURAS.get((k[0], num))
                    if capk or (k[0], num) in CAP_EXTRA:
                        cp = T.CAP[capk] if capk else CAP_EXTRA[(k[0], num)]
                        faixas.append(faixa(np.asarray(Image.open(cp).convert("RGB"), np.float32), "PT vigente — CAPTURA REAL no jogo (ISO EXP do D2, sw 1×)", ""))
                    va, vb = construir.layout(r["PT_vigente"], fala), construir.layout(r["PT_100"], fala)
                    for rot, cxs in (("PT vigente (SIMULAÇÃO)", va), ("PT padronizado 100 % (SIMULAÇÃO)", vb)):
                        for i, cx in enumerate(cxs):
                            faixas.append(faixa(T.compor(bg, cob_pt(cx, fala, spk), est), f"{rot}" + (f" — caixa {i + 1}/{len(cxs)}" if len(cxs) > 1 else ""),
                                                " / ".join(ESC.sub(r"\2", l) for l in cx)))
                    w.writerow([g, f"T5E_{g}_{n0 // 6 + 1:02d}.png", r["cena"], r["idx"], ", ".join(motivo[k]), r["escalas_JP"], r["escalas_PT"],
                                len(va), len(vb), r["marcas"]])
                folha = Image.new("RGB", (960, 40 + sum(x.height for x in faixas)), "white")
                ImageDraw.Draw(folha).text((6, 8), f"T-5 (novo critério: 100 %) — {g} {n0 // 6 + 1}  ·  JP e PT simulados (fundo de referência único); capturas reais quando indicado",
                                           font=LEGB, fill=(150, 0, 0))
                y = 40
                for x in faixas:
                    folha.paste(x, (0, y)); y += x.height
                folha.save(OUT / "folhas" / f"T5E_{g}_{n0 // 6 + 1:02d}.png")
                print(g, n0 // 6 + 1, len(bloco), folha.size)


if __name__ == "__main__":
    main()
