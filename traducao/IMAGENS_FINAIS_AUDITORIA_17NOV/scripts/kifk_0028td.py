#!/usr/bin/env python3
"""D2 KIFK_0028TD (balão "Não muda de assunto", Fase 14) — o contorno do texto saiu VERDE (estilo dos balões do Disco 1) num
balão de borda LARANJA (pedido do Mike: "não quero borda verde em balão com borda laranja"). Os outros 81 balões do D2 estão
certos (conferido). Correção: só o contorno muda de cor: cada pixel esverdeado p ≈ base·(1−w) + verde·w vira base·(1−w) +
laranja·w (w = quanto o pixel é "verde", pelo excesso de G; laranja = a cor da borda do balão JP, mediana). Texto, desenho e
resto do balão: idênticos à F14. Paleta: a do JP (disco2_imagens._na_paleta).
  build/venv/bin/python kifk_0028td.py
"""
import contextlib, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
F14 = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/CANDIDATA_RECURSOS/baloes/KIFK_0028TD.gim.png"
JP = ROOT / "build/imagens/disco2/jp/image_tukkomi__KIFK_0028TD.gim.png"


def main():
    p = np.array(Image.open(F14).convert("RGBA")).astype(float); j = np.array(Image.open(JP).convert("RGBA")).astype(int)
    verde = (p[..., 1] > p[..., 0] + 25) & (p[..., 1] > p[..., 2] + 25) & (p[..., 3] > 60)
    g0 = np.median(p[verde & (p[..., 1] - np.maximum(p[..., 0], p[..., 2]) > 120)][:, :3], 0)
    lar = (j[..., 0] > j[..., 1] + 40) & (j[..., 0] > j[..., 2] + 80) & (j[..., 3] > 200)
    o0 = np.median(j[lar][:, :3], 0).astype(float)
    exc = p[..., 1] - np.maximum(p[..., 0], p[..., 2])
    w = np.clip(exc / (g0[1] - max(g0[0], g0[2])), 0, 1) * (p[..., 3] > 0)
    q = p.copy()
    q[..., :3] = np.clip(p[..., :3] + w[..., None] * (o0 - g0), 0, 255)
    im = Image.fromarray(np.round(q).astype(np.uint8), "RGBA")
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens as d2
        im = d2._na_paleta("image_tukkomi__KIFK_0028TD.gim.png", im)
    sai = OUT / "candidatas/d2"; sai.mkdir(parents=True, exist_ok=True)
    im.save(sai / "KIFK_0028TD.gim.png")
    r = np.array(im).astype(int)
    info = dict(verde_F14=[int(v) for v in g0], laranja_borda_JP=[int(v) for v in o0], px_recoloridos=int((w > 0).sum()),
                px_verdes_depois=int(((r[..., 1] > r[..., 0] + 25) & (r[..., 1] > r[..., 2] + 25) & (r[..., 3] > 60)).sum()),
                px_alterados_vs_F14=int((np.abs(r - p.astype(int)).max(-1) > 0).sum()), cores=len(np.unique(r.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_KIFK_0028TD.json", "w"), indent=1)
    print(info)


if __name__ == "__main__":
    main()
