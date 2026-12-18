#!/usr/bin/env python3
"""D1 ICON0.PNG — "DADOS DE INSTALAÇÃO" reproduzido da REFERÊNCIA DO FIGMA do Mike (18/11; referência definitiva).
Nenhuma decisão artística: o texto (fonte, tamanho, espaçamento, posição) vem da captura do Figma.
  1. registro da captura na textura JP pela região do logotipo (idêntica): escala/deslocamento por mínimo erro de área
     (Nelder-Mead) → textura (x, y) ↔ captura (tx + x·sx, ty + y·sy);
  2. na captura, só a faixa entre as guias rosa (exclusive) entra; a guia azul vertical (centro) é removida por inpaint
     antes da extração; as guias não vão para a textura;
  3. cobertura do texto = (255 − luminância) / (255 − luminância da cor sólida do texto), na captura;
  4. levada à textura por média de área (8×8 amostras por pixel, a mesma transformação do registro);
  5. textura = ícone JP; faixa da legenda JP (y 63–77) → branco; texto = branco × (1 − c) + cor × c (cor sólida medida no
     Figma). Logotipo, cores, fundo e traço (y 78–79) = JP.
  build/venv/bin/python icon0_figma.py
"""
import json, shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy.optimize import minimize

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
REF = OUT / "referencias_mike/ICON0_figma_DADOS_DE_INSTALACAO.png"
SAI = OUT / "candidatas/d1"; HIST = OUT / "candidatas/_HISTORICO_ICON0"
SUB = 8
ALTURA_INFO = {}
CEDILHA_ATE_Y = 77.7                 # borda de baixo da cedilha original (desenho intacto) encosta no traço verde (y 78): o CORPO das letras ganha altura (Mike, 18/11)
AFINAR_X, AFINAR_Y = 0.10, 0.45       # recuo por lado (px da textura) das hastes / barras — traço dos kanas JP; ver main


def amostra(img, p, y0, y1, sub=4):
    """média de área da imagem da captura sobre os pixels de textura das linhas y0..y1-1 (todas as colunas)"""
    sx, sy, tx, ty = [float(v) for v in p]
    Y, X = np.mgrid[y0:y1, 0:144].astype(np.float32)
    o = (np.arange(sub) + 0.5) / sub
    acc = np.zeros(Y.shape + img.shape[2:], np.float32)
    for dy in o:
        for dx in o:
            u = (tx + (X + dx) * sx - 0.5).astype(np.float32); v = (ty + (Y + dy) * sy - 0.5).astype(np.float32)
            acc += cv2.remap(img, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return acc / (sub * sub)


def main():
    cap = np.array(Image.open(REF).convert("RGB")).astype(np.float32)
    jp_img = Image.open(ROOT / "build/extraido/disco1_jp/ICON0.PNG"); modo = jp_img.mode
    jp = np.array(jp_img.convert("RGB")).astype(np.float32)
    # 1. registro pelo logotipo (linhas 0–60 da textura)
    clara = cap.max(-1) > 60; ys, xs = np.where(clara)
    erro = lambda p: float(np.abs(amostra(cap, p, 0, 61) - jp[:61]).mean())
    best = None
    for sx in np.arange(2.0, 2.2, 0.02):
        for sy in np.arange(2.0, 2.25, 0.02):
            p = [sx, sy, float(xs.min()), float(ys.min())]; e = erro(p)
            if best is None or e < best[0]:
                best = (e, p)
    r = minimize(erro, best[1], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-4, maxiter=800))
    sx, sy, tx, ty = r.x
    # 2. guias: rosa (linhas) e azul (coluna) na captura
    c = cap.astype(int)
    rosa = (c[..., 0] > 180) & (c[..., 1] < 140) & (c[..., 2] > 150)
    linhas_rosa = sorted({int(y) for y in np.where(rosa.sum(1) > 50)[0]})
    # guia azul: sobre o branco é azul puro, sobre as letras mistura com o verde (ex.: 36,126,171) → B − R > 60 e B > 120
    azul = (c[..., 2] - c[..., 0] > 60) & (c[..., 2] > 120)
    contagem = azul.sum(0); colunas_azuis = [int(x) for x in np.where(contagem >= max(10, contagem.max() * 0.5))[0]]
    ya, yb = linhas_rosa[0] + 1, linhas_rosa[-1]                       # faixa entre as guias (exclusive)
    m = np.zeros(cap.shape[:2], np.uint8)
    for x in colunas_azuis:
        m[ya:yb, x] = 1                                                # só a coluna da guia (as vizinhas são texto limpo)
    limpa = cv2.inpaint(np.clip(cap, 0, 255).astype(np.uint8), m, 2, cv2.INPAINT_TELEA).astype(np.float32)
    # 3. cobertura do texto na faixa
    lum = limpa.mean(-1)
    faixa = np.zeros(lum.shape, bool); faixa[ya:yb, xs.min() + 3:xs.max() - 2] = True   # só o ícone, sem a moldura do visualizador (3 px)
    escuros = faixa & (lum < 120)
    cor = np.median(limpa[escuros], axis=0)
    l_txt = float(cor.mean())
    cov = np.clip((255 - lum) / (255 - l_txt), 0, 1); cov[~faixa] = 0; cov[cov < 0.04] = 0
    # 3b. PESO (pedido do Mike, 18/11): o traço do Figma é ≈ 0,3 px mais grosso que o dos kanas JP (medido: haste 2,39 × 2,10;
    #     barra 2,25 × 1,99 px). Como numa fonte de peso menor, o traço afina POR DENTRO: hastes recuam na horizontal
    #     (AFINAR_X px da textura por lado), barras na vertical (AFINAR_Y), e nas faixas do topo das versais e da linha de base
    #     a borda externa fica onde está (altura das versais preservada). Em alta resolução (16× a captura), antes da redução;
    #     desenho, posição, centro e espaçamento não mudam.
    ax = float(__import__("os").environ.get("AFINAR_X", AFINAR_X)); ay = float(__import__("os").environ.get("AFINAR_Y", AFINAR_Y))
    if ax > 0 or ay > 0:
        Hr = 16
        hi = cv2.resize(cov.astype(np.float32), (cov.shape[1] * Hr, cov.shape[0] * Hr), interpolation=cv2.INTER_CUBIC)
        dentro = (hi >= 0.5).astype(np.uint8)
        lin_ = dentro.sum(1); corpo = np.where(lin_ >= 0.15 * lin_.max())[0]; topo_, base_ = corpo.min(), corpo.max()
        # ALTURA DO CORPO (Mike, 18/11): o corpo das letras ganha altura a partir do topo das versais (fixo), o suficiente para
        # a cedilha ORIGINAL (mesmo desenho e tamanho, só deslocada com a base do C) encostar no traço verde (borda de baixo em
        # CEDILHA_ATE_Y). Acentos (acima das versais) não mudam; o que fica abaixo da linha de base (curvas de baixo e a
        # cedilha) só desce. O afinamento (peso dos kanas) vem DEPOIS, sobre as letras já mais altas.
        if CEDILHA_ATE_Y is not None:
            r_c = int(np.where(dentro[base_ + 1:].any(1))[0].max()) + base_ + 1          # última linha da cedilha
            r_alvo = int(np.floor((CEDILHA_ATE_Y * float(sy) + float(ty)) * Hr)) - 1
            d_ = r_alvo - r_c
            if d_ > 0:
                h0 = base_ - topo_ + 1; h1 = h0 + d_
                novo_ = np.zeros_like(dentro)
                novo_[:topo_] = dentro[:topo_]
                corpo_hi = cv2.resize(dentro[topo_:base_ + 1].astype(np.float32), (dentro.shape[1], h1), interpolation=cv2.INTER_LINEAR) >= 0.5
                novo_[topo_:topo_ + h1] = corpo_hi
                n_ab = dentro.shape[0] - (base_ + 1) - d_
                novo_[base_ + 1 + d_:base_ + 1 + d_ + n_ab] = dentro[base_ + 1:base_ + 1 + n_ab]
                dentro = novo_; base_ = base_ + d_
                ALTURA_INFO.update(corpo_antes_px=round(h0 / Hr / float(sy), 2), corpo_depois_px=round(h1 / Hr / float(sy), 2), deslocamento_cedilha_px=round(d_ / Hr / float(sy), 2))
        rx = int(round(ax * float(sx) * Hr)); ry = int(round(ay * float(sy) * Hr))
        ex = cv2.erode(dentro, np.ones((1, 2 * rx + 1), np.uint8)) if rx else dentro
        exy = cv2.erode(ex, np.ones((2 * ry + 1, 1), np.uint8)) if ry else ex
        fino = exy.copy()
        m_ = ry + Hr                                              # + 1 px da captura (curvas de O, S, C, D no topo/base)
        fino[max(0, topo_ - Hr):topo_ + m_ + 1] = ex[max(0, topo_ - Hr):topo_ + m_ + 1]
        fino[base_ - m_:base_ + Hr + 1] = ex[base_ - m_:base_ + Hr + 1]
        # acentos (acima das versais) e cedilha (abaixo da linha de base): traços pequenos — só afinamento horizontal,
        # para não perderem o desenho do Figma
        fino[:max(0, topo_ - Hr)] = ex[:max(0, topo_ - Hr)]
        fino[base_ + Hr + 1:] = ex[base_ + Hr + 1:]
        cov = fino.astype(np.float32).reshape(cov.shape[0], Hr, cov.shape[1], Hr).mean((1, 3))
    # 4. para a textura (linhas 62..79 cobrem a faixa)
    ct = amostra(cov.astype(np.float32), [sx, sy, tx, ty], 0, 80, sub=SUB)
    ct[ct < 0.02] = 0
    # 5. composição
    out = jp.copy()
    out[63:78] = 255.0
    out[62:78] = out[62:78] * (1 - ct[62:78, :, None]) + cor * ct[62:78, :, None]
    out = np.clip(np.round(out), 0, 255).astype(np.uint8)
    HIST.mkdir(parents=True, exist_ok=True)
    atual = SAI / "ICON0.PNG"
    if atual.exists():
        dst = HIST / "ICON0_DADOS_noto900_rejeitada.png"
        if not dst.exists():
            shutil.copy2(atual, dst)
        mj = SAI / "medidas_ICON0.json"
        if mj.exists() and not (HIST / "medidas_ICON0_noto900_rejeitada.json").exists():
            shutil.copy2(mj, HIST / "medidas_ICON0_noto900_rejeitada.json")
    Image.fromarray(out, "RGB").convert(modo).save(atual)
    np.save(SAI / "cobertura_ICON0_figma.npy", ct)
    yy, xx = np.where(ct > 0.5); ya2, xa2 = np.where(ct > 0.02)
    jj = jp.astype(np.uint8)
    fora = (out != jj).any(-1); fora[62:78] = False
    info = dict(origem="captura do Figma do Mike (referência definitiva)", registro=dict(sx=round(float(sx), 4), sy=round(float(sy), 4),
                tx=round(float(tx), 3), ty=round(float(ty), 3), erro_logo=round(float(r.fun), 2)),
                guias_captura=dict(rosa_y=linhas_rosa, azul_x=colunas_azuis,
                                   rosa_na_textura_y=[round((y + 0.5 - ty) / sy - 0.5, 2) for y in linhas_rosa],
                                   azul_na_textura_x=[round((x + 0.5 - tx) / sx - 0.5, 2) for x in colunas_azuis]),
                cor_texto=[round(float(v)) for v in cor],
                tinta_solida_x=[int(xx.min()), int(xx.max())], tinta_solida_y=[int(yy.min()), int(yy.max())],
                tinta_total_x=[int(xa2.min()), int(xa2.max())], tinta_total_y=[int(ya2.min()), int(ya2.max())],
                margem_esquerda_px=int(xa2.min()), margem_direita_px=int(143 - xa2.max()),
                centro_texto_x=round((xa2.min() + xa2.max() + 1) / 2, 2), linhas_livres_ate_o_traco=int(78 - (ya2.max() + 1)),
                traco_igual_JP=bool((out[78:80] == jj[78:80]).all()), px_alterados_fora_da_faixa=int(fora.sum()),
                tamanho=[144, 80], modo=modo, altura_do_corpo=ALTURA_INFO)
    json.dump(info, open(SAI / "medidas_ICON0.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
