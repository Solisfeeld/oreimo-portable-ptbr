"""Motor de letreiros para as imagens PT-BR (camadas: sombra, brilho, contornos, preenchimento).

Usado por imagens_texto.py e tukkomi.py. Tudo determinístico (reprodutível a partir dos originais JP).
* escrever(img, caixa, texto, estilo) — ajusta o tamanho para caber na caixa (sem distorcer), com
  preenchimento sólido ou gradiente vertical, contornos em várias camadas, brilho (glow) e sombra
  desfocados, inclinação (itálico sintético) e espaçamento entre letras;
* remover(img, mascara) — apaga texto reconstruindo o fundo com OpenCV (Telea) quando disponível
  (build/venv), senão por difusão; o alfa é reconstruído à parte.
Fontes livres em ferramentas/fontes/ (OFL, ver LEIA-ME.md).
"""
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
F = ROOT / "ferramentas" / "fontes"
FONTES = {
    "arred_medio": F / "mplusrounded1c" / "MPLUSRounded1c-Medium.ttf",
    "arred_negrito": F / "mplusrounded1c" / "MPLUSRounded1c-Bold.ttf",
    "arred_extra": F / "mplusrounded1c" / "MPLUSRounded1c-ExtraBold.ttf",
    "arred_preto": F / "mplusrounded1c" / "MPLUSRounded1c-Black.ttf",
    "maru_preto": F / "zenmarugothic" / "ZenMaruGothic-Black.ttf",
    "anton": F / "anton" / "Anton-Regular.ttf",
    "cond_extra": F / "barlowcondensed" / "BarlowCondensed-ExtraBold.ttf",
    "cond_preto": F / "barlowcondensed" / "BarlowCondensed-Black.ttf",
    "jp_black": (F / "notosansjp" / "NotoSansJP[wght].ttf", "Black"),
    "jp_extra": (F / "notosansjp" / "NotoSansJP[wght].ttf", "ExtraBold"),
    "jp_bold": (F / "notosansjp" / "NotoSansJP[wght].ttf", "Bold"),
    "geometrica": Path("/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf"),   # tipo Avant Garde (URW, livre)
    "geometrica_demi": Path("/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"),
    "gotica": Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"),
    "gotica_reg": Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"),
    "mincho": Path("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"),
}


@dataclass
class Estilo:
    fonte: str = "arred_extra"
    tam_max: int = 24
    tam_min: int = 9
    cor: tuple = (0, 0, 0, 255)               # preenchimento sólido
    grad: tuple | None = None                 # (cor_topo, cor_base) ou N paradas — gradiente vertical do texto
    contornos: list = field(default_factory=list)   # [(largura, cor)], do mais externo ao mais interno
    brilho: tuple | None = None               # (raio, cor, intensidade 0..1)
    sombra: tuple | None = None               # (dx, dy, desfoque, cor)
    inclinacao: float = 0.0                   # itálico sintético (deslocamento x por y; 0.18 ≈ 10°)
    rotacao: float = 0.0                      # graus, positivo = sobe para a direita (anti-horário)
    espaco: float = 0.0                       # espaçamento extra entre letras (px)
    entrelinha: float = 1.0
    alinhar: str = "centro"                   # centro | esq | dir
    valinhar: str = "centro"                  # centro | topo
    vazado: bool = False                      # texto recortado (transparente) da imagem


_CACHE = {}


def _fonte(nome, tam):
    if (nome, tam) in _CACHE:
        return _CACHE[(nome, tam)]
    p = FONTES[nome]
    if isinstance(p, tuple):                 # fonte variável: (arquivo, instância nomeada)
        f = ImageFont.truetype(str(p[0]), tam)
        f.set_variation_by_name(p[1])
    else:
        f = ImageFont.truetype(str(p), tam, index=0)
    _CACHE[(nome, tam)] = f
    return f


def _linha_mask(txt, f, espaco):
    """Máscara L de uma linha (com espaçamento entre letras) e a métrica (ascent+descent)."""
    asc, desc = f.getmetrics()
    if not espaco:
        w = int(np.ceil(f.getlength(txt))) + 4
        m = Image.new("L", (max(w, 1), asc + desc + 4), 0)
        ImageDraw.Draw(m).text((2, 2), txt, font=f, fill=255)
        return m
    larg = [f.getlength(c) for c in txt]
    w = int(np.ceil(sum(larg) + espaco * max(len(txt) - 1, 0))) + 4
    m = Image.new("L", (max(w, 1), asc + desc + 4), 0)
    d = ImageDraw.Draw(m)
    x = 2.0
    for c, lw in zip(txt, larg):
        d.text((x, 2), c, font=f, fill=255)
        x += lw + espaco
    return m


def _bloco_mask(texto, est, tam):
    f = _fonte(est.fonte, tam)
    linhas = [_linha_mask(t, f, est.espaco * tam / 24) for t in texto.split("\n")]
    # passo entre linhas proporcional ao tamanho (as métricas asc+desc das fontes CJK são ~1,45 em, largas
    # demais para latim): 1,2 em × entrelinha
    passo = int(round(tam * 1.2 * est.entrelinha))
    W = max(m.width for m in linhas)
    H = passo * (len(linhas) - 1) + linhas[-1].height
    m = Image.new("L", (W, H), 0)
    for i, ln in enumerate(linhas):
        x = {"centro": (W - ln.width) // 2, "esq": 0, "dir": W - ln.width}[est.alinhar]
        camada = Image.new("L", (W, H), 0)
        camada.paste(ln, (x, i * passo))
        m = ImageChops.lighter(m, camada)      # junta por máximo (paste cortaria a linha de cima)
    if est.inclinacao:
        extra = int(abs(est.inclinacao) * H) + 2
        m2 = Image.new("L", (W + extra, H), 0)
        m2.paste(m, (extra if est.inclinacao > 0 else 0, 0))
        k = est.inclinacao
        m = m2.transform(m2.size, Image.AFFINE, (1, k, -k * H if k > 0 else 0, 0, 1, 0), Image.BICUBIC)
    if est.rotacao:
        # renderiza em 4× e gira (bordas limpas), depois volta ao tamanho
        big = m.resize((m.width * 4, m.height * 4), Image.LANCZOS).rotate(est.rotacao, Image.BICUBIC, expand=True)
        m = big.resize((max(1, big.width // 4), max(1, big.height // 4)), Image.LANCZOS)
    bb = m.getbbox() or (0, 0, 1, 1)
    return m.crop(bb)


def _margem(est):
    return sum(w for w, _ in est.contornos) + (est.brilho[0] if est.brilho else 0) + \
        (max(abs(est.sombra[0]), abs(est.sombra[1])) + est.sombra[2] if est.sombra else 0)


def medir(texto, est, tam):
    m = _bloco_mask(texto, est, tam)
    e = sum(w for w, _ in est.contornos)
    return m.width + 2 * e, m.height + 2 * e


def ajustar(texto, est, larg, alt):
    for t in range(est.tam_max, est.tam_min - 1, -1):
        w, h = medir(texto, est, t)
        if w <= larg and h <= alt:
            return t
    return est.tam_min


def _dilatar(m, r):
    if r <= 0:
        return m
    return m.filter(ImageFilter.MaxFilter(2 * int(r) + 1))


def _cor_layer(size, cor):
    return Image.new("RGBA", size, tuple(cor))


def _camada(fill, mascara):
    """Cor do preenchimento com alfa = alfa da cor × máscara. (Image.composite contra um transparente
    PRETO escurecia as bordas semitransparentes: brilho branco virava cinza — corrigido em 23/10.)"""
    out = fill.copy()
    a = np.array(fill.getchannel("A"), dtype=np.uint16) * np.array(mascara, dtype=np.uint16) // 255
    out.putalpha(Image.fromarray(a.astype(np.uint8), "L"))
    return out


def escrever(img: Image.Image, caixa, texto, est: Estilo, tam=None):
    """Desenha `texto` dentro de caixa=(x0,y0,x1,y1). Devolve o tamanho de fonte usado."""
    x0, y0, x1, y1 = caixa
    e_contorno = sum(w for w, _ in est.contornos)
    if tam is None:
        tam = ajustar(texto, est, x1 - x0, y1 - y0)
    m = _bloco_mask(texto, est, tam)
    W, H = img.size
    px = {"centro": x0 + (x1 - x0 - m.width) / 2, "esq": x0 + e_contorno,
          "dir": x1 - e_contorno - m.width}[est.alinhar]
    py = y0 + (y1 - y0 - m.height) / 2 if est.valinhar == "centro" else y0 + e_contorno
    base = Image.new("L", (W, H), 0)
    base.paste(m, (int(round(px)), int(round(py))))
    if est.vazado:
        arr = np.array(img)
        arr[..., 3] = (arr[..., 3].astype(int) * (255 - np.array(base, int)) // 255).astype(np.uint8)
        img.paste(Image.fromarray(arr, "RGBA"))
        return tam
    cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    total = _dilatar(base, e_contorno)
    if est.sombra:
        dx, dy, blur, cor = est.sombra
        s = ImageChops.offset(total, int(dx), int(dy)).filter(ImageFilter.GaussianBlur(blur))
        cam.alpha_composite(_camada(_cor_layer((W, H), cor), s))
    if est.brilho:
        r, cor, k = est.brilho
        g = _dilatar(total, max(1, r // 2)).filter(ImageFilter.GaussianBlur(r))
        g = g.point(lambda v: min(255, int(v * k * 2)))
        cam.alpha_composite(_camada(_cor_layer((W, H), cor), g))
    acum = e_contorno
    for w, cor in est.contornos:
        mk = _dilatar(base, acum)
        cam.alpha_composite(_camada(_cor_layer((W, H), cor), mk))
        acum -= w
    if est.grad:
        # grad = (topo, base) ou lista de N paradas igualmente espaçadas (perfil amostrado do JP)
        paradas = np.array([tuple(c)[:4] if len(c) == 4 else tuple(c) + (255,) for c in est.grad], float)
        bb = base.getbbox() or (0, 0, W, H)
        n_l = texto.count("\n") + 1           # o degradê se repete em cada linha (como nos letreiros JP)
        faixa = max((bb[3] - bb[1]) / n_l, 1)
        ys = np.clip(((np.arange(H) - bb[1]) % faixa) / max(faixa - 1, 1), 0, 1)
        pos = ys * (len(paradas) - 1)
        i0 = np.clip(np.floor(pos).astype(int), 0, len(paradas) - 2)
        f = (pos - i0)[:, None]
        linha = paradas[i0] * (1 - f) + paradas[i0 + 1] * f
        arr = linha[:, None, :] * np.ones((1, W, 1))
        fill = Image.fromarray(arr.astype(np.uint8), "RGBA")
    else:
        fill = _cor_layer((W, H), est.cor)
    cam.alpha_composite(_camada(fill, base))
    img.alpha_composite(cam)
    return tam


# ------------------------------------------------------------------ remoção de texto
def remover(arr: np.ndarray, mascara: np.ndarray, raio=3, alfa="manter"):
    """Reconstrói os pixels de `mascara` (bool) a partir do entorno. arr = RGBA uint8.
    alfa: 'manter' (só RGB), 'reconstruir' (inpaint do alfa também), 'zerar' (transparente)."""
    out = arr.copy()
    try:
        import cv2
        rgb = np.ascontiguousarray(arr[..., :3])
        m8 = (mascara * 255).astype(np.uint8)
        out[..., :3] = cv2.inpaint(rgb, m8, raio, cv2.INPAINT_TELEA)
        if alfa == "reconstruir":
            out[..., 3] = cv2.inpaint(np.ascontiguousarray(arr[..., 3]), m8, raio, cv2.INPAINT_TELEA)
    except ImportError:
        out = _difusao(arr, mascara)
    if alfa == "zerar":
        out[mascara] = 0
    return out


def _difusao(a, mask, it=400):
    f = a.astype(float)
    acc = f.copy()
    acc[mask] = 0
    w = (~mask).astype(float)
    for _ in range(it):
        def viz(x):
            return np.roll(x, 1, 0) + np.roll(x, -1, 0) + np.roll(x, 1, 1) + np.roll(x, -1, 1)
        s, ws = viz(acc), viz(w)
        novo = np.where(ws[..., None] > 0, s / np.maximum(ws[..., None], 1e-6), 0)
        acc = np.where(mask[..., None], novo, f)
        w = np.where(mask, np.minimum(ws, 1.0), 1.0)
    return np.clip(acc, 0, 255).astype(np.uint8)


def dilatar_mask(m: np.ndarray, r: int) -> np.ndarray:
    if r <= 0:
        return m
    im = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1))
    return np.array(im) > 0
