#!/usr/bin/env python3
"""Limpeza do miolo SUPERIOR (olho) do 'e' (30/11, pedido do Mike), mesmo princípio do miolo do 'u' (pegou_u_miolo_30nov), sobre a candidata
e_largo_30nov/u_miolo, SEM mudar a geometria. No olho do 'e' (+1 px), os contornos brancos não se fecham no centro: um miolo de cobertura parcial
do contorno (0,44–0,84) mistura branco com o fundo = branco embaçado. Pixels do miolo (letra 0, contorno < 0,95, componente fechado dentro do olho):
contorno ≤ 0,8 → tom de SOMBRA do GET! JP da mesma textura; 0,8–0,95 → metade sombra + metade branco (antisserrilhado da borda). Tons só entre
cores NEUTRAS da paleta (sem rosado); contorno branco cheio ao redor, letra, faixa, abertura inferior, 'u' e demais letras byte a byte.
Uso: pegou_e_olho_30nov.py DIR_GEOM DIR_BASE DISCO K[,K…] → DIR_BASE/e_olho/final/D{n}/CUT_ORNk.png (0444) + medidas."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402
import pegou_perninha_gama_30nov as G  # noqa: E402


def mistura(c1, c2, t):
    pm = (1 - t) * Q.pm(np.asarray(c1)[None].astype(float)) + t * Q.pm(np.asarray(c2)[None].astype(float)); a_ = pm[0, 3]
    return np.concatenate([pm[0, :3] * 255 / max(a_, 1e-6), [a_]]).round().astype(int)


def main():
    GEO, B, d, ks = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], [int(v) for v in sys.argv[4].split(",")]
    out = B / "e_olho" / "final" / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        base = np.array(Image.open(B / "final" / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
        z = np.load(GEO / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); cl, cf = z["letra"], z["forma"]
        M = cl >= 0.5; xs = np.where(M.any(0))[0]; grupos = []; ini = ant = xs[0]
        for x in xs[1:]:
            if x - ant > 1: grupos.append((ini, ant)); ini = x
            ant = x
        grupos.append((ini, ant)); e0, e1 = grupos[1]                        # P, e, g, o, u, !
        ys = np.where(M[:, e0:e1 + 1].any(1))[0]; ymeio = (ys.min() + ys.max()) // 2
        # olho = furo da letra (fill_holes) acima da barra; miolo = pixels do olho com contorno < 0,95 e letra 0
        letra_e = np.zeros_like(M); letra_e[:, e0:e1 + 1] = M[:, e0:e1 + 1]
        furos = ndi.binary_fill_holes(letra_e) & ~letra_e; lf, nf = ndi.label(furos)
        olho = None
        for i in range(1, nf + 1):
            yy = np.where(lf == i)[0]
            if yy.max() < ymeio and (olho is None or yy.min() < olho[1]): olho = (i, yy.min())
        assert olho is not None, "olho do 'e' não encontrado"
        zona = ndi.binary_dilation(lf == olho[0], iterations=1)
        alvo = zona & (cl <= 0.005) & (cf < 0.95)
        nucleo = alvo & (cf <= 0.8); borda = alvo & ~nucleo
        yg, xg, _, J = G.canto_get(d, k); tom = J[yg, xg]
        branco = np.median(base[(cl <= 0.001) & (cf >= 0.999)][:, :4], 0)
        meio = mistura(tom, branco, 0.5)
        fixas = np.unique(base[~alvo].reshape(-1, 4), axis=0); vagas = 256 - len(fixas); pal = fixas.astype(float)
        extra = [tom, meio][:max(vagas, 0)]
        if extra: pal = np.vstack([pal, np.array(extra).astype(float)])
        pal = np.unique(pal, axis=0).astype(int)
        perto = lambda c: pal[int(np.sqrt(((Q.pm(np.asarray(c)[None].astype(float)) - Q.pm(pal)) ** 2).sum(-1)).argmin())]

        def perto_neutro(c):
            c = np.asarray(c).astype(float); croma_c = c[:3].max() - c[:3].min()
            cand = pal[(pal[:, :3].max(1) - pal[:, :3].min(1)) <= croma_c + 20]
            if not len(cand): return perto(tom)
            dd = np.sqrt(((Q.pm(c[None]) - Q.pm(cand.astype(float))) ** 2).sum(-1)); j = int(dd.argmin())
            return cand[j] if dd[j] <= 40 else perto(tom)
        nova = base.copy(); nova[nucleo] = perto_neutro(tom); nova[borda] = perto_neutro(meio)
        mud = (nova != base).any(-1); assert not (mud & ~alvo).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        yy, xx = np.where(alvo)
        med[k] = dict(colunas_e=[int(e0), int(e1)], px_retocados=int(alvo.sum()), nucleo=int(nucleo.sum()), borda=int(borda.sum()),
                      pixels=[[int(a), int(b)] for a, b in zip(yy, xx)], tom_sombra_get=tom.tolist(), tom_usado=nova[nucleo][0].tolist() if nucleo.any() else None,
                      meio=meio.tolist(), meio_usado=nova[borda][0].tolist() if borda.any() else None, cores_antes=[base[a, b].tolist() for a, b in zip(yy, xx)],
                      px_mudados=int(mud.sum()), fora=0)
        print(k, json.dumps({kk: v for kk, v in med[k].items() if kk != "cores_antes"}, ensure_ascii=False))
    j = B / "e_olho" / "final" / f"medidas_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
