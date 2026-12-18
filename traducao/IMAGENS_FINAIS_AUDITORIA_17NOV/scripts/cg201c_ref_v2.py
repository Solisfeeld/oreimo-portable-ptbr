#!/usr/bin/env python3
"""D2 CG201C — rodada 17/11-F: COPIAR o "Gya—" desenhado pelo Mike (referencias_mike/ref_CG201C_gya_v2.png, 390×233).

Nada é redesenhado: o lettering são os pixels do desenho do Mike, com UMA transformação — a redução da escala da captura
para a resolução nativa (média de área: 8×8 amostras por pixel da textura).
Registro: a captura tem 3 linhas de moldura escura no topo e 2 colunas à direita (descartadas); o conteúdo foi casado com
a CG201C JP fora das letras (contorno do balão, personagem, azul): escala 3,140, origem do recorte em (38,20; 50,20) da CG
(correlação 0,993; erro médio 9,5 níveis — a captura foi ampliada com suavização).
Base: a CG201C JP com o 「ギャ〜」 removido pela MESMA limpeza da candidata anterior (cg201c_ref.py: laranja + 2ª passada +
fantasmas claros). Colagem: só onde há tinta laranja/amarela do desenho (+1 px de antisserrilhado) e dentro do branco do
balão — contorno preto, personagem, azul e o resto da CG não são tocados. Paleta: a do JP (disco2_imagens._na_paleta).
  build/venv/bin/python cg201c_ref_v2.py
"""
import contextlib, io, json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

import cg201c_gyaa as cg
import referencia_mike as rm

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
S, OX, OY = 3.140, 38.20, 50.20          # CG = (u + 0,5)/S + OX − 0,5  (u = coluna no conteúdo da captura)
CORTE = (3, 388)                         # conteúdo da captura: linhas 3…, colunas …387
SUB = 8


def captura_para_textura(R, shape):
    """média de área: cada pixel da textura = média de SUB×SUB amostras (bilineares) da captura sob a sua área"""
    H, W = shape
    o = (np.arange(SUB) + 0.5) / SUB - 0.5
    acc = np.zeros((H, W, 3), np.float32)
    for dy in o:
        for dx in o:
            # pixel da textura (X+dx, Y+dy) → captura u = (X+dx − OX + 0,5)·S − 0,5
            M = np.array([[S, 0, S * (dx - OX + 0.5) - 0.5], [0, S, S * (dy - OY + 0.5) - 0.5]], np.float32)
            acc += cv2.warpAffine(R, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=(-1, -1, -1))
    return acc / (SUB * SUB)


def main():
    a = np.array(Image.open(cg.JP2 / "image_event__CG201C.gim.png").convert("RGBA"))
    out, _ = cg.limpar(a)                                   # = limpeza aprovada da rodada anterior
    oi = out.astype(int)
    zona = np.zeros(a.shape[:2], bool); zona[55:110, 45:142] = True; zona[50:84, 98:150] = False
    resto = zona & (oi[..., 0] - oi[..., 2] > 40) & (oi[..., 0] > 150)
    claro = (oi[..., :3].mean(2) > 215) & ~resto
    for y, x in zip(*np.where(resto)):
        win = (slice(max(0, y - 7), y + 8), slice(max(0, x - 7), x + 8)); sel = claro[win]
        if sel.sum() >= 5:
            out[y, x, :3] = np.median(oi[win][sel][:, :3], axis=0)
    ref = np.array(Image.open(rm.REF / "ref_CG201C_gya_v2.png").convert("RGB")).astype(np.float32)
    R = ref[CORTE[0]:, :CORTE[1]]
    T = captura_para_textura(R, a.shape[:2])
    cobre = (T >= 0).all(-1)
    tinta = cobre & (T[..., 0] > 170) & (T[..., 0] - T[..., 2] > 45)
    n, lab, st, cen = cv2.connectedComponentsWithStats(tinta.astype(np.uint8), 8)
    tinta = np.isin(lab, [i for i in range(1, n) if st[i][4] >= 3 and zona[int(cen[i][1]), int(cen[i][0])]])
    balao = out[..., :3].mean(-1) > 215
    escuro = cv2.dilate((out[..., :3].mean(-1) < 200).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    livre = zona & balao & ~escuro & ~cv2.dilate(tinta.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    med = cv2.medianBlur(np.clip(out[..., :3], 0, 255).astype(np.uint8), 9).astype(float)
    out[livre, :3] = np.maximum(out[livre, :3], med[livre])                       # fantasmas claros (= rodada anterior)
    z = cv2.dilate(tinta.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & balao & cobre
    res = out.copy(); res[z, :3] = T[z]
    res = Image.fromarray(np.clip(np.round(res), 0, 255).astype(np.uint8), "RGBA")
    with contextlib.redirect_stdout(io.StringIO()):
        sys.path.insert(0, str(ROOT / "ferramentas"))
        import disco2_imagens as d2
        res = d2._na_paleta("image_event__CG201C.gim.png", res)
    sai = OUT / "candidatas/d2"; res.save(sai / "CG201C.gim.png")
    np.save(sai / "CG201C_lettering_da_captura.npy", T)
    r = np.array(res).astype(int)
    alt = np.abs(r - a.astype(int)).sum(-1) > 0; ys, xs = np.where(alt)
    verde = int(((r[..., 1] > r[..., 0] + 25) & (r[..., 1] > r[..., 2] + 25) & (r[..., 3] > 60))[45:115, 40:150].sum())
    # fidelidade: lettering colado × captura reduzida (nos pixels de tinta)
    fid = np.abs(r[..., :3][tinta] - T[tinta]).max(-1)
    info = dict(pt="Gya—", registro=dict(escala=S, origem=[OX, OY], corte_captura=CORTE), px_lettering=int(tinta.sum()), px_colados=int(z.sum()),
                pixels_alterados_vs_JP=int(alt.sum()), caixa_alterada=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                fidelidade_vs_captura=dict(erro_medio=round(float(fid.mean()), 2), p95=round(float(np.percentile(fid, 95)), 2), maximo=int(fid.max())),
                px_verdes=verde, cores=len(np.unique(r.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_CG201C_ref_v2.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
