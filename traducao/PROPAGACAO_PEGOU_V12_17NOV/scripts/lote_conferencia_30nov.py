#!/usr/bin/env python3
"""Conferência do LOTE 'Pegou!' polida (30/11), depois de pegou_polida_pos_30nov.py: para cada textura reúne as medidas e confere
(a) nada fora da borda da letra mudou em relação ao aprovado; (b) pixels cheios intactos; (c) faixa sem preenchimento (fração ≤ 0,45);
(d) excesso sobre a regra f(cl) ≤ 0,15; (e) fundo do gerador = fundo do aprovado (dif. máx ≤ 60, só ruído de quantização);
(f) alfa alterado só na borda; (g) PNG → GIM (formato JP) → PNG sem diferença e sem quantização; (h) regiões = as da amostra do disco
(geometria idêntica, transladada). Uso: lote_conferencia_30nov.py LOTE_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo")


def main():
    lote = Path(sys.argv[1]); out = {}; falhas = []
    gim = {}
    for d in ("1", "2"):
        gim.update(json.loads((lote / "final" / f"ciclo_gim_d{d}.json").read_text()))
    ref = {}
    for d in ("1", "2"):
        med = json.loads((lote / "final" / f"medidas_final_d{d}.json").read_text())
        for k, m in med.items():
            k = int(k); ap_abs = ROOT / m["aprovado"]; po = lote / "final" / f"D{d}" / f"CUT_ORN{k:02d}.png"
            a = np.array(Image.open(ap_abs).convert("RGBA")).astype(int); p = np.array(Image.open(po).convert("RGBA")).astype(int)
            z = np.load(lote / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); cl, cf, pl = z["letra"], z["forma"], z["plano"]
            F, B, W, R, fill = Q.regioes(a, cl, cf, pl)
            t = Q.fracao(Q.pm(p), fill)[0]; fcl = np.where(cl < 0.5, np.minimum(cl, 0.38), 0.38 + (cl - 0.5) * 0.62 / 0.5)
            mud = (a != p).any(-1); dal = a[..., 3] != p[..., 3]
            # geometria: R deslocado para a origem da letra deve ser igual em todas as texturas do disco
            ys, xs = np.where(cl >= 0.5); y0, x0 = ys.min(), xs.min(); Rn = np.roll(np.roll(R, -y0, 0), -x0, 1)
            ref.setdefault(d, Rn); geo = bool((Rn == ref[d]).all())
            g = gim[f"D{d} CUT_ORN{k:02d}.gim"]
            r = dict(aprovado=m["aprovado"], aprovado_abs=str(ap_abs), polida=str(po), md5=m["md5"], px_mudados=int(mud.sum()),
                     fora_da_borda=int((mud & ~R).sum()), cheios_alterados=int((mud & (cl >= 0.99) & ~pl).sum()),
                     alfa_alterado=int(dal.sum()), alfa_fora_da_borda=int((dal & ~R).sum()),
                     faixa_max=round(float(t[B].max()), 2) if B.any() else 0.0, excesso_max=round(float((t - fcl)[R & (cl > 0.005)].max()), 2),
                     fundo_dif_max=m["base_igual_ao_aprovado_dif_max"], erro_paleta_max=m["erro_paleta_max"],
                     geometria_igual_a_amostra=geo, gim_ok=g["ok"], gim_ciclo=g["ciclo_px_visiveis"], gim_quantizou=g["quantizou"])
            prob = [n for n, c in (("fora", r["fora_da_borda"]), ("cheios", r["cheios_alterados"]), ("alfa_fora", r["alfa_fora_da_borda"]),
                                   ("faixa", r["faixa_max"] > 0.45), ("excesso", r["excesso_max"] > 0.15), ("fundo", r["fundo_dif_max"] > 60),
                                   ("geometria", not geo), ("gim", not g["ok"])) if c]
            r["problemas"] = prob
            if prob: falhas.append((d, k, prob))
            out[f"D{d} CUT_ORN{k:02d}"] = r
    j = lote / "conferencia_lote.json"; assert not j.exists(), j
    j.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); j.chmod(0o444)
    print(len(out), "texturas; com problema:", len(falhas)); [print(f) for f in falhas]
    for campo in ("px_mudados", "alfa_alterado", "faixa_max", "excesso_max", "fundo_dif_max", "erro_paleta_max"):
        v = [r[campo] for r in out.values()]; print(f"  {campo}: mín {min(v)} máx {max(v)}")


if __name__ == "__main__":
    main()
