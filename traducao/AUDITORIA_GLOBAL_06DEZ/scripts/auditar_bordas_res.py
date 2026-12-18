#!/usr/bin/env python3
"""Auditoria global (só leitura) das texturas PT que diferem do JP: cor RGB dos texels TRANSPARENTES vizinhos da arte.

Para cada GIM com o mesmo caminho interno nos dois arquivos (JP e PT) cujos bytes diferem: decodifica, mede
  - borda: texels alfa 0 vizinhos (4-viz.) de texel visível; luminância média e fração escura (lum < 64)
  - forte: texels alfa 0 ESCUROS vizinhos de texel com alfa >= 128 (onde a filtragem bilinear produz contorno escuro visível)
e marca ESCURECEU quando a fração escura da borda PT supera a do JP em mais de 0,3 e há borda forte escura.
Não grava nenhuma textura.

Uso: auditar_bordas_res.py SAIDA.tsv rotulo JP.DAT PT.DAT [rotulo JP.DAT PT.DAT ...]
"""
import sys
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
from imagens import percorrer  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


def rgba(g):
    with gim2png(g, SimpleNamespace(verbose=False)) as im:
        return np.array(im.convert("RGBA")).astype(int)


def viz(m):
    v = np.zeros_like(m)
    v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]
    return v


def medir(a):
    vis, transp = a[..., 3] > 0, a[..., 3] == 0
    b = transp & viz(vis)
    lum = a[..., :3].mean(-1)
    forte = transp & viz(a[..., 3] >= 128) & (lum < 64)
    n = int(b.sum())
    return n, (float(lum[b].mean()) if n else -1), (float((lum[b] < 64).mean()) if n else -1), int(forte.sum())


def main():
    saida = Path(sys.argv[1])
    args = sys.argv[2:]
    linhas = []
    for i in range(0, len(args), 3):
        rot, fj, fp = args[i:i + 3]
        J = defaultdict(list)
        for k, g in percorrer(Path(fj).read_bytes()):
            J[k].append(g)
        P = defaultdict(list)
        for k, g in percorrer(Path(fp).read_bytes()):
            P[k].append(g)
        for k in sorted(P):
            for n, gp in enumerate(P[k]):
                gj = J.get(k, [None] * (n + 1))[n] if n < len(J.get(k, [])) else None
                if gj is None or gj == gp:
                    continue
                try:
                    A, B = rgba(gj), rgba(gp)
                except Exception as e:  # noqa: BLE001
                    linhas.append([rot, k, n, "ERRO_DECODIFICACAO", repr(e)[:80]] + [""] * 8)
                    continue
                if A.shape != B.shape:
                    linhas.append([rot, k, n, f"{A.shape[1]}x{A.shape[0]}->{B.shape[1]}x{B.shape[0]}"] + [""] * 9)
                    continue
                mj, mp = medir(A), medir(B)
                al = "ESCURECEU" if mp[0] and mp[2] - max(mj[2], 0) > 0.3 and mp[3] > mj[3] else ""
                linhas.append([rot, k, n, f"{A.shape[1]}x{A.shape[0]}", mj[0], round(mj[1]), round(mj[2], 2), mj[3],
                               mp[0], round(mp[1]), round(mp[2], 2), mp[3], al])
        print(rot, "ok", flush=True)
    saida.parent.mkdir(parents=True, exist_ok=True)
    with open(saida, "w", encoding="utf-8") as s:
        s.write("disco\tcaminho\tocorrencia\ttamanho\tjp_n_borda\tjp_lum\tjp_frac_escura\tjp_forte_escura\t"
                "pt_n_borda\tpt_lum\tpt_frac_escura\tpt_forte_escura\talerta\n")
        for l in linhas:
            s.write("\t".join(map(str, l)) + "\n")
    print(saida, len(linhas), "texturas diferentes;", sum(1 for l in linhas if l[-1] == "ESCURECEU"), "ESCURECEU")


if __name__ == "__main__":
    main()
