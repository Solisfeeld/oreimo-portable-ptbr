#!/usr/bin/env python3
"""FOLHA FINAL (22/11) — os 4 ícones de salvamento/instalação com a VB (M2A x 100, 'ENTO' +2, V x 86). Só leitura.
1×, 4×, A–M–E 24×, círculos 1/2 (JP × candidata, 12×) e conferência: altura, base, glifos comuns, cores, fora da legenda, separações.
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import icones_sistema_pt as I  # noqa: E402
import icones_salvamento_espacos as E  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; C = OUT / "candidatas/_ICONES_SISTEMA"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
COR = {"D1": I.COR_D1, "D2": I.COR_D2}


def cob(a, cor):
    return np.clip(((255 - np.asarray(a, float)) / (255 - cor)).mean(-1), 0, 1)


def main():
    ic = {"D1": dict(sal=C / "D1_save_ICON0_DADOS_DE_SALVAMENTO_M2A_VB_22nov.png", ins=OUT / "candidatas/d1/ICON0.PNG", jps=I.PX / f"{I.JP['D1_save_ICON0']}.png"),
          "D2": dict(sal=C / "D2_save_ICON0_DADOS_DE_SALVAMENTO_M2A_VB_22nov.png", ins=C / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png", jps=I.PX / f"{I.JP['D2_save_ICON0']}.png",
                     jpi=I.PX / f"{I.JP['D2_INSDIR']}.png")}
    ic["D1"]["jpi"] = ic["D1"]["jps"]
    im = {d: {k: Image.open(p).convert("RGB") for k, p in v.items()} for d, v in ic.items()}
    R = json.load(open(C / "espacos_M2A.json")); vb = R["VB"]["pares"]
    linhas = []
    # 1) fora da legenda (logotipo, círculo 1/2, fundo, faixa): idêntico ao JP
    for d in ("D1", "D2"):
        for k, j in (("sal", "jps"), ("ins", "jpi")):
            a, b = np.array(im[d][k]).astype(int), np.array(im[d][j]).astype(int); dif = (a != b).any(-1)
            fora = int(dif[:I.Y0].sum() + dif[I.Y1:].sum()); ys = np.where(dif.any(1))[0]
            linhas.append(f"{d} {'SALVAMENTO' if k == 'sal' else 'INSTALAÇÃO'}: pixels ≠ JP fora da legenda = {fora} (logotipo, círculo com o número, fundo e faixa idênticos); linhas alteradas {ys.min()}–{ys.max()}")
    # 2) altura/base/peso
    for d in ("D1", "D2"):
        for k in ("sal", "ins"):
            w = cob(np.array(im[d][k])[62:77], COR[d]); t = w > 0.04
            linhas.append(f"{d} {'SALVAMENTO' if k == 'sal' else 'INSTALAÇÃO'}: máx. por linha 64 / 65 / 73 / 74 = {[round(float(w[y - 62].max()), 2) for y in (64, 65, 73, 74)]} (74 da INSTALAÇÃO = cedilha) · "
                          f"cobertura média por coluna de tinta {round(float(w.sum() / max(1, t.any(0).sum())), 2)}")
    # 3) glifos comuns (colunas de núcleo) e cores
    Rr = json.load(open(C / "salvamento_ref_mike.json")); G = I.glifos(I.cobertura())
    _, L = E.compor(100, 2, 0); w_sal = cob(np.array(im["D1"]["sal"])[62:78], COR["D1"]); com = []
    for (c, xx, lay) in L:
        if c in "VM":
            continue
        g = G[c][0]; nuc = np.where((g[2:12] >= 0.5).any(0))[0]; n0, n1 = int(nuc.min()), int(nuc.max()); x0 = xx - n0
        com.append(f"{c} {round(float(np.abs(w_sal[:, x0 + n0:x0 + n1 + 1] - g[:, n0:n1 + 1]).max()), 3)}")
    linhas.append("glifos comuns × legenda aprovada (dif. máx. de cobertura nas colunas de núcleo): " + ", ".join(com))
    cores = []
    for d in ("D1", "D2"):
        for k in ("sal", "ins"):
            a = np.array(im[d][k])[62:77].reshape(-1, 3); w = cob(a, COR[d]); cores.append(f"{d} {k} {tuple(int(v) for v in np.median(a[w > 0.97], 0))}")
    linhas.append("cor do texto (mediana dos pixels cheios): " + " · ".join(cores) + " — D1 (4,111,59) · D2 (150,37,46)")
    linhas.append(f"separações VB: A–M {vb['AM']['valor']} (x {vb['AM']['coluna']}) · M–E {vb['ME']['valor']} (x {vb['ME']['coluna']}) · todos os pares: " +
                  ", ".join(f"{k} {v['valor']}" for k, v in vb.items()) + f" · margens {R['VB']['margens']['esq']}/{R['VB']['margens']['dir']}")
    P = [rot("ÍCONES DE SALVAMENTO E INSTALAÇÃO — conferência final com a VB (M2A x 100 · 'ENTO' +2 · V x 86) · 22/11 · VB ainda NÃO aprovada · D2 INSTALAÇÃO = candidata", 4200, FL.FB, 24)]
    for e in (1, 4):
        P.append(rot(f"{e}×", 200, FL.FB, 22))
        for d in ("D1", "D2"):
            P.append(lado([pilha([rot(f"{d} — {n}", max(320, 144 * e)), z(im[d][k], (0, 0, 144, 80), e)], 2) for k, n in
                           (("sal", "save/ICON0 · DADOS DE SALVAMENTO (VB)"), ("ins", "INSDIR/ICON0 · DADOS DE INSTALAÇÃO" + (" (aprovada)" if d == "D1" else " (candidata)")))], 40))
    P.append(rot("tamanho real lado a lado (1×) e 2×, só as legendas", 1000, FL.FB, 20))
    P.append(lado([pilha([z(im[d][k], (0, 56, 144, 80), 1) for k in ("sal", "ins")], 4) for d in ("D1", "D2")] +
                  [pilha([z(im[d][k], (0, 56, 144, 80), 2) for k in ("sal", "ins")], 6) for d in ("D1", "D2")], 40))
    P.append(rot("A–M–E (x 90–116) 24× — VB, D1 e D2", 1000, FL.FB, 20))
    P.append(lado([pilha([rot(d, 300), grade(z(im[d]["sal"], (90, 62, 116, 77), 24), 24)], 2) for d in ("D1", "D2")], 40))
    P.append(rot("círculos com o número (x 124–144, y 38–60), 12× — JP original × ícone PT: idênticos", 1000, FL.FB, 20))
    P.append(lado([pilha([rot(f"{d} {n}", 300), grade(z(im[d][k], (124, 38, 144, 60), 12), 12)], 2) for d in ("D1", "D2") for k, n in (("jps", "JP"), ("sal", "SALVAMENTO VB"), ("ins", "INSTALAÇÃO"))], 24))
    P.append(rot("CONFERÊNCIA", 1000, FL.FB, 22))
    for l in linhas:
        P.append(rot(l, 4200, FL.FT, 17))
    o = FO / "QUATRO_ICONES_VB_final_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size); print("\n".join(linhas))


if __name__ == "__main__":
    main()
