"""Fonte TTF para rótulos das folhas (a fonte padrão do PIL não tem acentos)."""
from PIL import ImageFont
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fonte(tam=13):
    return ImageFont.truetype(FONTE, tam)
