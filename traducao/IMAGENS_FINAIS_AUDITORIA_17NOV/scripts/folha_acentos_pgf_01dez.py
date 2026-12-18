#!/usr/bin/env python3
"""Conferência dos acentos da FONTE.PGF (01/12, pedido do Mike) — SÓ LEITURA; nenhum glifo é alterado.
Fonte = a aprovada no 22NOV_ab (FONTE_A_agudo_v1_desl2.pgf; idêntica à original fora do Á).
Saídas (0444; recusa sobrescrever), em IF/folhas/:
  FONTE_acentos_matriz_01dez.png  — matriz em pixels (escala 10×, grade) dos acentuados + letras-base de referência;
  FONTE_acentos_leitura_01dez.png — leitura simulada com os bitmaps e avanços da PGF (1× e 3×; branco com sombra sobre o marrom da caixa
                                    de diálogo e preto sobre branco). NÃO é captura do PPSSPP.
  FONTE_acentos_medidas_01dez.tsv — por glifo: dimensões, linhas do acento, vão até a letra, largura, inclinação (desvio de x por linha).
Uso: python3 folha_acentos_pgf_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(R / "ferramentas"))
import pgf  # noqa: E402
IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
FONTE = R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf"
LINHAS = ["ÁÀÂÃÉÊÍÓÔÕÚÜÇ", "áàâãéêíóôõúüç"]
BASE = {c: b for l, bl in zip(LINHAS, ["AAAAEEIOOOUUC", "aaaaeeiooouuc"]) for c, b in zip(l, bl)}
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
_, G = pgf.ler(FONTE.read_bytes(), com_pixels=True)


def bitmap(c):
    g = G[ord(c)]
    return g, np.frombuffer(g.pixels, np.uint8).reshape(g.h, g.w).astype(int)


def medidas(c):
    """Acento = linhas do glifo acentuado acima (ou, no ç, abaixo) do corpo da letra-base, alinhando pela base (bearing_y)."""
    g, a = bitmap(c); gb, b = bitmap(BASE[c])
    ys = np.where((a >= 4).any(1))[0]
    if c in "Çç":
        # cedilha: linhas abaixo da última linha da letra-base (mesma altura de topo)
        corpo = gb.h + (g.top - gb.top); ac = [y for y in ys if y >= corpo]
    else:
        corpo_ini = g.top - gb.top                                # alinhado pela linha de base (top = linhas acima dela)
        ac = [y for y in ys if y < corpo_ini]
    if not ac:
        return dict(c=c, w=g.w, h=g.h, acento_linhas=0)
    ac = np.array(ac); y0, y1 = ac.min(), ac.max()
    corpo_rows = [y for y in ys if y not in ac]
    vao = (min(corpo_rows) - y1 - 1) if c not in "Çç" else (y0 - max(corpo_rows) - 1)
    xs = [np.average(np.arange(g.w), weights=a[y]) for y in range(y0, y1 + 1) if a[y].sum()]
    incl = round(float(xs[-1] - xs[0]), 2) if len(xs) > 1 else 0.0          # + = desce para a direita (grave), − = desce para a esquerda (agudo)
    cols = np.where((a[y0:y1 + 1] >= 4).any(0))[0]
    return dict(c=c, w=g.w, h=g.h, acento_linhas=int(y1 - y0 + 1), vao_px=int(vao), acento_larg=int(cols.max() - cols.min() + 1),
                inclinacao_dx=incl, tinta_max=int(a[y0:y1 + 1].max()))


def matriz():
    K = 10; cel = []
    for linha in LINHAS + ["AEIOUC", "aeiouc"]:
        fila = []
        for c in linha:
            g, a = bitmap(c)
            im = Image.new("RGB", (g.w * K + 1, g.h * K + 1), (255, 255, 255)); d = ImageDraw.Draw(im)
            for y in range(g.h):
                for x in range(g.w):
                    v = 255 - a[y, x] * 17
                    d.rectangle((x * K, y * K, x * K + K, y * K + K), fill=(v, v, v), outline=(225, 225, 225))
            fila.append((c, im))
        cel.append(fila)
    H0 = max(im.height for f in cel for _, im in f)
    W = max(sum(im.width + 14 for _, im in f) for f in cel) + 20
    out = Image.new("RGB", (W, len(cel) * (H0 + 34) + 30), (255, 255, 255)); d = ImageDraw.Draw(out)
    d.text((10, 4), "FONTE.PGF aprovada (22NOV_ab) — 10× — linhas 3–4: letras-base de referência", fill=(0, 0, 0), font=F)
    y = 28
    for f in cel:
        x = 10
        for c, im in f:
            d.text((x + im.width // 2 - 5, y), c, fill=(200, 0, 0), font=F); out.paste(im, (x, y + 20 + H0 - im.height)); x += im.width + 14
        y += H0 + 34
    return out


def texto(s, cor, sombra):
    """Composição 1× com bearing e avanço da PGF (coordenadas em 1/64 px)."""
    asc = max(G[ord(c)].top for c in s if ord(c) in G) + 2
    W = sum(G[ord(c)].avanco[0] for c in s if ord(c) in G) // 64 + 8; H = asc + 10
    im = np.zeros((H, W), float); x = 2.0
    for c in s:
        if ord(c) not in G:
            continue
        g, a = bitmap(c)
        bx = int(round(x)) + g.left; by = asc - g.top
        if g.w and g.h:
            im[by:by + g.h, bx:bx + g.w] = np.maximum(im[by:by + g.h, bx:bx + g.w], a / 15)
        x += g.avanco[0] / 64
    rgba = np.zeros((H, W, 4), np.uint8); rgba[..., :3] = cor; rgba[..., 3] = (im * 255).round()
    t = Image.fromarray(rgba, "RGBA")
    if sombra:
        s_ = np.zeros_like(rgba); s_[..., 3] = (np.roll(np.roll(im, 1, 0), 1, 1) * 200).round()
        base = Image.fromarray(s_, "RGBA"); base.alpha_composite(t); t = base
    return t


def leitura():
    frases = ["Á À Â Ã É Ê Í Ó Ô Õ Ú Ü Ç", "á à â ã é ê í ó ô õ ú ü ç", "Álbum, ÁREA, ÁGUA, À noite, Você, Avô, Avó, Irmã, Põe",
              "É, Está, Até, Café, Três, Você, Pânico, Água, Ônibus, Ótimo", "Müller, ação, Não, irmão, avó, avô, maçã, Ícone, Último"]
    blocos = []
    for k in (1, 3):
        for fundo, cor, sombra, nome in (((120, 72, 10), (255, 255, 255), True, "branco/sombra sobre marrom"), ((255, 255, 255), (0, 0, 0), False, "preto sobre branco")):
            ts = [texto(s, cor, sombra) for s in frases]
            W = max(t.width for t in ts) + 12; H = sum(t.height for t in ts) + 8
            b = Image.new("RGBA", (W, H), fundo + (255,)); y = 4
            for t in ts:
                b.alpha_composite(t, (6, y)); y += t.height
            b = b.convert("RGB").resize((W * k, H * k), Image.NEAREST)
            blocos.append((f"{k}× — {nome}", b))
    W = max(b.width for _, b in blocos) + 20; H = sum(b.height + 28 for _, b in blocos) + 30
    out = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(out)
    d.text((10, 4), "Leitura simulada com os bitmaps e avanços da FONTE.PGF aprovada (não é captura do PPSSPP)", fill=(0, 0, 0), font=F); y = 28
    for t, b in blocos:
        d.text((10, y), t, fill=(0, 0, 0), font=F); out.paste(b, (10, y + 20)); y += b.height + 28
    return out


def main():
    for nome, im in (("FONTE_acentos_matriz_01dez.png", matriz()), ("FONTE_acentos_leitura_01dez.png", leitura())):
        p = IF / "folhas" / nome; assert not p.exists(), p; im.save(p); p.chmod(0o444); print(p, im.size)
    linhas = ["glifo\tw\th\tacento_linhas\tvao_px\tacento_larg\tinclinacao_dx\ttinta_max"]
    for c in "".join(LINHAS):
        m = medidas(c); linhas.append("\t".join(str(m.get(k, "")) for k in ("c", "w", "h", "acento_linhas", "vao_px", "acento_larg", "inclinacao_dx", "tinta_max")))
    p = IF / "folhas/FONTE_acentos_medidas_01dez.tsv"; assert not p.exists(); p.write_text("\n".join(linhas) + "\n", encoding="utf-8"); p.chmod(0o444)
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
