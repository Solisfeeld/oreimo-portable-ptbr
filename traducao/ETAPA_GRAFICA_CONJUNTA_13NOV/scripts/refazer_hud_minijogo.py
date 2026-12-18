#!/usr/bin/env python3
"""Etapa gráfica (lote 8): HUD do quebra-blocos — bd_gbg (Discos 1 e 2) e bd_sbg (Disco 2; idêntico ao bd_gbg) —
"block" e 「残」 nos círculos à direita do campo → "blocos" e "vidas". Cópia isolada.

  build/venv/bin/python refazer_hud_minijogo.py PASTA_SAIDA [--fonte geometrica|geometrica_demi]

Medido no JP (os dois discos, mesma posição): "block" (minúsculas brancas, sans geométrica) em x 405–431, y 153–162,
no alto do círculo azul/lilás; 「残」 (branco) em x 440–452, y 181–192, à esquerda do círculo laranja/rosa. Os
números do jogo (bd_blno, bd_zano) são desenhados pelo programa; a posição deles foi vista no PPSSPP (Disco 2,
minijogo pelos Extras, lote 8) — os rótulos PT não podem invadir essa área.
Tradução: 残 = o que resta (vidas / bolas restantes, 残機) → "vidas"; "block" (inglês no JP; contador de blocos) →
"blocos". Fonte: M+ Rounded 1c Medium (IoU 0,58 com o "block" JP, a melhor entre 7 medidas; é a fonte dos rótulos dos Extras).
Remoção: máscara do texto (pixels mais claros que o círculo da própria linha, limiar relativo), inpaint TELEA; o texto PT
branco na mesma altura de x-height e ascendente do "block" JP, no mesmo alinhamento à esquerda.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
from textura_jp import textura  # noqa: E402

FONTES = {"arred_negrito": "/home/mike/Documentos/Oreimo/ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Bold.ttf",
          "arred_medio": "/home/mike/Documentos/Oreimo/ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Medium.ttf",
          "geometrica": "/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf",
          "geometrica_demi": "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"}
ROTULOS = (("block", (403, 151, 434, 165), "blocos"), ("zan", (438, 179, 455, 195), "vidas"))
K = 8


def limpar(a, caixa):
    x0, y0, x1, y1 = caixa
    reg = a[y0:y1, x0:x1].astype(np.float32)
    lum = reg[..., :3].mean(-1)
    # fundo de cada linha = mediana dos pixels não claros do círculo naquela linha
    m = np.zeros(lum.shape, bool)
    for y in range(lum.shape[0]):
        fundo = np.median(lum[y][lum[y] <= np.percentile(lum[y], 25)])
        m[y] = lum[y] > fundo + max(4.0, 0.12 * (255 - fundo))
    m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    M = np.zeros(a.shape[:2], np.uint8)
    M[y0:y1, x0:x1] = m
    rgb = cv2.inpaint(np.ascontiguousarray(a[..., :3]), M, 3, cv2.INPAINT_TELEA)
    out = a.copy()
    out[M > 0, :3] = rgb[M > 0]
    return out, int(m.sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--fonte", default="arred_medio")
    ap.add_argument("--corpo", type=float, default=10.0)
    ap.add_argument("--versao", default="v3", choices=["v1", "v2", "v3"],
                    help="v1 = 'blocos' + 'vidas' horizontal abaixo do número (lote 8, superada); v2 = 'bloco' no singular + "
                         "'vidas' girado 90° à esquerda do número (pedido do Mike, 15/11)")
    ap.add_argument("--giro", default="anti", choices=["anti", "horario"],
                    help="v2: sentido de 'vidas' — anti (lê-se de baixo para cima, padrão) ou horario (de cima para baixo)")
    ap.add_argument("--sufixo", default="")
    ap.add_argument("--disco", type=int, default=2, choices=[1, 2],
                    help="1: bd_gbg do Disco 1 (círculos menores: azul x 399–437, vermelho x 435–474 na altura do texto); 2: bd_gbg/bd_sbg do Disco 2")
    ap.add_argument("--vidas-fim", type=float, default=452.0, help="v3: coluna onde termina a tinta de 'vidas'")
    ap.add_argument("--vidas-base", type=float, default=189.0, help="v3: linha de base de 'vidas'")
    ap.add_argument("--vidas-corpo", type=float, default=7.25)
    ap.add_argument("--vidas-fonte", default=None, help="v3: fonte de 'vidas' (padrão: a de --fonte)")
    ap.add_argument("--bloco-fonte", default=None, help="fonte de 'bloco' (padrão: --fonte)")
    ap.add_argument("--bloco-espaco", type=float, default=0.0, help="espaçamento extra entre as letras de 'bloco' (px)")
    ap.add_argument("--bloco-escala", type=float, default=1.0, help="largura das letras de 'bloco' (1 = natural), centrada em x 418")
    ap.add_argument("--vidas-escala", type=float, default=1.0, help="v3: largura das letras de 'vidas' (1 = natural), ancorada no fim")
    ap.add_argument("--vidas-espaco", type=float, default=0.0, help="v3: espaçamento extra entre letras (px)")
    a = ap.parse_args()
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    # Só o Disco 2: no Disco 1 o círculo das vidas é menor (a palavra não cabe abaixo do número) e o minijogo não tem
    # acesso pelo jogo (os Extras do Disco 1 não têm o ícone) — o bd_gbg do Disco 1 fica como na entrega (registrado).
    for disco, nomes in (((1, ("bd_gbg",)),) if a.disco == 1 else ((2, ("bd_gbg", "bd_sbg")),)):
        for nome in nomes:
            pasta = "game_sharing" if nome == "bd_gbg" else "select"
            jp = np.array(textura(disco, f"image_block/{pasta}/{nome}.gim"))
            out = jp.copy()
            info = []
            for chave, caixa, texto in ROTULOS:
                out, n = limpar(out, caixa)
                info.append(f"{chave}: {n} px limpos")
            # texto PT, os dois rótulos no MESMO corpo (--corpo, padrão 10,5), centrados pela tinta:
            #   "blocos": centro x 418 (corda do círculo azul/lilás nessa altura ≈ 399–437), base 163 — acima do contador
            #             de blocos, que o jogo desenha em x 406–429, y 165–175 (medido no PPSSPP, L8_minijogo_antes);
            #   "vidas":  o jogo desenha o nº de vidas em x 454–465, y 177–195, à DIREITA de 「残」; "vidas" não cabe à
            #             esquerda dele (16 px) → vai ABAIXO do número, centro x 452,5 (centro do círculo), base 203,5:
            #             lê-se "3 / vidas", como "blocos / 137" no outro círculo.
            camada = Image.new("L", (out.shape[1] * K, out.shape[0] * K), 0)
            d = ImageDraw.Draw(camada)
            ff = ImageFont.truetype(FONTES[a.fonte], int(a.corpo * K))
            horizontais = (("blocos", 418.0, 163), ("vidas", 452.5, 203.5)) if a.versao == "v1" else (("bloco", 418.0, 163),)
            for texto, cx, base in horizontais:
                if texto == "bloco" and (a.bloco_fonte or a.bloco_espaco or a.bloco_escala != 1.0):
                    # 16/11 (v16): "bloco" com o MESMO tratamento de "vidas" (fonte, espaçamento, compactação), centrado em cx
                    fb = ImageFont.truetype(FONTES[a.bloco_fonte or a.fonte], int(a.corpo * K))
                    camb = Image.new("L", (int(sum(fb.getlength(c) for c in texto)) + 16 * K, out.shape[0] * K), 0)
                    db = ImageDraw.Draw(camb); xx = 2 * K
                    for c in texto:
                        db.text((xx, base * K), c, font=fb, anchor="ls", fill=255); xx += fb.getlength(c) + a.bloco_espaco * K
                    bbb = camb.getbbox(); camb = camb.crop((bbb[0], 0, bbb[2], camb.height))
                    if a.bloco_escala != 1.0:
                        camb = camb.resize((max(1, int(round(camb.width * a.bloco_escala))), camb.height), Image.LANCZOS)
                    x0 = int(round(cx * K - camb.width / 2))
                    camada.paste(camb, (x0, 0), camb)
                    info.append(f"{texto}: {a.bloco_fonte or a.fonte} corpo {a.corpo}, espaço {a.bloco_espaco:+.2f}, largura {a.bloco_escala:.2f}: x {x0 / K:.1f}–{(x0 + camb.width) / K:.1f}, y {bbb[1] / K:.1f}–{bbb[3] / K:.1f}")
                    continue
                bb = d.textbbox((0, 0), texto, font=ff, anchor="ls")
                x = cx * K - (bb[0] + bb[2]) / 2
                d.text((x, base * K), texto, font=ff, anchor="ls", fill=255)
                bb = d.textbbox((x, base * K), texto, font=ff, anchor="ls")
                info.append(f"{texto}: corpo {a.corpo}, x {bb[0] / K:.1f}–{bb[2] / K:.1f}, y {bb[1] / K:.1f}–{bb[3] / K:.1f}")
            if a.versao == "v3":
                # v3 (pedido do Mike, 15/11): "vidas" PEQUENO, na horizontal, à ESQUERDA do número, como o "left" do EN.
                # O número não pode ir para a direita: cada dígito ocupa x 1–14 de uma célula de 16 px (bd_zano) e a
                # posição da célula é do programa. Espaço à esquerda: borda do círculo (x 431,7 nessa altura) até o
                # número (x 454) → "vidas" em corpo 7,25 (18 px), terminando 2,5 px antes do número, base em y 190.
                fv = ImageFont.truetype(FONTES[a.vidas_fonte or a.fonte], int(a.vidas_corpo * K))
                larg = sum(fv.getlength(c) for c in "vidas") + 4 * a.vidas_espaco * K
                camv = Image.new("L", (int(larg) + 8 * K, out.shape[0] * K), 0)
                dv = ImageDraw.Draw(camv)
                xx = 2 * K
                for c in "vidas":
                    dv.text((xx, a.vidas_base * K), c, font=fv, anchor="ls", fill=255)
                    xx += fv.getlength(c) + a.vidas_espaco * K
                bbv = camv.getbbox()
                camv = camv.crop((bbv[0], 0, bbv[2], camv.height))
                if a.vidas_escala != 1.0:
                    camv = camv.resize((max(1, int(round(camv.width * a.vidas_escala))), camv.height), Image.LANCZOS)
                x_ini = a.vidas_fim * K - camv.width
                camada.paste(camv, (int(round(x_ini)), 0), camv)
                bb = (x_ini, bbv[1], a.vidas_fim * K, bbv[3])
                info.append(f"vidas (horizontal, {a.vidas_fonte or a.fonte} corpo {a.vidas_corpo}, espaço {a.vidas_espaco:+.2f}, largura {a.vidas_escala:.2f}): x {x_ini / K:.1f}–{a.vidas_fim:.1f}, y {bb[1] / K:.1f}–{bb[3] / K:.1f}")
            if a.versao == "v2":
                # "vidas" girado 90°, no lugar de 「残」: à ESQUERDA do número (que o jogo desenha em x 454–465, y 177–195),
                # centrado na altura do círculo (centro 452,5 × 187,5; raio ≈ 21). Faixa livre: x 435–451.
                # Centro da tinta em (444,5; 187): a palavra (≈25 px de comprimento, ≈7,6 de largura) fica inteira dentro
                # do círculo (corda em x 440,7 = y 170–205) e a 5 px do número.
                bb = d.textbbox((0, 0), "vidas", font=ff, anchor="ls")
                w, h = bb[2] - bb[0] + 4 * K, bb[3] - bb[1] + 4 * K
                t = Image.new("L", (w, h), 0)
                ImageDraw.Draw(t).text((2 * K - bb[0], 2 * K - bb[1]), "vidas", font=ff, anchor="ls", fill=255)
                t = t.rotate(90 if a.giro == "anti" else -90, expand=True, resample=Image.BICUBIC)
                tb = t.getbbox()
                t = t.crop(tb)
                cx, cy = 444.5 * K, 187.0 * K
                x0, y0 = int(round(cx - t.width / 2)), int(round(cy - t.height / 2))
                camada.paste(t, (x0, y0), t)
                info.append(f"vidas (90°, {a.giro}): corpo {a.corpo}, x {x0 / K:.1f}–{(x0 + t.width) / K:.1f}, y {y0 / K:.1f}–{(y0 + t.height) / K:.1f}")
            al = np.array(camada.resize((out.shape[1], out.shape[0]), Image.BOX)).astype(np.float32) / 255
            out = out.astype(np.float32)
            out[..., :3] = out[..., :3] * (1 - al[..., None]) + 255 * al[..., None]
            o = out.round().clip(0, 255).astype(np.uint8)
            # paleta do JP do disco (P8): vizinho mais próximo (pré-multiplicado)
            pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
            flat = o.reshape(-1, 4).astype(float)
            un, inv = np.unique(flat, axis=0, return_inverse=True)
            pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
            idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
            o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)
            arq = f"d{disco}_{nome}_{a.versao}{a.sufixo}.png"
            Image.fromarray(o, "RGBA").save(sai / arq)
            print(arq, "|", "; ".join(info))


if __name__ == "__main__":
    main()
