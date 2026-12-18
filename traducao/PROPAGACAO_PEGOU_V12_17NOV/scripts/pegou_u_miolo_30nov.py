#!/usr/bin/env python3
"""(ponta: cor escolhida só entre as cores NEUTRAS da paleta — no D1 40 a mais próxima era rosa (168,112,122); montagem com esse
defeito em u_miolo/_ponta_cor_errada_D1_40/.)
(ponta suave: o pixel mais baixo da linha de sombra recebe metade sombra + metade branco do contorno, como a ponta do "Γ" do GET!
— 142 → 163/184; a 1ª montagem, com a ponta seca, está em u_miolo/_sem_ponta_suave/.)
Retoque do miolo do 'u' (30/11, pedido do Mike), sobre a versão 'e' +1 px (e_largo_30nov), SEM mudar a geometria.
No vão do 'u' (3 px), as colunas de contorno das duas hastes não se fecham na coluna central: cobertura do contorno 0,75 → mistura de branco
com o fundo (acinzentado/rosado/translúcido) = o "branco embaçado". Essa coluna — e só ela, nas linhas em que as duas vizinhas são contorno
cheio — recebe o tom de SOMBRA do GET! JP da mesma textura (canto do "Γ" do 'e' do GET!: D2 cinza opaco, D1 preto translúcido), como os
miolos estreitos do GET!. O contorno branco legítimo das hastes (colunas vizinhas), a letra, a faixa e o resto da imagem ficam byte a byte.
Uso: pegou_u_miolo_30nov.py DIR_BASE DISCO K[,K…] → DIR_BASE/u_miolo/final/D{n}/CUT_ORNk.png (0444) + medidas."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402
import pegou_perninha_gama_30nov as G  # noqa: E402


def main():
    B, d, ks = Path(sys.argv[1]), sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
    out = B / "u_miolo" / "final" / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        base = np.array(Image.open(B / "final" / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
        z = np.load(B / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); cl, cf = z["letra"], z["forma"]
        M = cl >= 0.5; xs = np.where(M.any(0))[0]; grupos = []; ini = ant = xs[0]
        for x in xs[1:]:
            if x - ant > 1: grupos.append((ini, ant)); ini = x
            ant = x
        grupos.append((ini, ant)); u0, u1 = grupos[4]                       # P, e, g, o, u, !
        sub = M[:, u0:u1 + 1]; ys = np.where(sub.any(1))[0]; ymid = (ys.min() + ys.max()) // 2
        lin = np.where(M[ymid, u0:u1 + 1])[0] + u0
        gap = [x for x in range(lin.min(), lin.max() + 1) if not M[ymid, x]]   # colunas do vão (linha do meio)
        alvo = np.zeros(cl.shape, bool)
        for x in gap:
            for y in range(ys.min(), ys.max() + 1):
                if cl[y, x] <= 0.005 and 0.5 < cf[y, x] < 0.95 and cf[y, x - 1] >= 0.99 and cf[y, x + 1] >= 0.99:
                    alvo[y, x] = True
        yg, xg, _, J = G.canto_get(d, k); tom = J[yg, xg]
        ys_a, xs_a = np.where(alvo); ponta = np.zeros(cl.shape, bool)
        for x in set(xs_a.tolist()): ponta[ys_a[xs_a == x].max(), x] = True
        branco = np.median(base[(cl <= 0.001) & (cf >= 0.999)][:, :4], 0)
        meio_pm = 0.5 * Q.pm(tom[None].astype(float)) + 0.5 * Q.pm(branco[None].astype(float)); a_ = meio_pm[0, 3]
        tom_ponta = np.concatenate([meio_pm[0, :3] * 255 / max(a_, 1e-6), [a_]]).round().astype(int)
        fixas = np.unique(base[~alvo].reshape(-1, 4), axis=0); vagas = 256 - len(fixas); pal = fixas.astype(float)
        extra = [tom, tom_ponta][:max(vagas, 0)]
        if extra: pal = np.vstack([pal, np.array(extra).astype(float)])
        pal = np.unique(pal, axis=0).astype(int)
        perto = lambda c: pal[int(np.sqrt(((Q.pm(np.asarray(c)[None].astype(float)) - Q.pm(pal)) ** 2).sum(-1)).argmin())]
        def perto_neutro(c):                      # ponta: só cores da paleta com o mesmo matiz (diferença entre canais ≤ 20 a mais que o alvo)
            c = np.asarray(c).astype(float); croma_c = c[:3].max() - c[:3].min()
            cand = pal[(pal[:, :3].max(1) - pal[:, :3].min(1)) <= croma_c + 20]
            if not len(cand): return perto(tom)
            dd = np.sqrt(((Q.pm(c[None]) - Q.pm(cand.astype(float))) ** 2).sum(-1)); j = int(dd.argmin())
            return cand[j] if dd[j] <= 40 else perto(tom)
        nova = base.copy(); nova[alvo & ~ponta] = perto(tom); nova[ponta] = perto_neutro(tom_ponta); i = 0; pal = np.array([perto(tom)])
        mud = (nova != base).any(-1); assert not (mud & ~alvo).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        yy, xx = np.where(alvo)
        med[k] = dict(colunas_u=[int(u0), int(u1)], vao=[int(g) for g in gap], px_retocados=int(alvo.sum()), linhas=[int(yy.min()), int(yy.max())] if len(yy) else None,
                      coluna=sorted(set(int(v) for v in xx)), tom_sombra_get=tom.tolist(), tom_usado=pal[i].tolist(), tom_ponta=tom_ponta.tolist(), tom_ponta_usado=nova[ponta][0].tolist() if ponta.any() else None,
                      cor_antes=base[alvo][0].tolist() if alvo.any() else None, px_mudados=int(mud.sum()), fora=0)
        print(k, json.dumps(med[k], ensure_ascii=False))
    j = B / "u_miolo" / "final" / f"medidas_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
