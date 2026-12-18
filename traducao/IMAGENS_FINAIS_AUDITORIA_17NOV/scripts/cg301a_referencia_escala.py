#!/usr/bin/env python3
"""CG301A — MEDIÇÃO DA IMAGEM DE REFERÊNCIA PT ("⚠ História Alternativa", enviada pelo Mike em 21/11) em relação à textura 512×272.
Só medição. Ajusta escala e deslocamento (x' = sx·x + ox, y' = sy·y + oy) por mínimos quadrados usando SÓ o que não mudou entre o
original e a referência: o ícone de advertência (x 50–86) e as bordas das faixas (verde / linha branca / verde-claro, y 108–153).
Para cada (sx, sy, ox, oy) candidato, a referência é INTEGRADA POR ÁREA na grade da textura (cada pixel da textura = média exata dos
pixels da referência que caem dentro dele, com peso fracionário nas bordas) e comparada ao original (canal azul, 0–1).
Saída: candidatas/_testes_CG30x/cg301a_glifos/referencia_escala.json
  build/venv/bin/python cg301a_referencia_escala.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg301a_glifos as G  # noqa: E402

REF = Path("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/images/2.webp")


def ref_rgb():
    return np.array(Image.open(REF).convert("RGB")).astype(float)


def pesos(n_tex, s, o, n_ref):
    """matriz (n_tex × n_ref): fração de cada pixel da referência dentro de cada pixel da textura (integração por área, normalizada)"""
    M = np.zeros((n_tex, n_ref))
    for t in range(n_tex):
        a, b = s * t + o, s * (t + 1) + o
        i0, i1 = int(np.floor(a)), int(np.ceil(b))
        for i in range(max(0, i0), min(n_ref, i1)):
            M[t, i] = max(0.0, min(b, i + 1) - max(a, i))
        if M[t].sum() > 0:
            M[t] /= M[t].sum()
    return M


def integrar(canal, sx, ox, sy, oy, x0, x1, y0, y1):
    My = pesos(272, sy, oy, canal.shape[0])[y0:y1]; Mx = pesos(512, sx, ox, canal.shape[1])[x0:x1]
    return My @ canal @ Mx.T


def main():
    r = ref_rgb()[..., 2] / 255; o = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")).astype(float)[..., 2] / 255
    zonas = [(48, 88, 108, 152)]                                      # ícone + faixas (sem texto; a referência acaba em y ≈ 153)
    def erro(p):
        sx, ox, sy, oy = p; e = []
        for x0, x1, y0, y1 in zonas:
            d = integrar(r, sx, ox, sy, oy, x0, x1, y0, y1) - o[y0:y1, x0:x1]; e.append(d.ravel())
        return float(np.sqrt(np.mean(np.concatenate(e) ** 2)))
    # busca em grade grossa → fina (sem dependências externas)
    melhor = None
    for sy in np.arange(3.90, 4.40, 0.02):
        for oy in np.arange(9.7 - sy * 112 - 3, 9.7 - sy * 112 + 3, 0.5):    # faixa verde começa em y 112 → ~9,7 na referência
            for sx in (sy,):
                for ox in np.arange(338 - 55 * sx - 4, 338 - 55 * sx + 4, 0.5):
                    e = erro((sx, ox, sy, oy))
                    if melhor is None or e < melhor[0]:
                        melhor = (e, sx, ox, sy, oy)
    e, sx, ox, sy, oy = melhor
    for passo in (0.01, 0.004, 0.001):
        for _ in range(4):
            for k, d in ((1, passo), (2, passo * 20), (3, passo), (4, passo * 20)):
                for sinal in (-1, 1):
                    p = [sx, ox, sy, oy]; p[k - 1] += sinal * d; ee = erro(p)
                    if ee < e:
                        e, (sx, ox, sy, oy) = ee, p
    res = dict(sx=round(sx, 4), ox=round(ox, 2), sy=round(sy, 4), oy=round(oy, 2), rms_icone_faixas=round(e, 4),
               razao_sx_sy=round(sx / sy, 4), escala_inteira=False,
               x_textura_da_borda_esq_da_referencia=round(-ox / sx, 2), x_textura_da_borda_dir=round((2000 - ox) / sx, 2))
    # verificação: erro só no ícone e erro nas bordas horizontais das faixas
    res["rms_so_icone"] = round(float(np.sqrt(np.mean((integrar(r, sx, ox, sy, oy, 52, 86, 112, 144) - o[112:144, 52:86]) ** 2))), 4)
    res["max_abs_icone"] = round(float(np.abs(integrar(r, sx, ox, sy, oy, 52, 86, 112, 144) - o[112:144, 52:86]).max()), 3)
    json.dump(res, open(G.DEST / "referencia_escala.json", "w"), indent=1)
    print(res)


if __name__ == "__main__":
    main()
