#!/usr/bin/env python3
"""Gera a arte original do site e do README (SVG com o texto em curvas). Nada aqui usa imagem do jogo.

    build/venv/bin/python ferramentas/publicacao/gerar_arte_site.py

Fontes livres locais (OFL): só as curvas vão para os SVG; os arquivos de fonte não são publicados.
"""
import math
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
PUB = Path(__file__).resolve().parent / "docs_publicos"
SITE = PUB / "site" / "assets"
IMG = PUB / "docs" / "imagens"
ANTON = TTFont(ROOT / "ferramentas/fontes/anton/Anton-Regular.ttf")
NOTO = TTFont(ROOT / "ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf")
BARLOW = TTFont(ROOT / "ferramentas/fontes/barlowcondensed/BarlowCondensed-ExtraBold.ttf")
ROSA, LIMA, OURO, TINTA, CREME = "#ff3d7f", "#9be22d", "#ffc93c", "#17111f", "#fff6e9"
TITULO_JP = "俺の妹がこんなに可愛いわけがない ポータブルが続くわけがない"


def curvas(fonte, texto, tam, x, y, ancora="start", espaco=0.0, local=None):
    """-> atributo d com o texto em curvas; x, y = início da linha de base (ancora start/middle/end)."""
    gs = fonte.getGlyphSet(location=local) if local else fonte.getGlyphSet()
    cmap, upm = fonte.getBestCmap(), fonte["head"].unitsPerEm
    k = tam / upm
    nomes = [cmap.get(ord(c), ".notdef") for c in texto]
    larg = sum(gs[n].width * k + espaco for n in nomes) - espaco
    px = x - (larg if ancora == "end" else larg / 2 if ancora == "middle" else 0)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in nomes:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, px, y)))
        px += gs[n].width * k + espaco
    return pen.getCommands()


def estrela(cx, cy, r, rot=0, rel=0.42):
    p = []
    for i in range(10):
        a = math.radians(rot - 90 + i * 36)
        q = r if i % 2 == 0 else r * rel
        p.append(f"{cx + q * math.cos(a):.1f},{cy + q * math.sin(a):.1f}")
    return "M" + " ".join(p) + "Z"


def raios(cx, cy, r, n=28):
    d = []
    for i in range(0, n, 2):
        a, b = [math.radians(j * 360 / n) for j in (i, i + 1)]
        d.append(f"M{cx},{cy}L{cx + r * math.cos(a):.0f},{cy + r * math.sin(a):.0f}L{cx + r * math.cos(b):.0f},{cy + r * math.sin(b):.0f}Z")
    return "".join(d)


CORACAO = "M0,-14C-6,-30 -30,-30 -30,-8C-30,10 -12,22 0,34C12,22 30,10 30,-8C30,-30 6,-30 0,-14Z"


def umd(x, y, l, id_, cor1, cor2, rotulo, sub, ativo=True):
    """Cartucho estilo disco óptico portátil, desenho próprio: corpo, janela e disco. l = largura; altura = 1,04 × l."""
    h = l * 1.04
    cx, cy, r = x + l / 2, y + h * 0.5, l * 0.36
    def fatia(a, l_, c, op):
        return (f'<path d="M{cx},{cy}L{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}A{r},{r} 0 0 1 '
                f'{cx + r * math.cos(math.radians(a + l_)):.1f},{cy + r * math.sin(math.radians(a + l_)):.1f}Z" fill="{c}" opacity="{op}"/>')
    base = "#dfe3ee" if ativo else "#5d5a66"
    faixas = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}"/>'
    if ativo:                                      # brilho de disco: dois feixes opostos, com um toque de arco-íris nas bordas
        for a0 in (28, 208):
            faixas += fatia(a0 - 16, 16, "#ffb3d0", .55) + fatia(a0, 36, "#ffffff", .95) + fatia(a0 + 36, 14, "#a9e8ff", .6) + fatia(a0 + 50, 12, "#ffe08a", .5)
        for a0 in (118, 298):
            faixas += fatia(a0, 34, "#9aa3bd", .35)
    else:
        for a0 in (28, 208):
            faixas += fatia(a0, 36, "#8a8794", .6)
    return f'''<g>
<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{cor1}"/><stop offset="1" stop-color="{cor2}"/></linearGradient>
<path d="M{x + 14},{y}H{x + l - 14}Q{x + l},{y} {x + l},{y + 14}V{y + h - l * .22}Q{x + l},{y + h - 8} {x + l - l * .12},{y + h}H{x + l * .12}Q{x},{y + h - 8} {x},{y + h - l * .22}V{y + 14}Q{x},{y} {x + 14},{y}Z" fill="url(#{id_})" stroke="#000" stroke-opacity=".35" stroke-width="2"/>
<circle cx="{cx}" cy="{cy}" r="{r + 7}" fill="#0c0912"/>
<g class="umd-disco" style="transform-origin:{cx}px {cy}px;transform-box:view-box">{faixas}</g>
<circle cx="{cx}" cy="{cy}" r="{r * .3:.1f}" fill="{TINTA}"/><circle cx="{cx}" cy="{cy}" r="{r * .13:.1f}" fill="#fff" opacity=".85"/>
<path d="{curvas(ANTON, rotulo, l * .1, cx, y + l * .12, 'middle', 1.5)}" fill="#fff"/>
<path d="{curvas(BARLOW, sub, l * .075, cx, y + h - l * .045, 'middle', .8)}" fill="#fff" opacity=".92"/>
</g>'''


def capa():
    W, H = 600, 780
    est = "".join(f'<path d="{estrela(*e)}" fill="{c}"/>' for e, c in (
        ((96, 118, 26, 12), OURO), ((512, 96, 18, -10), "#fff"), ((540, 330, 30, 20), OURO), ((86, 400, 16, 8), "#fff"), ((470, 186, 10, 0), LIMA), ((150, 210, 9, 0), "#fff")))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">Capa ilustrativa do projeto Oreimo Portable PT-BR, Disco 1. Arte original, não é a capa oficial do jogo.</title>
<defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5c96"/><stop offset=".55" stop-color="#e01f6e"/><stop offset="1" stop-color="#5a1466"/></linearGradient>
<pattern id="m" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="7" cy="7" r="2.4" fill="#fff" opacity=".16"/></pattern>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#f)"/>
<path d="{raios(330, 330, 900)}" fill="#fff" opacity=".09"/><rect width="{W}" height="{H}" fill="url(#m)"/>
<g transform="translate(350 335) scale(7.2)" fill="#fff" opacity=".13"><path d="{CORACAO}"/></g>{est}
<rect width="46" height="{H}" fill="{TINTA}"/>
<g transform="translate(32 {H - 26}) rotate(-90)"><path d="{curvas(ANTON, 'OREIMO PORTABLE PT-BR', 24, 0, 0, espaco=2)}" fill="#fff"/></g>
<rect x="46" width="{W}" height="58" fill="{TINTA}"/><path d="{curvas(BARLOW, 'TRADUÇÃO DE FÃS PARA PSP', 25, 72, 39, espaco=2)}" fill="#fff"/>
<path d="{estrela(556, 29, 14)}" fill="{OURO}"/>
<g transform="rotate(-5 330 300)">
<path d="{curvas(ANTON, 'OREIMO', 152, 334, 318, 'middle', 3)}" fill="{TINTA}" transform="translate(7 7)"/>
<path d="{curvas(ANTON, 'OREIMO', 152, 334, 318, 'middle', 3)}" fill="#fff"/>
<path d="{curvas(ANTON, 'PORTABLE', 76, 334, 412, 'middle', 3)}" fill="{TINTA}" transform="translate(5 5)"/>
<path d="{curvas(ANTON, 'PORTABLE', 76, 334, 412, 'middle', 3)}" fill="{LIMA}"/></g>
<path d="{curvas(NOTO, TITULO_JP, 15.5, 334, 472, 'middle', local={'wght': 700})}" fill="#fff"/>
<rect x="46" y="{H - 214}" width="{W}" height="214" fill="{TINTA}" opacity=".92"/>
{umd(84, H - 196, 170, 'u1', '#ff5c96', '#a3134f', 'DISCO 1', 'TRADUÇÃO CONCLUÍDA')}
<path d="{curvas(ANTON, 'PT-BR', 88, 288, H - 90, espaco=2)}" fill="{OURO}"/>
<path d="{curvas(BARLOW, 'VOZES JAPONESAS ORIGINAIS', 22, 289, H - 56, espaco=1)}" fill="#fff"/>
<path d="{curvas(BARLOW, 'TEXTOS E MENUS EM PORTUGUÊS', 22, 289, H - 29, espaco=1)}" fill="#fff" opacity=".85"/>
</g></svg>'''


def umd_solo(nome, id_, c1, c2, rot, sub, ativo):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 244 258" role="img" aria-label="{nome}">{umd(2, 2, 240, id_, c1, c2, rot, sub, ativo)}</svg>'


def banner():
    W, H = 1280, 440
    est = "".join(f'<path d="{estrela(*e)}" fill="{c}"/>' for e, c in (
        ((70, 70, 26, 10), OURO), ((690, 66, 18, -12), "#fff"), ((1236, 66, 24, 18), OURO), ((36, 300, 12, 0), "#fff")))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">Oreimo Portable PT-BR: tradução brasileira de fãs para PSP. Arte original do projeto.</title>
<defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5c96"/><stop offset=".6" stop-color="#d91a69"/><stop offset="1" stop-color="#4a1260"/></linearGradient>
<pattern id="m" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="7" cy="7" r="2.4" fill="#fff" opacity=".15"/></pattern>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#f)"/><path d="{raios(1010, 220, 1300, 36)}" fill="#fff" opacity=".08"/><rect width="{W}" height="{H}" fill="url(#m)"/>
<g transform="translate(1010 212) scale(6.2)" fill="#fff" opacity=".13"><path d="{CORACAO}"/></g>{est}
<g transform="rotate(-3 380 200)">
<path d="{curvas(ANTON, 'OREIMO', 158, 70, 214, espaco=3)}" fill="{TINTA}" transform="translate(7 7)"/><path d="{curvas(ANTON, 'OREIMO', 158, 70, 214, espaco=3)}" fill="#fff"/>
<path d="{curvas(ANTON, 'PORTABLE', 78, 74, 310, espaco=3)}" fill="{TINTA}" transform="translate(5 5)"/><path d="{curvas(ANTON, 'PORTABLE', 78, 74, 310, espaco=3)}" fill="{LIMA}"/>
<path d="{curvas(ANTON, 'PT-BR', 78, 404, 310, espaco=3)}" fill="{TINTA}" transform="translate(5 5)"/><path d="{curvas(ANTON, 'PT-BR', 78, 404, 310, espaco=3)}" fill="{OURO}"/></g>
<path d="{curvas(BARLOW, 'TRADUÇÃO BRASILEIRA DE FÃS  ·  VISUAL NOVEL DE PSP', 31, 76, 386, espaco=1.6)}" fill="#fff"/>
{umd(780, 86, 248, 'u1', '#ff5c96', '#a3134f', 'DISCO 1', 'TRADUÇÃO CONCLUÍDA')}
{umd(1030, 106, 212, 'u2', '#6d6a76', '#3b3843', 'DISCO 2', 'INDISPONÍVEL', False)}
</g></svg>'''


def faixa(nome, rotulo, texto, cor, fundo="#17111f", tinta="#ffffff"):
    W, H = 640, 76
    (IMG / nome).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{rotulo}: {texto}"><title>{rotulo}: {texto}</title>
<rect width="{W}" height="{H}" rx="12" fill="{fundo}"/><rect width="150" height="{H}" rx="12" fill="{cor}"/><rect x="138" width="12" height="{H}" fill="{cor}"/>
<path d="{curvas(ANTON, rotulo, 34, 75, 52, 'middle', 1.5)}" fill="{'#17111f' if cor != '#6d6a76' else '#ffffff'}"/>
<path d="{curvas(ANTON, texto, 32, 176, 51, espaco=1.4)}" fill="{tinta}"/></svg>''', encoding="utf-8")


def demonstracao():
    """Ilustração de uma caixa de diálogo: desenho e frase criados para o site."""
    W, H = 720, 406
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">Ilustração criada para este site mostrando uma caixa de diálogo com acentos e um balão de réplica. Não é captura do jogo.</title>
<defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe4b8"/><stop offset="1" stop-color="#ffb0c8"/></linearGradient>
<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ad321" stop-opacity=".9"/><stop offset="1" stop-color="#3c8f12" stop-opacity=".95"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#c)"/><path d="{raios(360, 150, 700, 30)}" fill="#fff" opacity=".25"/>
<g transform="translate(360 140) scale(2.6)" fill="{ROSA}" opacity=".35"><path d="{CORACAO}"/></g>
<g transform="rotate(-4 545 112)"><path d="M420,48H670Q690,48 690,68V136Q690,156 670,156H560L528,190L532,156H420Q400,156 400,136V68Q400,48 420,48Z" fill="#fff" stroke="{TINTA}" stroke-width="5"/>
<path d="{curvas(ANTON, 'Isso é uma réplica!', 30, 545, 114, 'middle', 1)}" fill="{TINTA}"/></g>
<rect y="262" width="{W}" height="144" fill="url(#v)"/><rect y="262" width="{W}" height="5" fill="#fff" opacity=".65"/>
<path d="{estrela(690, 382, 13)}" fill="#fff"/>
<path d="{curvas(BARLOW, 'Exemplo para o site: acentos, ç, ã e õ na caixa de texto.', 29, 32, 320, espaco=.5)}" fill="#fff"/>
<path d="{curvas(BARLOW, 'Texto criado para esta ilustração, não é fala do jogo.', 27, 32, 358, espaco=.5)}" fill="#fff" opacity=".92"/>
</svg>'''


def og():
    return f'''<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}svg{{display:block;width:1200px;height:auto}}body{{background:#17111f}}</style>{(IMG / 'banner.svg').read_text(encoding='utf-8')}'''


def main():
    SITE.mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    (SITE / "disco1.svg").write_text(umd_solo("Disco 1, tradução concluída", "a", "#ff5c96", "#a3134f", "DISCO 1", "TRADUÇÃO CONCLUÍDA", True), encoding="utf-8")
    (SITE / "disco2.svg").write_text(umd_solo("Disco 2, indisponível", "b", "#6d6a76", "#3b3843", "DISCO 2", "INDISPONÍVEL", False), encoding="utf-8")
    faixa("estado-disco1.svg", "DISCO 1", "TRADUÇÃO CONCLUÍDA", LIMA)
    faixa("estado-disco2.svg", "DISCO 2", "INDISPONÍVEL / AINDA NÃO INICIADO", "#6d6a76", "#2a2730")
    (SITE / "favicon.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{TINTA}"/><g transform="translate(32 30) scale(.68)"><path d="{CORACAO}" fill="{ROSA}"/></g><path d="{estrela(48, 15, 9)}" fill="{OURO}"/></svg>''', encoding="utf-8")
    for p in sorted(list(SITE.glob("*.svg")) + list(IMG.glob("*.svg"))):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
