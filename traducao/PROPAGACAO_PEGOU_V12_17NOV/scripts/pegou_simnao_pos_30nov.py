#!/usr/bin/env python3
"""CUT_ORN100/101 (D2, 30/11): montagem do cut-in com o 'Pegou!' FINAL sobre o ícone APROVADO (SIM V4 / NÃO F) — mesma lógica do lote final
(pegou_e_largo_pos_lote_30nov.py), com a 'imagem aprovada' = o próprio ícone aprovado (o cut-in JP é o ícone 1:1 + o lettering):
troca SÓ os pixels em que a composição do 'Pegou!' (pré-paleta do gerador, camadas idênticas às do lote) difere do ícone > 3 níveis; o resto do
ícone fica byte a byte; paleta = cores do ícone fora da região + vagas (maior erro primeiro). Depois seguem os retoques aprovados do lote
(pegou_u_miolo_30nov, pegou_e_olho_30nov, pegou_e_olho_simetrico_30nov). --reserva-get: reserva na paleta o tom de sombra do GET! e o meio-tom
(sem isso, com a paleta cheia pelo ícone, os retoques caem num tom esverdeado). --tolerancia-icone=T: na cópia do ícone DENTRO do cut-in, cores
praticamente iguais (≤ T níveis) unificadas para liberar cores para o degradê do 'Pegou!' (sem isso, faixas visíveis no degradê); o ícone avulso não muda. Uso: pegou_simnao_pos_30nov.py DIR K=ICONE [K=ICONE …] [--reserva-get]"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402
import pegou_perninha_gama_30nov as G  # noqa: E402
from pegou_e_olho_30nov import mistura  # noqa: E402

RESERVA = '--reserva-get' in sys.argv
TOL = next((float(a.split('=')[1]) for a in sys.argv if a.startswith('--tolerancia-icone=')), 0.0)


def main():
    E = Path(sys.argv[1]); out = E / "final" / "D2"; out.mkdir(parents=True, exist_ok=True); med = {}
    for arg in [a for a in sys.argv[2:] if not a.startswith('--')]:
        k, ic = arg.split("=", 1); k = int(k)
        base = np.array(Image.open(ic).convert("RGBA")).astype(int)
        pqn = np.array(Image.open(E / "camadas_d2" / f"pre_quant_{k}.png").convert("RGBA")).astype(int)
        R = np.abs(Q.pm(pqn) - Q.pm(base)).max(-1) > 3.0
        if TOL > 0:                                   # SÓ na cópia do ícone dentro do cut-in: cores praticamente iguais (≤ TOL níveis, pré-mult.) unificadas
            cores, inv, cnt = np.unique(base[~R].reshape(-1, 4), axis=0, return_inverse=True, return_counts=True)
            reps = []; mapa = np.zeros(len(cores), int)
            for i in np.argsort(-cnt):
                c = Q.pm(cores[i][None].astype(float))[0]
                if reps:
                    dd = np.abs(Q.pm(cores[[r for r in reps]].astype(float)) - c).max(-1); j = int(dd.argmin())
                    if dd[j] <= TOL: mapa[i] = reps[j]; continue
                reps.append(i); mapa[i] = i
            ic_novo = base.copy(); ic_novo[~R] = cores[mapa[inv.ravel()]]
            dif_icone = float(np.abs(Q.pm(ic_novo) - Q.pm(base)).max()); px_icone = int((ic_novo != base).any(-1).sum()); base = ic_novo
        else:
            dif_icone, px_icone = 0.0, 0
        fixas = np.unique(base[~R].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        tgt = pqn[R].astype(float); PA = Q.pm(tgt); pal = fixas.astype(float)
        extras = []
        if RESERVA:                                   # tons do GET! usados pelos retoques aprovados (miolo do 'u', olho do 'e'): reservados na paleta
            yg, xg, _, J = G.canto_get("2", k); tom = J[yg, xg].astype(float)
            Wc = np.median(pqn[(np.load(E / "camadas_d2" / f"camadas_polidas_{k}.npz")["forma"] >= 0.999) & (np.load(E / "camadas_d2" / f"camadas_polidas_{k}.npz")["letra"] <= 0.001)], 0)
            meio = mistura(tom, Wc, 0.5)
            for c in (tom, meio):
                if vagas - len(extras) > 0: extras.append(np.asarray(c, float))
            pal = np.vstack([pal] + [e[None] for e in extras])
        dist = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).min(1)
        for _ in range(max(vagas - len(extras), 0)):
            i = int(np.argmax(dist))
            if dist[i] < 1: break
            extras.append(tgt[i]); dist = np.minimum(dist, np.sqrt(((PA - Q.pm(tgt[i][None])) ** 2).sum(-1)))
        pal = np.unique(np.vstack([pal, np.array(extras)]) if extras else pal, axis=0).round().astype(int)
        idx = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).argmin(1)
        nova = base.copy(); nova[R] = pal[idx]; err = np.abs(Q.pm(nova[R]) - PA).max(-1)
        mud = (nova != base).any(-1)
        assert not (mud & ~R).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        ys, xs = np.where(R)
        med[k] = dict(icone=ic, px_regiao=int(R.sum()), caixa_regiao=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())],
                      px_mudados=int(mud.sum()), icone_tolerancia=TOL, icone_px_unificados=px_icone, icone_dif_max_niveis=round(dif_icone, 2), vagas=int(vagas), erro_paleta_max=round(float(err.max()), 1),
                      cores=int(len(np.unique(nova.reshape(-1, 4), axis=0))))
        print(k, json.dumps(med[k], ensure_ascii=False))
    j = E / "final" / "medidas_d2.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
