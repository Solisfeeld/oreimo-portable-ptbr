#!/usr/bin/env python3
"""Acabamento do contorno amarelo (01/12, pedido do Mike) — balões do D2, sobre a candidata MAIS RECENTE de cada um (ultimas_d2_01dez).
Defeito comprovado: no contorno ORIGINAL intacto (pixels coloridos do contorno e seu antisserrilhado no JP, croma ≥ 12, onde a saída do tukkomi
sem P8 = JP e fora do lettering PT), o PT não tem os valores do JP — a requantização P8 da imagem inteira (com os verdes do anel do texto na
paleta) puxou as cores do contorno para entradas vizinhas (desvios de 1 a > 24 níveis) → irregularidade de cor/opacidade ao longo do contorno.
Correção: esses pixels recebem os valores RGBA EXATOS do JP. Miolo, degradê, lettering, anel do texto e correções anteriores intactos.
Paleta P8: se passar de 256 cores, fundem-se cores NÃO protegidas (contorno restaurado protegido), sem acúmulo de erro — cada
cor original é representada pela mantida mais próxima, desvio medido da original (rascunhos _RASCUNHO_fusao_encadeada: 5 níveis;
_RASCUNHO_sem_reencaminhar: 130). Uso: build/venv/bin/python acabamento_contorno_01dez.py [NOME ...]  (sem nomes: os 90)
Saída: candidatas/d2/contorno_jp_01dez/<NOME>_contorno_01dez.png (0444; recusa sobrescrever) + medidas.tsv"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ultimas_d2_01dez as U  # noqa: E402
import faixa_branca_baloes_01dez as K  # noqa: E402
import fundo_bordas_baloes_01dez as F  # noqa: E402

OUT = U.C / "contorno_jp_01dez"


def banda(n, jp, inter):
    texto, _ = F.area_texto(n)
    cr = jp[..., :3].max(-1) - jp[..., :3].min(-1)
    return (cr >= 12) & (jp[..., 3] > 0) & (inter == jp).all(-1) & ~texto


def reduzir(o, protegido):
    """Paleta P8 sem acúmulo de erro: cada cor original é representada pela cor MANTIDA mais próxima; a cada passo descarta-se a cor não protegida
    cuja remoção menos aumenta o maior desvio (cor original → cor final), desempate pelo nº de pixels. O desvio é sempre medido da cor ORIGINAL
    à final (rascunhos _RASCUNHO_fusao_encadeada e _RASCUNHO_sem_reencaminhar). Protegido: contorno restaurado."""
    flat = o.reshape(-1, 4); cores, inv, cnt = np.unique(flat, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
    ci = cores.astype(int); n = len(cores); D = np.abs(ci[:, None, :] - ci[None, :, :]).max(-1)
    prot = np.zeros(n, bool); prot[np.unique(inv[protegido.ravel()])] = True
    manter = np.ones(n, bool); rep = np.arange(n)
    while manter.sum() > 256:
        best = None
        for i in np.where(manter & ~prot)[0]:
            grupo = np.where(rep == i)[0]; outros = np.where(manter)[0]; outros = outros[outros != i]
            novo_rep = outros[D[np.ix_(grupo, outros)].argmin(1)]; custo = int(D[grupo, novo_rep].max())
            key = (custo, int(cnt[grupo].sum()))
            if best is None or key < best[0]:
                best = (key, i, grupo, novo_rep)
        _, i, grupo, novo_rep = best; manter[i] = False; rep[grupo] = novo_rep
    maxd = int(D[np.arange(n), rep].max()); nm = int((~manter).sum())
    return cores[rep[inv]].reshape(o.shape), maxd, nm


def corrigir(n, p):
    a = np.array(Image.open(p).convert("RGBA")).astype(int)
    jp = np.array(Image.open(U.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA")).astype(int)
    inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int)
    b = banda(n, jp, inter); o = a.copy(); m = b & (a != jp).any(-1); o[m] = jp[m]
    maxd = nm = 0
    if len(np.unique(o.reshape(-1, 4), axis=0)) > 256:
        o, maxd, nm = reduzir(o, b)                                             # protege o contorno restaurado (rascunho _RASCUNHO_protege_anel: 14 níveis)
    assert (o[b] == jp[b]).all()
    return a, o, m, maxd, nm


def main():
    OUT.mkdir(exist_ok=True); u = U.ultimas(); nomes = sys.argv[1:] or sorted(u)
    med = OUT / "medidas.tsv"; linhas = [] if med.exists() else ["balão\tbase\torigem\trestaurados\tfusoes\tfusao_max\tpx_fusao\tcores"]
    for n in nomes:
        p, orig = u[n]; a, o, m, maxd, nm = corrigir(n, p)
        dst = OUT / f"{n}_contorno_01dez.png"; assert not dst.exists(), dst
        Image.fromarray(o.astype(np.uint8), "RGBA").save(dst); dst.chmod(0o444)
        fus = int(((o != a).any(-1) & ~m).sum()); cores = len(np.unique(o.reshape(-1, 4), axis=0))
        linhas.append("\t".join(map(str, [n, p, orig, int(m.sum()), nm, maxd, fus, cores]))); print(n, int(m.sum()), nm, maxd, fus, cores)
    with med.open("a", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")


if __name__ == "__main__":
    main()
