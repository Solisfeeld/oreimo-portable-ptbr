#!/usr/bin/env python3
"""D2 image_title/fl_info2.gim.gz (+ image_main/fl_info2.gim; mesma imagem) — "Informações" com a geometria do JP
「インフォメーション」 (pedido do Mike, 18/11): mesmo comprimento total, mesmo vão entre caracteres, mesma posição.
  * base = textura JP; só o texto verde da faixa do título sai (mesma máscara do construtor: disco2_imagens.py, deslocamento
    (−2, −1) do fl_info2) e volta à cor do painel; fora disso nada muda;
  * fonte e cor do PT anterior (M PLUS Rounded 1c Black — arte_texto "arred_preto"; verde do JP 89,214,0);
  * medido no JP: tinta x 8–111 (104 px), y 6–16 (11 px); 9 kanas, vão real médio entre eles 1,75 px;
  * as letras são posicionadas uma a uma pela TINTA REAL com o vão médio do JP; o corpo da fonte é o que faz a palavra ocupar
    exatamente a largura do JP (x 8–111); topo das versais na linha do topo dos kanas (y 6); a cedilha do ç fica acima da
    linha pontilhada (y 21);
  * uma rasterização (8×8 amostras por pixel); cores novas só nos pixels do texto.
  build/venv/bin/python fl_info2_pt.py
"""
import json, shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
JP = ROOT / "build/imagens/disco2/jp/image_main__fl_info2.gim.png"
SAI = OUT / "candidatas/d2/fl_info2.gim.gz.png"; HIST = OUT / "candidatas/_HISTORICO_FLINFO2"
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf"
TXT = "Informações"; VERDE = np.array([89, 214, 0], float)
X0, X1, Y_TOPO, LINHA_PONTILHADA = 8, 111, 6, 21                  # medidas do JP (tinta x 8–111, topo y 6)
K = 8
VAO_DESENHO = 2.6                  # vão tinta a tinta em alta resolução (px da textura) — calibrado para o vão medido = JP; ver main


def glifos(px):
    """tinta real de cada letra no corpo px (alta-res) -> lista (máscara, x0 relativo à caneta, x1) e a linha de base"""
    f = ImageFont.truetype(str(FONTE), int(round(px * K)))
    H = int(px * K * 3); base = int(px * K * 2.2); out = []
    for c in TXT:
        im = Image.new("L", (int(px * K * 3), H), 0); ImageDraw.Draw(im).text((int(px * K), base), c, font=f, anchor="ls", fill=255)
        a = np.array(im); xs = np.where(a.max(0) > 0)[0]
        out.append((a[:, xs.min():xs.max() + 1], c))
    return out, base, f


def largura(px, vao):
    g, _, _ = glifos(px)
    return (sum(m.shape[1] for m, _ in g) / K) + vao * (len(g) - 1)


def vaos_jp(a):
    rgb = a[..., :3].astype(int)
    v = (((rgb[..., 1] - rgb[..., 0]) > 12) | ((rgb[..., 1] - rgb[..., 2]) > 12)) & (a[..., 3] > 0); v[25:] = False
    c = v.any(0); seg = []; i = 0
    while i < len(c):
        if c[i]:
            j = i
            while j < len(c) and c[j]:
                j += 1
            seg.append((i, j - 1)); i = j
        else:
            i += 1
    return seg, [seg[k + 1][0] - seg[k][1] - 1 for k in range(len(seg) - 1)]


def main():
    a = np.array(Image.open(JP).convert("RGBA"))
    seg_jp, gaps_jp = vaos_jp(a)
    vao_jp = float(np.mean(gaps_jp))
    alvo = X1 - X0 + 1
    # corpo: o maior em que a palavra cabe na altura disponível (topo das versais em y 6 → cedilha até y 20, acima da linha
    # pontilhada) E com vão ≥ o do JP na largura do JP; o vão é o que completa a largura do JP
    def altura_total(px):
        g, base, _ = glifos(px)
        topo = min(np.where(m.max(1) > 0)[0].min() for m, c in g if c == "I")
        fundo = max(np.where(m.max(1) > 0)[0].max() for m, _ in g)
        return (fundo + 1 - topo) / K
    # o vão "desenhado" (tinta a tinta em alta resolução) é maior que o vão medido no tamanho real (colunas sem tinta),
    # porque o antisserrilhado ocupa parte dele: VAO_DESENHO é escolhido para o vão MEDIDO igualar o do JP (mesma régua)
    vao_d = float(__import__("os").environ.get("VAO_DESENHO", VAO_DESENHO))
    lo, hi = 8.0, 24.0
    for _ in range(30):
        m = (lo + hi) / 2
        ok = (Y_TOPO + altura_total(m) <= LINHA_PONTILHADA - 0.25) and largura(m, vao_d) <= alvo
        lo, hi = (m, hi) if ok else (lo, m)
    px = lo
    g, base, f = glifos(px)
    vao = (alvo - sum(mm.shape[1] for mm, _ in g) / K) / (len(g) - 1)
    # topo das versais (tinta do "I") na linha Y_TOPO
    mI = g[0][0]; topo_I = np.where(mI.max(1) > 0)[0].min()
    dy = Y_TOPO * K - topo_I
    tela = np.zeros((a.shape[0] * K, a.shape[1] * K), np.float32); x = X0 * K
    for m, c in g:
        h, w = m.shape; y0 = dy; mm = m
        if y0 < 0:
            mm = m[-y0:]; y0 = 0
        hh = min(mm.shape[0], tela.shape[0] - y0); xi = int(round(x))
        tela[y0:y0 + hh, xi:xi + w] = np.maximum(tela[y0:y0 + hh, xi:xi + w], mm[:hh] / 255)
        x += w + vao * K
    cov = tela.reshape(a.shape[0], K, a.shape[1], K).mean((1, 3))
    # remove o texto JP: o INTERIOR da faixa do título (linhas 4–20, colunas 6–124 — dentro da moldura pontilhada, que fica)
    # volta inteiro ao fundo do painel (branco, alfa 128). Antes (18/11, 1ª versão) só os pixels esverdeados saíam e 9 pixels
    # quase brancos do antisserrilhado dos kanas (251,251,251, alfa 121–123) ficavam como resto.
    out = a.copy().astype(float)
    out[4:21, 6:125] = a[30, 100]
    # texto PT composto CORRETAMENTE sobre o fundo semitransparente (operador "over", alfa pré-multiplicado):
    #   alfa = c + (1 − c)·alfa_fundo ; cor = (c·verde + (1 − c)·alfa_fundo·cor_fundo) / alfa
    # (a 1ª versão misturava a cor como se o fundo fosse opaco e mantinha o alfa do fundo na borda → halo claro e transparente)
    af = out[..., 3:] / 255; cf = out[..., :3]
    A = cov[..., None] + (1 - cov[..., None]) * af
    C = (cov[..., None] * VERDE + (1 - cov[..., None]) * af * cf) / np.maximum(A, 1e-6)
    tem = cov > 0
    out[tem, :3] = C[tem]; out[tem, 3] = 255 * A[tem, 0]
    np.save(OUT / "candidatas/d2/cobertura_fl_info2.npy", cov)
    out = np.clip(np.round(out), 0, 255).astype(np.uint8)
    HIST.mkdir(parents=True, exist_ok=True)
    if SAI.exists() and not (HIST / "fl_info2_PT_anterior.png").exists():
        shutil.copy2(SAI, HIST / "fl_info2_PT_anterior.png")
    cores = len(np.unique(out.reshape(-1, 4), axis=0))
    if cores > 256:                    # paleta P8: as cores dos pixels que não mudaram ficam; o texto vai para as vagas
        mud = (out != a).any(-1)
        fixas = np.unique(out[~mud].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        q = Image.fromarray(out[mud][None], "RGBA").quantize(vagas, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        out[mud] = np.array(q)[0]
    transp = (a[..., 3] == 0) & (out[..., 3] == 0)
    out[transp] = a[transp]                                                         # cor escondida dos transparentes = JP
    Image.fromarray(out, "RGBA").save(SAI)
    seg_pt, gaps_pt = vaos_jp(out)
    ys = np.where((cov > 0.02).any(1))[0]; xs = np.where((cov > 0.02).any(0))[0]
    ys5 = np.where((cov >= 0.5).any(1))[0]
    vis = lambda z: np.where(z[..., 3:] == 0, 0, z.astype(int))
    dif = (vis(out) != vis(a)).any(-1); fora = dif.copy(); fora[4:21, 6:125] = False
    info = dict(texto=TXT, fonte="M PLUS Rounded 1c Black (a do PT anterior)", corpo_px=round(px, 2), vao_entre_letras_px=round(vao, 2), vao_jp_px=round(vao_jp, 2),
                jp=dict(tinta_x=[X0, X1], largura=alvo, tinta_y=[6, 16], altura=11, glifos=len(seg_jp), vaos=gaps_jp, vao_medio=round(vao_jp, 2)),
                pt=dict(tinta_x=[int(xs.min()), int(xs.max())], largura=int(xs.max() - xs.min() + 1), tinta_y=[int(ys.min()), int(ys.max())],
                        corpo_solido_y=[int(ys5.min()), int(ys5.max())], letras=len(seg_pt), vaos_medidos=gaps_pt, vao_medio_medido=round(float(np.mean(gaps_pt)), 2)),
                cedilha_ate_y=int(ys.max()), linha_pontilhada_y=LINHA_PONTILHADA, px_alterados_fora_da_faixa=int(fora.sum()), cores=int(len(np.unique(out.reshape(-1, 4), axis=0))))
    json.dump(info, open(OUT / "candidatas/d2/medidas_fl_info2.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
