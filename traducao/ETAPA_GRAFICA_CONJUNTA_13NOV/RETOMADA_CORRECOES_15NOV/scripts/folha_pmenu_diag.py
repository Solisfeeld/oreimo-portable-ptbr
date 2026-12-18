#!/usr/bin/env python3
"""Retomada 16/11 — diagnóstico bd_pmenu (Continuar/Personagens/Título/Próximo/Repetir) × família bd_tmenu. Só leitura.
  P1a/P1b: texturas JP × PT atual (v1) — Disco 1 e Disco 2, 1× e 3×;
  P4: no jogo (Disco 2, pausa): JP (X4) × PT v1 (L8c), 1× e 3×;
  P3: silhuetas das 8 manchas por disco (mesma escala) + manchas do pmenu PT × pincelada de referência (v3 recuperada),
      azul = entalhe (tinta a menos), vermelho = saliência (tinta a mais)."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import tmenu_v2 as v2, tmenu_v3 as v3  # noqa: E402
PM = lambda d, v: {"JP": E / f"_trabalho/png/d{d}/jp/image_block__game_sharing__bd_pmenu.gim.png",
                   "v1": E / f"RECURSOS_CORRIGIDOS/imagens/d{d}_bd_pmenu_v1.png"}[v]


def sobre(p, cor=(90, 90, 105)):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


for d in (1, 2):
    cel = [(f"JP original — Disco {d}", sobre(PM(d, "JP"))), (f"PT atual (v1) — Disco {d}", sobre(PM(d, "v1")))]
    folha(f"P{d}a_pmenu_D{d}_1x.png", f"Disco {d} — bd_pmenu, textura 1×",
          ["normal (esq.): mancha branca, texto vazado; selecionado (dir.): " + ("mancha BRANCA + verde" if d == 1 else "mancha PRETA + rosa"),
           "PT: Anton, maiúscula 15–17 px, reto, centrado; JP: katakana 20–21 px"], cel, 256, 280, ncol=2)
    cel = [(t, im.resize((768, 840), Image.NEAREST)) for t, im in cel]
    folha(f"P{d}b_pmenu_D{d}_3x.png", f"Disco {d} — bd_pmenu ampliado 3×", "", cel, 768, 840, ncol=2)

caps = [("JP (X4) — pausa, つづける selecionado", X / "X4_minijogo_d2_jp/sh/061_pausa_0.png"),
        ("PT v1 (L8c) — pausa, Continuar selecionado", X / "L8c_minijogo_depois/sh/056_pausa_1.png"),
        ("JP (X4) — pausa, outra opção", X / "X4_minijogo_d2_jp/sh/062_pausa_1.png"),
        ("PT v1 (L8c) — pausa, outra opção", X / "L8c_minijogo_depois/sh/057_pausa_2.png")]
cel = []
for t, p in caps:
    im = Image.open(p).convert("RGB").crop((30, 100, 450, 175)); cel.append((t + " (1×)", im))
cel += [(t.replace("(1×)", "(3×)"), im.resize((im.width * 3, im.height * 3), Image.NEAREST)) for t, im in cel[:2]]
folha("P4_pmenu_D2_jogo.png", "Disco 2 — menu de pausa do minijogo no PPSSPP (Continuar / Personagens / Título)",
      "Próximo e Repetir (menus de fim de fase) não foram capturados: conferidos só na textura.",
      cel, 1260, 225, ncol=1)

# silhuetas
cel = []
for d in (1, 2):
    tj = np.array(Image.open(E / f"_trabalho/png/d{d}/jp/image_block__title__bd_tmenu.gim.png").convert("RGBA"))
    pj = np.array(Image.open(PM(d, "JP")).convert("RGBA"))
    tiras = []
    for nome, a, li, col in [("Iniciar", tj, 0, 0), ("Ajuda", tj, 1, 0), ("Sair", tj, 2, 0)] + \
                             [(n, pj, i, 1) for i, n in enumerate(["Continuar", "Personagens", "Título", "Próximo", "Repetir"])]:
        s = a[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128, 3] > 128
        v = np.zeros((56, 128, 3), np.uint8) + 40; v[s] = (235, 235, 235)
        tiras.append(v)
    grid = np.concatenate([np.concatenate(tiras[:4], 1), np.concatenate(tiras[4:], 1)], 0)
    cel.append((f"Disco {d} — silhuetas JP (com o texto): Iniciar · Ajuda · Sair · Continuar / Personagens · Título · Próximo · Repetir",
                Image.fromarray(grid).resize((1024, 224), Image.NEAREST)))
folha("P3a_manchas_silhuetas.png", "As 8 manchas (silhueta, coluna selecionada; JP)",
      ["Mesma pincelada (IoU 0,98–0,99 após translação): Iniciar, Ajuda, Sair, Título, Próximo, Repetir.",
       "Continuar e Personagens: 0,96–0,97 e 0,95 SEM o texto (a silhueta JP de Personagens inclui キャラ選択/Chara select,",
       "que passa da mancha) — mesma família, pequenas diferenças de borda. D1 × D2: 0,94–0,99."],
      cel, 1024, 224, ncol=1)


def melhor(A, B, r=8):
    best = (-1, (0, 0))
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            Bs = np.roll(np.roll(B, dy, 0), dx, 1); i = (A & Bs).sum() / max(1, (A | Bs).sum())
            if i > best[0]: best = (i, (dx, dy))
    return best


cel = []
for d in (1, 2):
    limpa, _, _ = v3.mancha_v3(v2.jp_tex(d)); refs = [limpa[r * 56:(r + 1) * 56, 0:128, 3] > 128 for r in range(3)]
    v1 = np.array(Image.open(PM(d, "v1")).convert("RGBA"))
    tiras = []
    for li in range(5):
        P = v1[li * 56:(li + 1) * 56, 128:256]
        sil = P[..., 3] > 128
        ff = sil.astype(np.uint8).copy(); msk = np.zeros((58, 130), np.uint8); cv2.floodFill(ff, msk, (0, 0), 2); sil = ff != 2
        (iou, (dx, dy)), k = max(((melhor(sil, R), k) for k, R in enumerate(refs)), key=lambda t: t[0][0])
        R = np.roll(np.roll(refs[k], dy, 0), dx, 1)
        mais = sil & ~(cv2.dilate(R.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
        menos = (cv2.erode(R.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~sil
        v = np.zeros((56, 128, 3), np.uint8) + 40; v[R] = (110, 110, 110); v[sil & R] = (220, 220, 220); v[mais] = (255, 0, 0); v[menos] = (0, 170, 255)
        tiras.append(v)
    cel.append((f"Disco {d} — mancha PT (v1) × pincelada de referência: Continuar · Personagens · Título · Próximo · Repetir",
                Image.fromarray(np.concatenate(tiras, 1)).resize((1280, 112), Image.NEAREST)))
folha("P3b_manchas_pt_x_referencia.png", "Manchas do PT atual × a pincelada de referência (azul = entalhe, vermelho = saliência)",
      "Nenhuma saliência; entalhes de 3–23 px na borda de baixo, onde ficavam as legendas inglesas.", cel, 1280, 112, ncol=1)
print("ok")
