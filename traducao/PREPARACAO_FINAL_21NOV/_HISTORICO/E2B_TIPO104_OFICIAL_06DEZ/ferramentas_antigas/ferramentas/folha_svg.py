#!/usr/bin/env python3
"""Folha SVG de comparação JP × PT dos ícones alterados numa rodada (pedido do Mike, 25/10).

    build/venv/bin/python ferramentas/folha_svg.py <saida.svg>

Cada recurso aparece JP | PT (PT lido da ISO de entrega), em 1:1 e ampliado (pixels nítidos). As imagens vão embutidas em PNG (base64), então o SVG
abre sozinho em qualquer navegador. Seções desta rodada: "USOU!!" pequeno (os_icon), ORIGINAL (ORN28, ORN27, CUT_ORN28),
estrelas (CUT_PCUT04/03), os 64 cut-ins "Pegou!" (original × ISO) e as capturas do PPSSPP.
"""
import base64
from html import escape
import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagens_texto as it  # noqa: E402
import ornamentos  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

FUNDO = "#3c3c3c"


_FONTES_PNG = {}


def _fonte_png(tam):
    """fonte TrueType do PNG de apoio (a padrão do Pillow não tem acentos, → nem —)"""
    from PIL import ImageFont
    if tam not in _FONTES_PNG:
        try:
            _FONTES_PNG[tam] = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", tam)
        except OSError:
            _FONTES_PNG[tam] = ImageFont.load_default()
    return _FONTES_PNG[tam]


def png64(im):
    b = io.BytesIO()
    im.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


class Folha:
    def __init__(self, largura):
        self.L = largura
        self.y = 0
        self.partes = []
        self.png = []                                     # (tipo, x, y, dado) para o PNG de apoio

    def titulo(self, txt, tam=22):
        self.y += tam + 14
        self.partes.append(f'<text x="16" y="{self.y}" font-family="sans-serif" font-size="{tam}" fill="#ffd84a">{escape(txt)}</text>')
        self.png.append(("t", 16, self.y - tam, txt, ((255, 216, 74), tam)))
        self.y += 8

    def nota(self, txt):
        self.y += 18
        self.partes.append(f'<text x="16" y="{self.y}" font-family="sans-serif" font-size="13" fill="#dddddd">{escape(txt)}</text>')
        self.png.append(("t", 16, self.y - 13, txt, ((221, 221, 221), 13)))

    def par(self, rotulo, jp, pt, zoom, recorte=None):
        """JP | PT em 1:1 e ampliado; `recorte` = (x0, y0, x1, y1) para mostrar só uma parte."""
        if recorte:
            jp, pt = jp.crop(recorte), pt.crop(recorte)
        w, h = jp.size
        self.y += 20
        self.partes.append(f'<text x="16" y="{self.y}" font-family="sans-serif" font-size="14" fill="#ffffff">{escape(rotulo)}</text>')
        self.png.append(("t", 16, self.y - 14, rotulo, ((255, 255, 255), 14)))
        y0 = self.y + 8
        x = 16
        for nome, im in (("JP", jp), ("PT", pt)):
            self.partes.append(f'<text x="{x}" y="{y0 + 12}" font-family="sans-serif" font-size="11" fill="#aaaaaa">{nome} 1:1</text>')
            self.partes.append(f'<image x="{x}" y="{y0 + 16}" width="{w}" height="{h}" href="{png64(im)}" style="image-rendering:pixelated"/>')
            self.png.append(("i", x, y0 + 16, im, 1))
            x += w + 16
        for nome, im in (("JP", jp), ("PT", pt)):
            self.partes.append(f'<text x="{x}" y="{y0 + 12}" font-family="sans-serif" font-size="11" fill="#aaaaaa">{nome} {zoom}×</text>')
            self.partes.append(f'<image x="{x}" y="{y0 + 16}" width="{w * zoom}" height="{h * zoom}" href="{png64(im)}" style="image-rendering:pixelated"/>')
            self.png.append(("i", x, y0 + 16, im, zoom))
            x += w * zoom + 16
        self.y = y0 + 16 + max(h, h * zoom)

    def quadros(self, rotulo, itens, zoom):
        """vários quadros lado a lado, cada um em 1:1 (em cima) e ampliado (embaixo)"""
        w, h = itens[0][1].size
        self.y += 20
        self.partes.append(f'<text x="16" y="{self.y}" font-family="sans-serif" font-size="14" fill="#ffffff">{escape(rotulo)}</text>')
        self.png.append(("t", 16, self.y - 14, rotulo, ((255, 255, 255), 14)))
        y0 = self.y + 8
        for i, (nome, im) in enumerate(itens):
            x = 16 + i * (w * zoom + 20)
            self.partes.append(f'<text x="{x}" y="{y0 + 12}" font-family="sans-serif" font-size="12" fill="#ffd84a">{escape(nome)}</text>')
            self.png.append(("t", x, y0, nome, ((255, 216, 74), 12)))
            for yy, z in ((y0 + 18, 1), (y0 + 18 + h + 8, zoom)):
                self.partes.append(f'<image x="{x}" y="{yy}" width="{w * z}" height="{h * z}" href="{png64(im)}" style="image-rendering:pixelated"/>')
                self.png.append(("i", x, yy, im, z))
        self.y = y0 + 18 + h + 8 + h * zoom

    def grade(self, pares, colunas, zoom=1):
        """lista de (rótulo, jp, pt) em grade: cada célula = JP e PT lado a lado"""
        w, h = pares[0][1].size
        cel_w = 2 * w * zoom + 24
        self.y += 10
        for i, (rot, jp, pt) in enumerate(pares):
            c, r = i % colunas, i // colunas
            x0 = 16 + c * cel_w
            y0 = self.y + r * (h * zoom + 30)
            self.partes.append(f'<text x="{x0}" y="{y0 + 12}" font-family="sans-serif" font-size="11" fill="#cccccc">{escape(rot)}</text>')
            self.partes.append(f'<image x="{x0}" y="{y0 + 16}" width="{w * zoom}" height="{h * zoom}" href="{png64(jp)}" style="image-rendering:pixelated"/>')
            self.partes.append(f'<image x="{x0 + w * zoom + 4}" y="{y0 + 16}" width="{w * zoom}" height="{h * zoom}" href="{png64(pt)}" style="image-rendering:pixelated"/>')
            self.png += [("t", x0, y0, rot, ((204, 204, 204), 11)), ("i", x0, y0 + 16, jp, zoom), ("i", x0 + w * zoom + 4, y0 + 16, pt, zoom)]
        linhas = (len(pares) + colunas - 1) // colunas
        self.y += linhas * (h * zoom + 30)

    def svg(self):
        H = self.y + 30
        cab = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.L}" height="{H}" viewBox="0 0 {self.L} {H}">'
               f'<rect width="100%" height="100%" fill="{FUNDO}"/>')
        return cab + "".join(self.partes) + "</svg>"

    def png_apoio(self):
        H = self.y + 30
        im = Image.new("RGBA", (self.L, H), (60, 60, 60, 255))
        d = ImageDraw.Draw(im)
        for tipo, x, y, dado, extra in self.png:
            if tipo == "t":
                cor, tam = extra
                d.text((x, y), dado, fill=cor + (255,), font=_fonte_png(tam))
            else:
                im.alpha_composite(dado.resize((dado.width * extra, dado.height * extra), Image.NEAREST), (int(x), int(y)))
        return im


def sobre(im, cor=(90, 90, 90, 255)):
    b = Image.new("RGBA", im.size, cor)
    b.alpha_composite(im.convert("RGBA"))
    return b


QUADRO_V65 = "00108.15_b00047.png"
APROVADOS_MIKE = {f"CUT_ORN{k:02d}.gim" for k in range(1, 65)}          # ORN10/47/64 em 25/10; os 64 em 26/10


def da_iso(iso):
    """Recursos PT lidos da PRÓPRIA ISO de entrega (1ª ocorrência de cada pasta/NOME) → {"pasta/NOME": imagem}."""
    import imagens as img_mod
    import isofs
    res = isofs.read_file(str(iso), "/PSP_GAME/INSDIR/RES.DAT")
    out = {}
    for cam, gim in img_mod.percorrer(res):
        partes = cam.split("/")
        chave = f"{partes[0]}/{partes[-1]}"
        if partes[0] in ("image_main", "image_ornament", "image_cutin") and chave not in out:
            out[chave] = Image.open(io.BytesIO(img_mod.png(gim)[0])).convert("RGBA")
    return out


def main():
    import datetime
    import hashlib
    saida = Path(sys.argv[1])
    iso = ROOT / "entrega" / "Oreimo_Disco1_PTBR.iso"
    h = hashlib.md5()
    with open(iso, "rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 24), b""):
            h.update(bloco)
    md5 = h.hexdigest()
    pt = da_iso(iso)
    os_icon = pt["image_main/os_icon.gim"]
    f = Folha(1900)
    f.titulo("Oreimo PT-BR — imagens alteradas nas rodadas de 25 a 30/10 (JP × PT)", 26)
    f.nota(f"Todas as imagens PT desta folha foram lidas da ISO de entrega: {iso.name}, md5 {md5} — folha gerada em "
           f"{datetime.datetime.now():%d/%m/%Y %H:%M}. (Se o visualizador mostrar outra coisa, é cache: recarregue.)")
    f.titulo("1. \"USOU!!\" (os_icon) — quadros pequeno e grande = 4ª edição do Mike, copiada pixel a pixel")
    f.nota("Edição feita por ele sobre a captura desta folha (ref_mike/usou_mike4_*); ISO = edição (paleta de 256 cores: ≤ 13 níveis, média < 1).")
    ref = ROOT / "traducao" / "disco1" / "sistema" / "ref_mike"
    cinza = (60, 60, 60, 255)
    rec = (2, 167, 42, 192)
    rec_g = (0, 205, 44, 240)
    mike_p = Image.open(ref / "usou_mike4_pequeno_1x1_sobre60_os2_167.png").convert("RGBA")
    mike_g = Image.open(ref / "usou_mike4_grande_1x1_sobre90_os0_205.png").convert("RGBA")
    f.quadros("quadro pequeno do estouro — 1:1 e 8× (vizinho mais próximo), sobre cinza 60",
              [("SET!! JP", sobre(it.jp("os_icon.gim"), cinza).crop(rec)), ("4ª edição do Mike", mike_p),
               ("na ISO", sobre(os_icon, cinza).crop(rec))], 8)
    f.quadros("quadro grande do estouro — 1:1 e 6×, sobre cinza 90",
              [("SET!! JP", sobre(it.jp("os_icon.gim")).crop(rec_g)), ("4ª edição do Mike", mike_g),
               ("na ISO", sobre(os_icon).crop(rec_g))], 6)
    f.titulo("2. Ícones de palavra-chave: ORIGINAIS JP na build (decisão do Mike, 25/10), exceto ORN99 = CUIDADO! (26/10)")
    f.nota("As versões PT-BR dos outros (TORNEIO, VITÓRIA, KYOTO, Irmão mais velho, ORIGINAL, NOVO, Kuroneko) estão arquivadas em traducao/disco1/sistema/historico_icones_ptbr/icones_ore/. ORN99 = a versão final arquivada, sem refazer. A faixa preta à direita (x 48–63) é preenchimento do próprio GIM, igual no JP; o jogo só desenha 48 px.")
    f.par("ORN99 (aviso da Fuga) — JP × ISO, 4×", sobre(it.jp("image_main@ORN99.gim"), (60, 60, 60, 255)),
          sobre(pt["image_main/ORN99.gim"], (60, 60, 60, 255)), 4)
    f.titulo("3. Estrela de \"Fim/Início da Conversa a Dois\" — aresta direita reta até a quina e \"<\" depois dela")
    f.par("CUT_PCUT04 — detalhe da quina", sobre(it.jp("CUT_PCUT04.gim"), (30, 30, 30, 255)),
          sobre(pt["image_cutin/CUT_PCUT04.gim"], (30, 30, 30, 255)), 10, (140, 20, 200, 80))
    f.par("CUT_PCUT04 (inteiro)", sobre(it.jp("CUT_PCUT04.gim"), (110, 40, 15, 255)),
          sobre(pt["image_cutin/CUT_PCUT04.gim"], (110, 40, 15, 255)), 2)
    f.par("CUT_PCUT03 (inteiro, mesma correção)", sobre(it.jp("CUT_PCUT03.gim"), (110, 40, 15, 255)),
          sobre(pt["image_cutin/CUT_PCUT03.gim"], (110, 40, 15, 255)), 2)
    f.titulo("4. Cut-ins de obtenção: \"Get!\" → \"Pegou!\" (CUT_ORN01–64), cada um no estilo do seu \"Get!\" — 2×")
    f.nota("Esquerda: original (JP). Direita: o que está na ISO de entrega. Arte de fundo = a original JP em todos (no NOVO, sem o NEW, como no cut-in JP). Os 64 aprovados visualmente pelo Mike nesta folha (ORN10/47/64 em 25/10, o resto em 26/10); no jogo foi visto ao menos um cut-in, não os 64.")
    pares = []
    for k in range(1, 65):
        nome = f"CUT_ORN{k:02d}.gim"
        rot = nome + ("  — APROVADO (Mike)" if nome in APROVADOS_MIKE else "")
        pares.append((rot, sobre(it.jp(nome)), sobre(pt[f"image_cutin/{nome}"])))
    f.grade(pares, 3, 2)
    f.titulo("5. Conferência no PPSSPP (capturas do jogo rodando a ISO de entrega)")
    vis = ROOT / "testes" / "visuais"
    for arq_, caixa_, desl_, rot_ in (("04_square_0_b00025.png", rec, (54, 31), "pequeno"),
                                      ("04_square_1_b00025.png", rec_g, (52, 29), "grande")):
        hud = Image.open(vis / "v41_fuga" / arq_).convert("RGBA")
        w_, h_ = caixa_[2] - caixa_[0], caixa_[3] - caixa_[1]
        jogo = hud.crop((desl_[0], desl_[1], desl_[0] + w_, desl_[1] + h_))
        esperado = jogo.copy()
        esperado.alpha_composite(os_icon.crop(caixa_))
        f.quadros(f"\"USOU!!\" {rot_} no HUD da Fuga (AKYO_0039A, ← → ← □; v41_fuga/{arq_}) — ISO sobre o mesmo fundo × captura",
                  [("ISO sobre o fundo do jogo", esperado), ("PPSSPP", jogo)], 8 if rot_ == "pequeno" else 6)
    fuga = Image.open(vis / "v55_fuga" / "00_parado_b00025.png").convert("RGBA")
    f.quadros("CUIDADO! (ORN99) no HUD da Fuga (AKYO_0039A; v55_fuga/00_parado_b00025.png), 4×",
              [("PPSSPP", fuga.crop((10, 12, 60, 64)))], 4)
    bal = Image.open(vis / "v65_AKYO_0020T" / "quadros" / QUADRO_V65).convert("RGBA")
    f.quadros("Balão de réplica \"É um mal-entendido\" (TKA0020A; AKYO_0020T bloco 47; v65, 1 linha), 3×",
              [("PPSSPP", bal.crop((170, 6, 350, 86)))], 3)
    est = Image.open(vis / "v36_fim" / "q" / "00066.8_b00139.png").convert("RGBA")
    f.quadros("Estrela \"Fim da Conversa a Dois\" (AKYO_0043T, quadro 66,8 s; v36_fim) — quina da direita, 8×",
              [("PPSSPP", est.crop((128, 92, 178, 132)))], 8)
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(f.svg(), encoding="utf-8")
    f.png_apoio().save(saida.with_suffix(".png"))
    print(saida, f"{saida.stat().st_size / 1e6:.1f} MB", "+ PNG de apoio", saida.with_suffix(".png"), "| ISO", md5)


if __name__ == "__main__":
    main()
