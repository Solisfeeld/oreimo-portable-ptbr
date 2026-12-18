#!/usr/bin/env python3
"""FOLHAS (22/11) — ajuste do M (gerado a partir de folha_v_corrigido.py)
antigo: correção do V de "SALVAMENTO" (só o V mudou). Sem interpolação: todas as ampliações por vizinho mais próximo.
A: V isolado — referência do Mike (pixels da captura e registrada na grade da textura) · V da candidata anterior · V corrigido
B: L-V-A — antes · depois (x 86, escolhida) · alternativa x 85 · referência registrada
C: SALVAMENTO — antes · depois
D: ícones completos D1 e D2, antes · depois (1×, 4×, 12×); 24× e 48× dos ícones completos em arquivos à parte (tamanho)
Também confere: recompor x 86 = arquivo *_Vcorrigido (0 px) e grava a alternativa x 85 (só para comparação, em alternativas/).
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import icones_sistema_pt as I  # noqa: E402
import icones_salvamento_ref as S  # noqa: E402
import icones_salvamento_v as V  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_ICONES_SISTEMA"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
ESC = (1, 4, 12, 24, 48)


def z(img, box, e):
    c = img.crop(box); return c.resize((c.size[0] * e, c.size[1] * e), Image.NEAREST)


def grade(img, e):
    """linhas finas de grade a cada pixel da textura (só em ≥ 12×), para conferência pixel a pixel"""
    if e < 12:
        return img
    a = np.array(img).copy(); a[::e, :] = (a[::e, :] * 0.75 + 255 * 0.25).astype(np.uint8); a[:, ::e] = (a[:, ::e] * 0.75 + 255 * 0.25).astype(np.uint8)
    return Image.fromarray(a)


def compor_icone(jp, Mg, xm, cor):
    R = json.load(open(SAI / "salvamento_ref_mike.json")); G = I.glifos(I.cobertura()); Vg = np.load(SAI / "glifo_V_corrigido.npy")
    W = np.zeros((16, 144))
    for c, x in R["composicao"]["letras"]:
        g = Vg if c == "V" else (Mg if c == "M" else G[c][0]); W = 1 - (1 - W) * (1 - V.camada_letra(g, 86 if c == "V" else (xm if c == "M" else x)))
    o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx = W > 0; o[I.Y0:I.Y1][tx] = (255 * (1 - W[..., None]) + cor * W[..., None])[tx]
    return np.clip(np.round(o), 0, 255).astype(np.uint8)


def main():
    Rm = json.load(open(SAI / "m_corrigido.json")); R = json.load(open(SAI / "salvamento_ref_mike.json"))
    Mn = np.load(SAI / "glifo_M_corrigido.npy"); Mold = np.load(SAI / "glifo_M_ref_mike.npy"); XM = Rm["posicao_escolhida"]
    ic = {}; conf = {}
    for d, base, cor in (("D1", "D1_save_ICON0", I.COR_D1), ("D2", "D2_save_ICON0", I.COR_D2)):
        jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float)
        antes = Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_Vcorrigido_22nov.png").convert("RGB")
        depois = Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_Mcorrigido_22nov.png").convert("RGB")
        conf[d] = int((compor_icone(jp, Mn, XM, cor).astype(int) != np.array(depois).astype(int)).any(-1).sum())
        ic[d] = dict(jp=Image.fromarray(jp.astype(np.uint8)), antes=antes, depois=depois)
    print("recomposição × arquivo (px diferentes):", conf); assert all(v == 0 for v in conf.values())
    cap = Image.open(S.REF).convert("RGB"); capn = np.array(cap).astype(np.float32)
    p = [R["registro"][k] for k in ("sx", "sy", "tx", "ty")]; sx, sy, tx, ty = p
    def cbox(x0, y0, x1, y1):
        return (int(round(tx + x0 * sx)), int(round(ty + y0 * sy)), int(round(tx + x1 * sx)), int(round(ty + y1 * sy)))
    hi, m, _, _, _ = V.captura(); mv = m[12]; ys, xs = np.where(mv & (hi > 0.02)); x0, x1 = xs.min() / S.HR, xs.max() / S.HR
    def pint(Wg, cor):
        Wg = np.pad(Wg, ((0, 0), (1, 1))); return Image.fromarray(np.clip(np.round(255 * (1 - Wg[..., None]) + np.array(cor) * Wg[..., None]), 0, 255).astype(np.uint8))
    nref = V.nativo(hi * mv, 0); cs = np.where(nref.any(0))[0]; nref = nref[62 - V.Y0:78 - V.Y0, cs.min():cs.max() + 1]
    D1 = ic["D1"]; LB = 560; capesc = {1: 1, 4: 1, 12: 4, 24: 8, 48: 15}
    # ---------- A: M isolado ----------
    P = [rot("A — GLIFO M ISOLADO (linhas 62–77; topo do corpo = 64, base = 74) · D1; o D2 usa a MESMA cobertura · vizinho mais próximo · grade = 1 px (≥ 12×)", 3400, FL.FB, 22),
         rot(f"M atual: linha 64 = 0,96 · linha 74 = 0 (½ px acima)  →  M corrigido: linha 64 = {Rm['leituras'][Rm['leitura_escolhida']]['medidas']['max_por_linha_63_75'][1]} · linha 74 = "
             f"{Rm['leituras'][Rm['leitura_escolhida']]['medidas']['max_por_linha_63_75'][11]} (aprovadas D A O S E N T L ≈ 0,41–0,56 / 0,25–0,37) · tinta {Rm['medidas_M_atual']['tinta_total']} → "
             f"{Rm['leituras'][Rm['leitura_escolhida']]['medidas']['tinta_total']} · hastes {Rm['hastes_M_atual']} → {Rm['leituras'][Rm['leitura_escolhida']]['hastes']} · largura de núcleo 7 → 7", 3400, FL.FT, 18),
         rot("captura do Mike: resolução própria ≈ 3,2× → ampliada 1×, 1×, 4×, 8×, 15× (mesmo tamanho físico das colunas 1×…48×)", 3400, FL.FT, 18)]
    caixas = [("REFERÊNCIA MIKE — pixels da captura (recorte do M)", cap, cbox(np.floor(x0) - 0.5, 62, np.ceil(x1) + 1.5, 77)),
              ("REFERÊNCIA MIKE — M registrado na grade (média de área)", pint(nref, R["cor_texto_ref"]), None),
              ("M ATUAL (camada do M, cor D1)", pint(Mold, I.COR_D1), None),
              ("M CORRIGIDO (camada do M, cor D1)", pint(Mn, I.COR_D1), None),
              ("V corrigido + M corrigido (camadas, cor D1)", pint(np.hstack([np.load(SAI / "glifo_V_corrigido.npy"), np.zeros((16, 2)), Mn]), I.COR_D1), None)]
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        P.append(lado([pilha([rot(n, max(LB, 21 * e)), grade(z(img, box or (0, 0) + img.size, capesc[e] if img is cap else e), 0 if img is cap else e)], 2) for n, img, box in caixas], 40))
    FL_A = FO / "M_CORRIGIDO_A_glifo_22nov.png"; pilha(P, 8).save(FL_A)
    # ---------- B: A-M-E e V…M no contexto ----------
    va, me = Rm["vaos_antes"], [o for o in Rm["opcoes_posicao"] if o["x"] == XM][0]
    P = [rot(f"B — L-V-A-M-E (x 78–116, y 62–77), D1 · antes (V corrigido, M atual) · depois (V corrigido, M corrigido, x {XM}) · linha de base: todas as letras terminam com meio-tom na 74", 4800, FL.FB, 22),
         rot(f"vãos de núcleo por linha, px — A–M: antes médio {va['AM']['medio']} (mín {va['AM']['min_por_linha']}) → depois {me['AM']['medio']} (mín {me['AM']['min_por_linha']}) · "
             f"M–E: antes {va['ME']['medio']} (mín {va['ME']['min_por_linha']}) → depois {me['ME']['medio']} (mín {me['ME']['min_por_linha']}) · pontes {me['AM']['pontes']}/{me['ME']['pontes']}", 4800, FL.FT, 18)]
    bx = (78, 62, 116, 77)
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        P.append((lado if e <= 12 else pilha)([pilha([rot(n, 400), grade(z(img, bx, e), e)], 2) for n, img in (("ANTES", D1["antes"]), ("DEPOIS", D1["depois"]))], 24))
    FL_B = FO / "M_CORRIGIDO_B_VAME_22nov.png"; pilha(P, 8).save(FL_B)
    # ---------- C: SALVAMENTO ----------
    P = [rot("C — SALVAMENTO completo (x 64–136, y 62–77), D1 e D2 · antes (V corrigido) · depois (V corrigido + M corrigido) — só as colunas 100–107 mudaram", 3600, FL.FB, 22)]
    bx = (64, 62, 136, 77)
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        linhas = []
        for d in ("D1", "D2"):
            par = [pilha([rot(f"{d} ANTES", 300), grade(z(ic[d]["antes"], bx, e), e)], 2), pilha([rot(f"{d} DEPOIS", 300), grade(z(ic[d]["depois"], bx, e), e)], 2)]
            linhas.append(lado(par, 24) if e <= 12 else pilha(par, 10))
        P.append(pilha(linhas, 16) if e >= 24 else lado(linhas, 40))
    FL_C = FO / "M_CORRIGIDO_C_SALVAMENTO_22nov.png"; pilha(P, 8).save(FL_C)
    # ---------- D: ícones ----------
    P = [rot("D — ÍCONES COMPLETOS (144×80) · JP · antes · depois · 1×, 4×, 12× (24× e 48× em arquivos à parte)", 5400, FL.FB, 22)]
    for e in (1, 4, 12):
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        for d in ("D1", "D2"):
            P.append(lado([pilha([rot(f"{d} {n}", 300), z(ic[d][k], e, (0, 0, 144, 80)) if False else z(ic[d][k], (0, 0, 144, 80), e)], 2) for n, k in (("JP", "jp"), ("ANTES", "antes"), ("DEPOIS", "depois"))], 24))
    FL_D = FO / "M_CORRIGIDO_D_icones_22nov.png"; pilha(P, 8).save(FL_D)
    grandes = []
    for d in ("D1", "D2"):
        o = FO / f"M_CORRIGIDO_D_{d}_icone_24x_antes_depois_22nov.png"
        lado([pilha([rot(f"{d} ANTES 24×", 600, FL.FB, 30), z(ic[d]["antes"], (0, 0, 144, 80), 24)], 2), pilha([rot(f"{d} DEPOIS 24×", 600, FL.FB, 30), z(ic[d]["depois"], (0, 0, 144, 80), 24)], 2)], 60).save(o); grandes.append(o)
        o = FO / f"M_CORRIGIDO_D_{d}_icone_48x_depois_22nov.png"; z(ic[d]["depois"], (0, 0, 144, 80), 48).save(o); grandes.append(o)
    for d in ("D1", "D2"):
        a, b = np.array(ic[d]["antes"]).astype(int), np.array(ic[d]["depois"]).astype(int); dif = (a != b).any(-1); ys, xs = np.where(dif)
        print(d, "px alterados:", int(dif.sum()), "x", xs.min(), "–", xs.max(), "y", ys.min(), "–", ys.max())
    for f in (FL_A, FL_B, FL_C, FL_D, *grandes):
        print(f, Image.open(f).size)


if __name__ == "__main__":
    main()
