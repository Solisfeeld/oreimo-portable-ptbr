#!/usr/bin/env python3
"""FOLHA (22/11) — as 3 ocorrências do fundo da tela de Extras: D1 et_bg, D2 et_bg, D2 et_bg2. JP · EN · PT nos builds existentes
(entrega D1 01/11, candidata D1 13/11, F14 D2) · candidata do manifesto 22/11. Faixa do cabeçalho ampliada 3×. Só leitura.
"""
import csv, hashlib, sys
from pathlib import Path
from PIL import Image
ROOT = Path("/home/mike/Documentos/Oreimo"); A = Path(__file__).resolve().parent.parent; D = A / "dados"
sys.path.insert(0, str(ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts")); sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/scripts"))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import folha_formalizacao as FF  # noqa: E402
MAN = {(r["disco"], r["recurso"]): r for r in csv.DictReader(open(ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV.tsv", encoding="utf-8"), delimiter="\t")}


def rec(d, chave):
    for r in csv.DictReader(open(D / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t"):
        if r["chave"] == chave:
            return r


def main():
    P = [FL.rot("Fundo da tela de EXTRAS (おまけ) — as 3 ocorrências, separadas. Cabeçalho rosa: 「俺の妹がこんなに可愛いわけがないポータブルが続くわけがない_おまけ」 (título do jogo + _おまけ).", 2600, FL.FB, 22)]
    for d, nome, pts in (("1", "et_bg.gim.gz", ["entrega_d1", "cand13nov_d1"]), ("2", "et_bg.gim.gz", ["f14_d2"]), ("2", "et_bg2.gim.gz", ["f14_d2"])):
        r = rec(d, f"image_title/image_title/{nome}"); m = MAN[(d, nome)]
        p = Path(m["caminho_completo"]); assert hashlib.md5(p.read_bytes()).hexdigest() == m["md5"]
        fontes = [("JP", D / "png" / f"{r['px_jp']}.png"), ("EN", D / "png" / f"{r['px_en']}.png")] + \
                 [(f"PT {v}", D / "png" / f"{r['px_' + v]}.png") for v in pts] + [("PT manifesto 22/11", p)]
        P.append(FL.rot(f"D{d} {nome} — {r['ocorrencias']} ocorrência(s): {r['exemplo_caminho']} · manifesto: {m['aprovacao_visual'][:150]}", 2600, FL.FB, 17))
        P.append(FL.lado([FL.pilha([FL.rot(t, 480), FF.comp(q).crop((0, 0, 480, 272))], 0) for t, q in fontes], 14))
        P.append(FL.lado([FL.pilha([FL.rot(t + " (faixa 3×)", 600), FF.z(FF.comp(q), (20, 150, 420, 182), 3)], 0) for t, q in fontes[:2] + fontes[-1:]], 14))
    o = A / "folhas/ET_BG_tres_ocorrencias.png"; FL.pilha(P, 8).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
