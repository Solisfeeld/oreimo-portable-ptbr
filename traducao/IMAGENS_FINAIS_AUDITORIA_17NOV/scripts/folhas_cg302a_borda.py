#!/usr/bin/env python3
"""CG302A — investigação da extremidade direita da faixa inferior (x ≥ 470): transparência, "quadradinho" e enchimento x 480–511.
Folha: folhas/CG30x_CG302A_4_extremidade_transparencia.png — JP | EN | PT anterior | FUNDO LIMPO, cada um sobre BRANCO, PRETO,
XADREZ e com o CANAL ALFA isolado (alfa 0 = preto, 255 = branco), 8× (x 448–511, y 200–259) e 16× (quadradinho: x 472–491, y 224–241);
faixa inteira 8× sobre xadrez (x 256–511); evidência do enchimento x 480–511 em outras CGs; tabela RGBA do quadradinho e vizinhos;
mapas |fundo limpo − JP| (RGB e alfa) na extremidade. Vizinho mais próximo, sem suavização. Só leitura.
  build/venv/bin/python folhas_cg302a_borda.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundo_limpo as C  # noqa: E402

OUT, F = C.OUT, FL.F
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
V = [("JP ORIGINAL", C.JP2 / "image_event__CG302A.gim.png"), ("EN ORIGINAL", C.EN2 / "image_event__CG302A.gim.png"),
     ("PT ANTERIOR (Fase 14)", OUT / "candidatas/d2/CG302A.gim.png"), ("FUNDO LIMPO", OUT / "candidatas/_fundos_limpos_CG30x/CG302A_fundo_limpo.png")]


def sobre(p, modo):
    im = Image.open(p).convert("RGBA")
    if modo == "alfa":
        a = np.array(im)[..., 3]; return Image.fromarray(np.dstack([a, a, a]))
    if modo == "xadrez":
        yy, xx = np.mgrid[:im.size[1], :im.size[0]]; c = np.where(((yy // 4) + (xx // 4)) % 2 == 0, 200, 150).astype(np.uint8)
        bg = Image.fromarray(np.dstack([c, c, c])).convert("RGBA")
    else:
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255) if modo == "branco" else (0, 0, 0, 255))
    bg.alpha_composite(im); return bg.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def grade(cx, s, titulo):
    linhas = []
    for modo, desc in (("branco", "sobre BRANCO (fundo da folha)"), ("preto", "sobre PRETO (fundo da folha)"), ("xadrez", "sobre XADREZ (cinza = transparente)"),
                       ("alfa", "CANAL ALFA isolado (preto = 0, branco = 255)")):
        linhas.append(lado([pilha([rot(f"{n} — {desc}", (cx[2] - cx[0]) * s), z(sobre(p, modo), cx, s)], 0) for n, p in V], 12))
    return pilha([rot(titulo, 2800, FL.FB, 28)] + linhas, 8)


def main():
    A = {n: C.rgba(p) for n, p in V}; j = A["JP ORIGINAL"]; lim = A["FUNDO LIMPO"]
    # dados
    quad = [(x, y) for y in range(229, 249) for x in range(480, 512) if j[y, x, 3] != j[y, 490, 3]]
    tab = {f"({x},{y})": [list(map(int, A[n][y, x])) for n, _ in V] for x, y in quad}
    viz = {f"({x},{y})": list(map(int, j[y, x])) for x, y in ((483, 232), (480, 231), (480, 234), (479, 232))}
    ext = np.zeros(j.shape[:2], bool); ext[:, 448:] = True
    dif = (lim != j).any(-1) & ext; dif_alfa = (lim[..., 3] != j[..., 3]) & ext
    caixa = np.zeros(j.shape[:2], bool); caixa[230:250, 317:474] = True
    info = dict(quadradinho_px=[list(p) for p in quad], quadradinho_RGBA_JP_EN_PTant_LIMPO=tab, vizinhos_JP=viz,
                faixa_x480_511=dict(linhas_com_alfa=[229, 248], RGB=list(map(int, j[240, 490, :3])), alfa_por_linha={y: int(j[y, 490, 3]) for y in range(229, 249)},
                                    resto_RGBA=list(map(int, j[200, 490]))),
                limpo_vs_JP_x448_511=dict(px_diferentes=int(dif.sum()), todos_dentro_da_caixa_do_texto=bool((dif & ~caixa).sum() == 0),
                                          px_alfa_diferentes=int(dif_alfa.sum()), x_max_alterado=int(np.where(dif)[1].max()) if dif.any() else None),
                EN_igual_JP_x470_511=bool((A["EN ORIGINAL"][:, 470:] == j[:, 470:]).all()))
    json.dump(info, open(C.TST / "medidas_CG302A_extremidade.json", "w"), indent=1, ensure_ascii=False)
    # folha
    g1 = grade((448, 200, 512, 260), 8, "1. Extremidade direita da faixa inferior, 8× (x 448–511, y 200–259) — o mesmo recorte em 4 fundos de visualização e o canal alfa")
    g2 = grade((472, 224, 492, 242), 16, "2. Quadradinho, 16× (x 472–491, y 224–241): pixels x 480–482, y 232–233 (alfa 226; vizinhos alfa 170–174)")
    faixa = pilha([rot("3. Faixa inferior inteira 8× sobre XADREZ (x 256–511, y 220–255), JP e FUNDO LIMPO", 2048, FL.FB, 28)] +
                  [pilha([rot(n, 2048), z(sobre(p, "xadrez"), (256, 220, 512, 256), 8)], 0) for n, p in (V[0], V[3])], 6)
    # mapas de diferença (fundo limpo − JP) na extremidade, RGB e alfa
    def mapa(m):
        a = (m * 255).astype(np.uint8); return Image.fromarray(np.dstack([a, a, a]))
    mp = lado([pilha([rot("|FUNDO LIMPO − JP| RGBA, x 448–511 (branco = diferente)", 512), z(mapa(dif[:, :] & ext), (448, 200, 512, 260), 8)], 0),
               pilha([rot("|FUNDO LIMPO − JP| só ALFA, x 448–511", 512), z(mapa(dif_alfa), (448, 200, 512, 260), 8)], 0)], 20)
    # evidência: enchimento x 480–511 de outras CGs do mesmo disco
    ev = []
    for n in ("CG001A", "CG010A", "CG301A", "CG303A", "CG302A"):
        p = C.JP2 / f"image_event__{n}.gim.png"; im = sobre(p, "xadrez").crop((400, 0, 512, 272)).resize((224, 544), Image.NEAREST)
        d = ImageDraw.Draw(im); d.line([(160, 0), (160, 543)], fill=(255, 0, 0), width=1)
        ev.append(pilha([rot(f"{n} JP x 400–511", 224, h=22), im], 0))
    evid = pilha([rot("4. Outras CGs do Disco 2 (sobre xadrez, 2×; linha vermelha = x 480, só nesta evidência): a ilustração termina em x 479; x 480–511 é "
                      "enchimento até a largura 512 (preto opaco nas CGs comuns, branco no CG301A, transparente + faixa translúcida nos CG30x)", 2800), lado(ev, 16)], 4)
    txt = [f"Quadradinho = {len(quad)} px em x 480–482, y 232–233, RGB (228,132,37) alfa 226 — o mesmo RGB da faixa translúcida em x 480–511 (alfa 164–198 por linha). "
           f"Idêntico em JP, EN, PT anterior e FUNDO LIMPO.",
           f"Fundo limpo × JP em x 448–511: {info['limpo_vs_JP_x448_511']['px_diferentes']} px diferentes, todos dentro da caixa do texto (x ≤ {info['limpo_vs_JP_x448_511']['x_max_alterado']}); "
           f"alfa diferente: {info['limpo_vs_JP_x448_511']['px_alfa_diferentes']} px. Nenhum pixel foi corrigido (nenhum defeito comprovado)."]
    pilha([rot("CG302A — EXTREMIDADE DA FAIXA, TRANSPARÊNCIA E QUADRADINHO", 2800, FL.FB, 30)] + [rot(t, 2800) for t in txt] + [g1, g2, faixa, mp, evid], 14) \
        .save(F / "CG30x_CG302A_4_extremidade_transparencia.png")
    print(json.dumps(info, ensure_ascii=False)[:1800])


if __name__ == "__main__":
    main()
