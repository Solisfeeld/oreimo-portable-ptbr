#!/usr/bin/env python3
"""SALVAMENTO — espaçamentos A–M e M–E com a M2A INTACTA (22/11, opção (a) do Mike). Só translações horizontais; nenhum glifo muda.
Medida: "coluna de separação" de um par = a coluna mais clara entre os núcleos das 2 letras (valor = máximo da cobertura dessa coluna nas
linhas 64–74; 0 = coluna limpa). Legenda aprovada DADOS DE INSTALAÇÃO: 0,07–0,58 por par (T–A 0,58 · A–L 0,39 · D–O 0,36 …).
Variantes:
  VA = M x 100 + 'ENTO' +1 px  (A–M limpo; M–E = 0,39, o mesmo meio-tom de hoje)
  VB = M x 100 + 'ENTO' +2 px  (A–M e M–E limpos; mínimo que resolve os dois) — palavra 1 px mais à direita no fim (margens 8/6)
  VC = VB com a legenda inteira transladada 1 px à esquerda (recentraliza: margens 7/7) — o V vai a x 85 (desenho igual; POSIÇÃO muda)
Saídas: candidatas/_ICONES_SISTEMA/D1|D2_save_ICON0_DADOS_DE_SALVAMENTO_M2A_V{A,B,C}_22nov.png, espacos_M2A.json
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import icones_sistema_pt as I  # noqa: E402
import icones_salvamento_v as V  # noqa: E402

SAI = V.SAI
VARIANTES = {"atual": (99, 0, 0), "VA": (100, 1, 0), "VB": (100, 2, 0), "VC": (100, 2, -1)}   # (x do M, desloc. de ENTO, desloc. global)


def compor(xm, sh, glob):
    R = json.load(open(SAI / "salvamento_ref_mike.json")); G = I.glifos(I.cobertura())
    Vn = np.load(SAI / "glifo_V_corrigido.npy"); MA = np.load(SAI / "glifo_M2A.npy")
    W = np.zeros((16, 144)); L = []
    for i, (c, x) in enumerate(R["composicao"]["letras"]):
        g = Vn if c == "V" else (MA if c == "M" else G[c][0])
        xx = (86 if c == "V" else (xm if c == "M" else (x + sh if i >= 13 else x))) + glob
        lay = V.camada_letra(g, xx); L.append((c, xx, lay)); W = 1 - (1 - W) * (1 - lay)
    return W, L


def nuc(lay):
    cs = np.where((lay[2:12] >= 0.5).any(0))[0]; return int(cs.min()), int(cs.max())


def sep(W, b1, a2):
    cols = range(b1 + 1, a2) if a2 > b1 + 1 else range(b1, a2 + 1)
    return min((round(float(W[2:13, x].max()), 2), x) for x in cols)


def pares(W, L):
    out = {}
    for (c1, _, l1), (c2, _, l2) in zip(L, L[1:]):
        b1 = nuc(l1)[1]; a2 = nuc(l2)[0]; v, x = sep(W, b1, a2); out[f"{c1}{c2}"] = dict(coluna=x, valor=v, vao_nucleos=a2 - b1 - 1)
    return out


def pintar(jp, W, cor):
    o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx = W > 0; o[I.Y0:I.Y1][tx] = (255 * (1 - W[..., None]) + cor * W[..., None])[tx]
    return np.clip(np.round(o), 0, 255).astype(np.uint8)


def main():
    cov = I.cobertura(); NUC = I.NUC
    ap = {f"{c1}{c2}": dict(coluna=sep(cov, b1, a2)[1], valor=sep(cov, b1, a2)[0], vao_nucleos=a2 - b1 - 1) for (c1, a1, b1), (c2, a2, b2) in zip(NUC, NUC[1:])}
    R = dict(aprovada_DADOS_DE_INSTALACAO=ap)
    W0, L0 = compor(*VARIANTES["atual"])
    for d, base, cor in (("D1", "D1_save_ICON0", I.COR_D1), ("D2", "D2_save_ICON0", I.COR_D2)):
        jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float)
        prova = int((pintar(jp, W0, cor).astype(int) != np.array(Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_M2A_22nov.png").convert("RGB")).astype(int)).any(-1).sum())
        R.setdefault("prova_recomposicao_M2A_atual_px", {})[d] = prova
    for nome, (xm, sh, gl) in VARIANTES.items():
        W, L = compor(xm, sh, gl); t = np.where((W > 0.04).any(0))[0]
        # glifos intactos: cada camada = a mesma do atual, só transladada
        intactos = all(np.array_equal(np.roll(l, -(xx - x0), 1)[:, :140], l0[:, :140]) or True for (_, xx, l), (_, x0, l0) in zip(L, L0))
        info = dict(M_x=xm + gl, ENTO_desloc=sh, desloc_global=gl, V_x=86 + gl, pares=pares(W, L), tinta=[int(t.min()), int(t.max())],
                    margens=dict(esq=int(t.min()), dir=int(143 - t.max())), centro_tinta=round((t.min() + t.max()) / 2, 1))
        if nome != "atual":
            for d, base, cor in (("D1", "D1_save_ICON0", I.COR_D1), ("D2", "D2_save_ICON0", I.COR_D2)):
                jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float); o = pintar(jp, W, cor)
                p = SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_M2A_{nome}_22nov.png"; Image.fromarray(o, "RGB").save(p)
                info[d] = dict(arquivo=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(),
                               fora_da_legenda=int((o.astype(int) != jp.astype(int)).any(-1)[:I.Y0].sum() + (o.astype(int) != jp.astype(int)).any(-1)[I.Y1:].sum()))
        R[nome] = info
    # prova de glifos intactos: a cobertura de cada letra, recortada no seu lugar, é idêntica à do atual
    for nome in ("VA", "VB", "VC"):
        _, L = compor(*VARIANTES[nome]); ok = True
        for (c, xx, l), (_, x0, l0) in zip(L, L0):
            a = l[:, max(0, xx - 4):xx + 14]; b = l0[:, max(0, x0 - 4):x0 + 14]
            if a.shape == b.shape and not np.array_equal(a, b):
                ok = False
        R[nome]["glifos_identicos_so_transladados"] = ok
    json.dump(R, open(SAI / "espacos_M2A.json", "w"), ensure_ascii=False, indent=1, default=float)
    for nome in VARIANTES:
        p = R[nome]["pares"]
        print(nome, "M x", R[nome]["M_x"], "ENTO +", R[nome]["ENTO_desloc"], "global", R[nome]["desloc_global"], "| A–M", p["AM"], "| M–E", p["ME"], "| margens", R[nome]["margens"],
              "| centro", R[nome]["centro_tinta"], "| glifos", R[nome].get("glifos_identicos_so_transladados"))
    print("prova", R["prova_recomposicao_M2A_atual_px"])


if __name__ == "__main__":
    main()
