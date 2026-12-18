#!/usr/bin/env python3
"""Retomada 16/11 (4ª rodada do HUD do Disco 1): algarismos dos dois contadores redesenhados com largura e posição
uniformes. Cópia isolada.

Como o motor desenha (medido nas capturas do PPSSPP, erro de correspondência 0 em 20 valores):
  * contador azul ("bloco"): bd_blno.gim (10×120 = 10 células de 10×12, algarismos 0–9), 3 células em x 402 / 412 / 422,
    y 164, pixel a pixel (sem reamostragem); zeros à esquerda ("083").
  * vidas: bd_zano.gim (16×120 = 6 células de 16×20, algarismos 0–5), 1 célula em x 453, y 176.
  As duas texturas são separadas (mexer numa não move a outra), idênticas nos dois discos, brancas com 16 níveis de alfa
  (múltiplos de 17). Só aparecem no HUD (partida; escurecido sob a pausa e o fim de partida).
Defeito do JP no contador azul: algarismos de 4 a 9 px de largura em posições diferentes dentro da célula (o 4 e o 6
começam uma linha acima) → "101" com 3 px e 4 px de espaço, "100" com 1 px; o conjunto fica 1,5 px à esquerda do
centro de "bloco".

Desenho novo: M+ Rounded 1c (a família de "bloco"/"vidas"), algarismos tabulares — mesma caixa para todos (0–9 com a
largura do mais largo; o "1" centrado pela métrica da fonte, como o desenhista da fonte o centrou), altura de algarismo
exata, desenhados a 16× e reduzidos por média; cada algarismo recebe o deslocamento de subpixel (±3/8 px) que deixa as
hastes mais nítidas; alfa quantizado nos 16 níveis do original.
  * blno: caixa 8×11 nas colunas 2–9 de cada célula, linhas 1–11 → na tela, x 404–411 / 414–421 / 424–431 (2 px entre
    algarismos), y 165–175; centro do conjunto = 418,0 = centro de "bloco" (405,2–430,8) e do círculo azul.
  * zano: caixa 7×13 nas colunas 9–15 (tela x 462–468: 3 px depois do "s" de "vidas", que termina em 458 — com 8 px
    de largura e 2 px de folga, a prévia mostrou o número encostando visualmente: "vidas0"), linhas 5–17
    (tela y 181–193) → centro vertical 187 = centro da caixa visível de "vidas" (y 184–190).

  build/venv/bin/python digitos_hud_d1.py SAIDA_DIR [--peso Bold|ExtraBold|Black] [--sufixo S]
"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FD = Path("/home/mike/Documentos/Oreimo/ferramentas/fontes")
NUNITO = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/fontes_experimentais/arredondadas/Nunito[wght].ttf")


def fonte(nome, tam):
    """mplus_<Peso> | zen_<Peso> | nunito_<wght>"""
    fam, peso = nome.split("_")
    if fam == "mplus":
        return ImageFont.truetype(str(FD / f"mplusrounded1c/MPLUSRounded1c-{peso}.ttf"), tam)
    if fam == "zen":
        return ImageFont.truetype(str(FD / f"zenmarugothic/ZenMaruGothic-{peso}.ttf"), tam)
    f = ImageFont.truetype(str(NUNITO), tam); f.set_variation_by_axes([int(peso)]); return f
K = 16


def glifos(peso, W, H):
    """devolve {d: alfa float (H, W)} com caixa tabular comum"""
    f = fonte(peso, 40 * K)
    tinta = {}
    for d in "0123456789":
        im = Image.new("L", (60 * K, 60 * K), 0)
        ImageDraw.Draw(im).text((10 * K, 50 * K), d, font=f, anchor="ls", fill=255)
        tinta[d] = np.array(im).astype(np.float32) / 255
    # caixa comum: altura = altura do "0" (tinta), largura = a do mais largo (sem o 1)
    def bb(a):
        ys, xs = np.where(a > 0.5); return xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    y0 = min(bb(tinta[d])[2] for d in "0235689"); y1 = max(bb(tinta[d])[3] for d in "0235689")
    x0 = min(bb(tinta[d])[0] for d in "0234567890".replace("1", "")); x1 = max(bb(tinta[d])[1] for d in "023456789")
    sx, sy = W / (x1 - x0), H / (y1 - y0)
    out = {}
    for d in "0123456789":
        melhor = None
        for dx in np.arange(-3, 4) / 8:
            # amostra a caixa [x0 - dx/sx, x1 - dx/sx) × [y0, y1) em W×H
            src = Image.fromarray((tinta[d] * 255).astype(np.uint8))
            box = (x0 - dx / sx, y0, x1 - dx / sx, y1)
            a = np.array(src.resize((W * 8, H * 8), Image.BICUBIC, box=box)).astype(np.float32) / 255
            a = a.reshape(H, 8, W, 8).mean((1, 3))
            if d != "1" and (a[:, 0].max() < 0.3 or a[:, -1].max() < 0.3) and dx != 0:
                continue                                  # não deixa o algarismo largo perder a coluna da borda
            nit = (a * (1 - a)).sum()
            if melhor is None or nit < melhor[0] - 1e-6 or (abs(nit - melhor[0]) < 1e-6 and abs(dx) < abs(melhor[1])):
                melhor = (nit, dx, a)
        out[d] = (np.round(np.clip(melhor[2], 0, 1) * 15) * 17).astype(np.uint8), melhor[1]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--peso", default="mplus_Bold", help="mplus_<Peso> | zen_<Peso> | nunito_<wght>")
    ap.add_argument("--sufixo", default="")
    ap.add_argument("--zano-larg", type=int, default=7, help="largura dos algarismos das vidas (fim fixo em x 468)")
    a = ap.parse_args()
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    # contador azul
    g = glifos(a.peso, 8, 11)
    blno = np.zeros((120, 10, 4), np.uint8); blno[..., :3] = 255
    for i, d in enumerate("0123456789"):
        blno[12 * i + 1:12 * i + 12, 2:10, 3] = g[d][0]
    blno[blno[..., 3] == 0] = (255, 255, 255, 0)
    Image.fromarray(blno, "RGBA").save(sai / f"d1_bd_blno_v1{a.sufixo}.png")
    # vidas
    gz = glifos(a.peso, a.zano_larg, 13)
    zano = np.zeros((120, 16, 4), np.uint8); zano[..., :3] = 255
    for i, d in enumerate("012345"):
        zano[20 * i + 5:20 * i + 18, 16 - a.zano_larg:16, 3] = gz[d][0]
    zano[zano[..., 3] == 0] = (255, 255, 255, 0)
    Image.fromarray(zano, "RGBA").save(sai / f"d1_bd_zano_v7{a.sufixo}.png")
    print(f"peso {a.peso}: blno 8×11 (desloc. subpixel {[float(g[d][1]) for d in '0123456789']}), zano {a.zano_larg}×13 "
          f"({[float(gz[d][1]) for d in '012345']}) → {sai}")




# ---------------------------------------------------------------------------------------------------------------------
# Estilo "jp" (padrão a partir da 2ª prévia): nenhuma fonte reproduz o desenho dos algarismos do JP (IoU médio 0,61–0,64
# com M+ Rounded, Zen Maru Gothic e Nunito; o 3 da M+ tem o topo reto). Por isso os algarismos saem dos PRÓPRIOS pixels
# do bd_blno JP, sem reamostragem:
#   * altura: o 4 e o 6 têm uma ponta na linha 0 da célula (12 linhas; os outros 11) → a ponta é recolhida na linha 1;
#   * largura: os de 9 px (0, 4, 5, 7) perdem a coluna interna mais redundante (a mais parecida com a vizinha) → 8 px;
#   * posição: todos centrados (pela caixa de tinta ≥ 0,4) na mesma caixa de 8 colunas (2–9 da célula);
#   * vidas (bd_zano 0–5): os mesmos desenhos de 8 px, com mais uma coluna redundante removida (→ 7 px) e as 2 linhas
#     mais redundantes duplicadas (11 → 13 linhas): traço de 2 px, como no contador azul.
def _jp_blno():
    sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
    from textura_jp import textura
    b = np.array(textura(1, "image_block/game_sharing/bd_blno.gim"))[..., 3].astype(np.int32)
    out = {}
    for i in range(10):
        c = b[12 * i:12 * i + 12].copy()
        if c[0].any():
            c[1] = np.maximum(c[1], c[0]); c[0] = 0
        out[str(i)] = c[1:12]                       # 11 linhas
    return out


def _corta(a):
    xs = np.where(a.max(0) > 0)[0]
    return a[:, xs.min():xs.max() + 1]


def _tira_coluna(a):
    """remove a coluna interna (não a primeira nem a última) mais parecida com a vizinha"""
    custos = [np.abs(a[:, c] - a[:, c + 1]).sum() + np.abs(a[:, c] - a[:, c - 1]).sum() for c in range(1, a.shape[1] - 1)]
    c = 1 + int(np.argmin(custos))
    return np.delete(a, c, axis=1)


def _dobra_linhas(a, n):
    """duplica as n linhas internas mais redundantes (distantes entre si)"""
    usadas = []
    for _ in range(n):
        custos = []
        for r in range(1, a.shape[0] - 1):
            if any(abs(r - u) < 3 for u in usadas):
                custos.append(1e9); continue
            custos.append(np.abs(a[r] - a[r + 1]).sum() + np.abs(a[r] - a[r - 1]).sum())
        r = 1 + int(np.argmin(custos))
        a = np.insert(a, r, a[r], axis=0)
        usadas = [u + (1 if u > r else 0) for u in usadas] + [r]
    return a


def _centra(a, larg):
    """coloca o desenho a (já ≤ larg) centrado numa caixa de largura larg, pela caixa de tinta ≥ 0,4"""
    forte = np.where(a.max(0) >= 102)[0]
    meio_tinta = (forte.min() + forte.max() + 1) / 2
    x = int(np.floor(larg / 2 - meio_tinta + 0.5))
    x = max(0, min(larg - a.shape[1], x))
    out = np.zeros((a.shape[0], larg), np.int32); out[:, x:x + a.shape[1]] = a
    return out


def estilo_jp(sai, sufixo=""):
    g = {d: _corta(v) for d, v in _jp_blno().items()}
    g8 = {}
    for d, a in g.items():
        while a.shape[1] > 8:
            a = _tira_coluna(a)
        g8[d] = a
    blno = np.zeros((120, 10, 4), np.uint8); blno[..., :3] = 255
    rel = []
    for i, d in enumerate("0123456789"):
        blno[12 * i + 1:12 * i + 12, 2:10, 3] = _centra(g8[d], 8)
        rel.append(f"{d}:{g[d].shape[1]}→{g8[d].shape[1]}")
    Image.fromarray(blno, "RGBA").save(sai / f"d1_bd_blno_v1{sufixo}.png")
    zano = np.zeros((120, 16, 4), np.uint8); zano[..., :3] = 255
    for i, d in enumerate("012345"):
        a = g8[d]
        while a.shape[1] > 7:
            a = _tira_coluna(a)
        a = _dobra_linhas(a, 2)
        zano[20 * i + 5:20 * i + 18, 9:16, 3] = _centra(a, 7)
    Image.fromarray(zano, "RGBA").save(sai / f"d1_bd_zano_v7{sufixo}.png")
    print("estilo jp | larguras", " ".join(rel), "| vidas 7×13 →", sai)


def vidas_zano_jp(engrossa, larg=7, alt=13, lin0=5):
    """vidas: os algarismos do bd_zano JP (14×19, o desenho do 残 original), reduzidos a larg×alt e engrossados
    (dilatação de `engrossa` px, na escala final, antes da redução) até o traço do contador azul (~2 px); deslocamento
    de subpixel (±3/8) escolhido pela nitidez; alfa nos 16 níveis do original."""
    import cv2
    sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
    from textura_jp import textura
    z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim"))[..., 3].astype(np.float32) / 255
    S = 16
    zano = np.zeros((120, 16, 4), np.uint8); zano[..., :3] = 255
    rel = []
    for i in range(6):
        g = z[20 * i + 1:20 * i + 20, 1:15]                       # 19×14, caixa comum a todos os algarismos
        melhor = None
        for dx in np.arange(-3, 4) / 8:
            for dy in (0,):
                big = cv2.resize(g, (larg * S, alt * S), interpolation=cv2.INTER_CUBIC)
                m = (big > 0.5).astype(np.uint8)
                r = int(round(engrossa * S))
                if r > 0:
                    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
                M = np.float32([[1, 0, dx * S], [0, 1, dy * S]])
                m = cv2.warpAffine(m.astype(np.float32), M, (larg * S, alt * S))
                a = m.reshape(alt, S, larg, S).mean((1, 3))
                if a[:, 0].max() < 0.25 and i != 1 or a[:, -1].max() < 0.25 and i != 1:
                    continue
                nit = (a * (1 - a)).sum()
                if melhor is None or nit < melhor[0] - 1e-6:
                    melhor = (nit, dx, a)
        a = (np.round(np.clip(melhor[2], 0, 1) * 15) * 17).astype(np.uint8)
        zano[20 * i + lin0:20 * i + lin0 + alt, 16 - larg:16, 3] = a
        rel.append(f"{i}:{melhor[1]:+.3f}")
    zano[zano[..., 3] == 0] = (255, 255, 255, 0)
    return zano, rel


if __name__ == "__main__":
    if "--vidas-zano" in sys.argv:
        sys.argv.remove("--vidas-zano")
        sai = Path(sys.argv[1]); eng = float(sys.argv[2])
        zano, rel = vidas_zano_jp(eng)
        Image.fromarray(zano, "RGBA").save(sai / f"d1_bd_zano_v7_zano_e{eng}.png")
        print("vidas a partir do bd_zano JP, engrossa", eng, rel)
        sys.exit()
    if "--estilo-jp" in sys.argv:
        sys.argv.remove("--estilo-jp")
        sai = Path(sys.argv[1]); sai.mkdir(parents=True, exist_ok=True)
        estilo_jp(sai, sys.argv[2] if len(sys.argv) > 2 else "")
    else:
        main()
