#!/usr/bin/env python3
"""CG301A — TESTE DE COMPOSIÇÃO de "História alternativa" (e "História Alternativa", como na imagem de referência) com os glifos de partes
autênticas (cg301a_glifos_autenticos.py) e KERNING PAR A PAR pelo par original de mesma geometria (21/11). Só estudo, nada é registrado.
Para cada par: vão entre núcleos de 0 a 4 px → escolhe o que deixa o VÃO EFETIVO (fundo real entre os núcleos, pixel parcial conta 1 − w,
média das linhas em que as duas letras têm núcleo) mais perto do vão efetivo do par original de referência. Tabela em kerning_teste.tsv.
  build/venv/bin/python cg301a_composicao_teste.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

# par PT → (par original de referência, vão efetivo medido no original — cg301a_metricas.py)
REF = {"Hi": ("if", 3.40), "is": ("he", 3.16), "st": ("St", 4.55), "tó": ("to", 3.21), "ór": ("or", 2.97), "ri": ("ro", 5.40),
       "ia": ("no", 3.29), "al": ("if", 3.40), "lt": ("ut", 3.61), "te": ("te", 3.19), "er": ("er", 3.27), "rn": ("ro", 5.40),
       "na": ("no", 3.29), "at": ("ut", 3.61), "ti": ("th", 3.10), "iv": ("if", 3.40), "va": ("ry", 5.68), "Al": ("An", 4.68)}
ESPACO_REF = ("r S", 7.62)
# decisões MANUAIS que substituem a escolha numérica (com motivo)
MANUAL = {"tó": (1, "com 0 px (o mais perto do 'to' original) a ponta da barra do t encosta no ó (1 px de antisserrilhado sobreposto); "
                     "1 px fica ~1 px mais aberto que o original, sem contato")}


def glifos():
    Z = np.load(G.DEST / "glifos_autenticos.npz"); return {chr(int(k[1:])): Z[k] for k in Z.files}


def nucleo(m):
    xs = np.where((m > 0.5).any(0))[0]; return int(xs.min()), int(xs.max())


def efetivo(a, b, vao):
    """a, b colocadas com 'vao' px entre os núcleos → média do fundo real entre os núcleos nas linhas em que as duas têm núcleo"""
    na0, na1 = nucleo(a); nb0, nb1 = nucleo(b); ox = na1 + 1 + vao - nb0; L = max(a.shape[1], ox + b.shape[1]) + 2
    A = np.zeros((26, L)); B = np.zeros((26, L)); A[:, :a.shape[1]] = a; B[:, ox:ox + b.shape[1]] = b; comp = 1 - (1 - A) * (1 - B); ef = []
    for y in range(26):
        ra = np.where(A[y] > 0.5)[0]; lb = np.where(B[y] > 0.5)[0]
        if len(ra) and len(lb):
            xa, xb = ra.max(), lb.min()
            ef.append(float((1 - comp[y, xa + 1:xb]).sum()) if xb > xa + 1 else 0.0)
    contato = int(((A > 0.15) & (B > 0.15)).sum())
    return (round(float(np.mean(np.minimum(ef, 8))), 2) if ef else None), contato


def kerning(g, texto):
    tab = []
    for i in range(1, len(texto)):
        a, b = texto[i - 1], texto[i]
        if " " in (a, b):
            continue
        par = a + b; ref, alvo = REF[par]; op = []
        for v in range(0, 5):
            e, c = efetivo(g[a], g[b], v); op.append((abs(e - alvo), v, e, c))
        _, v, e, c = min(op); motivo = "o vão efetivo mais perto do par de referência"
        if par in MANUAL:
            v, motivo = MANUAL[par]; e, c = efetivo(g[a], g[b], v)
        tab.append(dict(par=par, ref=ref, ref_efetivo=alvo, vao_nucleo=v, efetivo=e, contato_borda=c, opcoes={o[1]: o[2] for o in op}, motivo=motivo))
    return tab


def espaco(g, a, b):
    op = [(abs(efetivo(g[a], g[b], v)[0] - ESPACO_REF[1]), v, efetivo(g[a], g[b], v)[0]) for v in range(3, 10)]
    return min(op)[1:]


def compor(g, texto, x_ini=89):
    tab = {t["par"]: t for t in kerning(g, texto)}; W = np.zeros((26, 560)); pos = []; x = x_ini; fim = None; prev = None; esp = None
    for c in texto:
        if c == " ":
            esp = prev; continue
        n0, n1 = nucleo(g[c])
        if prev is None and esp is None:
            xn = x
        elif esp is not None:
            v, _ = espaco(g, esp, c); xn = fim + 1 + v; esp = None
        else:
            xn = fim + 1 + tab[prev + c]["vao_nucleo"]
        x0 = xn - n0; sl = W[:, x0:x0 + g[c].shape[1]]; W[:, x0:x0 + g[c].shape[1]] = 1 - (1 - sl) * (1 - g[c])
        pos.append((c, xn, xn + n1 - n0)); fim = xn + n1 - n0; prev = c
    return W, pos


def main():
    g = glifos(); out = {}
    for texto in ("História alternativa", "História Alternativa"):
        tab = kerning(g, texto); W, pos = compor(g, texto)
        a_esp = texto[texto.index(" ") - 1]; b_esp = texto[texto.index(" ") + 1]; v_esp, e_esp = espaco(g, a_esp, b_esp)
        out[texto] = dict(pares=tab, espaco=dict(par=a_esp + "␣" + b_esp, vao_nucleo=v_esp, efetivo=e_esp, ref=ESPACO_REF),
                          posicoes=pos, x_inicio=pos[0][1], x_fim=pos[-1][2], largura=pos[-1][2] - pos[0][1] + 1)
        np.save(G.DEST / f"composicao_{'minuscula' if 'alt' in texto else 'maiuscula'}.npy", W)
        print(texto, "x", pos[0][1], "–", pos[-1][2], "largura", pos[-1][2] - pos[0][1] + 1, "| espaço", a_esp + "␣" + b_esp, v_esp, e_esp)
        for t in tab:
            print(f"   {t['par']}: núcleo {t['vao_nucleo']} → efetivo {t['efetivo']} (ref {t['ref']} {t['ref_efetivo']}) · contato de borda {t['contato_borda']} px · opções {t['opcoes']}")
    json.dump(out, open(G.DEST / "kerning_teste.json", "w"), indent=1, ensure_ascii=False)
    with open(G.DEST / "kerning_teste.tsv", "w") as f:
        f.write("texto\tpar\tref_original\tref_efetivo\tvao_nucleo\tefetivo\tcontato_borda_px\n")
        for texto, d in out.items():
            for t in d["pares"]:
                f.write(f"{texto}\t{t['par']}\t{t['ref']}\t{t['ref_efetivo']}\t{t['vao_nucleo']}\t{t['efetivo']}\t{t['contato_borda']}\n")
            f.write(f"{texto}\t{d['espaco']['par']}\t{ESPACO_REF[0]}\t{ESPACO_REF[1]}\t{d['espaco']['vao_nucleo']}\t{d['espaco']['efetivo']}\t—\n")


if __name__ == "__main__":
    main()
