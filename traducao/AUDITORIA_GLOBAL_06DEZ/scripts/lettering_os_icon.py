#!/usr/bin/env python3
"""Lettering dos comandos do os_icon (SELECT/SET? → ESCOLHA|ESCOLHER/USAR?) no PRINCÍPIO DE CONSTRUÇÃO do JP (etapa D, 06/12).

Análise do JP (pixel a pixel): letras de 3–4 px renderizadas com antisserrilhado (hastes brancas OU em tom claro conforme a fase
sub-pixel), placa = dilatação de 1 px da letra (vazada onde a letra é aberta: boca do C, pescoço do ?), linha de sombra embaixo.
Este módulo:
  cobertura_jp(cel)            -> mapa de cobertura das letras no JP (canal azul: placa ≈ 0, branco = 1)
  renderizar(texto, fonte, ...) -> cobertura por super-amostragem (8×) e redução por média (antisserrilhado real)
  ajustar()                    -> busca fonte/peso/largura/tamanho/fase que melhor reproduz o SELECT e o SET? do JP
Só gera candidatas em arquivos separados; nada vigente é alterado.
"""
import itertools
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SS = 8
ROOT = Path(__file__).resolve().parents[3]
FONTES = {
    "NimbusSansNarrow-Regular": ("/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Regular.otf", None),
    "NimbusSansNarrow-Bold": ("/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf", None),
    "Ubuntu-C": ("/usr/share/fonts/truetype/ubuntu/Ubuntu-C.ttf", None),
    "URWGothic-Book": ("/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf", None),
    "URWGothic-Demi": ("/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf", None),
}
for w in (75, 87, 100):
    for g in (400, 500, 600):
        FONTES[f"Archivo-w{w}-g{g}"] = (str(ROOT / "ferramentas/fontes/archivo/Archivo[wdth,wght].ttf"), {"wdth": w, "wght": g})
        FONTES[f"Saira-w{w}-g{g}"] = (str(ROOT / "ferramentas/fontes/saira/Saira[wdth,wght].ttf"), {"wdth": w, "wght": g})


def carregar(nome, tam):
    arq, var = FONTES[nome]
    f = ImageFont.truetype(arq, tam)
    if var:
        try:
            eixos = f.get_variation_axes()
            f.set_variation_by_axes([var.get(e["name"].decode() if isinstance(e["name"], bytes) else e["name"],
                                             e["default"]) for e in eixos])
        except Exception:  # noqa: BLE001
            nomes = {"wdth": "Width", "wght": "Weight"}
            f.set_variation_by_axes([var[k] for k in ("wdth", "wght")])
    return f


def renderizar(texto, nome, cap_px, track_px, fx, fy, larg, alt):
    """Cobertura (alt × larg) com o topo das maiúsculas na linha 0 + fy/SS e início em fx/SS."""
    tam = 40
    f = carregar(nome, tam)
    capH = f.getbbox("H")[3] - f.getbbox("H")[1]
    tam = max(4, int(round(tam * cap_px * SS / capH)))
    f = carregar(nome, tam)
    topo = f.getbbox("H")[1]
    im = Image.new("L", (larg * SS, alt * SS), 0)
    d = ImageDraw.Draw(im)
    x = fx
    for ch in texto:
        d.text((x, fy - topo), ch, fill=255, font=f)
        x += f.getlength(ch) + track_px * SS
    a = np.array(im, float).reshape(alt, SS, larg, SS).mean((1, 3)) / 255
    return a


def cobertura_jp(cel_rgba, linhas, colunas):
    a = cel_rgba[linhas[0]:linhas[1], colunas[0]:colunas[1]].astype(float)
    b = a[..., 2]
    placa_b = np.median(b[(a[..., 3] > 200) & (b < 120)])
    c = np.clip((b - placa_b) / (255 - placa_b), 0, 1)
    c[a[..., 3] < 200] = 0
    return c


def ajustar(alvo, texto, caps):
    alt, larg = alvo.shape
    melhor = []
    for nome in FONTES:
        for cap in caps:
            for tr in (0.0, 0.5, 1.0):
                for fx in range(0, 3 * SS, 2):
                    for fy in range(0, SS, 2):
                        try:
                            r = renderizar(texto, nome, cap, tr, fx, fy, larg, alt)
                        except Exception:  # noqa: BLE001
                            continue
                        e = float(np.abs(r - alvo).sum())
                        melhor.append((e, nome, cap, tr, fx, fy))
    melhor.sort()
    return melhor[:12]


if __name__ == "__main__":
    os_png = sys.argv[1]
    a = np.array(Image.open(os_png).convert("RGBA")).astype(int)
    # SELECT: célula 0, linhas 31–36 (maiúsculas), colunas x 6–33 (com folga); SET?: célula 2, linhas 30–36, x 9–30
    sel = cobertura_jp(a[0:40], (30, 38), (6, 34))
    print("SELECT JP cobertura (linhas 30–37):")
    for l in sel:
        print("  " + "".join(" .:-=+*#%@"[min(9, int(v * 9.99))] for v in l))
    res = ajustar(sel, "SELECT", (5.5, 6.0, 6.5))
    for r in res:
        print("  erro %.2f %s cap %.1f track %.1f fx %d fy %d" % r)


# ---------------------------------------------------------------- composição da célula (candidata)
def _dil(m):
    v = m.copy()
    v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]
    return v


def compor_celula(cel_jp, texto, fonte, cap, linha_cap, track=0.0, centro_x=None):
    """cel_jp: célula 64×40 RGBA do JP do disco (cores/alfas da placa e da sombra lidos dela).
    Mantém o JP nas linhas 0–29 (círculo); refaz placa/letras/sombra das linhas 30–39."""
    J = cel_jp.astype(float)
    sub = J[30:38]
    placa = np.median(sub[(sub[..., 3] > 200) & (sub[..., 2] < 120)], axis=0)        # cor e alfa da placa
    somb_px = J[38][(J[38][..., 3] > 20) & (J[38][..., 3] < 120)]
    sombra = np.median(somb_px, axis=0) if len(somb_px) else np.array([195, 195, 195, 60.0])
    larg = 64
    cov = renderizar(texto, fonte, cap, track, 0, 0, larg, 10)
    cols = np.nonzero(cov.max(0) > 0.12)[0]
    w = cols.max() - cols.min() + 1
    if centro_x is None:
        centro_x = 19.0
    dx = int(round(centro_x - (cols.min() + cols.max()) / 2.0)) - cols.min()
    full = np.zeros((40, larg))
    for y in range(10):
        yy = linha_cap + y
        if yy < 40:
            linha = np.roll(cov[y], dx + cols.min()) if False else np.zeros(larg)
            src = cov[y, cols.min():cols.max() + 1]
            x0 = cols.min() + dx
            linha[x0:x0 + w] = src
            full[yy] = linha
    letra = full > 0.12
    pl = _dil(letra)
    diag = np.zeros_like(letra)
    diag[1:, 1:] |= letra[:-1, :-1]; diag[1:, :-1] |= letra[:-1, 1:]; diag[:-1, 1:] |= letra[1:, :-1]; diag[:-1, :-1] |= letra[1:, 1:]
    canto = diag & ~pl
    out = J.copy()
    out[30:40] = [255, 255, 255, 0]
    for y in range(30, 40):
        for x in range(larg):
            if pl[y, x] or canto[y, x]:
                a = placa[3] if pl[y, x] else placa[3] * 0.3
                c = full[y, x]
                rgb = placa[:3] * (1 - c) + 255 * c
                out[y, x] = [*rgb, max(a, 255 * c)]
    # sombra (+1,+1) onde não há placa
    m = pl | canto
    sh = np.zeros_like(m); sh[1:, 1:] = m[:-1, :-1]
    for y in range(30, 40):
        for x in range(larg):
            if sh[y, x] and not m[y, x]:
                out[y, x] = sombra
    return np.clip(out.round(), 0, 255).astype(np.uint8), (int(cols.min() + dx), int(cols.min() + dx + w - 1))


def renderizar_grade(texto, nome, cap_px, track_px, larg, alt, contraste=(0.15, 0.85)):
    """Como renderizar(), mas cada letra é posicionada na fase sub-pixel (x e y) que minimiza os meios-tons
    (Σ c·(1−c)) — equivalente a um "hinting" — e o avanço é arredondado ao pixel. Curva de contraste linear
    entre contraste[0] e contraste[1]."""
    tam = 40
    f = carregar(nome, tam)
    capH = f.getbbox("H")[3] - f.getbbox("H")[1]
    tam = max(4, int(round(tam * cap_px * SS / capH)))
    f = carregar(nome, tam)
    topo = f.getbbox("H")[1]
    # fase vertical única (pela letra H)
    melhor_fy, melhor = 0, None
    for fy in range(SS):
        im = Image.new("L", (8 * SS, alt * SS), 0)
        ImageDraw.Draw(im).text((0, fy - topo), "H", fill=255, font=f)
        c = np.array(im, float).reshape(alt, SS, 8, SS).mean((1, 3)) / 255
        e = (c * (1 - c)).sum()
        if melhor is None or e < melhor:
            melhor, melhor_fy = e, fy
    out = np.zeros((alt, larg))
    x = 0
    for ch in texto:
        g = None
        for fx in range(SS):
            im = Image.new("L", (12 * SS, alt * SS), 0)
            ImageDraw.Draw(im).text((fx - f.getbbox(ch)[0], melhor_fy - topo), ch, fill=255, font=f)
            c = np.array(im, float).reshape(alt, SS, 12, SS).mean((1, 3)) / 255
            e = (c * (1 - c)).sum()
            if g is None or e < g[0]:
                g = (e, c)
        c = g[1]
        cols = np.nonzero(c.max(0) > 0.05)[0]
        if len(cols):
            w = cols.max() + 1
            out[:, x:x + w] = np.maximum(out[:, x:x + w], c[:, :w][:, :max(0, min(w, larg - x))])
            x += w + int(round(track_px)) + 1
        else:
            x += int(round(f.getlength(ch) / SS))
    lo, hi = contraste
    return np.clip((out - lo) / (hi - lo), 0, 1)


def compor_celula2(cel_jp, cov, linha_cap, centro_x=19.0):
    """Igual a compor_celula, recebendo a cobertura já pronta (alt × 64)."""
    J = cel_jp.astype(float)
    sub = J[30:38]
    placa = np.median(sub[(sub[..., 3] > 200) & (sub[..., 2] < 120)], axis=0)
    somb_px = J[38][(J[38][..., 3] > 20) & (J[38][..., 3] < 120)]
    sombra = np.median(somb_px, axis=0) if len(somb_px) else np.array([195, 195, 195, 60.0])
    larg = 64
    cols = np.nonzero(cov.max(0) > 0.12)[0]
    w = cols.max() - cols.min() + 1
    x0 = int(round(centro_x - (w - 1) / 2.0))
    full = np.zeros((40, larg))
    for y in range(cov.shape[0]):
        if linha_cap + y < 40:
            full[linha_cap + y, x0:x0 + w] = cov[y, cols.min():cols.max() + 1]
    letra = full > 0.12
    pl = _dil(letra)
    diag = np.zeros_like(letra)
    diag[1:, 1:] |= letra[:-1, :-1]; diag[1:, :-1] |= letra[:-1, 1:]; diag[:-1, 1:] |= letra[1:, :-1]; diag[:-1, :-1] |= letra[1:, 1:]
    canto = diag & ~pl
    out = J.copy()
    out[30:40] = [255, 255, 255, 0]
    for y in range(30, 40):
        for x in range(larg):
            if pl[y, x] or canto[y, x]:
                a = placa[3] if pl[y, x] else placa[3] * 0.3
                c = full[y, x]
                out[y, x] = [*(placa[:3] * (1 - c) + 255 * c), max(a, 255 * c)]
    m = pl | canto
    sh = np.zeros_like(m); sh[1:, 1:] = m[:-1, :-1]
    for y in range(30, 40):
        for x in range(larg):
            if sh[y, x] and not m[y, x]:
                out[y, x] = sombra
    return np.clip(out.round(), 0, 255).astype(np.uint8), (x0, x0 + w - 1)


def renderizar_grade2(texto, nome, cap_px, alt, gap=1, contraste=(0.2, 0.8), fase_x=True):
    """Maiúscula com exatamente cap_px pixels (tamanho escolhido pela altura real do H a 8×), topo na linha 0,
    letras recortadas na tinta e separadas por `gap` px; fase sub-pixel horizontal por letra (menos meios-tons)."""
    alvo = cap_px * SS
    tam, f = None, None
    for t in range(20, 400):
        ft = carregar(nome, t)
        bb = ft.getbbox("H")
        if bb[3] - bb[1] >= alvo:
            tam, f = t, ft
            break
    topo = f.getbbox("H")[1]
    out = np.zeros((alt, 200))
    x = 0
    for ch in texto:
        melhor = None
        for fx in (range(SS) if fase_x else (0,)):
            im = Image.new("L", (16 * SS, alt * SS), 0)
            ImageDraw.Draw(im).text((fx - f.getbbox(ch)[0] + SS, -topo), ch, fill=255, font=f)
            c = np.array(im, float).reshape(alt, SS, 16, SS).mean((1, 3)) / 255
            c = np.clip((c - contraste[0]) / (contraste[1] - contraste[0]), 0, 1)
            e = (c * (1 - c)).sum() + 0.02 * c.sum()
            if melhor is None or e < melhor[0]:
                melhor = (e, c)
        c = melhor[1]
        cols = np.nonzero(c.max(0) > 0.1)[0]
        if not len(cols):
            x += 2
            continue
        g = c[:, cols.min():cols.max() + 1]
        out[:, x:x + g.shape[1]] = np.maximum(out[:, x:x + g.shape[1]], g)
        x += g.shape[1] + gap
    return out[:, :max(1, x - gap)]
