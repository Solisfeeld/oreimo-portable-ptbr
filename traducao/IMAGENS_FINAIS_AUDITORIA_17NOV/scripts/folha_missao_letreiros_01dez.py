#!/usr/bin/env python3
"""Folha dos letreiros de missão (01/12): JP | EN | PT atual | PT nova (D1 e D2), zooms da "!", da palavra de baixo e de "Missão" D1 × D2;
medições com a MESMA régua (cobertura das letras brancas lida na textura final) para EN, PT atual e PT nova. Recusa sobrescrever.
  build/venv/bin/python folha_missao_letreiros_01dez.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402
from folha_bd_tbg_subtitulo_01dez import FT, FB, amp, rot, col, lin  # noqa: E402

SAI = M.IF / "folhas/MISSAO_letreiros_D1_D2_JP_EN_atual_nova_01dez.png"; MED = M.OUT / "medidas_comparacao.json"


def fundo(a, cor=(40, 40, 40)):
    b = Image.new("RGBA", (a.shape[1], a.shape[0]), cor + (255,)); b.alpha_composite(Image.fromarray(a)); return np.array(b.convert("RGB"))


def nova_png(d, rec):
    return np.array(Image.open(M.OUT / f"d{d}/{rec}.png").convert("RGBA"))


def medir_img(a):
    c = M.cob(a); (t0, t1), (b0, b1) = M.linhas(c)
    return M.medir(M.corta(c, t0, t1)), M.medir(M.corta(c, b0, b1)), (b0, b1)


def caixa_excl(a):
    c = M.cob(a); _, (b0, b1) = M.linhas(c); cb = M.corta(c, b0, b1)
    lab, cp = M.comps(cb, 1); alt = max(d["y1"] - d["y0"] for d in cp); altos = [d for d in cp if d["y1"] - d["y0"] >= 0.45 * alt]
    ds = [d for d in cp if d["x0"] >= altos[-1]["x0"] - 1]
    x0, x1 = min(d["x0"] for d in ds), max(d["x1"] for d in ds); y0, y1 = min(d["y0"] for d in ds), max(d["y1"] for d in ds)
    return x0, x1, y0, y1


def main():
    assert not SAI.exists() and not MED.exists()
    M.D1["gap_missao"] = json.loads((M.OUT / "medidas.json").read_text())["D1"]["parametros"]["missao"]["vao_param"]   # o mesmo da geração
    med = {}; rows = []
    tit = Image.new("RGB", (1900, 34), "white")
    ImageDraw.Draw(tit).text((4, 4), "Letreiros de missão (bd_mstart/mclear/mlost/mcomp) — JP | EN | PT atual | PT nova — D1 e D2 (01/12; candidatas, não formalizadas)", fill=(0, 0, 0), font=FB)
    rows.append(np.array(tit))
    for d in ("1", "2"):
        for rec, txt in M.RECS:
            j, a, n = M.jp_png(d, rec), M.atual_png(d, rec), nova_png(d, rec)
            sep = np.full((j.shape[0] * 2, 10, 3), 255, np.uint8)
            rows.append(rot(np.hstack([amp(fundo(j), 2), sep, amp(fundo(j), 2), sep, amp(fundo(a), 2), sep, amp(fundo(n), 2)]),
                            f"D{d} {rec} — 2× — JP | EN (a linha inglesa do JP; textura idêntica) | PT atual (D1 v1 / D2 v5) | PT nova"))
            tj, bj, _ = medir_img(j); ta, ba, _ = medir_img(a); tn, bn, _ = medir_img(n)
            ex_j, ex_n = caixa_excl(j), caixa_excl(n)
            med[f"D{d}/{rec}"] = dict(EN_baixo=bj, atual_missao=ta, atual_baixo=ba, nova_missao=tn, nova_baixo=bn,
                                     exclamacao=dict(EN=dict(larg=ex_j[1] - ex_j[0] + 1, alt=ex_j[3] - ex_j[2] + 1), nova=dict(larg=ex_n[1] - ex_n[0] + 1, alt=ex_n[3] - ex_n[2] + 1)))
    # zoom da "!": EN × PT nova, 8×
    zs = []
    for d in ("1", "2"):
        for rec, _ in M.RECS:
            j, n = M.jp_png(d, rec), nova_png(d, rec); out = []
            for a in (j, n):
                x0, x1, y0, y1 = caixa_excl(a); out.append(amp(fundo(a)[y0 - 3:y1 + 4, x0 - 4:x1 + 5], 8))
            zs.append(rot(lin(out, gap=20), f"D{d} {rec}: '!' EN | PT nova, 8×"))
    rows += [lin(zs[:4], gap=30), lin(zs[4:], gap=30)]
    # palavra de baixo: EN | PT atual | PT nova, 4×
    for d in ("1", "2"):
        for rec, _ in M.RECS:
            out = []
            for a in (M.jp_png(d, rec), M.atual_png(d, rec), nova_png(d, rec)):
                c = M.cob(a); _, (b0, b1) = M.linhas(c); out.append(amp(fundo(a)[b0 - 2:b1 + 2, 4:252], 4))
            rows.append(rot(col(out, gap=6), f"D{d} {rec}: palavra de baixo — EN | PT atual | PT nova (de cima para baixo), 4×"))
    # "Missão" D1 × D2 (PT nova), 4×, mesma escala
    m1, m2 = nova_png("1", "bd_mstart"), nova_png("2", "bd_mstart")
    c1, c2 = M.cob(m1), M.cob(m2); (t10, t11), _ = M.linhas(c1); (t20, t21), _ = M.linhas(c2)
    rows.append(rot(lin([amp(fundo(m1)[t10 - 3:t11 + 3, 4:236], 4), amp(fundo(m2)[t20 - 3:t21 + 3, 4:236], 4)], gap=30), "\"Missão\" — D1 nova | D2 nova (referência), 4×, mesma escala"))
    a1, a2 = M.atual_png("1", "bd_mstart"), M.atual_png("2", "bd_mstart")
    c1, c2 = M.cob(a1), M.cob(a2); (u10, u11), _ = M.linhas(c1); (u20, u21), _ = M.linhas(c2)
    rows.append(rot(lin([amp(fundo(a1)[u10 - 3:u11 + 3, 4:236], 4), amp(fundo(a2)[u20 - 3:u21 + 3, 4:236], 4)], gap=30), "\"Missão\" — D1 atual (v1) | D2 atual (v5), 4× (antes)"))
    # texto das medidas
    t = ["Medições (mesma régua para todos: cobertura das letras brancas lida na textura final; vão = distância horizontal mínima entre letras vizinhas; traço = 2·área/perímetro):"]
    for d in ("1", "2"):
        for rec, txt in M.RECS:
            x = med[f"D{d}/{rec}"]; e, a, n = x["EN_baixo"], x["atual_baixo"], x["nova_baixo"]
            t.append(f"  D{d} {rec} — baixo: larg EN {e['largura']} / atual {a['largura']} / nova {n['largura']} px · alt. maiúscula {e['altura_maiuscula']} / {a['altura_maiuscula']} / {n['altura_maiuscula']} · "
                     f"vão médio {e['vao_medio']} / {a['vao_medio']} / {n['vao_medio']} · traço {e['traco']} / {a['traco']} / {n['traco']} · traço/altura {e['traco_por_altura']} / {a['traco_por_altura']} / {n['traco_por_altura']} · "
                     f"'!' EN {x['exclamacao']['EN']['larg']}×{x['exclamacao']['EN']['alt']} → nova {x['exclamacao']['nova']['larg']}×{x['exclamacao']['nova']['alt']}")
    for d in ("1", "2"):
        a, n = med[f"D{d}/bd_mstart"]["atual_missao"], med[f"D{d}/bd_mstart"]["nova_missao"]
        t.append(f"  D{d} \"Missão\": atual {a['largura']}×{a['altura']} px, traço {a['traco']}, vão {a['vao_medio']} → nova {n['largura']}×{n['altura']} px, traço {n['traco']}, vão {n['vao_medio']} (x {n['x'][0]}–{n['x'][1]}, y {n['y'][0]}–{n['y'][1]})")
    ex = {d: M.medir(M.baixa(M.missao(d), (M.D1 if d == "1" else M.D2)["W"], (M.D1 if d == "1" else M.D2)["H"])) for d in ("1", "2")}
    med["missao_regua_exata"] = ex
    t.append("  \"Missão\" D1 × D2 na régua EXATA (máscara das letras antes do brilho; o brilho de cada disco muda a leitura acima): "
             + " · ".join(f"D{d} {ex[d]['largura']}×{ex[d]['altura']} px, traço {ex[d]['traco']}, vãos {ex[d]['vaos']} (média {ex[d]['vao_medio']})" for d in ("1", "2")))
    t.append("  '!': D1 = a do inglês do próprio letreiro, 1:1; D2 = a do inglês do próprio letreiro × 0,83 (altura de maiúscula PT 22 px / EN 26,8 px), a mesma escala nos 4.")
    im = Image.new("RGB", (1900, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(SAI); SAI.chmod(0o444)
    MED.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=int)); MED.chmod(0o444)
    for x in t:
        print(x)
    print(SAI)


if __name__ == "__main__":
    main()
