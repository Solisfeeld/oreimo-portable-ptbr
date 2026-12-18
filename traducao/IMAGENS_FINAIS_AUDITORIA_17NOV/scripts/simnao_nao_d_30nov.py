#!/usr/bin/env python3
"""NÃO — candidata D (30/11, polimento pedido pelo Mike), a partir da C. MESMO desenho da C (esqueletos do Figma na posição da B; Ã −1 px no meio da
altura; til acompanhando o ápice); o que muda é o ACABAMENTO:
* faixa limpa: TODO vestígio das letras do EN ('NO') removido (cobertura bruta > 0,02, dilatada 1 px, só na parte opaca → verde da faixa); a arte da
  faixa (forma, borda, alfa) fica como no EN;
* 128×128: lettering desenhado de uma vez (superamostragem 16×), antisserrilhado uniforme — a C era remendada (pixels copiados da A/B + Ã recomposto);
* til com traço 3,2 px (antes 3,49; letras 3,72): vão til–Ã 0,4 → 1,0 px, til a 2 px da parte transparente, nada sobre a borda;
* 64×48: o MESMO esqueleto desenhado direto na escala 0,375 (traço 3,72 × 0,375) sobre a faixa do pequeno EN limpa — a C remendava o pequeno do EN;
* letras pintadas SÓ sobre a faixa (cor = mistura verde/branco; alfa = o do EN); paleta ≤ 256 (níveis de cobertura quantizados se preciso).
Uso: simnao_nao_d_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402

DX, DY = -3, 2; TIL = 3.2


def geometria():
    p = list(M.FIGMA_NAO); sh = lambda pts: [(x + DX, y + DY) for x, y in pts]
    t = np.linspace(0, 2 * np.pi, 96); ca, sa = np.cos(p[30]), np.sin(p[30])
    N = [sh([(p[0], p[1]), (p[2], p[3]), (p[4], p[5]), (p[6], p[7])])]
    O = [sh([(p[26] + p[28] * np.cos(q) * ca - p[29] * np.sin(q) * sa, p[27] + p[28] * np.cos(q) * sa + p[29] * np.sin(q) * ca) for q in t])]
    A = [sh([(p[8], p[9]), (p[10], p[11]), (p[12], p[13])]), sh([(p[14], p[15]), (p[16], p[17])])]
    T = sh(M.bez((p[18], p[19]), (p[20], p[21]), (p[22], p[23]), (p[24], p[25]), 32))
    yb = max(A[0][0][1], A[0][2][1]); ya = A[0][1][1]; h = yb - ya; k = (h - 1) / h; xc = (A[0][0][0] + A[0][2][0]) / 2; ay = (ya + yb) / 2
    f = lambda q: (xc + k * (q[0] - xc), ay + k * (q[1] - ay)); A2 = [[f(q) for q in pl] for pl in A]
    d = (A2[0][1][0] - A[0][1][0], A2[0][1][1] - A[0][1][1]); T2 = [(x + d[0], y + d[1]) for x, y in T]
    return N, A2, O, T2, p[31]


def render(tracos, larg, W, H, esc, SS=16):
    im = Image.new("L", (W * SS, H * SS), 0); d = ImageDraw.Draw(im); r = larg * esc * SS / 2
    for pl in tracos:
        pts = [((x + 0.5) * esc * SS, (y + 0.5) * esc * SS) for x, y in pl]
        d.line(pts, fill=255, width=max(1, int(round(larg * esc * SS))), joint="curve")
        for x, y in (pts[0], pts[-1]): d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    return np.array(im, float).reshape(H, SS, W, SS).mean((1, 3)) / 255


def compor(en, c):
    craw = np.clip((en[..., 2] - 86) / (253 - 86), 0, 1) * (en[..., 3] >= 128)
    z = ndi.binary_dilation(craw > 0.02, iterations=1) & (en[..., 3] == 255)
    base = en.copy(); base[z, :3] = M.VERDE
    c = c * (en[..., 3] > 0)
    for L in (4096, 160, 120, 96, 80, 64):
        q = c if L == 4096 else np.round(c * (L - 1)) / (L - 1)
        rgb = base[..., :3] * (1 - q[..., None]) + M.BRANCO * q[..., None]
        out = np.concatenate([np.clip(rgb + 0.5, 0, 255), base[..., 3:]], -1).astype(np.uint8)
        if len(np.unique(out.reshape(-1, 4), axis=0)) <= 256: return out, z, L
    raise RuntimeError("paleta")


def main():
    sai = Path(sys.argv[1]); N, A2, O, T2, w = geometria(); med = {}
    for nome, (W, H, esc), en_p in (("ornament", (128, 128, 1.0), "en/image_ornament__ORN101.gim.png"), ("main", (64, 48, 0.375), "en/image_main__ORN101.gim.png")):
        en = np.array(Image.open(M.B / en_p).convert("RGBA")).astype(float)
        cL = render(N + A2 + O, w, W, H, esc); cT = render([T2], TIL, W, H, esc); c = np.maximum(cL, cT)
        out, z, L = compor(en, c)
        dist = ndi.distance_transform_edt(en[..., 3] >= 128); cA = render(A2, w, W, H, esc); dA = ndi.distance_transform_edt(~(cA > 0.5))
        craw = np.clip((en[..., 2] - 86) / (253 - 86), 0, 1)
        co = np.clip((out[..., 2].astype(float) - 86) / (253 - 86), 0, 1)
        residuos = int(((craw > 0.05) & (c < 0.02) & (co > 0.05) & (en[..., 3] == 255)).sum())
        med[nome] = dict(cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), niveis=L, alfa_igual_EN=bool((out[..., 3] == en[..., 3].astype(np.uint8)).all()),
                         px_faixa_limpos=int(z.sum()), residuos_restantes=residuos, vao_til_A=round(float(dA[cT > 0.5].min()) - 1, 2),
                         til_ate_transparente=round(float(dist[cT > 0.05].min()), 2))
        q = sai / f"ORN101_{nome}_NAO_D.png"; assert not q.exists(), q; Image.fromarray(out, "RGBA").save(q); q.chmod(0o444)
    j = sai / "medidas_nao_D.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
