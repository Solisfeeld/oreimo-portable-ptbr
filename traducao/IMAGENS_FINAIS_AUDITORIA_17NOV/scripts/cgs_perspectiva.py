#!/usr/bin/env python3
"""Cartões "Mudança de perspectiva" (D2 CG302A–305A, CG307A–311A) — CORREÇÃO da limpeza de fundo da Fase 14 (17/11).
Defeito (pedido do Mike: "traço marrom embaixo de 'Visão'" na Manami, e pixels espúrios em geral): o limpador da F14
(imagens_f14.perspectiva) mascarava também bordas de silhueta e a ponta diagonal da faixa e, quando o trecho mascarado
encostava na borda da caixa de texto, pintava o trecho todo com UMA cor → retângulos chapados (atrás de "ectiva" e a faixa
à esquerda de "Visão da Manami", y 241–245, x 312–322: 122–124 onde a faixa é 103–104).
Correção mínima: o LETTERING PT é exatamente o da F14 (mesma fonte Noto Sans JP Medium, mesmo corpo, mesma posição, mesma
sombra: funções tinta/corpo_jp/PERSP/ESQ/X_DIR do próprio imagens_f14.py); muda só a limpeza: máscara = SÓ a letra JP branca
(mais clara que a faixa local, até 3 px abaixo da caixa da F14) + a sombra dela (+1…+2), dilatada 1 px; reconstrução por inpaint (Telea, raio 3) — sem blocos.
Saída: candidatas/d2/CGxxxA.gim.png (paleta JP: disco2_imagens._na_paleta) + medidas.
  build/venv/bin/python cgs_perspectiva.py
"""
import contextlib, io, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/scripts"))
sys.path.insert(0, str(ROOT / "ferramentas"))
import imagens_f14 as f14  # noqa: E402
F14 = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/CANDIDATA_RECURSOS/imagens"
JP2 = ROOT / "build/imagens/disco2/jp"


METODO = "linhas"   # faixas horizontais: interpola cada linha entre os pixels limpos mais próximos (Telea/NS deixavam riscos)


def preencher_linhas(rgb, m):
    """cada trecho mascarado de cada linha = interpolação linear entre o 1º pixel limpo à esquerda e à direita (sem a regra
    da F14 de pintar o trecho todo com uma cor quando encostava na borda da caixa)"""
    out = rgb.copy()
    for y in np.where(m.any(1))[0]:
        xs = np.where(m[y])[0]
        for seg in np.split(xs, np.where(np.diff(xs) > 1)[0] + 1):
            xl, xr = seg[0] - 1, seg[-1] + 1
            if xl < 0: xl = xr
            if xr >= m.shape[1]: xr = xl
            t = ((seg - xl) / max(1, xr - xl))[:, None]
            out[y, seg] = rgb[y, xl] * (1 - t) + rgb[y, xr] * t
    return np.clip(np.round(out), 0, 255).astype(np.uint8)


def mascara_letra(a, cx):
    """letra branca do JP (≥ 25 acima da faixa estimada na linha) + sombra (+1,+1), dilatada 1 px, dentro da caixa"""
    from scipy.ndimage import median_filter
    x0, x1, y0, y1 = cx
    yx = min(y1 + 3, 254)                    # linhas extra: só para pernas (y, g) que CONTINUAM uma letra de dentro da caixa
    lum = a[..., :3].astype(float).mean(2)
    pad = 24
    sub = lum[y0:yx, max(0, x0 - pad):x1 + pad]
    ref = median_filter(sub, size=(1, 41), mode="nearest")
    d = (sub - ref)[:, x0 - max(0, x0 - pad):x0 - max(0, x0 - pad) + (x1 - x0)] > 25
    m = np.zeros(lum.shape, bool)
    m[y0:y1, x0:x1] = d[:y1 - y0]
    for y in range(y1, yx):                  # continuidade vertical com a letra da linha de cima (±1 coluna)
        cima = cv2.dilate(m[y - 1, x0:x1].astype(np.uint8)[None], np.ones((1, 3), np.uint8))[0] > 0
        m[y, x0:x1] = d[y - y0] & cima
    sombra = np.zeros_like(m)
    for dy, dx in ((1, 1), (2, 2), (1, 2), (2, 1)):                 # sombra preta deslocada (+1…+2) do JP
        sombra[dy:, dx:] |= m[:-dy, :-dx]
    return cv2.dilate((m | sombra).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0


def cartao(nome, pt_dir, tam):
    a = np.array(Image.open(JP2 / f"image_event__{nome}.gim.png").convert("RGBA"))
    m = mascara_letra(a, f14.CX_ESQ) | mascara_letra(a, f14.CX_DIR)
    rgb = preencher_linhas(a[..., :3].astype(float), m) if METODO == "linhas" else \
        cv2.inpaint(a[..., :3].copy(), m.astype(np.uint8), METODO[1], METODO[0])
    b = a.copy(); b[m, :3] = rgb[m]
    out = b.astype(float)
    for txt, alinhar, xref, base in ((f14.ESQ, "dir", 255, 228), (pt_dir, "esq", f14.X_DIR, 245)):      # = imagens_f14.perspectiva
        cob, bl = f14.tinta(txt, tam)
        cols = np.where(cob.max(0) > 0.02)[0]
        c0, c1 = cols.min(), cols.max()
        x = xref - c1 if alinhar == "dir" else xref - c0
        y = base - bl
        h, w = cob.shape
        sombra = np.zeros_like(cob); sombra[1:, 1:] = cob[:-1, :-1]
        reg = out[y:y + h, x:x + w, :3] * (1 - 0.5 * sombra[:, :, None])
        al = cob[:, :, None]
        out[y:y + h, x:x + w, :3] = reg * (1 - al) + 255 * al
    im = Image.fromarray(np.clip(np.round(out), 0, 255).astype(np.uint8), "RGBA")
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens as d2
        im = d2._na_paleta(f"image_event__{nome}.gim.png", im)
    return im, int(m.sum())


def espurios(p, j):
    """PT × JP fora do texto dos dois (Δ > 10): componentes"""
    def txt(x):
        claro = x[..., :3].min(-1) > 185
        mm = np.zeros(claro.shape, bool); mm[200:252, :480] = claro[200:252, :480]
        return cv2.dilate(mm.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    R = ~(txt(p) | txt(j)); R[:200] = False; R[252:] = False; R[:, 480:] = False
    d = (np.abs(p - j)[..., :3].max(-1) > 10) & R
    n, lab, st, _ = cv2.connectedComponentsWithStats(d.astype(np.uint8), 8)
    return int(d.sum()), [tuple(int(v) for v in st[i]) for i in range(1, n) if st[i][4] >= 4]


def main():
    sai = OUT / "candidatas/d2"; sai.mkdir(parents=True, exist_ok=True)
    tam, _w = f14.corpo_jp()
    med = {}
    for nome, txt in f14.PERSP.items():
        im, mpx = cartao(nome, txt, tam)
        # (corrigir só o que precisa) base = a F14; só nos DEFEITOS medidos na F14 (componentes espúrios, + 3 px) entra a
        # reconstrução nova; o resto fica byte a byte como a F14
        j = np.array(Image.open(JP2 / f"image_event__{nome}.gim.png").convert("RGBA")).astype(int)
        f = np.array(Image.open(F14 / f"{nome}.gim.png").convert("RGBA")).astype(int)
        _n, comps = espurios(f, j)
        zona = np.zeros(j.shape[:2], bool)
        for (x, y, w, h, _a) in comps:
            zona[max(0, y - 3):y + h + 3, max(0, x - 3):x + w + 3] = True
        nv = np.array(im)
        fin = f.astype(np.uint8).copy(); fin[zona] = nv[zona]
        with contextlib.redirect_stdout(io.StringIO()):
            import disco2_imagens as d2
            im = d2._na_paleta(f"image_event__{nome}.gim.png", Image.fromarray(fin, "RGBA"))
        im.save(sai / f"{nome}.gim.png")
        p = np.array(im).astype(int)
        e_novo, c_novo = espurios(p, j); e_f14, c_f14 = espurios(f, j)
        # o lettering é o mesmo da F14? (pixels de letra clara iguais)
        claro_n = (p[200:252, :480, :3].min(-1) > 200); claro_f = (f[200:252, :480, :3].min(-1) > 200)
        med[nome] = dict(pt=[f14.ESQ, txt], corpo=tam, mascara_px=mpx, zonas_corrigidas=comps, px_trocados_vs_F14=int((np.abs(p - f).max(-1) > 0).sum()), espurios_F14=[e_f14, c_f14], espurios_novo=[e_novo, c_novo],
                         letra_igual_F14=round(float((claro_n == claro_f).mean()), 4), cores=len(np.unique(p.reshape(-1, 4), axis=0)))
        print(nome, txt, "| espúrios F14:", e_f14, c_f14, "→ novo:", e_novo, c_novo, "| letra = F14:", med[nome]["letra_igual_F14"])
    json.dump(med, open(OUT / "candidatas/d2/medidas_cgs_perspectiva.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
