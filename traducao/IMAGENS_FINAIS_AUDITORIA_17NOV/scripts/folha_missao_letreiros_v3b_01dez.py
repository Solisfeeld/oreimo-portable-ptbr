#!/usr/bin/env python3
"""Folha da verificação do brilho nas bordas do D1 (01/12): JP | v3 | v3b — letreiros a 2× e bordas (linhas 0–13 e 74–87) a 4× sobre
fundo cinza; alfa máximo por linha nas 8 linhas de cada borda. Recusa sobrescrever."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402
import folha_missao_letreiros_v2_01dez as F2  # noqa: E402
from folha_bd_tbg_subtitulo_01dez import FT, FB, amp, rot, col, lin  # noqa: E402

SAI = M.IF / "folhas/MISSAO_D1_brilho_bordas_JP_v3_v3b_01dez.png"
V3, V3B = M.IF / "candidatas/missao_01dez_v3/d1", M.IF / "candidatas/missao_01dez_v3b/d1"


def main():
    assert not SAI.exists()
    med = json.loads((V3B.parent / "medidas.json").read_text()); rows = []
    tit = Image.new("RGB", (1800, 34), "white")
    ImageDraw.Draw(tit).text((4, 4), "D1 — brilho junto das bordas: JP | v3 | v3b (só o acabamento do brilho nas 8 linhas de cada borda; letras idênticas) — 01/12", fill=(0, 0, 0), font=FB)
    rows.append(np.array(tit))
    for rec, _ in M.RECS:
        ims = [M.jp_png("1", rec), np.array(Image.open(V3 / f"{rec}.png").convert("RGBA")), np.array(Image.open(V3B / f"{rec}.png").convert("RGBA"))]
        rows.append(rot(lin([amp(F2.fundo(a, (90, 90, 90)), 2) for a in ims], gap=20), f"{rec} — 2×, fundo cinza: JP | v3 | v3b"))
        rows.append(rot(col([lin([amp(F2.fundo(a, (90, 90, 90))[0:14], 4), amp(F2.fundo(a, (90, 90, 90))[74:88], 4)], gap=20) for a in ims], gap=6),
                        f"{rec} — bordas 4× (linhas 0–13 | 74–87), de cima para baixo: JP | v3 | v3b"))
    t = [f"Envelope do JP (maior alfa por linha entre os 4 letreiros JP): em cima {med['envelope_topo']} · embaixo (da borda para dentro) {med['envelope_base']}"]
    for rec, _ in M.RECS:
        x = med[rec]
        t.append(f"  {rec}: linhas 0–5 JP {x['topo_0a7']['JP'][:6]} v3 {x['topo_0a7']['v3'][:6]} v3b {x['topo_0a7']['v3b'][:6]} · linhas 82–87 JP {x['base_80a87']['JP'][2:]} v3 {x['base_80a87']['v3'][2:]} v3b {x['base_80a87']['v3b'][2:]} · {x['px_alterados']} px de brilho alterados")
    im = Image.new("RGB", (1800, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(SAI); SAI.chmod(0o444); print(SAI)


if __name__ == "__main__":
    main()
