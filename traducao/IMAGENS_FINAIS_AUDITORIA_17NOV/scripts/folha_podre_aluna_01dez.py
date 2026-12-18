#!/usr/bin/env python3
"""Folhas de avaliação (01/12): ORN149 PODRE (JP × EN × PT atual × PT v3: ornamento 1×/3×, pequeno 1×/3×/6×, cut-in 1×/3×, letras 12×)
e ORN102 (JP × EN × A aprovada "FUNDA / MENTAL" × B "FUNDAMENTAL" em 1 linha: ornamento e pequeno em 1×/3×/6×). Só leitura das imagens.
  build/venv/bin/python folha_podre_aluna_01dez.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas/d2/records"; B = R / "build/imagens/disco2"
FUNDO = (40, 40, 40); FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def sobre(p, esc, caixa=None):
    a = Image.open(p).convert("RGBA")
    if caixa:
        a = a.crop(caixa)
    bg = Image.new("RGBA", a.size, FUNDO + (255,)); bg.alpha_composite(a)
    return bg.convert("RGB").resize((a.width * esc, a.height * esc), Image.NEAREST)


def folha(colunas, linhas, titulo, saida):
    """colunas = [(rótulo, {chave: caminho})]; linhas = [(rótulo, chave, esc, caixa)]"""
    cel = [[sobre(cs[ch], e, cx) for _, cs in colunas] for _, ch, e, cx in linhas]
    larg = [max(cel[i][j].width for i in range(len(linhas))) for j in range(len(colunas))]
    alt = [max(c.height for c in fila) for fila in cel]
    M = 16; LR = 130; W = LR + sum(larg) + M * (len(colunas) + 1); H = 40 + 24 + sum(alt) + M * (len(linhas) + 1)
    out = Image.new("RGB", (W, H), (70, 70, 70)); d = ImageDraw.Draw(out); d.text((M, 10), titulo, font=FT, fill=(255, 255, 255))
    x = LR + M
    for j, (rot, _) in enumerate(colunas):
        d.text((x, 40), rot, font=FT, fill=(255, 230, 120)); x += larg[j] + M
    y = 40 + 24 + M
    for i, (rot, _, _, _) in enumerate(linhas):
        d.text((M, y + 4), rot, font=FS, fill=(220, 220, 220)); x = LR + M
        for j in range(len(colunas)):
            out.paste(cel[i][j], (x, y)); x += larg[j] + M
        y += alt[i] + M
    out.save(saida); saida.chmod(0o444); print(saida, out.size)


def main():
    P = C / "podre_preenchimento_01dez"; CUT = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2/CUT_ORN149.png"
    ref = lambda lg, n: {"o": B / f"{lg}/image_ornament__{n}.gim.png", "m": B / f"{lg}/image_main__{n}.gim.png", "c": B / f"{lg}/image_cutin__CUT_{n}.gim.png"}
    cols = [("JP", ref("jp", "ORN149")), ("EN", ref("en", "ORN149")),
            ("PT atual (aprovado 18/11)", {"o": C / "ORN149_ornament.png", "m": C / "ORN149_main.png", "c": CUT}),
            ("PT v3 (preenchimento)", {"o": P / "ORN149_ornament_v3.png", "m": P / "ORN149_main_v3.png", "c": P / "CUT_ORN149_v3.png"})]
    lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("letras 6×", "o", 6, (50, 0, 128, 72)),
           ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
           ("cut-in 1×", "c", 1, None), ("cut-in 3×", "c", 3, None)]
    folha(cols, lin, "ORN149 PODRE — preenchimento branco das letras (v3) — JP × EN × PT atual × PT corrigida", IF / "folhas/ORN149_PODRE_preenchimento_v3_01dez.png")
    L = C / "aluna_en/linha_unica_01dez"
    cols = [("JP", ref("jp", "ORN102")), ("EN", ref("en", "ORN102")),
            ("A — aprovada (FUNDA / MENTAL)", {"o": C / "ORN102_ornament.png", "m": C / "ORN102_main.png"}),
            ("B — FUNDAMENTAL em 1 linha", {"o": L / "ORN102_ornament_B_linha_unica.png", "m": L / "ORN102_main_B_linha_unica.png"})]
    lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
           ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None)]
    folha(cols, lin, "ORN102 ALUNA DO FUNDAMENTAL — marca d'água: A (2 linhas, aprovada) × B (1 linha) — JP × EN × A × B", IF / "folhas/ORN102_marca_A_B_01dez.png")


if __name__ == "__main__":
    main()
