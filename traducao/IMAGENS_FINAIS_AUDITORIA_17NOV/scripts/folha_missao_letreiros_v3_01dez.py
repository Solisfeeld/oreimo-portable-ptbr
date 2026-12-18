#!/usr/bin/env python3
"""Folha dos letreiros de missão v3 (01/12): os 8 letreiros JP | EN | PT atual (v2) | Figma (D1: amostra E; D2: amostra A) | PT nova
(D1 = v3, letras do inglês do D1; D2 = v2, sem mudança) em 1× e 2×; palavra de baixo do D1 a 4× (EN | Figma E | v2 Anton | v3);
bordas do D1 (JP | v2 | v3); medições com a mesma régua (EN × nova) e perfil do brilho. Recusa sobrescrever.
  build/venv/bin/python folha_missao_letreiros_v3_01dez.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402
import missao_letreiros_v3_01dez as V3  # noqa: E402
import folha_missao_letreiros_v2_01dez as F2  # noqa: E402
from folha_bd_tbg_subtitulo_01dez import FT, FB, amp, rot, col, lin  # noqa: E402

SAI = M.IF / "folhas/MISSAO_letreiros_v3_D1_letras_do_ingles_01dez.png"; MED = V3.OUT / "medidas_comparacao.json"
V2 = M.IF / "candidatas/missao_01dez_v2"
FIG_D1 = M.IF / "referencias_mike/figma_missao_d1_01dez/amostra_E.webp"
PAINEIS_D1 = [(17, 439), (534, 956), (1051, 1473), (1566, 1988)]


def figma_d1(i, W, H):
    a = Image.open(FIG_D1).convert("RGB"); y0, y1 = PAINEIS_D1[i]
    return np.array(a.crop((0, y0, 1256, y1 + 1)).resize((W, H), Image.LANCZOS))


def le(p):
    return np.array(Image.open(p).convert("RGBA"))


def nova(d, rec):
    return le((V3.OUT if d == "1" else V2) / f"d{d}/{rec}.png")


def main():
    assert not SAI.exists() and not MED.exists()
    med = json.loads((V3.OUT / "medidas.json").read_text()); comp = {}; rows = []
    tit = Image.new("RGB", (2000, 34), "white")
    ImageDraw.Draw(tit).text((4, 4), "Letreiros de missão v3 — JP | EN | PT atual (v2) | Figma (D1 amostra E, D2 amostra A) | PT nova (D1 v3; D2 = v2, sem mudança) — 01/12, nada formalizado", fill=(0, 0, 0), font=FB)
    rows.append(np.array(tit))
    for d in ("1", "2"):
        for i, (rec, txt) in enumerate(M.RECS):
            j, a, n = M.jp_png(d, rec), le(V2 / f"d{d}/{rec}.png"), nova(d, rec); H, W = j.shape[:2]
            f = figma_d1(i, W, H) if d == "1" else F2.figma(i, W, H)
            cols = [F2.fundo(j), F2.fundo(j), F2.fundo(a), f, F2.fundo(n)]
            s1 = np.full((H, 8, 3), 255, np.uint8); s2 = np.full((H * 2, 12, 3), 255, np.uint8)
            rows.append(rot(lin([np.hstack(sum([[c, s1] for c in cols], [])[:-1]), np.hstack(sum([[amp(c, 2), s2] for c in cols], [])[:-1])], gap=30),
                            f"D{d} {rec} — 1× e 2×: JP | EN | PT atual (v2) | Figma {'E' if d == '1' else 'A'} | PT nova{' (= v2)' if d == '2' else ' (v3)'}"))
            c = M.cob(n); _, (b0, b1) = M.linhas(c); mn = M.medir(M.corta(c, b0, b1))
            ce = M.cob(j); _, (e0, e1) = M.linhas(ce); me = M.medir(M.corta(ce, e0, e1))
            ca = M.cob(a); _, (a0, a1) = M.linhas(ca); ma = M.medir(M.corta(ca, a0, a1))
            pj, pn = F2.perfil(j), F2.perfil(n)
            comp[f"D{d}/{rec}"] = dict(EN=me, atual_v2=ma, nova=mn, perfil_alfa_JP=pj[0], perfil_alfa_nova=pn[0],
                                       dif_media_alfa=round(float(np.mean(np.abs(np.array(pj[0]) - np.array(pn[0])))), 1),
                                       cor_JP=pj[1], cor_nova=pn[1], bordas=V3.V.borda_alfa(n), bordas_JP=V3.V.borda_alfa(j))
    for i, (rec, txt) in enumerate(M.RECS):
        j, a, n = M.jp_png("1", rec), le(V2 / f"d1/{rec}.png"), nova("1", rec); H, W = j.shape[:2]
        f = figma_d1(i, W, H)
        rows.append(rot(col([amp(F2.fundo(j)[46:88], 4), amp(f[46:88], 4), amp(F2.fundo(a)[46:88], 4), amp(F2.fundo(n)[46:88], 4)], gap=6),
                        f"D1 {rec} — palavra de baixo, 4× (de cima para baixo): EN | Figma E | v2 (Anton) | nova v3 (letras do próprio inglês do D1)"))
    for rec, _ in M.RECS:
        out = []
        for a in (M.jp_png("1", rec), le(V2 / f"d1/{rec}.png"), nova("1", rec)):
            out.append(lin([amp(F2.fundo(a, (90, 90, 90))[0:14], 4), amp(F2.fundo(a, (90, 90, 90))[74:88], 4)], gap=20))
        rows.append(rot(col(out, gap=6), f"D1 {rec} — bordas (fundo cinza), 4×: linhas 0–13 | 74–87 — de cima para baixo: JP | v2 | v3"))
    t = ["Medições (mesma régua para EN, atual e nova: cobertura das letras brancas lida na textura final):",
         "  D1: amostra do Figma mais próxima do inglês = E (IoU 0,828 no trecho 'Complet'; D 0,820, C 0,779, A 0,743, B 0,673). As letras vêm da própria linha inglesa do D1 "
         "(n = u girado, d = p girado, I = l), no tamanho original (sem reamostrar), vão 2 px."]
    for d in ("1", "2"):
        for rec, _ in M.RECS:
            c = comp[f"D{d}/{rec}"]; e, a, n = c["EN"], c["atual_v2"], c["nova"]; b, bj = c["bordas"], c["bordas_JP"]
            t.append(f"  D{d} {rec}: baixo — alt. maiúscula EN {e['altura_maiuscula']} / v2 {a['altura_maiuscula']} / nova {n['altura_maiuscula']} · traço {e['traco']} / {a['traco']} / {n['traco']} · "
                     f"traço/altura {e['traco_por_altura']} / {a['traco_por_altura']} / {n['traco_por_altura']} · vão médio {e['vao_medio']} / {a['vao_medio']} / {n['vao_medio']} · larg {e['largura']} / {a['largura']} / {n['largura']} · "
                     f"brilho dif. {c['dif_media_alfa']} · bordas (2ª/penúlt.) JP {bj['linha1']}/{bj['penultima']} nova {b['linha1']}/{b['penultima']}")
    t.append("  D1 posição vertical: " + " · ".join(f"{k} 'Missão' y {v['missao_topo_y']}, base {v['base_palavra_y']}" for k, v in med["D1"]["posicao"].items())
             + f" · brilho deslocado {med['D1']['desloc_brilho_px']} px")
    im = Image.new("RGB", (2000, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(SAI); SAI.chmod(0o444)
    MED.write_text(json.dumps(comp, ensure_ascii=False, indent=1, default=int)); MED.chmod(0o444)
    for x in t:
        print(x)
    print(SAI)


if __name__ == "__main__":
    main()
