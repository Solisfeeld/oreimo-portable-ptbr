#!/usr/bin/env python3
"""G-3, correção pontual final (pedido do Mike de 15/12/2026): remove o pixel da placa no canto superior direito do USAR?
(x 31, linha 29 da célula; logo acima do fim do gancho do "?"), nas células 2 e 3 (as duas variantes de cor) dos dois discos.

- Base = CAND4b de cada disco, byte a byte.
- O pixel passa a transparente (alfa 0). O RGB dele recebe o sangramento E5 B pela mesma fórmula (`g3_cand4_15dez.sangrar_zona`,
  zona = só esse pixel), dentro do limite de 256 cores.
- Todo o resto fica idêntico à CAND4b, inclusive a sombra (o pixel de sombra em x 32, linha 30, que já era fraco, fica como está), os
  vazados, os meios-tons e o USOU!!.
- Folhas JP × EN × v6 vigente × CAND4b × FINAL (1:1, ×10 sem suavização, 2× bilinear; branco, preto, cinza, transparente).

  g3_final_pixel_15dez.py SAIDA
"""
import hashlib
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import g3_cand4_15dez as G  # noqa: E402
from e5_transparencias_07dez import verificar_a3  # noqa: E402

ROOT = G.ROOT
B4 = G.AG / "G3_LETTERING_CAND4b_15DEZ/candidatas"
BASE = {1: (B4 / "d1_os_icon_CAND4b_interrogacao_1px_esq_E5B.png", "bded9d86c773fc3a343649c75d3fe36f"),
        2: (B4 / "d2_os_icon_CAND4b_interrogacao_1px_esq_circuloJP_E5B.png", "52022a81ed64954db64822c2484f1bc2")}
PX = (31, 29)          # (x, linha dentro da célula)


def main():
    sai = Path(sys.argv[1]).resolve()
    for sub in ("texturas_finais", "folhas"):
        (sai / sub).mkdir(parents=True, exist_ok=True)
    for d in (1, 2):
        arq, md5 = BASE[d]
        assert hashlib.md5(arq.read_bytes()).hexdigest() == md5, "CAND4b alterada"
        base = G.rgba(arq)
        B = base.copy(); zona = np.zeros(base.shape[:2], bool)
        for cel in (2, 3):
            y, x = cel * 40 + PX[1], PX[0]
            antes = tuple(int(v) for v in base[y, x])
            assert antes[3] == 255 and (base[y - 1, x - 1:x + 2, 3] < 255).all(), (d, cel, antes)   # pixel de placa, canto
            B[y, x, 3] = 0
            zona[y, x] = True
            print(f"D{d} célula {cel}: pixel (x {x}, linha {y}) {antes} → transparente")
        C = G.sangrar_zona(base, B, zona)
        dif = (C != base).any(-1)
        ok = bool(dif.sum() == 2 and (dif == zona).all())
        _, _, _, a3 = verificar_a3(C, C)
        cores = len(np.unique(C.reshape(-1, 4), axis=0))
        nome = f"d{d}_os_icon_G3_FINAL_ESCOLHER_USAR{'_circuloJP' if d == 2 else ''}_E5B.png"
        b = io.BytesIO(); Image.fromarray(C, "RGBA").save(b, format="PNG"); (sai / "texturas_finais" / nome).write_bytes(b.getvalue())
        dest = sai / "texturas_finais" / nome
        print(f"   {dest.relative_to(ROOT)}\n   md5 {hashlib.md5(dest.read_bytes()).hexdigest()}  sha256 {hashlib.sha256(dest.read_bytes()).hexdigest()}")
        print(f"   só esses 2 pixels mudaram: {ok}; RGB novo dos 2: {[tuple(int(v) for v in C[y, x]) for y, x in zip(*np.where(zona))]}; "
              f"USOU!! = CAND4b: {bool((C[160:] == base[160:]).all())}; cores {cores}; A3 P8 idêntico: {a3}")
        versoes = [("JP", G.rgba(G.REF[d]["JP"])), ("EN", G.rgba(G.REF[d]["EN"])), ("v6 vigente (E5 B)", G.rgba(G.REF[d]["v6"])),
                   ("CAND4b", base), ("FINAL (aprovada)", C)]
        for modo, n in (("1x", "1x_nativa"), ("zoom", "x10_sem_suavizacao"), ("bilinear", "sim2x_bilinear")):
            G.folha(sai / f"folhas/D{d}_FINAL_{n}.png", f"D{d} os_icon — {n.replace('_', ' ')} — JP × EN × v6 × CAND4b × FINAL", versoes, modo)
        Image.fromarray(C, "RGBA").resize((640, 2400), Image.NEAREST).save(sai / f"texturas_finais/d{d}_FINAL_10x_sem_suavizacao.png")


if __name__ == "__main__":
    main()
