#!/usr/bin/env python3
"""D2 Record 149 — PODRE: VERSÃO FINAL FORNECIDA/EDITADA PELO USUÁRIO — USAR EXATAMENTE ESTA ARTE.
Fonte: referencias_mike/ORN149_PODRE_APROVADO_arte_do_Mike.png (captura 180×184, composta sobre branco, com moldura).
A arte do Mike é uma composição refeita (personagem maior, redemoinho e acabamento próprios): a textura é a imagem INTEIRA
dele. Nada do EN entra nos pixels; nada é redesenhado.
Técnico (o mínimo): a área útil da captura (x 4–173, y 6–178 = 170×173 px) vira a textura 128×128 (redução única, média de
área 8×8 por pixel; razão de aspecto 1,7 % diferente entre os eixos, como a captura). Transparência recuperada da composição
sobre branco:
  * branco cercado (letras, caveira, olhos: sem ligação com o branco do fundo) → branco opaco;
  * corpo da personagem (silhueta: pixels escuros + o que eles cercam: pele, camisa, calça) → opaco, cor da captura;
  * o resto → vermelho sobre transparente: α = 1 − G/255, cor = ((R − (1−α)·255)/α, 0, 0) — sobre branco reproduz a captura;
  * branco do fundo → transparente.
Paleta P8: 256 cores (libimagequant, sem pontilhado).
  build/venv/bin/python podre_arte_mike_v2.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent
ARTE = OUT / "referencias_mike/ORN149_PODRE_APROVADO_arte_do_Mike.png"
SAI = OUT / "candidatas/d2/records"
X0, Y0, WC, HC = 4, 6, 170, 173          # área útil da captura (col. 3 e lin. 5 = moldura da janela)
SUB = 8


def main():
    cap = np.array(Image.open(ARTE).convert("RGB")).astype(np.float32)
    C = cap[Y0:Y0 + HC, X0:X0 + WC]
    R, G, B = C[..., 0], C[..., 1], C[..., 2]
    branco = C.min(-1) > 238
    n, lab, st, _ = cv2.connectedComponentsWithStats(branco.astype(np.uint8), 4)
    borda = np.zeros(branco.shape, bool); borda[:4, :] = borda[-4:, :] = borda[:, :4] = borda[:, -4:] = True   # faixa de 4 px (a 1ª linha/coluna da captura não é branco puro)
    fundo = np.isin(lab, [i for i in range(1, n) if (lab == i)[borda].any() or st[i][4] > 1500])
    cercado = branco & ~fundo
    # só é "objeto branco" (letra, caveira, olho) o cercado cuja borda tem vermelho forte ou escuro (G < 60);
    # vãos entre linhas do redemoinho (borda rosada) continuam sendo fundo transparente
    n3, lab3, st3, _ = cv2.connectedComponentsWithStats(cercado.astype(np.uint8), 4)
    manter = []
    for i in range(1, n3):
        comp = lab3 == i
        anel = cv2.dilate(comp.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~comp
        if not anel.any():
            continue
        escuro_borda = (C[anel].max(-1) < 100).mean() > 0.3                 # olhos (cercados pela personagem)
        corpo_ok = st3[i][4] >= 40 and cv2.distanceTransform(comp.astype(np.uint8), cv2.DIST_L2, 3).max() >= 1.5
        if escuro_borda or (corpo_ok and np.percentile(G[anel], 20) < 60):
            manter.append(i)
    cercado = np.isin(lab3, manter)
    # silhueta da personagem: escuro (não vermelho) + regiões que ele cerca (pele/camisa/calça)
    escuro = (C.max(-1) < 160) | ((R - G < 60) & (C.max(-1) < 215) & ~branco)
    faixa_borda = np.zeros(C.shape[:2], bool); faixa_borda[:2, :] = faixa_borda[-2:, :] = faixa_borda[:, :2] = faixa_borda[:, -2:] = True
    fio_janela = faixa_borda & (C.max(-1) - C.min(-1) < 20) & (C.min(-1) > 150)          # fio cinza da janela (não é arte)
    escuro &= ~fio_janela
    esc = cv2.morphologyEx(escuro.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(esc, 8)
    corpo_ids = [i for i in range(1, n2) if st2[i][4] > 400]
    corpo = np.isin(lab2, corpo_ids)
    # preenche buracos da silhueta (pele/camisa/calça cercadas pelo contorno escuro)
    cont, _ = cv2.findContours(corpo.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cheio = np.zeros(corpo.shape, np.uint8); cv2.drawContours(cheio, cont, -1, 1, -1)
    corpo = cheio.astype(bool) & ~cercado
    # camada pré-multiplicada na resolução da captura
    al = np.clip(1 - G / 255, 0, 1)
    cr = np.clip(np.where(al > 0.01, (R - (1 - al) * 255) / np.maximum(al, 1e-3), 0), 0, 255)
    L = np.zeros(C.shape[:2] + (4,), np.float32)
    L[..., 0] = cr * al; L[..., 3] = al * 255
    # fundo: branco (quase puro) fora dos objetos → transparente; fio cinza-claro da janela na borda da área útil → fundo
    fundo_branco = (C.min(-1) > 245) & ~cercado & ~corpo
    fio = np.zeros(C.shape[:2], bool); fio[:2, :] = fio[-2:, :] = fio[:, :2] = fio[:, -2:] = True
    fio &= (C.max(-1) - C.min(-1) < 20) & (C.min(-1) > 150) & ~corpo
    L[fundo_branco | fio] = 0
    L[corpo, :3] = C[corpo]; L[corpo, 3] = 255
    L[cercado] = (255, 255, 255, 255)
    # lettering (e demais objetos brancos): a transição branco→vermelho e os detalhes rosados DENTRO/JUNTO das letras são
    # parte do desenho → opacos com a cor exata da captura (antes: α = 1 − G/255 deixava o fundo aparecer no contorno).
    # O brilho de fora (além do contorno vermelho) continua semitransparente. Correção pedida pelo Mike, 18/11.
    # faixa INTERNA: alcançável a partir do branco da letra em até 2 px SEM atravessar o vermelho sólido (G < 60)
    nao_solido = ~((R > 200) & (G < 60))
    alc = cercado.copy()
    for _ in range(2):
        alc = alc | (cv2.dilate(alc.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & nao_solido)
    rosado = (R > 150) & ~branco & ~corpo & ~cercado
    contorno_letra = alc & rosado
    # claros CERCADOS pelo vermelho sólido na região do lettering (traços finos, detalhes) também são arte → opacos
    from scipy.ndimage import binary_fill_holes
    solido_v = (R > 200) & (G < 60)
    preenchido = binary_fill_holes(solido_v | cercado | corpo)
    cercado_vermelho = preenchido & ~(solido_v | cercado | corpo) & cv2.dilate(cercado.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))).astype(bool)   # até 2 px do branco das letras
    # vãos de FUNDO entre faixas vermelhas (branco puro com corpo, ≥ 3 px) continuam transparentes, com a borda de 1 px
    vb = (C.min(-1) > 235) & cercado_vermelho
    nv, labv, stv, _ = cv2.connectedComponentsWithStats(vb.astype(np.uint8), 8)
    vaos = np.isin(labv, [i for i in range(1, nv) if stv[i][4] >= 3])
    vaos = cv2.dilate(vaos.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    cercado_vermelho &= ~vaos
    contorno_letra = (contorno_letra & ~vaos) | cercado_vermelho
    # traços claros finos LIGADOS ao branco da letra (respingo do P etc.): seguem o claro (G > 100) a partir do branco
    # da letra, sem atravessar o vermelho sólido nem os vãos de fundo → opacos com a cor da captura
    claro = (R > 200) & (G > 100) & ~corpo & ~vaos & ~fundo_branco
    traco = cercado | contorno_letra
    for _ in range(int(__import__('os').environ.get('PASSOS_TRACO', '6'))):
        traco = traco | (cv2.dilate(traco.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & claro)
    # miolos das letras (vermelho cercado pelo branco da letra: barriga do P, O, D, R) → opacos com a cor da captura
    letra = traco | cercado
    miolo_letra = binary_fill_holes(letra) & ~letra & ~corpo
    contorno_letra = contorno_letra | (traco & ~cercado) | miolo_letra
    if __import__("os").environ.get("MASCARA_LETRAS"):
        np.save(__import__("os").environ["MASCARA_LETRAS"], np.stack([cercado, contorno_letra, miolo_letra, traco & ~cercado]))
    if not __import__('os').environ.get('SEM_REGRA_LETRAS'):
        L[contorno_letra, :3] = C[contorno_letra]; L[contorno_letra, 3] = 255
    # caveira (crânio + mandíbula + antisserrilhado): área inteiramente cercada pela mancha vermelha sólida, sem nada
    # transparente dentro → tudo opaco, com a cor exata da captura (a mandíbula é uma peça branca pequena e separada
    # do crânio pela boca vermelha; a regra geral de "objeto branco" a descartava) — correção pedida pelo Mike, 18/11
    CAVEIRA = (slice(56, 84), slice(83, 108))                      # linhas 56–83, colunas 83–107 da área útil
    L[CAVEIRA][..., :3] = C[CAVEIRA]; L[CAVEIRA][..., 3] = 255
    # redução única: área útil → 128×128 (média de área)
    o = (np.arange(SUB) + 0.5) / SUB
    yy, xx = np.mgrid[0:128, 0:128]
    acc = np.zeros((128, 128, 4), np.float32)
    for dy in o:
        for dx in o:
            u = (xx + dx) * WC / 128 - 0.5; v = (yy + dy) * HC / 128 - 0.5
            acc += cv2.remap(L, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    T = acc / (SUB * SUB)
    import os
    if os.environ.get("SO_CAMADA"):
        np.save(os.environ["SO_CAMADA"], T); return
    rgb = np.where(T[..., 3:] > 0, T[..., :3] * 255 / np.maximum(T[..., 3:], 1e-6), 255)
    out = np.clip(np.round(np.dstack([rgb, T[..., 3]])), 0, 255).astype(np.uint8)
    out[out[..., 3] == 0] = (255, 255, 255, 0)
    im = Image.fromarray(out, "RGBA")
    if len(np.unique(out.reshape(-1, 4), axis=0)) > 256:
        im = im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        # conserto de pixels mal quantizados: erro pré-multiplicado > 30 → cor da paleta mais próxima do valor original
        q = np.array(im).astype(float); o_ = out.astype(float)
        pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
        ruim = np.abs(pre(q) - pre(o_)).max(-1) > 30
        if ruim.any():
            pal = np.unique(q.reshape(-1, 4), axis=0)
            idx = ((pre(o_[ruim])[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
            q[ruim] = pal[idx]
        im = Image.fromarray(q.astype(np.uint8), "RGBA")
        print("pixels mal quantizados consertados:", int(ruim.sum()))
    SAI.mkdir(parents=True, exist_ok=True)
    im.save(SAI / "ORN149_ornament.png")
    # conferência: textura sobre branco, levada de volta à geometria da captura × a captura
    tex = np.array(im).astype(np.float32)
    sob = tex[..., :3] * tex[..., 3:] / 255 + 255 * (1 - tex[..., 3:] / 255)
    uu, vv = np.meshgrid((np.arange(WC) + 0.5) * 128 / WC - 0.5, (np.arange(HC) + 0.5) * 128 / HC - 0.5)
    volta = cv2.remap(sob, uu.astype(np.float32), vv.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    d = np.abs(volta - C).max(-1)
    # referência justa: a própria captura reduzida e ampliada de novo (perda inevitável da resolução 128)
    pura = cv2.resize(cv2.resize(C, (128, 128), interpolation=cv2.INTER_AREA), (WC, HC), interpolation=cv2.INTER_LINEAR)
    d0 = np.abs(pura - C).max(-1)
    np.save(SAI / "ORN149_conferencia_dif.npy", d)
    med = dict(registro="PODRE — versão final fornecida/editada pelo usuário — usar exatamente esta arte",
               area_util_captura=[X0, Y0, X0 + WC - 1, Y0 + HC - 1], escala=[round(WC / 128, 4), round(HC / 128, 4)],
               px_cercados_brancos=int(cercado.sum()), px_corpo_opaco=int(corpo.sum()),
               diferenca_vs_captura=dict(media=round(float(d.mean()), 2), p95=round(float(np.percentile(d, 95)), 2)),
               perda_so_pela_resolucao_128=dict(media=round(float(d0.mean()), 2), p95=round(float(np.percentile(d0, 95)), 2)),
               cores=len(np.unique(np.array(im).reshape(-1, 4), axis=0)))
    json.dump(med, open(SAI / "medidas_ORN149_arte_mike.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
