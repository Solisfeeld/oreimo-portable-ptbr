#!/usr/bin/env python3
"""E4 / AG06 — SIMULAÇÃO visual das descrições O.R.E. revisadas (NÃO é captura do PPSSPP).

Fundo: painel No. 01 da captura JP do D2 (sem descrição e sem ícone), em
AG06_dicas_sobre_icone/evidencias_jogo/JP_D2_original_Dicas_No01_05_07_48_49_50_sw1x.png.
Cabeçalho, selo "página" e rodapé: da captura PT. Ícones: recortados das capturas JP (o do No. 50 é o JP 腐, não o PT "PoDRE",
porque na captura PT o ícone está coberto pelo texto antigo) (No. 05 = token 2598, No. 07 = 2606, No. 48 = 2747, No. 50 = 2755); nas demais páginas a
região do ícone (x 296–440, y 40–170) é só marcada com um retângulo tracejado. O D1 usa o mesmo fundo (não há captura das Dicas do D1).
Texto: glifos da fonte aprovada (FONTE_A_agudo_v1_desl2.pgf), preto, reduzidos à escala medida na captura PT
(evidencias_jogo/PT_D2_22NOV_ap_Dicas_No50_sw1x.png); x0, entrelinha e escala são calibrados por busca contra essa captura e impressos.

Saídas (AG06_dicas_sobre_icone/revisao_E4/simulacao/): SIM_icones_reais_antes_depois.png, SIM_texto_alterado_antes_depois_{1,2}.png,
SIM_D{1,2}_folha_{n}.png (todas as páginas, versão revisada). Só leitura dos vigentes.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import pgf  # noqa: E402

AG06 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG06_dicas_sobre_icone"
SAI = AG06 / "revisao_E4/simulacao"
FONTE = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf"
CAP_JP = AG06 / "evidencias_jogo/JP_D2_original_Dicas_No01_05_07_48_49_50_sw1x.png"
CAP_PT = AG06 / "evidencias_jogo/PT_D2_22NOV_ap_Dicas_No50_sw1x.png"
ICONES = {(2, "2598"): (1, 0), (2, "2606"): (2, 0), (2, "2747"): (0, 1), (2, "2755"): (2, 1)}   # token -> (coluna, linha) na captura JP
ICONE_CAIXA = (293, 30, 480, 172)
LEG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
LEG_B = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)

_, G = pgf.ler(FONTE.read_bytes(), com_pixels=True)


def alfa_linha(s, escala):
    """máscara (0–255) de uma linha na escala do jogo; retorna (img L, deslocamento do topo em relação à linha de base)"""
    asc, desc = 30, 10
    larg = int(sum(G[ord(ch)].avanco[0] for ch in s if ord(ch) in G) / 64) + 8
    a = np.zeros((asc + desc, larg), np.float32)
    pen = 2.0
    for ch in s:
        g = G.get(ord(ch))
        if g is None:
            raise KeyError(f"glifo ausente na PGF: {ch!r}")
        if g.w and g.h:
            px = np.frombuffer(g.pixels, np.uint8).reshape(g.h, g.w).astype(np.float32) * 17
            x, y = int(round(pen)) + g.left, asc - g.top
            reg = a[y:y + g.h, x:x + g.w]
            np.maximum(reg, px[:reg.shape[0], :reg.shape[1]], out=reg)
        pen += g.avanco[0] / 64
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "L")
    nw, nh = max(1, round(im.width * escala)), max(1, round(im.height * escala))
    return im.resize((nw, nh), Image.LANCZOS), asc * escala


def desenhar_texto(base, s, x, y_base, escala, cor=(0, 0, 0), contorno=None):
    m, topo = alfa_linha(s, escala)
    pos = (int(round(x)), int(round(y_base - topo)))
    if contorno:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    base.paste(Image.new("RGB", m.size, contorno), (pos[0] + dx, pos[1] + dy), m)
    base.paste(Image.new("RGB", m.size, cor), pos, m)


def tile(img, col, lin):
    return img.crop((col * 480, lin * 272, col * 480 + 480, lin * 272 + 272)).convert("RGB")


def calibrar(cap_pt, linhas_pt):
    """busca escala, x0, base da 1ª linha e entrelinha que melhor reproduzem a captura PT (região à esquerda do ícone)"""
    alvo = np.asarray(cap_pt.convert("L"), np.float32)[75:200, 50:290]
    fundo_branco = Image.new("RGB", (480, 272), (255, 255, 255))
    melhor = None
    for escala in (0.665, 0.67, 0.675, 0.68):
        for y0 in np.arange(88, 93.01, 0.5):
            for passo in (23.5, 24.0, 24.5):
                for x0 in (54.5, 55, 55.5, 56, 56.5, 57):
                    im = fundo_branco.copy()
                    for k, l in enumerate(linhas_pt[:5]):
                        desenhar_texto(im, l, x0, y0 + k * passo, escala)
                    sim = np.asarray(im.convert("L"), np.float32)[75:200, 50:290]
                    # compara só a tinta (pixels escuros); o fundo da captura não é branco
                    err = np.mean(((sim < 128) != (alvo < 90)).astype(np.float32))
                    if melhor is None or err < melhor[0]:
                        melhor = (err, escala, x0, y0, passo)
    return melhor


def calibrar_titulo(cap_pt, titulo, x0):
    """escala e base do título (amarelo) contra a captura PT"""
    a = np.asarray(cap_pt, np.int32)
    alvo = ((a[..., 0] > 200) & (a[..., 1] > 200) & (a[..., 2] < 80))[35:70, 50:300]
    melhor = None
    for escala in np.arange(0.76, 0.86, 0.01):
        for yb in np.arange(50, 57.01, 0.5):
            im = Image.new("RGB", (480, 272), (255, 255, 255))
            desenhar_texto(im, titulo, x0, yb, float(escala))
            sim = (np.asarray(im.convert("L")) < 128)[35:70, 50:300]
            err = np.mean(sim != alvo)
            if melhor is None or err < melhor[0]:
                melhor = (err, round(float(escala), 3), float(yb))
    return melhor


# partes da interface já em PT, tiradas da captura PT (sem texto de descrição nessas áreas): cabeçalho, selo "página", rodapé
UI_PT = [(0, 0, 480, 36), (0, 36, 54, 84), (0, 244, 480, 272)]


def pagina(fundo, icones_img, chave, titulo, linhas, P, marcar=True, rotulo=None):
    im = fundo.copy()
    for cx in UI_PT:
        im.paste(P["cap_pt"].crop(cx), cx[:2])
    d = ImageDraw.Draw(im)
    if chave in ICONES:
        col, lin = ICONES[chave]
        im.paste(tile(icones_img, col, lin).crop(ICONE_CAIXA), ICONE_CAIXA[:2])
    elif marcar:
        for x in range(296, 441, 6):
            d.line((x, 40, x + 3, 40), fill=(220, 0, 0)); d.line((x, 170, x + 3, 170), fill=(220, 0, 0))
        for y in range(40, 171, 6):
            d.line((296, y, 296, y + 3), fill=(220, 0, 0)); d.line((440, y, 440, y + 3), fill=(220, 0, 0))
    if titulo:
        desenhar_texto(im, titulo, P["x0"], P["y_tit"], P["escala_tit"], cor=(255, 255, 0), contorno=(70, 70, 0))
    for k, l in enumerate(linhas):
        desenhar_texto(im, l, P["x0"], P["y0"] + k * P["passo"], P["escala"])
    return im, (rotulo or "SIMULAÇÃO — não é captura do PPSSPP")


def grade(imgs, cols, titulo):
    """imgs = [(imagem 480×272, legenda)]; a legenda vai numa faixa abaixo da imagem (não cobre a tela)"""
    w, h, fx = 480, 272, 18
    lin = (len(imgs) + cols - 1) // cols
    out = Image.new("RGB", (cols * (w + 8) + 8, lin * (h + fx + 8) + 34), (40, 40, 40))
    d = ImageDraw.Draw(out)
    d.text((8, 8), titulo, fill=(255, 255, 255), font=LEG_B)
    for i, (im, leg) in enumerate(imgs):
        x, y = 8 + (i % cols) * (w + 8), 34 + (i // cols) * (h + fx + 8)
        out.paste(im, (x, y))
        d.text((x + 2, y + h + 2), leg, fill=(255, 255, 255), font=LEG)
    return out


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    cap_jp = Image.open(CAP_JP).convert("RGB")
    cap_pt = Image.open(CAP_PT).convert("RGB")
    fundo = tile(cap_jp, 0, 0)

    rev, titulos = {}, {}
    with open(AG06 / "revisao_E4/REVISAO_DICAS_D1_D2.tsv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rev[(int(r["disco"]), r["token"])] = r
    for d in (1, 2):
        with open(ROOT / f"traducao/disco{d}/sistema/envpsp.tsv", encoding="utf-8", newline="") as f:
            for r in csv.reader(f, delimiter="\t"):
                if r[0].isdigit():
                    titulos[(d, r[0])] = (r[1], r[3])

    def titulo(chave):
        """título = token anterior mais próximo sem quebra no JP (algumas entradas têm 2 descrições: 2596 -> 2598 e 2599)"""
        for k in range(int(chave[1]) - 1, int(chave[1]) - 6, -1):
            t = titulos.get((chave[0], str(k)))
            if t and "_" not in t[0] and t[1]:
                return t[1]
        return ""

    err, escala, x0, y0, passo = calibrar(cap_pt, rev[(2, "2755")]["pt_anterior"].split("_"))
    et, esc_t, y_t = calibrar_titulo(cap_pt, titulo((2, "2755")), x0)
    P = dict(escala=escala, x0=x0, y0=y0, passo=passo, escala_tit=esc_t, y_tit=y_t, cap_pt=cap_pt)
    print(f"calibração: escala {escala}, x0 {x0}, base da linha 1 {y0}, entrelinha {passo}, divergência de tinta {err:.4f}; "
          f"título: escala {esc_t}, base {y_t}, divergência {et:.4f}")

    # 0) controle: a página antiga do No. 50 simulada x a captura real (valida o simulador)
    ctrl = pagina(fundo, cap_jp, (2, "2755"), titulo((2, "2755")), rev[(2, "2755")]["pt_anterior"].split("_"), P,
                  rotulo="SIMULAÇÃO do texto ANTIGO (controle)")
    real = (cap_pt.copy(), "CAPTURA REAL PPSSPP (22NOV_ap, sw 1×)")
    grade([real, ctrl], 2, "Controle do simulador: captura real × simulação do mesmo texto (No. 50, D2 2755)").save(
        SAI / "SIM_controle_captura_x_simulacao.png")

    # 1) ícones reais, antes × depois
    imgs = []
    for ch in ICONES:
        r = rev[ch]
        imgs.append(pagina(fundo, cap_jp, ch, titulo(ch), r["pt_anterior"].split("_"), P, rotulo=f"ANTES — D2 {ch[1]} (SIMULAÇÃO)"))
        imgs.append(pagina(fundo, cap_jp, ch, titulo(ch), r["pt_revisado"].split("_"), P, rotulo=f"DEPOIS — D2 {ch[1]} (SIMULAÇÃO)"))
    grade(imgs, 2, "AG06 / E4 — páginas com ícone real (recortado da captura JP): texto vigente × proposta").save(
        SAI / "SIM_icones_reais_antes_depois.png")

    # 2) páginas com texto alterado (reformulação/ajuste), antes × depois
    alt = [ch for ch, r in rev.items() if r["mesmas_palavras"] != "sim"]
    for n, i in enumerate(range(0, len(alt), 8), 1):
        imgs = []
        for ch in alt[i:i + 8]:
            r = rev[ch]
            imgs.append(pagina(fundo, cap_jp, ch, titulo(ch), r["pt_anterior"].split("_"), P,
                               rotulo=f"ANTES — D{ch[0]} {ch[1]} (SIMULAÇÃO)"))
            imgs.append(pagina(fundo, cap_jp, ch, titulo(ch), r["pt_revisado"].split("_"), P,
                               rotulo=f"DEPOIS — D{ch[0]} {ch[1]} — texto alterado (SIMULAÇÃO)"))
        grade(imgs, 2, f"AG06 / E4 — páginas com redação alterada ({n}): vigente × proposta; tracejado = região do ícone").save(
            SAI / f"SIM_texto_alterado_antes_depois_{n}.png")

    # 3) todas as páginas, versão revisada
    for d in (1, 2):
        chs = sorted((ch for ch in rev if ch[0] == d), key=lambda c: int(c[1]))
        for n, i in enumerate(range(0, len(chs), 20), 1):
            imgs = [pagina(fundo, cap_jp, ch, titulo(ch), rev[ch]["pt_revisado"].split("_"), P,
                           rotulo=f"D{d} {ch[1]} — proposta (SIMULAÇÃO)") for ch in chs[i:i + 20]]
            grade(imgs, 4, f"AG06 / E4 — D{d}, folha {n}: todas as páginas revisadas (SIMULAÇÃO; fundo e ícones das capturas D2 JP)").save(
                SAI / f"SIM_D{d}_folha_{n}.png")
    print("ok:", sorted(p.name for p in SAI.glob("*.png")))


if __name__ == "__main__":
    main()
