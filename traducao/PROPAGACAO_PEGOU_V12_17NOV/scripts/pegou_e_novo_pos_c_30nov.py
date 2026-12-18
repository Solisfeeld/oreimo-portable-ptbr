#!/usr/bin/env python3
"""(versão _c: igual à _b, mas o miolo é MISTURADO pela cobertura do contorno — branco × cf + sombra do GET! × (1 − cf) — para manter o
antisserrilhado do branco; a _b pintava os pixels inteiros e virava duas barras cinza de 2 px. Saída em DIR_E/final_c/.)
(versão _b: o miolo dos espaços internos do novo "e" — olho e bolso, pixels que o contorno não cobre — recebe o tom de SOMBRA do GET! JP da
mesma textura (canto do "Γ", como na perninha em Γ): no LOLICON o miolo do bolso mostrava o raio vermelho da arte dos Records; no GET! é
sombra cinza (D2) / preta translúcida (D1). Saída em DIR_E/final_b/.)
Novo "e" (30/11): imagem final = POLIDA do lote (final_b) com SÓ os pixels que o novo "e" muda trocados.
Região trocada = pixels em que a composição do novo "e" (pré-paleta) difere da composição da polida (pré-paleta do lote) — letra, faixa,
contorno e sombra do "e"; o resto fica byte a byte. Confere: letra/forma só mudam nas colunas do "e"; P, g, o, u, ! idênticos; nenhum
preenchimento fora da máscara nova (fração ≤ f(cl)); paleta da textura + vagas (maior erro primeiro).
Uso: pegou_e_novo_pos_30nov.py DIR_E DIR_LOTE DISCO K[,K…] → DIR_E/final/D{n}/CUT_ORNk.png (0444) + medidas."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402
import pegou_perninha_gama_30nov as G  # noqa: E402
from scipy import ndimage as ndi


def main():
    E, LOTE, d, ks = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], [int(v) for v in sys.argv[4].split(",")]
    out = E / "final_c" / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        base = np.array(Image.open(LOTE / "final_b" / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
        pqn = np.array(Image.open(E / f"camadas_d{d}" / f"pre_quant_{k}.png").convert("RGBA")).astype(int)
        pqo = np.array(Image.open(LOTE / f"camadas_d{d}" / f"pre_quant_{k}.png").convert("RGBA")).astype(int)
        zn = np.load(E / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); zo = np.load(LOTE / f"camadas_d{d}" / f"camadas_polidas_{k}.npz")
        dcl = np.abs(zn["letra"] - zo["letra"]) > 1e-6; dcf = np.abs(zn["forma"] - zo["forma"]) > 1e-6
        xs = np.where((dcl | dcf).any(0))[0]; col0, col1 = int(xs.min()), int(xs.max())
        cln, cfn = zn["letra"], zn["forma"]
        # miolos dos espaços internos do "e": componentes de (forma < 0,99) totalmente dentro das colunas do "e" e pequenos
        lab, n = ndi.label(cfn < 0.99); miolo = np.zeros(cln.shape, bool)
        for i in range(1, n + 1):
            m_ = lab == i; ys_, xs_ = np.where(m_)
            if m_.sum() <= 20 and xs_.min() > col0 and xs_.max() < col1 and ys_.min() > 0: miolo |= m_
        yg, xg, _, J = G.canto_get(d, k); tom = J[yg, xg]
        branco = np.median(pqo[(cfn >= 0.999) & (cln <= 0.001) & (zo["forma"] >= 0.999) & (zo["letra"] <= 0.001)][:, :4], 0)   # branco do contorno
        cfm = cfn[miolo][:, None]
        mix_pm = cfm * Q.pm(branco[None].astype(float)) + (1 - cfm) * Q.pm(tom[None].astype(float))   # pré-multiplicado
        a_ = mix_pm[:, 3:4]; rgb = np.where(a_ > 0, mix_pm[:, :3] * 255 / np.maximum(a_, 1e-6), 0)
        pqn = pqn.copy(); pqn[miolo] = np.concatenate([rgb, a_], 1).round().astype(int)
        R = (np.abs(Q.pm(pqn) - Q.pm(pqo)).max(-1) > 0.5)
        ysR, xsR = np.where(R)
        fixas = np.unique(base[~R].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        tgt = pqn[R].astype(float); PA = Q.pm(tgt); pal = fixas.astype(float)
        dist = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).min(1); extras = []
        for _ in range(max(vagas, 0)):
            i = int(np.argmax(dist))
            if dist[i] < 1: break
            extras.append(tgt[i]); dist = np.minimum(dist, np.sqrt(((PA - Q.pm(tgt[i][None])) ** 2).sum(-1)))
        pal = np.unique(np.vstack([pal, np.array(extras)]) if extras else pal, axis=0).astype(int)
        idx = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).argmin(1)
        nova = base.copy(); nova[R] = pal[idx]; err = np.abs(Q.pm(nova[R]) - PA).max(-1)
        mud = (nova != base).any(-1)
        assert not (mud & ~R).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        cl = zn["letra"]
        med[k] = dict(miolo_px=int(miolo.sum()), tom_sombra_get=tom.tolist(), colunas_letra_forma_alteradas=[col0, col1], px_regiao=int(R.sum()),
                      caixa_regiao=[int(ysR.min()), int(ysR.max()), int(xsR.min()), int(xsR.max())] if R.any() else None,
                      px_mudados=int(mud.sum()), px_mudados_fora_da_regiao=0, vagas=int(vagas), erro_paleta_max=round(float(err.max()), 1),
                      px_letra_antiga=int((zo["letra"] >= 0.5).sum()), px_letra_nova=int((cl >= 0.5).sum()))
        print(k, json.dumps(med[k], ensure_ascii=False))
    j = E / "final_c" / f"medidas_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
