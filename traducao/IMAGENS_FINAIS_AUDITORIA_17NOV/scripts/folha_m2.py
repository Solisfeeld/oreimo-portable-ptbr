#!/usr/bin/env python3
"""FOLHAS (22/11) — M de SALVAMENTO, 2ª correção: referência do Mike · M anterior · variantes M2A e M2B. Vizinho mais próximo. Só leitura.
A: M isolado (1×, 4×, 12×, 24×, 48×) · B: L-V-A-M-E · C: SALVAMENTO (D1 e D2) · D: ícones completos (1×, 4×, 12×) + 48× à parte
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
from folha_v_corrigido import z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_ICONES_SISTEMA"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
ESC = (1, 4, 12, 24, 48)


def main():
    R2 = json.load(open(SAI / "m2.json")); R = json.load(open(SAI / "salvamento_ref_mike.json"))
    ic = {}
    for d in ("D1", "D2"):
        jp = I.PX / f"{I.JP[d + '_save_ICON0']}.png"
        ic[d] = dict(jp=Image.open(jp).convert("RGB"), antes=Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_Mcorrigido_22nov.png").convert("RGB"),
                     A=Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_M2A_22nov.png").convert("RGB"),
                     B=Image.open(SAI / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_M2B_22nov.png").convert("RGB"))
    cap = Image.open(S.REF).convert("RGB"); p = [R["registro"][k] for k in ("sx", "sy", "tx", "ty")]; sx, sy, tx, ty = p
    hi, m, _, _, _ = V.captura(); mv = m[12]; ys, xs = np.where(mv & (hi > 0.02)); x0, x1 = xs.min() / S.HR, xs.max() / S.HR
    cb = (int(round(tx + (np.floor(x0) - 0.5) * sx)), int(round(ty + 62 * sy)), int(round(tx + (np.ceil(x1) + 1.5) * sx)), int(round(ty + 77 * sy)))
    def pint(Wg, cor):
        Wg = np.pad(Wg, ((0, 0), (1, 1))); return Image.fromarray(np.clip(np.round(255 * (1 - Wg[..., None]) + np.array(cor) * Wg[..., None]), 0, 255).astype(np.uint8))
    nref = V.nativo(hi * mv, 0); cs = np.where(nref.any(0))[0]; nref = nref[62 - V.Y0:78 - V.Y0, cs.min():cs.max() + 1]
    capesc = {1: 1, 4: 1, 12: 4, 24: 8, 48: 15}
    ma, mb = R2["M2A"]["medidas"], R2["M2B"]["medidas"]
    P = [rot("A — M ISOLADO · referência do Mike · M anterior · M2A · M2B (linhas 62–77; topo 64, base 74) · D1; o D2 usa a mesma cobertura · vizinho mais próximo", 3800, FL.FB, 22),
         rot("M anterior: diagonais de 1 px (afinamento herdado), vértice = filete de 1 coluna, coluna fraca ao lado da haste esquerda.  "
             "M2A: M COMPLETO da referência SEM afinamento, fase de maior simetria; correções manuais: núcleo das hastes 1,0 em toda a altura, vértice até a base (73 → 1,3; 74 → 0,4), simetria exata. "
             f"M2B: o mesmo com a borda externa das hastes no pixel (como N/E aprovados).  linha 64/74: M2A {ma['max_64']}/{ma['max_74']} · M2B {mb['max_64']}/{mb['max_74']} (aprovadas ≈ 0,51/0,31)", 3800, FL.FT, 18),
         rot("captura do Mike: resolução própria ≈ 3,2× → ampliada 1×, 1×, 4×, 8×, 15× (mesmo tamanho físico das colunas 1×…48×)", 3800, FL.FT, 18)]
    cx = [("REFERÊNCIA MIKE — pixels da captura", cap, cb), ("REFERÊNCIA MIKE — registrada na grade (sem escala)", pint(nref, R["cor_texto_ref"]), None),
          ("M ANTERIOR", pint(np.load(SAI / "glifo_M_corrigido.npy"), I.COR_D1), None),
          ("M2A (referência, bordas da referência)", pint(np.load(SAI / "glifo_M2A.npy"), I.COR_D1), None),
          ("M2B (referência, borda externa no pixel)", pint(np.load(SAI / "glifo_M2B.npy"), I.COR_D1), None),
          ("N aprovado (comparação de peso)", pint(I.glifos(I.cobertura())["N"][0], I.COR_D1), None)]
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        P.append(lado([pilha([rot(n, max(470, 12 * e)), grade(z(img, box or (0, 0) + img.size, capesc[e] if img is cap else e), 0 if img is cap else e)], 2) for n, img, box in cx], 36))
    FA = FO / "M2_A_glifo_22nov.png"; pilha(P, 8).save(FA)
    # B: L-V-A-M-E
    P = [rot(f"B — L-V-A-M-E (x 78–116), D1 · anterior (x 100) · M2A (x {R2['M2A']['posicao']}) · M2B (x {R2['M2B']['posicao']}) · M centralizado no vão A…E (centro 102,3; M2 102,5)", 4800, FL.FB, 22)]
    pares = "  ".join(f"{n}: A–M médio {o['AM']['medio']} (mín {o['AM']['min_por_linha']}), M–E {o['ME']['medio']} (mín {o['ME']['min_por_linha']}), pontes {o['AM']['pontes']}/{o['ME']['pontes']}"
                      for n in ("M2A", "M2B") for o in R2[n]["opcoes_posicao"] if o["x"] == R2[n]["posicao"])
    P.append(rot(f"vãos de núcleo (≥ 0,5) — anterior: A–M 2,22 (mín 1), M–E 1,0 (mín 1) · {pares}", 4800, FL.FT, 18))
    bx = (78, 62, 116, 77)
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20)); q = [("ANTERIOR", ic["D1"]["antes"]), ("M2A", ic["D1"]["A"]), ("M2B", ic["D1"]["B"])]
        P.append((lado if e <= 12 else pilha)([pilha([rot(n, 300), grade(z(img, bx, e), e)], 2) for n, img in q], 24))
    FB_ = FO / "M2_B_LVAME_22nov.png"; pilha(P, 8).save(FB_)
    # C: SALVAMENTO
    P = [rot("C — SALVAMENTO (x 64–136), D1 e D2 · anterior · M2A · M2B — só as colunas do M mudam (V x 86 e demais letras idênticos)", 3600, FL.FB, 22)]
    bx = (64, 62, 136, 77)
    for e in ESC:
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        for d in ("D1", "D2"):
            q = [pilha([rot(f"{d} {n}", 300), grade(z(ic[d][k], bx, e), e)], 2) for n, k in (("ANTERIOR", "antes"), ("M2A", "A"), ("M2B", "B"))]
            P.append(lado(q, 24) if e <= 12 else pilha(q, 10))
    FC = FO / "M2_C_SALVAMENTO_22nov.png"; pilha(P, 8).save(FC)
    # D: ícones
    P = [rot("D — ÍCONES COMPLETOS (144×80) · JP · anterior · M2A · M2B · 1×, 4×, 12× (48× do M2A/M2B em arquivos à parte)", 7200, FL.FB, 22)]
    for e in (1, 4, 12):
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        for d in ("D1", "D2"):
            P.append(lado([pilha([rot(f"{d} {n}", 300), z(ic[d][k], (0, 0, 144, 80), e)], 2) for n, k in (("JP", "jp"), ("ANTERIOR", "antes"), ("M2A", "A"), ("M2B", "B"))], 24))
    FD = FO / "M2_D_icones_22nov.png"; pilha(P, 8).save(FD)
    for d in ("D1", "D2"):
        for k in ("A", "B"):
            z(ic[d][k], (0, 0, 144, 80), 48).save(FO / f"M2_D_{d}_icone_48x_M2{k}_22nov.png")
    for d in ("D1", "D2"):
        for k in ("A", "B"):
            dif = (np.array(ic[d]["antes"]).astype(int) != np.array(ic[d][k]).astype(int)).any(-1); ys, xs = np.where(dif)
            print(d, k, "px alterados × anterior:", int(dif.sum()), "x", xs.min(), "–", xs.max(), "y", ys.min(), "–", ys.max())
    for f in (FA, FB_, FC, FD):
        print(f, Image.open(f).size)


if __name__ == "__main__":
    main()
