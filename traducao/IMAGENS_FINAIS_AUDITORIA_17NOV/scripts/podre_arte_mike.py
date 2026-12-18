#!/usr/bin/env python3
"""D2 Record 149 — PODRE APROVADO: ARTE EDITADA MANUALMENTE PELO MIKE (referencias_mike/ORN149_PODRE_APROVADO_arte_do_Mike.png).
Nenhuma decisão artística: este script só leva a captura do Mike (180×184, composta sobre branco, com moldura) para a
textura do jogo (128×128 RGBA, P8).

Registro (pontos SIFT + RANSAC, 33 pontos coerentes): textura → captura = afim [[1,3285 0,0042 1,0265] [−0,0052 1,2854 5,0450]]
(a captura está esticada ≈3 % na horizontal; a personagem e os olhos batem exatamente; a caveira, a 1 px da captura).
Fora da zona editada (letras + brilho delas) a imagem do Mike = o EN: lá ficam os pixels EXATOS do EN (a captura só
difere nas partes semitransparentes por causa da composição sobre o branco feita pelo visualizador).
Na zona editada (letras do Mike + brilho, e a área do ROTTEN do EN), os pixels vêm da captura do Mike:
  * miolo branco das letras (branco cercado pelo contorno vermelho, sem ligação com o branco do fundo) → branco opaco;
  * faixa de 1 px em volta do miolo (antisserrilhado branco/vermelho) → opaco, com a cor da captura;
  * resto → vermelho sobre transparente: α = 1 − G/255 (a captura é a composição sobre branco), cor = (R − (1−α)·255)/α.
Uma única redução de escala (média de área, 8×8 amostras por pixel da textura). Caveira e personagem: EN (não são tocadas).
  build/venv/bin/python podre_arte_mike.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN149.gim.png"
ARTE = OUT / "referencias_mike/ORN149_PODRE_APROVADO_arte_do_Mike.png"
SAI = OUT / "candidatas/d2/records"
A = np.array([[1.3285, 0.0042, 1.0265], [-0.0052, 1.2854, 5.0450]])      # textura (x, y) → captura (u, v)
SUB = 8


def disco(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def dil(m, r):
    return cv2.dilate(m.astype(np.uint8), disco(r)).astype(bool)


def main():
    import podre_camadas as P
    en = np.array(Image.open(EN).convert("RGBA")); cap = np.array(Image.open(ARTE).convert("RGB")).astype(np.float32)
    Hc, Wc = cap.shape[:2]
    # ---- camada RGBA (pré-multiplicada) na resolução da captura
    G = cap[..., 1]; Rr = cap[..., 0]
    branco = cap.min(-1) > 232
    conteudo = np.zeros((Hc, Wc), bool); conteudo[5:179, 3:174] = True
    n, lab, st, _ = cv2.connectedComponentsWithStats((branco & conteudo).astype(np.uint8), 4)
    # fundo branco = componentes que tocam a borda do conteúdo ou são grandes demais para miolo de letra
    borda = np.zeros_like(conteudo); borda[5, :] = borda[178, :] = True; borda[:, 3] = borda[:, 173] = True
    fundo_ids = {i for i in range(1, n) if (lab == i)[borda].any() or st[i][4] > 900}
    miolo = (lab > 0) & ~np.isin(lab, list(fundo_ids))
    faixa = dil(miolo, 1) & ~miolo
    al = np.clip(1 - G / 255, 0, 1)
    cr = np.clip(np.where(al > 0.01, (Rr - (1 - al) * 255) / np.maximum(al, 1e-3), 0), 0, 255)
    L = np.zeros((Hc, Wc, 4), np.float32)
    L[..., 0] = cr * al; L[..., 3] = al * 255                                   # vermelho sobre transparente (pré-mult.)
    L[miolo] = (255, 255, 255, 255)
    L[faixa, :3] = cap[faixa]; L[faixa, 3] = 255
    # ---- leva à textura: média de área (SUB×SUB amostras por pixel)
    o = (np.arange(SUB) + 0.5) / SUB
    yy, xx = np.mgrid[0:128, 0:128]
    acc = np.zeros((128, 128, 4), np.float32)
    for dy in o:
        for dx in o:
            x = xx + dx; y = yy + dy
            u = A[0, 0] * x + A[0, 1] * y + A[0, 2]; v = A[1, 0] * x + A[1, 1] * y + A[1, 2]
            acc += cv2.remap(L, (u - 0.5).astype(np.float32), (v - 0.5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    T = acc / (SUB * SUB)
    # miolo das letras do Mike na grade da textura (para a zona)
    mi = np.zeros((128, 128), np.float32)
    for dy in o:
        for dx in o:
            x = xx + dx; y = yy + dy
            u = A[0, 0] * x + A[0, 1] * y + A[0, 2]; v = A[1, 0] * x + A[1, 1] * y + A[1, 2]
            mi += cv2.remap(miolo.astype(np.float32), (u - 0.5).astype(np.float32), (v - 0.5).astype(np.float32), cv2.INTER_LINEAR)
    letras_mike = (mi / (SUB * SUB)) > 0.25
    # ---- zona editada: letras do Mike + brilho (6 px) ∪ área do ROTTEN do EN (letras + brilho); sem caveira/personagem
    letras_en, caveira = P.componentes_en(en)
    al_en = en[..., 3].astype(int)
    rotten = (dil(letras_en, 9) & (al_en > 60)) | dil(letras_en, 3)
    escuro = (en[..., :3].max(-1) < 150) & (en[..., 3] > 150)
    d_let = cv2.distanceTransform((~(letras_en | letras_mike)).astype(np.uint8), cv2.DIST_L2, 5)
    d_per = cv2.distanceTransform((~escuro).astype(np.uint8), cv2.DIST_L2, 5)
    zona = (dil(letras_mike, 6) | rotten) & (d_let <= d_per) & ~dil(caveira, 1) & ~escuro
    zona[:, :44] = False
    # ---- calibração da composição do visualizador: fora da zona, a captura e o EN mostram o MESMO vermelho; compara o alfa
    # indicado pela captura com o alfa real do EN (pixels vermelhos semitransparentes) e ajusta uma curva monotônica
    enf = en.astype(np.float32)
    verm_en = (enf[..., 1] < 40) & (enf[..., 3] > 0) & (enf[..., 3] < 250) & ~zona & ~dil(escuro, 2) & ~dil(caveira, 2)
    verm_en[:6] = False; verm_en[:, :2] = False
    aT = T[..., 3][verm_en] / 255; aE = enf[..., 3][verm_en] / 255
    bins = np.linspace(0, 1, 21); xs_c, ys_c = [0.0], [0.0]
    for b0, b1 in zip(bins[:-1], bins[1:]):
        s_ = (aT >= b0) & (aT < b1)
        if s_.sum() >= 8:
            xs_c.append(float(aT[s_].mean())); ys_c.append(float(np.median(aE[s_])))
    xs_c.append(1.0); ys_c.append(1.0)
    ys_c = list(np.maximum.accumulate(ys_c))
    vermelho_T = ~(dil(letras_mike, 1))                                     # nunca o branco/antisserrilhado das letras
    aT_all = T[..., 3] / 255
    a_cal = np.interp(aT_all, xs_c, ys_c)
    # perto do opaco a curva não tem dados confiáveis: transição para a identidade entre 0,85 e 0,97 (o sólido fica sólido)
    t_ = np.clip((aT_all - 0.85) / 0.12, 0, 1)
    a_corr = a_cal * (1 - t_) + aT_all * t_
    fator = np.where(T[..., 3] > 0, a_corr * 255 / np.maximum(T[..., 3], 1e-6), 1.0)
    T[vermelho_T] *= fator[vermelho_T][:, None]
    # tom do vermelho: no vermelho sólido do EN fora da zona, a captura mostra R mais alto → razão mediana EN/captura
    sol_en = (enf[..., 3] >= 250) & (enf[..., 1] < 20) & (enf[..., 0] > 200) & ~zona & ~dil(escuro, 2)
    Tr = np.where(T[..., 3] > 0, T[..., 0] * 255 / np.maximum(T[..., 3], 1e-6), 0)
    k_r = float(np.median(enf[..., 0][sol_en] / np.maximum(Tr[sol_en], 1)))
    vermelho_puro = vermelho_T & (T[..., 1] < 0.12 * np.maximum(T[..., 3], 1))
    T[vermelho_puro, 0] *= k_r
    calib = dict(fator_tom_vermelho=round(k_r, 4), pontos=len(aT), curva=dict(zip([round(v, 3) for v in xs_c], [round(v, 3) for v in ys_c])))
    # ---- composição: zona = arte do Mike; fora = EN
    rgb = np.where(T[..., 3:] > 0, T[..., :3] * 255 / np.maximum(T[..., 3:], 1e-6), 255)
    novo = np.clip(np.round(np.dstack([rgb, T[..., 3]])), 0, 255).astype(np.uint8)
    out = en.copy(); out[zona] = novo[zona]
    # paleta (P8): as cores do EN fora da zona ficam exatas; a zona é quantizada nas vagas restantes
    cores_fora = np.unique(out[~zona].reshape(-1, 4), axis=0); vagas = 256 - len(cores_fora)
    px = out[zona]
    if len(np.unique(px, axis=0)) > vagas:
        q = Image.fromarray(px[None], "RGBA").quantize(vagas, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        out[zona] = np.array(q)[0]
    SAI.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(SAI / "ORN149_ornament.png")
    r = out.astype(int); e = en.astype(int)
    ys, xs = np.where(zona)
    med = dict(calibracao_alfa=calib, origem="ARTE EDITADA MANUALMENTE PELO MIKE (aprovada, definitiva)", registro_afim_textura_para_captura=A.tolist(),
               zona_editada=dict(px=int(zona.sum()), caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]),
               fora_da_zona_igual_EN=bool((r[~zona] == e[~zona]).all()), caveira_igual_EN=bool((r[dil(caveira, 1)] == e[dil(caveira, 1)]).all()),
               personagem_igual_EN=bool((r[escuro] == e[escuro]).all()), letras_miolo_px=int(letras_mike.sum()),
               paleta=dict(cores_fora_da_zona=int(len(cores_fora)), vagas=int(vagas)), cores=len(np.unique(r.reshape(-1, 4), axis=0)))
    json.dump(med, open(SAI / "medidas_ORN149_arte_mike.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
