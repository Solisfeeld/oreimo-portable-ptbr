#!/usr/bin/env python3
"""FOLHAS (22/11) — (1) evidência do contato A–M / M–E da M2A; (2) os 4 ícones de salvamento/instalação dos 2 discos, 1× e 4×,
com conferência de altura, peso, glifos comuns e cores. Só leitura (não altera nenhuma imagem).
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import icones_sistema_pt as I  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; C = OUT / "candidatas/_ICONES_SISTEMA"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
COR = {"D1": I.COR_D1, "D2": I.COR_D2}


def cob(img, cor):
    a = np.array(img.convert("RGB")).astype(float); return np.clip(((255 - a) / (255 - cor)).mean(-1), 0, 1)


def marca(img, e, cols, ys, c=(230, 0, 0)):
    im = img.copy(); d = ImageDraw.Draw(im)
    for x in cols:
        for y in ys:
            d.rectangle([x * e, y * e, (x + 1) * e - 1, (y + 1) * e - 1], outline=c, width=max(1, e // 8))
    return im


def main():
    ic = {"D1": dict(sal=Image.open(C / "D1_save_ICON0_DADOS_DE_SALVAMENTO_M2A_22nov.png").convert("RGB"), ins=Image.open(OUT / "candidatas/d1/ICON0.PNG").convert("RGB"),
                     ant=Image.open(C / "D1_save_ICON0_DADOS_DE_SALVAMENTO_Mcorrigido_22nov.png").convert("RGB")),
          "D2": dict(sal=Image.open(C / "D2_save_ICON0_DADOS_DE_SALVAMENTO_M2A_22nov.png").convert("RGB"), ins=Image.open(C / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png").convert("RGB"),
                     ant=Image.open(C / "D2_save_ICON0_DADOS_DE_SALVAMENTO_Mcorrigido_22nov.png").convert("RGB"))}
    # ---------- (1) contato da M2A ----------
    S1 = ic["D1"]["sal"]; P = [rot("M2A — CONTATO ENTRE LETRAS (D1; o D2 é idêntico em cobertura) · vermelho = coluna entre as letras SEM meio-tom claro (≥ 0,35) · verde = coluna clara de referência", 3200, FL.FB, 22),
                               rot("Legenda aprovada: entre letras vizinhas há SEMPRE uma coluna ≤ 0,16 (ex.: base de D–A, x 17 = 0,09/0,05). M2A em x 99: A–M sem coluna clara nas linhas 72–73 (x 98 = 0,56/0,76: pé do A + borda da haste do M); "
                                   "M–E sem coluna clara em NENHUMA linha (x 106 = 0,64 borda da haste + x 107 = 0,37 meio-tom do E). Em x 100 o A–M fica limpo (x 99 = 0,08) mas o M–E fecha (0,77).", 3200, FL.FT, 18)]
    bx = (92, 62, 112, 77)
    for e, nome in ((1, "1×"), (3, "3×"), (8, "8×"), (24, "24×")):
        quadros = []
        for n, img in (("M anterior (x 100, recusado pelo desenho)", ic["D1"]["ant"]), ("M2A (x 99)", S1)):
            q = z(img, bx, e)
            if e >= 8 and "M2A" in n:
                q = marca(q, e, [98 - bx[0]], [72 - bx[1], 73 - bx[1]]); q = marca(q, e, [106 - bx[0], 107 - bx[0]], [y - bx[1] for y in range(65, 74)])
            quadros.append(pilha([rot(n, max(420, q.size[0])), grade(q, e) if e >= 8 else q], 2))
        ap = OUT / "candidatas/d1/ICON0.PNG"; qa = z(Image.open(ap).convert("RGB"), (12, 62, 32, 77), e)
        if e >= 8:
            qa = marca(qa, e, [17 - 12], [72 - 62, 73 - 62], (0, 170, 0))
        quadros.append(pilha([rot("aprovada: D–A (x 12–31), coluna clara x 17", max(420, qa.size[0])), grade(qa, e) if e >= 8 else qa], 2))
        P.append(rot(nome, 200, FL.FB, 20)); P.append(lado(quadros, 40))
    P.append(rot("palavra inteira em 1× e 2× (tamanho real e dobro), M anterior × M2A", 3200, FL.FB, 20))
    P.append(lado([pilha([rot(n, 300), z(img, (0, 56, 144, 80), k)], 2) for n, img in (("anterior 1×", ic["D1"]["ant"]), ("M2A 1×", S1)) for k in (1,)] +
                  [pilha([rot(n, 300), z(img, (0, 56, 144, 80), 2)], 2) for n, img in (("anterior 2×", ic["D1"]["ant"]), ("M2A 2×", S1))], 30))
    o1 = FO / "M2A_contato_AM_ME_22nov.png"; pilha(P, 10).save(o1)
    # ---------- (2) os 4 ícones ----------
    R = json.load(open(C / "salvamento_ref_mike.json")); G = I.glifos(I.cobertura())
    linhas_tab = []
    for d in ("D1", "D2"):
        for k, nome in (("sal", "DADOS DE SALVAMENTO"), ("ins", "DADOS DE INSTALAÇÃO")):
            w = cob(ic[d][k], COR[d])[62:77]; t = w > 0.04
            rows = np.where(t.any(1))[0] + 62; prof = [round(float(w[y - 62].max()), 2) for y in (64, 65, 73, 74)]
            linhas_tab.append(f"{d} {nome}: tinta nas linhas {rows.min()}–{rows.max()} · máx. linha 64/65/73/74 = {prof} · cobertura média por coluna de tinta {round(float(w.sum() / max(1, t.any(0).sum())), 2)}")
    # glifos comuns: cada letra de SALVAMENTO (exceto V/M) × a mesma letra da legenda aprovada (instância de origem)
    w_sal = cob(ic["D1"]["sal"], COR["D1"])[62:78]; w_ins = cob(ic["D1"]["ins"], COR["D1"])[62:78]
    comuns = []
    for c, x in R["composicao"]["letras"]:
        if c in "VM":
            continue
        g = G[c][0]; nuc = np.where((g[2:12] >= 0.5).any(0))[0]; n0, n1 = int(nuc.min()), int(nuc.max()); x0 = x - n0
        s = w_sal[:, x0 + n0:x0 + n1 + 1]; comuns.append((c, round(float(np.abs(s - g[:, n0:n1 + 1]).max()), 3)))   # só as colunas de núcleo da letra
    pref = float(np.abs(cob(ic["D1"]["sal"], COR["D1"])[62:78, 5:62] - cob(ic["D1"]["ins"], COR["D1"])[62:78, 8:65]).max())   # 'DADOS DE' (D…E), sem o S/I seguinte
    cores = {}
    for d in ("D1", "D2"):
        for k in ("sal", "ins"):
            a = np.array(ic[d][k]).reshape(-1, 3)[np.array(ic[d][k])[62:77].reshape(-1, 3).shape[0] * 0:]
            sub = np.array(ic[d][k])[62:77].reshape(-1, 3); w = cob(Image.fromarray(np.array(ic[d][k])[62:77]), COR[d]).ravel()
            cheios = sub[w > 0.97]; cores[f"{d} {k}"] = tuple(int(v) for v in np.median(cheios, 0)) if len(cheios) else None
    P = [rot("ÍCONES DE SALVAMENTO E INSTALAÇÃO — os 4 dos 2 discos (22/11) · 1× e 4× · M2A AINDA NÃO APROVADA (ver folha do contato) · D2 INSTALAÇÃO = candidata (legenda aprovada do D1 na cor do D2)", 4000, FL.FB, 22)]
    for e in (1, 4):
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        for d in ("D1", "D2"):
            P.append(lado([pilha([rot(f"{d} — {n}", max(300, 144 * e)), z(ic[d][k], (0, 0, 144, 80), e)], 2) for k, n in
                           (("sal", "save/ICON0 · DADOS DE SALVAMENTO (V x86 + M2A)"), ("ins", "INSDIR/ICON0 · DADOS DE INSTALAÇÃO" + (" (APROVADA)" if d == "D1" else " (candidata)")))], 40))
    P.append(rot("legendas lado a lado (4×, linhas 58–80): mesma altura, mesma linha de base, mesmo peso", 4000, FL.FB, 20))
    for d in ("D1", "D2"):
        P.append(pilha([z(ic[d][k], (0, 58, 144, 80), 4) for k in ("sal", "ins")], 4))
    P.append(rot("CONFERÊNCIA", 4000, FL.FB, 20))
    for l in linhas_tab:
        P.append(rot(l, 4000, FL.FT, 17))
    P.append(rot("glifos comuns (diferença máxima de cobertura entre a letra em SALVAMENTO e a mesma letra da legenda aprovada): " + ", ".join(f"{c} {v}" for c, v in comuns) +
                 f" · prefixo 'DADOS DE' (colunas do D ao E) SALVAMENTO × INSTALAÇÃO (deslocado 3 px): {round(pref, 3)}", 4000, FL.FT, 17))
    P.append(rot("cor do texto (mediana dos pixels cheios): " + " · ".join(f"{k} {v}" for k, v in cores.items()) + f" — D1 aprovada {tuple(int(v) for v in I.COR_D1)}, D2 {tuple(int(v) for v in I.COR_D2)}", 4000, FL.FT, 17))
    o2 = FO / "QUATRO_ICONES_salvamento_instalacao_22nov.png"; pilha(P, 10).save(o2)
    print(o1, o2); print("\n".join(linhas_tab)); print("comuns", comuns, "prefixo", round(pref, 3)); print("cores", cores)


if __name__ == "__main__":
    main()
