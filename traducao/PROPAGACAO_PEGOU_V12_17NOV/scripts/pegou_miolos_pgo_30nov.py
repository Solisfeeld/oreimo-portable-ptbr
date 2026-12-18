#!/usr/bin/env python3
"""Limpeza dos miolos internos de P, g e o do 'Pegou!' (30/11, pedido do Mike) — CANDIDATA em amostras; NÃO é o lote; nada integrado.
Mesmo princípio JÁ APROVADO no miolo do 'u' e no olho do 'e' (pegou_e_olho_30nov.py) e mesma lógica do GET! JP: no miolo estreito o GET! não
mostra a arte do fundo nem branco translúcido — mostra o TOM DE SOMBRA (D2 144,143,143 no 'e' do GET!) com degraus de cinza até o branco.
Para cada letra (P, g, o): furo da letra (fill_holes da máscara da letra, só nas colunas da letra) dilatado 1 px ∩ (letra = 0) ∩ (contorno < 0,95):
contorno ≤ 0,8 → tom de sombra do GET! JP da mesma textura (pegou_perninha_gama_30nov.canto_get); 0,8–0,95 → metade sombra + metade branco
(antisserrilhado). Tons só entre cores NEUTRAS da paleta (sem rosado), como no 'e'. Geometria, letra, contorno branco cheio, faixa, posição,
largura, 'e', 'u', '!' e tudo fora desses furos: byte a byte. Aberturas (não fechadas) do 'e' (inferior) e do 'g' (descendente) NÃO são tocadas.
Base = lote final aprovado (…/lote_final_b_30nov/u_miolo/e_olho/simetrico/final). Camadas = lote_final_30nov/camadas_d{n}.
Uso: pegou_miolos_pgo_30nov.py SAIDA DISCO K[,K…] → SAIDA/D{n}/CUT_ORNk.png (0444) + SAIDA/D{n}/mapa_CUT_ORNk.npy + SAIDA/medidas_d{n}.json"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402
import pegou_perninha_gama_30nov as G  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1] / "correcao_cor_29nov"
BASE = RAIZ / "lote_final_b_30nov/u_miolo/e_olho/simetrico/final"; GEO = RAIZ / "lote_final_30nov"
LETRAS = {"P": 0, "g": 2, "o": 3}                                   # grupos de colunas: P, e, g, o, u, !


def mistura(c1, c2, t):
    pm = (1 - t) * Q.pm(np.asarray(c1)[None].astype(float)) + t * Q.pm(np.asarray(c2)[None].astype(float)); a_ = pm[0, 3]
    return np.concatenate([pm[0, :3] * 255 / max(a_, 1e-6), [a_]]).round().astype(int)


def grupos_colunas(M):
    xs = np.where(M.any(0))[0]; g = []; ini = ant = xs[0]
    for x in xs[1:]:
        if x - ant > 1: g.append((ini, ant)); ini = x
        ant = x
    g.append((ini, ant)); assert len(g) == 6, g
    return g


def alvos(cl, cf):
    M = cl >= 0.5; g = grupos_colunas(M); out = {}
    for nome, i in LETRAS.items():
        a, b = g[i]; le = np.zeros_like(M); le[:, a:b + 1] = M[:, a:b + 1]
        furo = ndi.binary_fill_holes(le) & ~le
        assert furo.any(), f"furo de {nome} não encontrado"
        out[nome] = ndi.binary_dilation(furo, iterations=1) & (cl <= 0.005) & (cf < 0.95)
    return out


def main():
    S, d, ks = Path(sys.argv[1]), sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
    out = S / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        base = np.array(Image.open(BASE / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
        z = np.load(GEO / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); cl, cf = z["letra"], z["forma"]
        A = alvos(cl, cf); alvo = np.zeros_like(cl, bool)
        for m in A.values(): alvo |= m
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
        mud = (nova != base).any(-1)
        assert not (mud & ~alvo).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        mp = out / f"mapa_CUT_ORN{k:02d}.npy"; assert not mp.exists(); np.save(mp, mud)
        med[k] = dict(px_mudados=int(mud.sum()), por_letra={n: int((m & mud).sum()) for n, m in A.items()}, nucleo=int(nucleo.sum()), borda=int(borda.sum()),
                      tom_sombra_get=tom.tolist(), tom_usado=nova[nucleo][0].tolist() if nucleo.any() else None, meio=meio.tolist(),
                      meio_usado=nova[borda][0].tolist() if borda.any() else None, cores=int(len(np.unique(nova.reshape(-1, 4), axis=0))), fora_dos_furos=0)
        print(d, k, json.dumps(med[k], ensure_ascii=False))
    j = S / f"medidas_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
