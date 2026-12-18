#!/usr/bin/env python3
"""FOLHAS (22/11) — comparações que faltavam, com os arquivos atuais (nada é redesenhado):
A) tt_cesa D1/D2 (JP · EN D1 · EN D2 · PT) · B) fluxograma D2 fl_info2/fl_info + halo · C) minijogo (bd_tbg D2, bd_m* D1/D2, capturas dos acentos)."""
import csv, io, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); A = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"; OUT = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
PX = A / "png"; rot, pilha, lado = FL.rot, FL.pilha, FL.lado
MAN = list(csv.DictReader(io.StringIO((OUT / "MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv").read_text(encoding="utf-8")), delimiter="\t"))
REC = {d: list(csv.DictReader(open(A / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t")) for d in "12"}
F14 = {r["caminho"]: r["px"] for r in csv.DictReader(open(A / "ocorrencias_pt_f14_d2.tsv", encoding="utf-8"), delimiter="\t")}


def img(h):
    return Image.open(PX / f"{h}.png").convert("RGBA")


def sob(im, cor=(40, 40, 40)):
    bg = Image.new("RGBA", im.size, cor + (255,)); bg.alpha_composite(im); return bg.convert("RGB")


def rec(d, fim):
    return next(x for x in REC[d] if x["chave"].endswith(fim))


def man(d, r):
    return next(x for x in MAN if x["disco"] == d and x["recurso"] == r)


def tinta(a, b):
    d = (np.array(a).astype(int) != np.array(b).astype(int)).any(-1); ys, xs = np.where(d)
    return f"px ≠ JP {int(d.sum())}, região x {xs.min()}–{xs.max()} y {ys.min()}–{ys.max()}" if d.any() else "= JP"


def main():
    # A) tt_cesa
    jp = sob(img("10423b7ea86ac542bbf40df9644fbc5b")); en2 = sob(img("f544616f898330170ae5fe677b9098f6"))
    pt = sob(Image.open(OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png").convert("RGBA")); r1 = man("1", "first.dat:logo/tt_cesa.gim"); r2 = man("2", "first.dat:logo/tt_cesa.gim")
    P = [rot("A — TELA DE INFORMAÇÕES first.dat logo/tt_cesa.gim (512×272) · D1 e D2 · JP · EN (D1 = JP; D2 próprio) · PT candidata (a MESMA nos 2 discos) · texto e site inalterados", 3200, FL.FB, 22),
         rot(f"PT D1 md5 {r1['md5']} · D2 md5 {r2['md5']} (iguais) · {r1['aprovacao_visual'][:170]} · {tinta(pt, jp)}", 3200, FL.FT, 16),
         lado([pilha([rot(n, 512), im], 2) for n, im in (("JP (D1 e D2)", jp), ("EN D1 (= JP)", sob(img("10423b7ea86ac542bbf40df9644fbc5b"))), ("EN D2", en2), ("PT candidata (D1 e D2)", pt))], 20),
         rot("créditos da equipe Solisfeeld e endereço do site (PT, 3×) · trecho equivalente do EN D2 (créditos Rinjinbu + link, 2×)", 3200, FL.FB, 18),
         lado([z(pt, (40, 10, 470, 175), 3), z(en2, (90, 20, 500, 255), 2)], 30)]
    oA = OUT / "folhas/RESTANTES_A_tt_cesa_D1_D2_22nov.png"; pilha(P, 10).save(oA)
    # B) fluxograma D2
    r = man("2", "fl_info2.gim + fl_info2.gim.gz"); cand = Image.open(r["caminho_completo"]).convert("RGBA")
    j2, e2 = img(rec("2", "image_main/fl_info2.gim")["px_jp"]), img(rec("2", "image_main/fl_info2.gim")["px_en"]); f2 = img(F14["image_main/fl_info2.gim"])
    j1, e1 = img(rec("2", "image_main/fl_info.gim")["px_jp"]), img(rec("2", "image_main/fl_info.gim")["px_en"]); f1 = img(F14["image_main/fl_info.gim"])
    def alfa(im):
        a = np.array(im)[..., 3]; return Image.fromarray(np.stack([a] * 3, -1).astype(np.uint8))
    P = [rot("B — FLUXOGRAMA D2: fl_info2 (256×196; RES.DAT image_main/fl_info2.gim + image_title/fl_info2.gim.gz) e fl_info (256×136) · decidir SÓ o halo", 3200, FL.FB, 22),
         rot(f"candidata (manifesto) md5 {r['md5']}: {r['aprovacao_visual'][:260]}", 3200, FL.FT, 15),
         rot("fl_info2 — JP · EN · PT candidata (manifesto) · PT da F14 (build atual) — sobre fundo escuro e claro · canal alfa (o halo é a área semitransparente em volta das letras)", 3200, FL.FB, 16)]
    for cor in ((40, 40, 40), (235, 235, 235)):
        P.append(lado([pilha([rot(n, 512), z(sob(im, cor), (0, 0) + im.size, 2)], 2) for n, im in (("JP", j2), ("EN", e2), ("PT candidata", cand), ("PT F14", f2))], 16))
    P.append(lado([pilha([rot(f"alfa {n}", 512), z(alfa(im), (0, 0) + im.size, 2)], 2) for n, im in (("JP", j2), ("EN", e2), ("PT candidata", cand))], 16))
    P.append(rot("halo — ampliação 6× da palavra (fundo escuro): JP · PT candidata", 3200, FL.FB, 16))
    bx = (60, 0, 200, 40)
    P.append(lado([z(sob(im), bx, 6) for im in (j2, cand)], 20))
    P.append(rot(f"fl_info (256×136; image_main/fl_info.gim + image_title/fl_info.gim.gz) — JP · EN · PT da F14 (sem aprovação registrada no D2) · {tinta(sob(f1), sob(j1))}", 3200, FL.FB, 16))
    P.append(lado([pilha([rot(n, 512), z(sob(im), (0, 0) + im.size, 2)], 2) for n, im in (("JP", j1), ("EN", e1), ("PT F14", f1))], 16))
    oB = OUT / "folhas/RESTANTES_B_fluxograma_D2_halo_22nov.png"; pilha(P, 10).save(oB)
    # C) minijogo
    P = [rot("C — MINIJOGO (quebra-blocos): bd_tbg (D2) · letreiros de missão bd_mstart/mclear/mlost/mcomp (D1 e D2) · glifo 'Á' (capturas existentes) · nada redesenhado", 3200, FL.FB, 22)]
    t = rec("2", "bd_tbg.gim"); tj = img(t["px_jp"]); tf = img(F14["image_block/title/bd_tbg.gim"])
    P.append(rot(f"bd_tbg D2 (512×272; RES.DAT image_block/title/bd_tbg.gim) — JP (= EN) · PT da F14 (construtor do D2; sem aprovação registrada) · {tinta(sob(tf), sob(tj))}", 3200, FL.FB, 16))
    P.append(lado([pilha([rot(n, 512), sob(im)], 2) for n, im in (("JP = EN", tj), ("PT F14", tf))], 20))
    for d in "12":
        q = []
        for nome in ("bd_mstart", "bd_mclear", "bd_mlost", "bd_mcomp"):
            rr = rec(d, f"{nome}.gim"); m = man(d, f"{nome}.gim"); c = Image.open(m["caminho_completo"]).convert("RGBA")
            q.append(pilha([rot(f"D{d} {nome} — JP · EN · PT candidata ({m['candidata_escolhida'].split('/')[-1]})", 3 * c.size[0] * 2 + 30, FL.FB, 13),
                            lado([z(sob(im), (0, 0) + im.size, 2) for im in (img(rr["px_jp"]), img(rr["px_en"]), c)], 8),
                            rot(f"md5 {m['md5']} · {m['aprovacao_visual'][:90]}", 3 * c.size[0] * 2 + 30, FL.FT, 12)], 2))
        P.append(lado(q, 24))
    cap = sorted((ROOT / "testes/visuais/v83_acentos/caixas").glob("*.png"))
    P.append(rot("glifo 'Á' — capturas do jogo já existentes (testes/visuais/v83_acentos: caixa de teste com À Á Â Ã Ç É Ê Í Ó Ô Õ Ú Ü …), ISO de inspeção com a FONTE.PGF candidata", 3200, FL.FB, 16))
    P.append(lado([pilha([rot(p.name, 480), Image.open(p).convert("RGB")], 2) for p in cap[:4]], 12))
    oC = OUT / "folhas/RESTANTES_C_minijogo_22nov.png"; pilha(P, 10).save(oC)
    for o in (oA, oB, oC):
        print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
