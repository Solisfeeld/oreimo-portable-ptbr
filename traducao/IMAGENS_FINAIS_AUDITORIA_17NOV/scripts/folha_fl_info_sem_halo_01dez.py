#!/usr/bin/env python3
"""Folha do fl_info (D2) sem halo (01/12): JP | EN | PT atual | PT corrigida — faixa do título (com a moldura pontilhada) a 16×
sobre o fundo original (painel semitransparente sobre o fundo do fluxograma fl_bg, mesma região), claro (branco) e escuro (preto),
+ canal alfa; e a textura inteira 2× sobre o fundo original (arte do painel). Medidas do medidas_fl_info_sem_halo_01dez.json.
Recusa sobrescrever.  build/venv/bin/python folha_fl_info_sem_halo_01dez.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, col

ROOT = Path("/home/mike/Documentos/Oreimo"); IF = Path(__file__).resolve().parents[1]; F = IF / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
Y0, Y1, X0, X1 = 3, 24, 6, 129                 # faixa do título do fl_info + moldura pontilhada (linha 22)
SAI = F / "D2_fl_info_halo_JP_EN_PTatual_PTcorrigida_01dez.png"


def sobre(x, fundo):
    b = fundo[..., :3].astype(float) if isinstance(fundo, np.ndarray) else np.array(fundo, float)
    a = x[..., 3:].astype(float) / 255
    return np.clip(x[..., :3] * a + b * (1 - a), 0, 255).astype(np.uint8)


def main():
    assert not SAI.exists(), SAI
    V = [("JP original", ROOT / "build/imagens/disco2/jp/image_main__fl_info.gim.png"), ("EN original", ROOT / "build/imagens/disco2/en/image_main__fl_info.gim.png"),
         ("PT atual (F14)", ROOT / "build/imagens/disco2/pt_ui/fl_info.gim.png"), ("PT corrigida", IF / "candidatas/d2/fl_info_sem_halo_01dez.png")]
    ims = [(n, np.array(Image.open(p).convert("RGBA"))) for n, p in V]
    bgf = np.array(Image.open(ROOT / "build/imagens/disco2/jp/image_main__fl_bg.gim.png").convert("RGB"))
    rows = []
    for nome_f, fundo in (("fundo original (painel semitransparente sobre o fundo do fluxograma)", bgf[Y0:Y1, X0:X1]),
                          ("fundo claro (branco)", (255, 255, 255)), ("fundo escuro (preto)", (0, 0, 0))):
        for n, a in ims:
            rows.append(rot(amp(sobre(a[Y0:Y1, X0:X1], fundo), 16), f"{n} — sobre {nome_f}, 16×"))
    for n, a in ims:
        rows.append(rot(amp(np.dstack([a[Y0:Y1, X0:X1, 3]] * 3).astype(np.uint8), 16), f"{n} — canal alfa (branco = opaco; fundo do painel = 128), 16×"))
    h, w = ims[0][1].shape[:2]
    for n, a in ims:
        rows.append(rot(amp(sobre(a, bgf[:h, :w]), 2), f"{n} — textura inteira {w}×{h} sobre o fundo original, 2× (arte do painel)"))
    m = json.loads((IF / "candidatas/d2/medidas_fl_info_sem_halo_01dez.json").read_text()); b = m["borda"]
    t = ["Medidas (faixa do título; régua comum: nos pixels de borda, cobertura estimada pelo alfa e cor esperada pelo operador 'over' sobre o fundo do painel):",
         f"  erro de cor mediano / máximo — JP {b['jp']['erro_cor_mediano']} / {b['jp']['erro_cor_max']} · EN {b['en']['erro_cor_mediano']} / {b['en']['erro_cor_max']} · "
         f"PT atual {b['pt_atual']['erro_cor_mediano']} / {b['pt_atual']['erro_cor_max']} · PT corrigida {b['corrigida']['erro_cor_mediano']} / {b['corrigida']['erro_cor_max']}",
         f"  restos do antisserrilhado dos kanas dentro da faixa: PT atual {m['restos_na_faixa']['pt_atual']} px (251/253 cinza-claro, alfa 122–123) · PT corrigida {m['restos_na_faixa']['corrigida']}",
         "Diagnóstico: a PT atual tem o MESMO halo da versão anterior do fl_info2 — a borda das letras foi misturada como se o fundo fosse opaco (cor clareada pelo branco do",
         "painel), e sobram 12 px dos kanas. Correção = a aprovada no fl_info2: interior da faixa (linhas 5–21, colunas 8–126) volta ao fundo do painel e as letras são",
         "compostas sobre o fundo semitransparente (operador 'over'). Tipografia intacta: mesma cobertura/alfa da PT atual em 100 % dos pixels do texto (M PLUS Rounded 1c",
         f"Black 14, mesma posição e espaçamento). Fora da faixa: {m['px_alterados_fora_da_faixa_vs_JP']} px diferentes do JP (moldura, sombra e arte intactas). {m['cores']} cores (P8)."]
    im = Image.new("RGB", (1960, 20 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 20 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(SAI); SAI.chmod(0o444); print(SAI)


if __name__ == "__main__":
    main()
