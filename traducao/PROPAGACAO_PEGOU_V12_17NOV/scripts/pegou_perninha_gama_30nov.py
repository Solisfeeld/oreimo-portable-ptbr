#!/usr/bin/env python3
"""Perninha do "e" em "Γ" (30/11, 2ª versão, pedido do Mike): a candidata anterior (furo de 1 px) parecia um risco vertical e mostrava o fundo
(vermelho no LOLICON). No GET! JP o "Γ" é a SOMBRA da letra dentro da abertura: braço horizontal sob a barra + perninha à esquerda + ponta
suave — cinza opaco sobre o branco no D2, preto translúcido no D1.
Método (sem compositor; tons tirados DIRETAMENTE do GET! JP da MESMA textura):
* o canto do "Γ" no GET! JP de cada textura é localizado por casamento de padrão perto da posição da amostra (D2 (113,65), D1 (110,64));
* molde (deslocamentos a partir do canto, iguais nos 2 discos): braço (0,0)…(0,4); perninha (1,0), (2,0), (3,0); ponta suave (3,1), (4,1);
* no nosso "e" o canto fica na fenda horizontal, na coluna da fenda vertical do mestre (x0+35, yt+27): cada pixel do molde recebe o RGBA do
  pixel correspondente do GET!; (1,1) e (2,1) recebem o branco do contorno da própria textura (a abertura não escurece); a linha branca sob a
  barra fica intacta (separação do preenchimento);
* só pixels com cobertura da letra 0 (conferido); base = a POLIDA do lote (final_b); cor → paleta da textura (+ vagas, maior erro primeiro).
Uso: pegou_perninha_gama_30nov.py DIR_SAIDA DIR_LOTE DISCO K[,K…] → DIR_SAIDA/final_g/D{n}/CUT_ORNk.png (0444) + medidas."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402

R = Path("/home/mike/Documentos/Oreimo")
JPDIR = {"1": R / "build/imagens/jp", "2": R / "build/imagens/disco2/jp"}
AMOSTRA = {"1": (5, (110, 64)), "2": (146, (113, 65))}
MOLDE = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 0), (2, 0), (3, 0), (3, 1), (4, 1)]
BRANCO = [(1, 1), (2, 1)]


def jp(d, k):
    return np.array(Image.open(JPDIR[d] / f"image_cutin__CUT_ORN{k:02d}.gim.png").convert("RGBA")).astype(int)


def canto_get(d, k):
    ka, (ya, xa) = AMOSTRA[d]; A = jp(d, ka); J = jp(d, k)
    mol = Q.pm(A[ya - 2:ya + 6, xa - 2:xa + 7]); melhor = None
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            y, x = ya + dy, xa + dx
            c = np.abs(Q.pm(J[y - 2:y + 6, x - 2:x + 7]) - mol)[..., 3].mean() + np.abs(Q.pm(J[y - 2:y + 6, x - 2:x + 7]) - mol)[..., :3].mean() * 0.0
            lum = (0.299 * J[y - 2:y + 6, x - 2:x + 7, 0] + 0.587 * J[y - 2:y + 6, x - 2:x + 7, 1] + 0.114 * J[y - 2:y + 6, x - 2:x + 7, 2]) * J[y - 2:y + 6, x - 2:x + 7, 3] / 255
            luma = (0.299 * A[ya - 2:ya + 6, xa - 2:xa + 7, 0] + 0.587 * A[ya - 2:ya + 6, xa - 2:xa + 7, 1] + 0.114 * A[ya - 2:ya + 6, xa - 2:xa + 7, 2]) * A[ya - 2:ya + 6, xa - 2:xa + 7, 3] / 255
            c = float(np.abs(lum - luma).mean()) + c
            if melhor is None or c < melhor[0]: melhor = (c, y, x)
    return melhor[1], melhor[2], round(melhor[0], 1), J


def main():
    S, LOTE, d, ks = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], [int(v) for v in sys.argv[4].split(",")]
    out = S / "final_g" / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        base = np.array(Image.open(LOTE / "final_b" / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
        z = np.load(LOTE / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); cl, cf = z["letra"], z["forma"]
        m = cl >= 0.5; m[:, 30 + int(np.where(m.any(0))[0].min()):] = False
        ys, xs = np.where(m); yt, x0 = int(ys.min()), int(xs.min()); ye, xe = yt + 27, x0 + 35
        yg, xg, custo, J = canto_get(d, k)
        alvo = {}
        for dy, dx in MOLDE: alvo[(ye + dy, xe + dx)] = J[yg + dy, xg + dx]
        # branco do contorno da própria textura: mediana dos pixels de contorno puro (cl = 0, cf = 1) da linha branca sob a barra
        lin = [(ye - 1, x) for x in range(xe, xe + 6)]
        branco = np.median(np.array([base[p] for p in lin]), 0).round().astype(int)
        for dy, dx in BRANCO: alvo[(ye + dy, xe + dx)] = branco
        for (y, x) in alvo: assert cl[y, x] < 0.005, ("pixel com letra", k, y, x)
        mask = np.zeros(cl.shape, bool)
        for p in alvo: mask[p] = True
        fixas = np.unique(base[~mask].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        tgt = np.array([alvo[tuple(p)] for p in np.argwhere(mask)]).astype(float); PA = Q.pm(tgt); pal = fixas.astype(float)
        dist = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).min(1); extras = []
        for _ in range(max(vagas, 0)):
            i = int(np.argmax(dist))
            if dist[i] < 1: break
            extras.append(tgt[i]); dist = np.minimum(dist, np.sqrt(((PA - Q.pm(tgt[i][None])) ** 2).sum(-1)))
        pal = np.unique(np.vstack([pal, np.array(extras)]) if extras else pal, axis=0).astype(int)
        idx = np.sqrt(((PA[:, None] - Q.pm(pal)[None]) ** 2).sum(-1)).argmin(1)
        nova = base.copy(); nova[mask] = pal[idx]
        err = np.abs(Q.pm(nova[mask]) - PA).max(-1); mud = (nova != base).any(-1)
        assert not (mud & ~mask).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        med[k] = dict(canto_get=[yg, xg], custo_casamento=custo, canto_e=[ye, xe], px_molde=int(mask.sum()), px_mudados=int(mud.sum()),
                      erro_paleta_max=round(float(err.max()), 1), tons_get={f"{dy},{dx}": J[yg + dy, xg + dx].tolist() for dy, dx in MOLDE}, branco=branco.tolist())
        print(k, json.dumps({kk: v for kk, v in med[k].items() if kk != "tons_get"}, ensure_ascii=False))
    j = S / "final_g" / f"medidas_gama_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
