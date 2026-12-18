#!/usr/bin/env python3
"""FOLHA — itens que só precisam de FORMALIZAÇÃO (21/11): cabeçalhos dos Extras (D1 et_bg; D2 et_bg2 e et_bg) e ícones pequenos 64×48
dos Records aprovados ORN102/ORN103/ORN149. Só leitura: candidatas existentes (manifesto de 21/11, hashes conferidos), originais JP/EN.
Transparência: composta sobre xadrez cinza. Sem interpolação.
  build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/scripts/folha_formalizacao.py
"""
import csv, hashlib, sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); IMG = ROOT / "build/imagens"; AUD = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
sys.path.insert(0, str(AUD / "scripts"))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
OUT = ROOT / "traducao/PREPARACAO_FINAL_21NOV/folhas"; OUT.mkdir(parents=True, exist_ok=True)
MAN = {(r["disco"], r["recurso"]): r for r in csv.DictReader(open(AUD / "MANIFESTO_IMAGENS_FINAIS_21NOV.tsv", encoding="utf-8"), delimiter="\t")}


def xadrez(w, h, t=4):
    a = np.full((h, w, 3), 200, np.uint8); yy, xx = np.mgrid[0:h, 0:w]; a[((yy // t + xx // t) % 2) == 0] = 160; return Image.fromarray(a)


def comp(p):
    im = Image.open(p).convert("RGBA"); bg = xadrez(*im.size).convert("RGBA"); return Image.alpha_composite(bg, im).convert("RGB")


def z(im, box, e):
    c = im.crop(box); return c.resize((c.size[0] * e, c.size[1] * e), Image.NEAREST)


def cand(disco, recurso):
    r = MAN[(disco, recurso)]; p = ROOT / r["candidata_escolhida"]
    assert hashlib.md5(p.read_bytes()).hexdigest() == r["md5"], f"hash diferente do manifesto: {p}"
    return p, r


def cabecalho(titulo, jp, en, disco, recurso, nota):
    p, r = cand(disco, recurso); J, E, Pt = comp(jp), comp(en), comp(p)
    a, b = np.array(Image.open(jp).convert("RGBA")).astype(int), np.array(Image.open(p).convert("RGBA")).astype(int); d = (a != b).any(-1)
    y0, y1, x0, x1 = 156, 178, 30, 470                                   # faixa do texto do cabeçalho (a mesma nos 3)
    fora = d.copy(); fora[y0:y1, x0:x1] = False; dif_fora = np.abs(a - b)[fora].max() if fora.any() else 0
    P = [rot(f"{titulo} — candidata {r['candidata_escolhida']} (md5 {r['md5'][:12]}…) · × JP: {int(d[y0:y1, x0:x1].sum())} px na faixa do texto (y {y0}–{y1 - 1}); "
             f"{int(fora.sum())} px fora dela, diferença máx. {int(dif_fora)} níveis (requantização da paleta P8)", 2400, FL.FB, 18),
         rot("   estado: " + r["aprovacao_visual"][:260], 2400), rot("   " + nota, 2400)]
    P.append(lado([pilha([rot(t, 480), im.crop((0, 0, 480, 272))], 0) for t, im in (("JP", J), ("EN", E), ("PT candidata", Pt))], 20))
    for e in (4, 8):
        P.append(rot(f"{e}× (x {x0}–{x1}, y {y0}–{y1}) — JP · EN · PT", 2400, FL.FB, 16))
        P.append(pilha([pilha([rot(t, (x1 - x0) * e), z(im, (x0, y0, x1, y1), e)], 0) for t, im in (("JP", J), ("EN", E), ("PT", Pt))], 6))
    return pilha(P, 8)


def icones():
    P = [rot("ÍCONES PEQUENOS 64×48 dos Records APROVADOS (Lista O.R.E.) — JP · EN · PT · e o ícone 128 aprovado como referência", 2400, FL.FB, 18)]
    for n, nome in (("102", "ALUNA DO / FUNDAMENTAL"), ("103", "ALUNA DO / ENSINO MÉDIO"), ("149", "PODRE")):
        pm, rm = cand("2", f"image_main/ORN{n}.gim"); po, ro = cand("2", f"image_ornament/ORN{n}.gim")
        jp, en = IMG / f"disco2/jp/image_main__ORN{n}.gim.png", IMG / f"disco2/en/image_main__ORN{n}.gim.png"
        P.append(rot(f"ORN{n} — {nome} · pequeno: {rm['aprovacao_visual'][:90]} (md5 {rm['md5'][:10]}…) · ícone 128: {ro['aprovacao_visual'][:70]}", 2400, FL.FB, 16))
        linhas = []
        for e in (1, 4, 8):
            linhas.append(lado([pilha([rot(f"{t} {e}×", max(90, 64 * e)), comp(p).resize((64 * e, 48 * e), Image.NEAREST)], 0)
                                for t, p in (("JP", jp), ("EN", en), ("PT", pm))], 12))
        linhas.append(pilha([rot("ícone 128 APROVADO 2×", 256), comp(po).resize((256, 256), Image.NEAREST)], 0))
        P.append(lado(linhas, 30))
    return pilha(P, 8)


def main():
    blocos = [cabecalho("D1 et_bg (cabeçalho dos Extras)", IMG / "jp/image_title__image_title__et_bg.gim.gz.png", IMG / "en/image_title__image_title__et_bg.gim.gz.png", "1", "et_bg.gim.gz",
                        "lettering pixel a pixel (variante A, tom cheio) APROVADO VISUALMENTE em 20/11 (\"ficou boa\"; \"as duas versões ficaram perfeitas\") — falta só a aprovação final"),
              cabecalho("D2 et_bg2 (cabeçalho dos Extras do D2)", IMG / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png", IMG / "disco2/en/image_title__image_title__et_bg2.gim.gz.png", "2", "et_bg2.gim.gz",
                        "mesma fonte e acabamento do D1; \"nai_omake\" com o '_' do JP (20/11) — tipografia aprovada em 20/11, falta só a aprovação final"),
              cabecalho("D2 et_bg (2º cabeçalho do D2) — ATENÇÃO: versão de 17/11, NÃO refeita no estilo aprovado em 20/11", IMG / "disco2/jp/image_title__image_title__et_bg.gim.gz.png",
                        IMG / "disco2/en/image_title__image_title__et_bg.gim.gz.png", "2", "et_bg.gim.gz",
                        "não estava na lista dos 19: o manifesto registra 'D2 et_bg: versão de 17/11 — aguarda aprovação final' → decidir se fica assim ou se recebe o lettering aprovado"),
              icones()]
    titulo = rot("FORMALIZAÇÃO — itens já aprovados visualmente ou derivados de aprovados (21/11; nada refeito; nada promovido)", 2400, FL.FB, 26)
    for nome, b in zip(("1_D1_et_bg", "2_D2_et_bg2", "3_D2_et_bg_17nov", "4_icones_pequenos_102_103_149"), blocos):
        o = OUT / f"FORMALIZACAO_{nome}.png"; pilha([titulo, b], 12).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
