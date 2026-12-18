#!/usr/bin/env python3
"""FOLHAS (22/11) — correção do V de "SALVAMENTO" (só o V mudou). Sem interpolação: todas as ampliações por vizinho mais próximo.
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


def compor_icone(jp, Vg, xv, cor):
    R = json.load(open(SAI / "salvamento_ref_mike.json")); G = I.glifos(I.cobertura()); Mg = np.load(SAI / "glifo_M_ref_mike.npy")
    W = np.zeros((16, 144))
    for c, x in R["composicao"]["letras"]:
        g = Vg if c == "V" else (Mg if c == "M" else G[c][0]); W = 1 - (1 - W) * (1 - V.camada_letra(g, xv if c == "V" else x))
    o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx = W > 0; o[I.Y0:I.Y1][tx] = (255 * (1 - W[..., None]) + cor * W[..., None])[tx]
    return np.clip(np.round(o), 0, 255).astype(np.uint8)


def main():
    Rv = json.load(open(SAI / "v_corrigido.json")); R = json.load(open(SAI / "salvamento_ref_mike.json"))
    Vn = np.load(SAI / "glifo_V_corrigido.npy")
    ic = {}
    (SAI / "alternativas").mkdir(exist_ok=True); conf = {}
    for d, base, cor in (("D1", "D1_save_ICON0", I.COR_D1), ("D2", "D2_save_ICON0", I.COR_D2)):
        jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float)
        antes = Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_ref_mike_22nov.png").convert("RGB")
        depois = Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_Vcorrigido_22nov.png").convert("RGB")
        r86 = compor_icone(jp, Vn, 86, cor); conf[d] = int((r86.astype(int) != np.array(depois).astype(int)).any(-1).sum())
        alt = Image.fromarray(compor_icone(jp, Vn, 85, cor)); alt.save(SAI / f"alternativas/{d}_save_ICON0_DADOS_DE_SALVAMENTO_Vcorrigido_x85_22nov.png")
        ic[d] = dict(jp=Image.fromarray(jp.astype(np.uint8)), antes=antes, depois=depois, alt=alt)
    print("recomposição x86 × arquivo (px diferentes):", conf); assert all(v == 0 for v in conf.values())
    cap = Image.open(S.REF).convert("RGB"); capn = np.array(cap).astype(np.float32)
    p = [R["registro"][k] for k in ("sx", "sy", "tx", "ty")]
    ref_nat = Image.fromarray(np.clip(S.hires(capn, p, 0, 80).reshape(80, S.HR, 144, S.HR, 3).mean((1, 3)), 0, 255).astype(np.uint8))
    sx, sy, tx, ty = p
    def cbox(x0, y0, x1, y1):
        return (int(round(tx + x0 * sx)), int(round(ty + y0 * sy)), int(round(tx + x1 * sx)), int(round(ty + y1 * sy)))
    D1 = ic["D1"]; xv_ant, xv_novo = Rv["posicao_antiga"], Rv["posicao_escolhida"]
    LB = 520
    # ---------- A: V isolado ----------
    P = [rot("A — GLIFO V ISOLADO (linhas 62–77; topo do corpo = 64, base = 74 como nas letras aprovadas) (D1; o D2 usa a MESMA cobertura, só a cor muda) · vizinho mais próximo, sem interpolação · grade fina = 1 px da textura (≥ 12×)", 3200, FL.FB, 22),
         rot("captura do Mike: resolução própria ≈ 3,2× a da textura → ampliada 1×, 1×, 4×, 8×, 15× para ocupar o mesmo tamanho físico das colunas 1×, 4×, 12×, 24×, 48×", 3200, FL.FT, 18)]
    # V ISOLADO: referência = componente conectado do V na captura registrada (o mesmo que a correção usou); candidatas = só a camada do V
    hi, m, _, _, _ = V.captura(); mv = m[10]; ys, xs = np.where(mv & (hi > 0.02)); HRr = S.HR
    x0, x1 = xs.min() / HRr + V.Y0 * 0, xs.max() / HRr; y0, y1 = ys.min() / HRr + V.Y0, ys.max() / HRr + V.Y0
    def pint(Wg, cor):
        Wg = np.pad(Wg, ((0, 0), (1, 1))); return Image.fromarray(np.clip(np.round(255 * (1 - Wg[..., None]) + np.array(cor) * Wg[..., None]), 0, 255).astype(np.uint8))
    nref = V.nativo(hi * mv, 0); cs = np.where(nref.any(0))[0]; nref = nref[62 - V.Y0:78 - V.Y0, cs.min():cs.max() + 1]
    Vold = np.load(SAI / "glifo_V_ref_mike.npy")
    caixas = [("REFERÊNCIA MIKE — pixels originais da captura (recorte do V)", cap, cbox(np.floor(x0) - 0.5, 62, np.ceil(x1) + 1.5, 77)),
              ("REFERÊNCIA MIKE — V registrado na grade da textura (média de área, sem vizinhos)", pint(nref, R["cor_texto_ref"]), None),
              (f"V da candidata ANTERIOR (camada do V, cor D1)", pint(Vold, I.COR_D1), None),
              (f"V CORRIGIDO (camada do V, cor D1)", pint(Vn, I.COR_D1), None)]
    capesc = {1: 1, 4: 1, 12: 4, 24: 8, 48: 15}
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        P.append(lado([pilha([rot(n, max(LB, 13 * e)), grade(z(img, box or (0, 0) + img.size, capesc[e] if img is cap else e), 0 if img is cap else e)], 2) for n, img, box in caixas], 40))
    FL_A = FO / "V_CORRIGIDO_A_glifo_22nov.png"; pilha(P, 8).save(FL_A)
    # ---------- B: L-V-A ----------
    P = [rot("B — L-V-A (x 78–102, y 62–77) · antes · depois (x 86, ESCOLHIDA) · alternativa x 85 · referência registrada (outra diagramação: posições não coincidem)", 4800, FL.FB, 22),
         rot("vãos de núcleo (≥ 0,5) por linha, px — referência após a escala: L–V médio 3,8 · V–A 1,78 | antes: L–V 2,8 · V–A 3,2 | x 86: L–V 4,2 (mín 2) · V–A 1,6 (mín 1), 0 pontes "
             "| x 85: L–V 3,2 (mín 1) · V–A 2,6 (mín 2), 0 pontes", 4800, FL.FT, 18)]
    bx = (78, 62, 102, 77)
    col = [("ANTES (V anterior, x 85)", D1["antes"], bx), ("DEPOIS — V corrigido x 86 (escolhida)", D1["depois"], bx),
           ("alternativa — V corrigido x 85", D1["alt"], bx), ("referência Mike registrada", ref_nat, (78, 62, 102, 77))]
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        P.append(lado([pilha([rot(n, max(LB, 24 * e)), grade(z(img, b, e), e)], 2) for n, img, b in col], 24))
    FL_B = FO / "V_CORRIGIDO_B_LVA_22nov.png"; pilha(P, 8).save(FL_B)
    # ---------- C: SALVAMENTO ----------
    P = [rot("C — SALVAMENTO completo (x 64–136, y 62–77), D1 e D2 · antes · depois (x 86) — só as colunas 85–93 mudaram", 3600, FL.FB, 22)]
    bx = (64, 62, 136, 77)
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        linhas = []
        for d in ("D1", "D2"):
            linhas.append(lado([pilha([rot(f"{d} ANTES", 300), grade(z(ic[d]["antes"], bx, e), e)], 2), pilha([rot(f"{d} DEPOIS", 300), grade(z(ic[d]["depois"], bx, e), e)], 2)], 24)
                          if e <= 12 else pilha([pilha([rot(f"{d} ANTES", 300), grade(z(ic[d]["antes"], bx, e), e)], 2), pilha([rot(f"{d} DEPOIS", 300), grade(z(ic[d]["depois"], bx, e), e)], 2)], 10))
        P.append(pilha(linhas, 16) if e >= 24 else lado(linhas, 40))
    FL_C = FO / "V_CORRIGIDO_C_SALVAMENTO_22nov.png"; pilha(P, 8).save(FL_C)
    # ---------- D: ícones completos ----------
    P = [rot("D — ÍCONES COMPLETOS (144×80) · JP · antes · depois · 1×, 4×, 12× (24× e 48× em arquivos à parte) · logotipos, fundos, bordas e demais letras idênticos", 5400, FL.FB, 22)]
    for e in (1, 4, 12):
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        for d in ("D1", "D2"):
            P.append(lado([pilha([rot(f"{d} {n}", 300), z(ic[d][k], (0, 0, 144, 80), e)], 2) for n, k in (("JP", "jp"), ("ANTES", "antes"), ("DEPOIS", "depois"))], 24))
    FL_D = FO / "V_CORRIGIDO_D_icones_22nov.png"; pilha(P, 8).save(FL_D)
    grandes = []
    for d in ("D1", "D2"):
        o = FO / f"V_CORRIGIDO_D_{d}_icone_24x_antes_depois_22nov.png"
        lado([pilha([rot(f"{d} ANTES 24×", 600, FL.FB, 30), z(ic[d]["antes"], (0, 0, 144, 80), 24)], 2), pilha([rot(f"{d} DEPOIS 24×", 600, FL.FB, 30), z(ic[d]["depois"], (0, 0, 144, 80), 24)], 2)], 60).save(o); grandes.append(o)
        for k in ("antes", "depois"):
            o = FO / f"V_CORRIGIDO_D_{d}_icone_48x_{k}_22nov.png"; z(ic[d][k], (0, 0, 144, 80), 48).save(o); grandes.append(o)
    # fora da legenda: nada mudou
    for d in ("D1", "D2"):
        a, b = np.array(ic[d]["antes"]).astype(int), np.array(ic[d]["depois"]).astype(int); dif = (a != b).any(-1); ys, xs = np.where(dif)
        print(d, "px alterados:", int(dif.sum()), "x", xs.min(), "–", xs.max(), "y", ys.min(), "–", ys.max())
    for f in (FL_A, FL_B, FL_C, FL_D, *grandes):
        print(f, Image.open(f).size)


if __name__ == "__main__":
    main()
