#!/usr/bin/env python3
"""Retomada 16/11 — HUD do quebra-blocos do DISCO 1, algarismos com o DESENHO ORIGINAL DO JP (correção do Mike: "não
alterar a fonte dos números"). Substitui digitos_hud_d1.py (que estreitava/engrossava glifos — recusado). Cópia isolada.

Texturas (medido): bd_blno.gim = contador azul (10 células 10×12, 0–9; o motor desenha 3 células em x 402/412/422,
y 164); bd_zano.gim = só o número de vidas (6 células 16×20, 0–5; 1 célula em x 453, y 176). São texturas separadas,
idênticas nos dois discos, e só aparecem no HUD (partida; escurecido sob a pausa e o fim de partida).

  * bd_blno (d1_bd_blno_v2.png): CADA ALGARISMO É O GLIFO JP PIXEL A PIXEL (nenhum pixel alterado), só deslocado por
    inteiro dentro da sua célula. Busca EXAUSTIVA (todas as 24 192 combinações de deslocamento por algarismo que não
    cortam tinta, avaliadas nos 1000 valores 000–999, com peso extra para 101/100/083/061/010/001/000): com os glifos
    intactos, o espaço entre dois algarismos é sempre 10 − (larguras) — nenhum deslocamento por algarismo melhora o
    espaçamento relativo sem piorar outro par (ex.: a 1ª busca melhorava 101 e estragava 083: 2/2 → 1/3). A melhor
    solução é deslocar TODOS 1 px para a direita: espaços iguais aos do JP e o conjunto centrado em "bloco" (desvio
    médio do centro 1,35 → 0,51 px; 101 exatamente no centro). Espaços de 1 px entre algarismos de 9 px (0, 4, 5, 7)
    — ex. "000" — são do desenho JP + célula fixa do motor (10 px); abri-los exigiria estreitar os glifos (recusado)
    ou mudar o passo de 10 px no programa (fora desta etapa: só texturas).
    Linhas sem mudança (o 4 e o 6 têm, no JP, uma ponta uma linha acima — parte do desenho, mantida).
    Limite físico: as células têm 10 px e o 0, o 4, o 5 e o 7 têm 9 px de tinta → entre dois deles o espaço é sempre
    1 px (como no JP); só daria para abrir estreitando o desenho, o que foi recusado.
  * bd_zano (d1_bd_zano_v8.png): os algarismos JP do 残 (14×19) reduzidos para caber à direita de "vidas" (que não se
    move: tinta até x 459) — caixa 7×13 em x 462–468, y 180–192 (centro 186,5 = centro da tinta visível de "vidas",
    y 182–190); mesma proporção de traço do original na largura (sem engrossar), redução por área de alta resolução e
    deslocamento de subpixel (±3/8 px) escolhido pela nitidez; alfa nos 16 níveis do original.
"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402


DESLOC = {d: 1 for d in range(10)}


def blno_centrado(alvo=6.0):
    b = np.array(textura(1, "image_block/game_sharing/bd_blno.gim"))
    out = np.zeros_like(b); out[..., :3] = 255
    rel = []
    for i in range(10):
        c = b[12 * i:12 * i + 12]
        a = c[..., 3]
        tudo = np.where(a.max(0) > 0)[0]; forte = np.where(a.max(0) >= 102)[0]
        meio = (forte.min() + forte.max() + 1) / 2
        lo, hi = -tudo.min(), 9 - tudo.max()                      # deslocamentos que não cortam tinta
        dx = DESLOC[i]
        assert lo <= dx <= hi
        out[12 * i:12 * i + 12] = np.roll(c, dx, axis=1) if dx else c
        if dx > 0: out[12 * i:12 * i + 12, :dx] = (255, 255, 255, 0)
        if dx < 0: out[12 * i:12 * i + 12, dx:] = (255, 255, 255, 0)
        assert (np.roll(c, dx, axis=1)[..., 3] == out[12 * i:12 * i + 12, ..., 3]).all()   # mesmos pixels
        rel.append(f"{i}:{dx:+d}")
    return out, rel


def zano_reduzido(larg=7, alt=13, lin0=4):
    z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim"))[..., 3].astype(np.float32) / 255
    S = 16
    out = np.zeros((120, 16, 4), np.uint8); out[..., :3] = 255
    rel = []
    for i in range(6):
        g = z[20 * i + 1:20 * i + 20, 1:15]                        # 19×14, a caixa comum do JP
        big = cv2.resize(g, (larg * S, alt * S), interpolation=cv2.INTER_CUBIC)
        melhor = None
        for dx in np.arange(-3, 4) / 8:
            M = np.float32([[1, 0, dx * S], [0, 1, 0]])
            m = cv2.warpAffine(np.clip(big, 0, 1), M, (larg * S, alt * S))
            a = m.reshape(alt, S, larg, S).mean((1, 3))
            if i != 1 and (a[:, 0].max() < 0.25 or a[:, -1].max() < 0.25):
                continue
            nit = (a * (1 - a)).sum()
            if melhor is None or nit < melhor[0] - 1e-6:
                melhor = (nit, dx, a)
        out[20 * i + lin0:20 * i + lin0 + alt, 16 - larg:16, 3] = (np.round(np.clip(melhor[2], 0, 1) * 15) * 17).astype(np.uint8)
        rel.append(f"{i}:{melhor[1]:+.3f}")
    out[out[..., 3] == 0] = (255, 255, 255, 0)
    return out, rel


def _main_v9():
    sai = Path(sys.argv[1]); alt, eng = int(sys.argv[3]), float(sys.argv[4]); suf = sys.argv[5] if len(sys.argv) > 5 else ""
    z, rz, ys = zano_v9(alt, eng)
    Image.fromarray(z, "RGBA").save(sai / f"d1_bd_zano_v9{suf}.png")
    print(f"d1_bd_zano_v9{suf}.png | JP 14×19 → 7×{alt}, traço +{eng} px, x 462–468, y {ys[0]}–{ys[1]} (centro 188); subpixel:", " ".join(rz))


if __name__ == "__main__" and not (len(sys.argv) > 2 and sys.argv[2] == "--v9"):
    sai = Path(sys.argv[1])
    b, rb = blno_centrado()
    Image.fromarray(b, "RGBA").save(sai / "d1_bd_blno_v2.png")
    z, rz = zano_reduzido()
    Image.fromarray(z, "RGBA").save(sai / "d1_bd_zano_v8.png")
    print("d1_bd_blno_v2.png | deslocamento inteiro de cada glifo JP:", " ".join(rb))
    print("d1_bd_zano_v8.png | algarismos JP 14×19 → 7×13 (x 462–468, y 180–192); subpixel:", " ".join(rz))


# ---------------------------------------------------------------------------------------------------------------------
# v9 do número de vidas (correção do Mike, 16/11: "número maior, mais forte, aproveitar a direita; 'vidas' como eixo do
# meio do número"). A célula do número é fixa no programa (x 453–468, y 176–195; o EBOOT é criptografado, a posição não
# está em arquivo de dados) e "vidas" (fixa) vai até x 459 → largura máxima 7 px (x 462–468, 2 px de folga).
# Eixo: o corpo de "vidas" ocupa y 186–190 e as hastes/pingo, fracos, sobem a 183; o peso visual fica em y ≈ 188 →
# o número é centrado em 188,0 (metade acima, metade abaixo). Desenho = algarismos JP do 残 (14×19), reduzidos e com
# o traço reforçado (dilatação de `eng` px antes da redução, com cuidado para não fechar os vazios); todos encostados
# na borda direita da célula (x 468).
def zano_v9(alt=16, eng=0.2, centro=188.0, larg=7):
    z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim"))[..., 3].astype(np.float32) / 255
    S = 16
    lin0 = int(round(centro - alt / 2)) - 176
    out = np.zeros((120, 16, 4), np.uint8); out[..., :3] = 255
    rel = []
    for i in range(6):
        g = z[20 * i + 1:20 * i + 20, 1:15]
        big = cv2.resize(g, (larg * S, alt * S), interpolation=cv2.INTER_CUBIC)
        m = (big > 0.5).astype(np.uint8)
        r = int(round(eng * S))
        if r > 0:
            m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
        m = m.astype(np.float32)
        melhor = None
        for dx in np.arange(-3, 4) / 8:
            mm = cv2.warpAffine(m, np.float32([[1, 0, dx * S], [0, 1, 0]]), (larg * S, alt * S))
            a = mm.reshape(alt, S, larg, S).mean((1, 3))
            if i != 1 and a[:, -1].max() < 0.5:          # encosta na borda direita (x 468)
                continue
            nit = (a * (1 - a)).sum()
            if melhor is None or nit < melhor[0] - 1e-6:
                melhor = (nit, dx, a)
        out[20 * i + lin0:20 * i + lin0 + alt, 16 - larg:16, 3] = (np.round(np.clip(melhor[2], 0, 1) * 15) * 17).astype(np.uint8)
        rel.append(f"{i}:{melhor[1]:+.3f}")
    out[out[..., 3] == 0] = (255, 255, 255, 0)
    return out, rel, (176 + lin0, 176 + lin0 + alt - 1)


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "--v9":
    _main_v9()
