#!/usr/bin/env python3
"""Conferência do LOTE FINAL do 'Pegou!' (30/11; matriz aprovada pelo Mike: polida + "e" +1 px + miolo do "u" + olho do "e" + topo simétrico).
Para cada textura (final = LOTE/u_miolo/e_olho/simetrico/final), comparando com o APROVADO do manifesto 22NOV_k:
(a) arte externa: nenhum pixel alterado fora da zona do lettering (letra/forma antiga ∪ nova, dilatada 5 px — alcance da sombra);
(b) bordas: nenhum pixel alterado nas colunas 0–3 / 124–127 ou linhas 124–127 sem letra/forma nova a ≤ 4 px (sombra que volta pela borda);
(c) faixa: fração do preenchimento acrescentada pela paleta (final − pré-paleta) ≤ 0,10; resíduo do fundo na borda coberta (médio ≤ 6);
(d) alfa: alterado só dentro da zona; (e) paleta ≤ 256 cores; (f) geometria: máscara da letra (cl ≥ 0,5) idêntica em todas as texturas do disco e
entre os discos (transladada); (g) PNG → GIM (formato JP) → PNG sem diferença (ciclo_gim_d{1,2}.json).
Uso: lote_final_conferencia_30nov.py LOTE_DIR → LOTE_DIR/conferencia_final.json"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); LP = ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_polida_30nov"


def main():
    L = Path(sys.argv[1]); FIN = L / "u_miolo/e_olho/simetrico/final"; out = {}; falhas = []; ref = {}
    gim = {}
    for d in ("1", "2"): gim.update(json.loads((FIN / f"ciclo_gim_d{d}.json").read_text()))
    for d in ("1", "2"):
        for p in sorted((FIN / f"D{d}").glob("CUT_ORN*.png")):
            k = int(p.stem.replace("CUT_ORN", "")); ap_abs, _ = Q.aprovado(d, k)
            a = np.array(Image.open(ap_abs).convert("RGBA")).astype(int); f = np.array(Image.open(p).convert("RGBA")).astype(int)
            pq = np.array(Image.open(L / f"camadas_d{d}/pre_quant_{k}.png").convert("RGBA")).astype(int)
            zn = np.load(L / f"camadas_d{d}/camadas_polidas_{k}.npz"); zo = np.load(LP / f"camadas_d{d}/camadas_polidas_{k}.npz")
            cl, cf = zn["letra"], zn["forma"]
            zona = ndi.binary_dilation((zn["forma"] > 0.005) | (zn["letra"] > 0.005) | (zo["forma"] > 0.005) | (zo["letra"] > 0.005), iterations=5)
            mud = (a != f).any(-1); dal = a[..., 3] != f[..., 3]
            perto = ndi.binary_dilation((cf > 0.005) | (cl > 0.005), iterations=4)
            borda = np.zeros(mud.shape, bool); borda[:, :4] = borda[:, 124:] = True; borda[124:, :] = True
            F, B, W, R, fill = Q.regioes(a, cl, cf, zn["plano"])
            t = Q.fracao(Q.pm(f), fill)[0]; tq = Q.fracao(Q.pm(pq), fill)[0]; r = Q.fracao(Q.pm(f), fill)[1]
            cob = (cl > 0.005) & (cl < 0.99) & (cf >= 0.99)
            M = cl >= 0.5; ys, xs = np.where(M); Mn = np.roll(np.roll(M, -ys.min(), 0), -xs.min(), 1)[:60, :128]
            ref.setdefault("geo", Mn); geo = bool((Mn == ref["geo"]).all())
            g = gim[f"D{d} CUT_ORN{k:02d}.gim"]
            rr = dict(aprovado=str(ap_abs), final=str(p), px_mudados=int(mud.sum()), fora_da_zona=int((mud & ~zona).sum()),
                      borda_sem_letra=int((mud & borda & ~perto).sum()), alfa_fora_da_zona=int((dal & ~zona).sum()),
                      paleta_excesso_faixa=round(float((t - tq)[B].max()), 2) if B.any() else 0.0,
                      residuo_borda_medio=round(float(r[cob].mean()), 1) if cob.any() else 0.0, cores=int(len(np.unique(f.reshape(-1, 4), axis=0))),
                      geometria_igual=geo, gim_ok=g["ok"], gim_ciclo=g["ciclo_px_visiveis"])
            prob = [n for n, c in (("arte externa", rr["fora_da_zona"]), ("borda", rr["borda_sem_letra"]), ("alfa", rr["alfa_fora_da_zona"]),
                                   ("faixa", rr["paleta_excesso_faixa"] > 0.10), ("resíduo", rr["residuo_borda_medio"] > 6), ("paleta", rr["cores"] > 256),
                                   ("geometria", not geo), ("gim", not g["ok"])) if c]
            rr["problemas"] = prob
            if prob: falhas.append((d, k, prob))
            # chaves usadas pela folha de contato
            rr.update(aprovado_abs=str(ap_abs), polida=str(p))
            out[f"D{d} CUT_ORN{k:02d}"] = rr
    j = L / "conferencia_final.json"; assert not j.exists(); j.write_text(json.dumps(out, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(len(out), "texturas; com problema:", len(falhas)); [print(f) for f in falhas]
    for c in ("px_mudados", "fora_da_zona", "borda_sem_letra", "alfa_fora_da_zona", "paleta_excesso_faixa", "residuo_borda_medio", "cores"):
        v = [x[c] for x in out.values()]; print(f"  {c}: mín {min(v)} máx {max(v)}")


if __name__ == "__main__":
    main()
