#!/usr/bin/env python3
"""D2 Record 149 — rodada 17/11-B: COPIAR o "PODRE" da referência do Mike (referencias_mike/ref_ORN149_podre.png).

A referência é uma captura (RGB, composta sobre cinza 106, escala 1,21 da textura). Registro: escala 1,21, deslocamento
(−58, −2) — correlação 0,75 na personagem/caveira (fora das letras). Inversão da composição: nesta arte tudo na zona das
letras é vermelho (244,0,0) ↔ branco com alfa; resolvendo R e G da captura (fundo cinza 106) dá alfa e o tom de cada pixel
(validado no próprio EN: erro médio 1,4 níveis pré-multiplicados, alfa 2,8). Na zona das letras (letras da referência e do
EN + 5 px de brilho), o pixel final vem da referência (reamostrada para a grade da textura); fora dela, a textura EN
fica intacta; transição de 2 px. Onde a captura não cobre a textura (x ≥ 124: borda do recorte), o "N" do EN que sobra
sai pela reconstrução concêntrica de records_149.py. Cores → paleta do EN.
  build/venv/bin/python records_149_ref.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

import records_149 as r149
import referencia_mike as rm

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN149.gim.png"
S, TX, TY, G0 = 1.21, -58.0, -2.0, 106.0


def main():
    a = np.array(Image.open(EN).convert("RGBA")); P = r149.pm(a)
    ref = np.array(Image.open(rm.REF / "ref_ORN149_podre.png").convert("RGB")).astype(np.float32)
    ref = ref[:, :93]                                       # x ≥ 93: moldura escura da folha do Mike
    xmax = int(np.floor((92 - TX) / S))                     # último x da textura coberto pela captura
    ymin = int(np.ceil((4 - TY) / S))                       # y < 4 na captura: linha vermelha da moldura
    C = rm.para_textura(ref, S, TX, TY, (128, 128))
    k = 11 / 255
    al = np.clip((C[..., 0] - G0 - k * (C[..., 1] - G0)) / (244 - G0 + k * G0), 0, 1)
    cg = np.clip(np.where(al > 0.02, (C[..., 1] - (1 - al) * G0) / np.maximum(al, 1e-3), 0), 0, 255)
    cb = np.clip(np.where(al > 0.02, (C[..., 2] - (1 - al) * G0) / np.maximum(al, 1e-3), 0), 0, 255)
    L = np.dstack([(244 + k * cg) * al, cg * al, cb * al, al * 255])      # pré-multiplicado
    # zona: letras brancas (referência e EN) + brilho
    w_en = (a[..., :3].astype(int).min(-1) > 215) & (a[..., 3] > 200); w_en[:, :55] = False; w_en[80:] = False
    n, lab, st, cen = cv2.connectedComponentsWithStats(w_en.astype(np.uint8), 8)
    caveira = lab == min(range(1, n), key=lambda i: np.hypot(cen[i][0] - 73.8, cen[i][1] - 51.7))
    letras_en = w_en & ~caveira
    w_ref = (C.min(-1) > 200); w_ref[:, :50] = False; w_ref[80:] = False
    figura = (C.max(-1) < 100) | ((a[..., :3].max(-1) < 120) & (a[..., 3] > 100))
    zona = r149.dil(w_ref | letras_en, 5) & ~r149.dil(figura, 1)
    zona[:ymin] = False; zona[:, xmax + 1:] = False; zona[:, :50] = False
    peso = np.clip(cv2.GaussianBlur(zona.astype(np.float32), (0, 0), 0.8) * 1.6 - 0.3, 0, 1); peso[~r149.dil(zona, 2)] = 0
    peso[:, xmax + 1:] = 0
    Q = P * (1 - peso[..., None]) + L * peso[..., None]
    # sobra do N do EN fora da captura (x > xmax)
    resto = r149.dil(letras_en, 3) & (np.arange(128)[None] > xmax)
    if resto.any():
        Q = r149.preencher(Q, resto, r149.dil(w_en, 3) & ~resto | (np.arange(128)[None] <= xmax) & (peso > 0))
    out = r149.de_pm(Q)
    mudou = (out.astype(int) != a.astype(int)).any(-1)
    out = r149.na_paleta(out, a, mudou)
    sai = OUT / "candidatas/d2/records"
    Image.fromarray(out, "RGBA").save(sai / "ORN149_ornament.png")
    ys, xs = np.where((out[..., :3].astype(int).min(-1) > 215) & (out[..., 3] > 200) & ~caveira & (np.arange(128)[None] >= 55) & (np.arange(128)[:, None] < 80))
    info = dict(registro=dict(escala=S, dx=TX, dy=TY, fundo_captura=G0), cobertura_x_max=xmax, y_min=ymin,
                letras_PODRE_caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                letras_ROTTEN_EN_caixa=[int(np.where(letras_en)[1].min()), int(np.where(letras_en)[0].min()), int(np.where(letras_en)[1].max()), int(np.where(letras_en)[0].max())],
                px_zona=int((peso > 0).sum()), px_resto_N_reconstruido=int(resto.sum()), px_alterados_vs_EN=int(mudou.sum()),
                cores=len(np.unique(out.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_149_ref.json", "w"), indent=1, ensure_ascii=False)
    print(info)


if __name__ == "__main__":
    main()
