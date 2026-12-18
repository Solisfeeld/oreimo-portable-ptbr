#!/usr/bin/env python3
"""Folha dos letreiros de missão v2 (01/12): JP × EN × PT atual (candidata 01/12) × referência do Figma (amostra A; só D2) × nova (v2),
1× e 2×; zoom da tipografia do D2 (4×); acabamento do brilho (bordas do D1, margem direita de "Fracassada!" no D2) e perfil do brilho
por distância (JP × nova). Recusa sobrescrever.   build/venv/bin/python folha_missao_letreiros_v2_01dez.py"""
import json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import missao_letreiros_01dez as M  # noqa: E402
import missao_letreiros_v2_01dez as V  # noqa: E402
from folha_bd_tbg_subtitulo_01dez import FT, FB, amp, rot, col, lin  # noqa: E402

SAI = M.IF / "folhas/MISSAO_letreiros_v2_JP_EN_atual_Figma_nova_01dez.png"; MED = V.OUT / "medidas_comparacao.json"
FIG = M.IF / "referencias_mike/figma_missao_01dez/amostra_A.webp"
PAINEIS = (0, 594, 1190, 1788)


def fundo(a, cor=(40, 40, 40)):
    b = Image.new("RGBA", (a.shape[1], a.shape[0]), cor + (255,)); b.alpha_composite(Image.fromarray(a)); return np.array(b.convert("RGB"))


def figma(i, W, H):
    """painel i da amostra A, sem o branco da página, levado ao tamanho da textura (o Figma exportou a ~0,75×)"""
    a = np.array(Image.open(FIG).convert("RGB")).astype(int)[0:94, PAINEIS[i]:PAINEIS[i] + 200].copy()
    claro = a.min(-1) > 200; lab, _ = ndi.label(claro)
    borda = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}; a[np.isin(lab, list(borda))] = 40
    esc = (a.sum(-1) < 200).mean(1); rows = np.where(esc > 0.3)[0]; cols = np.where((a.sum(-1) < 200).mean(0) > 0.3)[0]
    p = a[rows.min():rows.max() + 1, cols.min():cols.max() + 1].astype(np.uint8)
    return np.array(Image.fromarray(p).resize((W, H), Image.LANCZOS))


def le(p):
    return np.array(Image.open(p).convert("RGBA"))


def perfil(a):
    let = (a[..., :3].min(2) > 235) & (a[..., 3] > 230); dt = cv2.distanceTransform((~let).astype(np.uint8), cv2.DIST_L2, 5)
    alf = [float(a[..., 3][(dt > k - 0.5) & (dt <= k + 0.5)].mean()) for k in range(1, 11)]
    perto = (dt >= 2) & (dt <= 4) & (a[..., 3] > 60)
    return [round(x, 1) for x in alf], [int(v) for v in np.median(a[perto][:, :3], 0)]


def main():
    assert not SAI.exists() and not MED.exists()
    med = json.loads((V.OUT / "medidas.json").read_text()); comp = {}
    rows = []
    tit = Image.new("RGB", (2000, 34), "white")
    ImageDraw.Draw(tit).text((4, 4), "Letreiros de missão v2 — JP | EN | PT atual (candidata 01/12) | referência Figma (amostra A, só D2) | PT nova — 01/12 (candidatas; nada formalizado)", fill=(0, 0, 0), font=FB)
    rows.append(np.array(tit))
    for d in ("1", "2"):
        for i, (rec, txt) in enumerate(M.RECS):
            j, a, n = M.jp_png(d, rec), le(V1p(d, rec)), le(V.OUT / f"d{d}/{rec}.png")
            H, W = j.shape[:2]
            f = figma(i, W, H) if d == "2" else np.full((H, W, 3), 255, np.uint8)
            cols = [fundo(j), fundo(j), fundo(a), f, fundo(n)]
            sep1 = np.full((H, 8, 3), 255, np.uint8); sep2 = np.full((H * 2, 12, 3), 255, np.uint8)
            linha1 = np.hstack(sum([[c, sep1] for c in cols], [])[:-1])
            linha2 = np.hstack(sum([[amp(c, 2), sep2] for c in cols], [])[:-1])
            rows.append(rot(lin([linha1, linha2], gap=30), f"D{d} {rec} — 1× (esquerda) e 2× (direita): JP | EN | PT atual | Figma A{' (não há para o D1)' if d == '1' else ''} | PT nova"))
            pj, pn = perfil(j), perfil(n)
            comp[f"D{d}/{rec}"] = dict(perfil_alfa_JP=pj[0], perfil_alfa_nova=pn[0], cor_brilho_2a4px_JP=pj[1], cor_brilho_2a4px_nova=pn[1],
                                       dif_media_alfa=round(float(np.mean(np.abs(np.array(pj[0]) - np.array(pn[0])))), 1), bordas=med[f"D{d}"][rec]["borda"], bordas_JP=med[f"D{d}"][rec]["borda_jp"])
    # D2: tipografia da palavra de baixo, 4×: EN | Figma A | candidata 01/12 (Bowlby One) | nova (letras do inglês)
    for i, (rec, txt) in enumerate(M.RECS):
        j, a, n = M.jp_png("2", rec), le(V1p("2", rec)), le(V.OUT / f"d2/{rec}.png"); H, W = j.shape[:2]
        f = figma(i, W, H); y0, y1 = 50, 92
        rows.append(rot(col([amp(fundo(j)[y0:y1], 4), amp(f[y0:y1], 4), amp(fundo(a)[y0:y1], 4), amp(fundo(n)[y0:y1], 4)], gap=6),
                        f"D2 {rec} — palavra de baixo, 4× (de cima para baixo): EN | Figma A | candidata 01/12 (Bowlby One) | nova (letras do próprio inglês)"))
    # D1: bordas de cima e de baixo, 4×: JP | atual | nova
    for rec, _ in M.RECS:
        out = []
        for a in (M.jp_png("1", rec), le(V1p("1", rec)), le(V.OUT / f"d1/{rec}.png")):
            out.append(lin([amp(fundo(a, (90, 90, 90))[0:14], 4), amp(fundo(a, (90, 90, 90))[74:88], 4)], gap=20))
        rows.append(rot(col(out, gap=6), f"D1 {rec} — bordas (fundo cinza para ver o corte), 4×: linhas 0–13 | 74–87 — de cima para baixo: JP | atual | nova"))
    # D2: margem direita de "Fracassada!", 4×
    out = [amp(fundo(a, (90, 90, 90))[40:100, 176:256], 4) for a in (M.jp_png("2", "bd_mlost"), le(V1p("2", "bd_mlost")), le(V.OUT / "d2/bd_mlost.png"))]
    rows.append(rot(lin(out, gap=20), "D2 bd_mlost — margem direita (x 176–255), fundo cinza, 4×: JP | atual | nova"))
    t = ["Medições:"]
    p2 = med["D2"]["parametros"]
    t.append(f"  D2 tipografia: amostra do Figma mais próxima do inglês = A (IoU 0,604 no trecho 'Complet'; C 0,602, E 0,590, D 0,534, B 0,508). Fonte livre mais próxima do inglês: Bowlby One (IoU 0,725; a da candidata 01/12);")
    t.append(f"  nenhuma reproduz o desenho Gill Sans Ultra Bold → as letras vêm da própria linha inglesa (n = u girado, d = p girado, I = l), escala {p2['escala_glifos_en']} (maiúscula ~{round(26.8 * p2['escala_glifos_en'], 1)} px; a maior em que 'Fracassada!' cabe com o brilho), vão do inglês.")
    for d in ("1", "2"):
        for rec, _ in M.RECS:
            c = comp[f"D{d}/{rec}"]; b, bj = c["bordas"], c["bordas_JP"]
            t.append(f"  D{d} {rec}: alfa do brilho por distância 1–10 px — JP {c['perfil_alfa_JP'][:8]} | nova {c['perfil_alfa_nova'][:8]} (dif. média {c['dif_media_alfa']}); cor junto da letra JP {c['cor_brilho_2a4px_JP']} | nova {c['cor_brilho_2a4px_nova']}; "
                     f"bordas (2ª linha/penúltima/col. dir.) JP {bj['linha1']}/{bj['penultima']}/{bj['col_dir']} | nova {b['linha1']}/{b['penultima']}/{b['col_dir']}")
    if "posicao" in med["D1"]:
        t.append("  D1 posição vertical (tipografia inalterada): " + " · ".join(f"{k} 'Missão' y {v['missao_topo_y']}, base {v['base_palavra_y']}" for k, v in med["D1"]["posicao"].items()))
    im = Image.new("RGB", (2000, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(SAI); SAI.chmod(0o444)
    MED.write_text(json.dumps(comp, ensure_ascii=False, indent=1)); MED.chmod(0o444)
    for x in t:
        print(x)
    print(SAI)


def V1p(d, rec):
    return M.OUT / f"d{d}/{rec}.png"


if __name__ == "__main__":
    main()
