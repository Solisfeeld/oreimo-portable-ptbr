#!/usr/bin/env python3
"""D2 CG201C — rodada 17/11-B: "Gya—" COPIADO do lettering da referência do Mike (referencias_mike/ref_CG201C_gya.png).
Formato pedido: G maiúsculo, y e a menores (efeito decrescente), travessão longo no fim; nada de "GYAA".

Registro da captura na textura: escala 2,34, deslocamento (−94, −124) (contorno do balão, losango preto e azul batem).
Base = CG201C JP com o 「ギャ〜」 removido pela MESMA limpeza da candidata anterior (cg201c_gyaa.limpar + 2ª passada).
Lettering: os pixels da captura reamostrados para a grade da textura (média de área) — só onde há tinta laranja/amarela
(+1 px de antisserrilhado) e dentro do branco do balão; o balão é opaco e branco, então a cor da captura é a cor final.
Sem contorno (o JP não tem; nenhum verde). Paleta: a do JP (disco2_imagens._na_paleta).
  build/venv/bin/python cg201c_ref.py
"""
import contextlib, io, json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

import cg201c_gyaa as cg
import referencia_mike as rm

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
S, TX, TY = 2.34, -94.0, -124.0


def main():
    a = np.array(Image.open(cg.JP2 / "image_event__CG201C.gim.png").convert("RGBA"))
    out, mpx = cg.limpar(a)
    oi = out.astype(int)
    zona = np.zeros(a.shape[:2], bool); zona[55:110, 45:142] = True; zona[50:84, 98:150] = False
    resto = zona & (oi[..., 0] - oi[..., 2] > 40) & (oi[..., 0] > 150)
    claro = (oi[..., :3].mean(2) > 215) & ~resto
    for y, x in zip(*np.where(resto)):
        win = (slice(max(0, y - 7), y + 8), slice(max(0, x - 7), x + 8)); sel = claro[win]
        if sel.sum() >= 5:
            out[y, x, :3] = np.median(oi[win][sel][:, :3], axis=0)
    ref = np.array(Image.open(rm.REF / "ref_CG201C_gya.png").convert("RGB")).astype(np.float32)
    R = rm.para_textura(ref, S, TX, TY, a.shape[:2])
    cobre = np.zeros(a.shape[:2], bool)
    ys0, ys1 = int(np.ceil(-TY / S)), int(np.floor((ref.shape[0] - 1 - TY) / S))
    xs0, xs1 = int(np.ceil(-TX / S)), int(np.floor((ref.shape[1] - 1 - TX) / S))
    cobre[ys0:ys1 + 1, xs0:xs1 + 1] = True
    tinta = (R[..., 0] > 170) & (R[..., 0] - R[..., 2] > 45) & cobre
    n, lab, st, cen = cv2.connectedComponentsWithStats(tinta.astype(np.uint8), 8)
    # só as componentes do lettering: centro dentro da zona do texto JP (fora dela é a pele do personagem no losango)
    tinta = np.isin(lab, [i for i in range(1, n) if st[i][4] >= 3 and zona[int(cen[i][1]), int(cen[i][0])]])
    balao = (out[..., :3].mean(-1) > 215)
    # fantasmas claros do 「ギャ〜」 (antisserrilhado acinzentado, 243–246, que a limpeza do laranja não pega): no branco do
    # balão, dentro da zona do texto antigo, longe do contorno preto e das letras novas → mediana 9×9 do próprio branco
    escuro = cv2.dilate((out[..., :3].mean(-1) < 200).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    livre = zona & balao & ~escuro & ~cv2.dilate(tinta.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    med = cv2.medianBlur(np.clip(out[..., :3], 0, 255).astype(np.uint8), 9).astype(float)
    fantasmas = int((livre & (np.abs(out[..., :3] - med).max(-1) > 2)).sum())
    out[livre, :3] = np.maximum(out[livre, :3], med[livre])                       # só clareia (o fantasma é mais escuro)
    z =cv2.dilate(tinta.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & balao
    res = out.copy(); res[z, :3] = R[z]
    res = Image.fromarray(np.clip(np.round(res), 0, 255).astype(np.uint8), "RGBA")
    with contextlib.redirect_stdout(io.StringIO()):
        sys.path.insert(0, str(ROOT / "ferramentas"))
        import disco2_imagens as d2
        res = d2._na_paleta("image_event__CG201C.gim.png", res)
    sai = OUT / "candidatas/d2"; res.save(sai / "CG201C.gim.png")
    r = np.array(res).astype(int)
    alt = np.abs(r - a.astype(int)).sum(-1) > 0; fora = alt.copy(); fora[45:115, 40:150] = False
    verde = int(((r[..., 1] > r[..., 0] + 25) & (r[..., 1] > r[..., 2] + 25) & (r[..., 3] > 60))[45:115, 40:150].sum())
    ys, xs = np.where(tinta)
    comp = sorted([(int(st[i][0]), int(st[i][1]), int(st[i][2]), int(st[i][3])) for i in range(1, n) if st[i][4] >= 3 and zona[int(cen[i][1]), int(cen[i][0])]])
    info = dict(pt="Gya—", registro=dict(escala=S, dx=TX, dy=TY), lettering_caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                componentes_xywh=comp, px_copiados_da_referencia=int(z.sum()), pixels_alterados=int(alt.sum()), alterados_fora_da_area=int(fora.sum()),
                fantasmas_clareados=fantasmas, px_verdes=verde, cores=len(np.unique(r.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_CG201C_ref.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
