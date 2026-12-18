#!/usr/bin/env python3
"""G-7, complemento (15/12/2026): folhas dos derivados do ORN126 — JP × EN × PT anterior × PT atualizado (recuo do JP).
Linhas: 1:1 sobre cinza e xadrez; ampliação sem suavização; simulação OpenGL 2× (bilinear, RGBA direto, a do E5) sobre cinza, preto,
vermelho e branco; franjas medidas (escura/clara, pior fundo) no rodapé de cada coluna.
Uso: build/venv/bin/python g7_folhas_derivados_15dez.py PASTA_G7_DERIVADOS"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
AQUI = Path(__file__).resolve().parent; TR = AQUI.parents[1]; IF = TR / "IMAGENS_FINAIS_AUDITORIA_17NOV"
sys.path.insert(0, str(AQUI))
import e5_transparencias_07dez as e5  # noqa: E402
B = TR.parent / "build/imagens/disco2"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FTB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
FUNDOS = [("cinza", (128, 128, 128)), ("preto", (0, 0, 0)), ("vermelho", (190, 30, 30)), ("branco", (255, 255, 255))]


def xadrez(h, w, n=4):
    yy, xx = np.mgrid[0:h, 0:w]; c = np.where(((yy // n + xx // n) % 2) == 0, 200, 150); return np.stack([c] * 3, -1).astype(float)


def comp(a, fundo):
    a = a.astype(float); al = a[..., 3:4] / 255.0
    return np.clip(a[..., :3] * al + fundo * (1 - al) + .5, 0, 255).astype(np.uint8)


def folha(titulo, cols, k, saida):
    h, w = cols[0][1].shape[:2]; W = max(w * k, 2 * w * 2 + 8, 2 * w + 8); pad = 12
    blocos = 30 + 22 + h + 10 + h * k + 10 + len(FUNDOS) * (2 * h + 22) + 50
    im = Image.new("RGB", (pad + len(cols) * (W + pad), blocos), (32, 32, 32)); d = ImageDraw.Draw(im)
    d.text((pad, 8), titulo, font=FT, fill=(255, 220, 120))
    for i, (nome, a) in enumerate(cols):
        x = pad + i * (W + pad); y = 30
        d.text((x, y), nome, font=FTB, fill=(235, 235, 235)); y += 22
        im.paste(Image.fromarray(comp(a, np.array([128, 128, 128.]))), (x, y)); im.paste(Image.fromarray(comp(a, xadrez(h, w))), (x + w + 8, y)); y += h + 10
        im.paste(Image.fromarray(np.kron(comp(a, np.array([128, 128, 128.])), np.ones((k, k, 1), np.uint8))), (x, y)); y += h * k + 10
        for fn, cor in FUNDOS:
            d.text((x, y), f"simulação 2× · {fn}", font=FT, fill=(200, 200, 200)); y += 18
            s, _ = e5.simular(a, cor); im.paste(Image.fromarray(s), (x, y)); y += 2 * h + 4
        m = e5.metricas(a)[1]
        d.text((x, y + 4), f"franja escura {m[0]} px · clara {m[1]} px", font=FTB, fill=(255, 170, 120))
        d.text((x, y + 24), f"ΔL mín {m[2]} · máx {m[3]} (simulação 2×, pior fundo)", font=FT, fill=(210, 210, 210))
    im.save(saida, optimize=True); return im.size


def main(pasta):
    pasta = Path(pasta); (pasta / "folhas").mkdir(exist_ok=True)
    L = lambda p: np.array(Image.open(p).convert("RGBA"))  # noqa: E731
    REC = IF / "candidatas/d2/records"; LOTE = TR / "PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2"
    print(folha("G-7 · ORN126 pequeno (D2, image_main/ORN126.gim, 64×48) · 1:1 cinza e xadrez · ×6 sem suavização · simulação OpenGL 2×",
                [("JP", L(B / "jp/image_main__ORN126.gim.png")), ("EN", L(B / "en/image_main__ORN126.gim.png")),
                 ("PT anterior (x 17)", L(REC / "ORN126_main.png")), ("PT ATUALIZADO (recuo do JP)", L(pasta / "derivados/ORN126_main_G7_recuo_JP.png"))],
                6, pasta / "folhas/G7_ORN126_pequeno_JP_EN_anterior_atualizado.png"))
    print(folha("G-7 · CUT_ORN126 (D2, image_cutin, 128×128) · 1:1 cinza e xadrez · ×4 sem suavização · simulação OpenGL 2×",
                [("JP", L(B / "jp/image_cutin__CUT_ORN126.gim.png")), ("EN", L(B / "en/image_cutin__CUT_ORN126.gim.png")),
                 ("PT anterior (30/11, x 17, sem E5)", L(LOTE / "CUT_ORN126.png")),
                 ("PT ATUALIZADO (recuo do JP + E5 A)", L(pasta / "derivados/CUT_ORN126_G7_recuo_JP_E5A.png"))],
                4, pasta / "folhas/G7_CUT_ORN126_JP_EN_anterior_atualizado.png"))


if __name__ == "__main__":
    main(sys.argv[1])
