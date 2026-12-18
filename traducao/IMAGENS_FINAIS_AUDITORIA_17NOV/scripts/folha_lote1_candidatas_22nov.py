#!/usr/bin/env python3
"""FOLHAS (22/11) — lote 1 de candidatas prontas (nada alterado): D2 ORN123/124/146/155 (128 · pequeno 64×48 · cut-in) e
D2 CG201C + balão KIFK_0028TD. JP · EN · PT em resolução nativa e 2× (ícones), contagem de px ≠ JP e ≠ EN, caixa da região
alterada e mapa (magenta = PT ≠ EN; ciano = PT = EN mas ≠ JP)."""
import csv, io, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); A = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"; OUT = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
MAN = list(csv.DictReader(io.StringIO((OUT / "MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv").read_text(encoding="utf-8")), delimiter="\t"))
REC = list(csv.DictReader(open(A / "recursos_d2.tsv", encoding="utf-8"), delimiter="\t"))


def linha(rec):
    return next(r for r in MAN if r["disco"] == "2" and r["recurso"] == rec)


def orig(fim, lado_):
    r = [x for x in REC if x["chave"].endswith(fim)]
    return (Image.open(A / "png" / f"{r[0][lado_]}.png").convert("RGBA"), r[0]) if r else (None, None)


def sobre(im, cor=(90, 90, 90)):
    bg = Image.new("RGBA", im.size, cor + (255,)); bg.alpha_composite(im); return bg.convert("RGB")


def medir(jp, en, pt):
    a, j, e = (np.array(x).astype(int) for x in (pt, jp, en))
    dj, de = (a != j).any(-1), (a != e).any(-1)
    ys, xs = np.where(dj)
    m = (np.array(sobre(jp)).astype(float) * 0.35 + 150).astype(np.uint8); m[dj & ~de] = (0, 200, 220); m[de] = (230, 0, 130)
    return dict(px_dif_JP=int(dj.sum()), px_dif_EN=int(de.sum()), caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if dj.any() else None), Image.fromarray(m)


def bloco(titulo, rec, fim, escala, nota):
    r = linha(rec); jp, rr = orig(fim, "px_jp"); en, _ = orig(fim, "px_en"); pt = Image.open(r["caminho_completo"]).convert("RGBA")
    med, mapa = medir(jp, en, pt); w = pt.size[0] * escala
    cab = [rot(f"{titulo} — {rec} ({pt.size[0]}×{pt.size[1]}) · caminho: {rr['chave']} · ocorrências: {rr['ocorrencias']}", 4 * w + 120, FL.FB, 15),
           rot(f"PT ≠ JP: {med['px_dif_JP']} px · PT ≠ EN: {med['px_dif_EN']} px · região alterada {med['caixa']} · md5 {r['md5']} · {nota}", 4 * w + 120, FL.FT, 13),
           rot(f"manifesto: {r['aprovacao_visual'][:150]}", 4 * w + 120, FL.FT, 13)]
    ims = [("JP", sobre(jp)), ("EN", sobre(en)), ("PT candidata", sobre(pt)), ("mapa (magenta ≠ EN; ciano = EN ≠ JP)", mapa)]
    return pilha(cab + [lado([pilha([rot(n, max(110, w)), z(im, (0, 0) + im.size, escala)], 2) for n, im in ims], 12)], 3), med


def main():
    P = [rot("LOTE 1 — RECORDS DO D2 (O.R.E.): ORN123 · ORN124 · ORN146 · ORN155 — 128 (Lista O.R.E.) · pequeno 64×48 · cut-in (obtenção em cena) · nada alterado", 3800, FL.FB, 24)]
    NOTA = {"123": "decisão do Mike: cópia do EN (interjeição 'Ufuu~n')", "124": "decisão do Mike: cópia do EN", "146": "decisão do Mike: cópia do EN",
            "155": "texto PT 'GOLPE ESPECIAL' (fonte do LUTAR/DEFENDER, 14 px)"}
    resumo = []
    for n in ("123", "124", "146", "155"):
        P.append(rot(f"ORN{n} — {NOTA[n]}", 3800, FL.FB, 20)); q = []
        for t, rec, fim, e in (("128", f"image_ornament/ORN{n}.gim", f"image_ornament/ORN{n}.gim", 2), ("pequeno", f"image_main/ORN{n}.gim", f"image_main/ORN{n}.gim", 3),
                               ("cut-in", f"CUT_ORN{n}.gim", f"CUT_ORN{n}.gim", 2)):
            b, med = bloco(t, rec, fim, e, NOTA[n] if t == "128" else ("derivado do 128" if t == "pequeno" else "128 + 'Pegou!' final aprovado")); q.append(b); resumo.append((rec, med))
        P.append(lado(q, 30))
    o1 = OUT / "folhas/LOTE1_records_123_124_146_155_22nov.png"; pilha(P, 10).save(o1)
    P = [rot("LOTE 1 — D2 CG201C (image_event/CG201C.gim) e balão de réplica KIFK_0028TD (image_tukkomi/KIFK_0028TD.gim) · nada alterado", 3800, FL.FB, 24)]
    for rec, fim, nota, bx, cor in (("CG201C.gim", "image_event/CG201C.gim", "cópia do lettering 'Gya—' desenhado pelo Mike", None, (90, 90, 90)),
                                    ("KIFK_0028TD.gim", "image_tukkomi/KIFK_0028TD.gim", "contorno verde → laranja da borda (pedido do Mike)", None, (40, 40, 40))):
        b, med = bloco("D2", rec, fim, 1, nota); P.append(b); resumo.append((rec, med))
        r = linha(rec); jp, _ = orig(fim, "px_jp"); en, _ = orig(fim, "px_en"); pt = Image.open(r["caminho_completo"]).convert("RGBA")
        c = med["caixa"]; c = (max(0, c[0] - 6), max(0, c[1] - 6), min(pt.size[0], c[2] + 7), min(pt.size[1], c[3] + 7))
        e = max(1, min(4, 1400 // max(1, c[2] - c[0])))
        P.append(rot(f"ampliação da região alterada {c} — {e}×", 3800, FL.FB, 16))
        P.append(lado([pilha([rot(n, (c[2] - c[0]) * e), z(sobre(im, cor), c, e)], 2) for n, im in (("JP", jp), ("EN", en), ("PT candidata", pt))], 16))
    o2 = OUT / "folhas/LOTE1_CG201C_KIFK_0028TD_22nov.png"; pilha(P, 12).save(o2)
    for rec, m in resumo:
        print(rec, m)
    print(o1, Image.open(o1).size); print(o2, Image.open(o2).size)


if __name__ == "__main__":
    main()
