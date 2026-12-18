#!/usr/bin/env python3
"""Conferência técnica PNG → GIM (formato da textura JP) → PNG dos CUT_ORN do 'Pegou!' (30/11), com as MESMAS funções da A3
(sobrepor_manifesto: folhas/_chave/bruto/peek_format/encode_to_gim/gim_rgba). Nada é gravado em ISO; só leitura do RES.DAT JP extraído.
Uso: conferir_gim_pegou_30nov.py SAIDA.json DISCO:PNG [DISCO:PNG …]   (o nome do PNG dá a chave: CUT_ORNk.png → CUT_ORNk.gim)"""
import io, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import sobrepor_manifesto as A3  # noqa: E402


def main():
    saida = Path(sys.argv[1]); itens = [a.split(":", 1) for a in sys.argv[2:]]
    jp_raw = {}
    for d in sorted({d for d, _ in itens}):
        nomes = {Path(p).stem.split("_")[-1] + ".gim" if Path(p).stem.startswith("D") else Path(p).stem + ".gim" for dd, p in itens if dd == d}
        blob = (A3.JP_EXTRAIDO[d] / "RES.DAT").read_bytes(); jp_raw[d] = {}
        for c, b in A3.folhas(blob).items():
            k = A3._chave(c, nomes)
            if k and k not in jp_raw[d]:
                jp_raw[d][k] = A3.bruto(b)
    res = {}; falhas = 0
    for d, p in itens:
        st = Path(p).stem; chave = (st.split("_")[-1] if st.startswith("D") else st) + ".gim"
        b = Path(p).read_bytes(); pt = np.array(Image.open(io.BytesIO(b)).convert("RGBA"))
        fmt = A3.peek_format(jp_raw[d][chave]); j = A3.gim_rgba(jp_raw[d][chave])
        g, aviso = A3.encode_to_gim(b, fmt); dec = A3.gim_rgba(g)
        vis = (pt[..., 3] > 0) | (dec[..., 3] > 0)
        ciclo = int(((dec != pt).any(-1) & vis).sum())
        cores = len(np.unique(pt.reshape(-1, 4), axis=0))
        ok = (not aviso) and ciclo == 0 and j.shape == pt.shape
        falhas += not ok
        res[f"D{d} {chave}"] = dict(png=p, formato_gim_jp=fmt, dim_ok=j.shape == pt.shape, cores=cores, quantizou=aviso or "", ciclo_px_visiveis=ciclo, ok=ok)
    saida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(res)} texturas; falhas {falhas}"); [print(k, v) for k, v in res.items() if not v["ok"]]
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
