#!/usr/bin/env python3
"""FOLHA (22/11) — formalização dos derivados CUT_ORN102/103/120/149 + ícone 128 + pequeno 64×48 (D2), JP · EN · PT (manifesto 22/11,
hashes conferidos). Nada refeito. Medidas impressas: os pequenos 102/103/120 são reproduzidos byte a byte pela derivação documentada
(records_pequenos.pequeno) a partir do 128 aprovado; a arte dos 4 cut-ins = 128 aprovado (Δ médio ~2 níveis = paleta P8).
  build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/scripts/folha_formalizacao_cutins.py
"""
import csv, hashlib, sys
from pathlib import Path
from PIL import Image
ROOT = Path("/home/mike/Documentos/Oreimo"); AUD = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
sys.path.insert(0, str(AUD / "scripts")); sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import folha_formalizacao as FF  # noqa: E402
MAN = {(r["disco"], r["recurso"]): r for r in csv.DictReader(open(AUD / "MANIFESTO_IMAGENS_FINAIS_22NOV.tsv", encoding="utf-8"), delimiter="\t")}
B = ROOT / "build/imagens/disco2"
NOMES = {102: "ALUNA DO / FUNDAMENTAL", 103: "ALUNA DO / ENSINO MÉDIO", 120: "RAZÃO × INSTINTO", 149: "PODRE"}


def cand(rec):
    r = MAN[("2", rec)]; p = Path(r["caminho_completo"]); assert hashlib.md5(p.read_bytes()).hexdigest() == r["md5"]; return p, r


def main():
    P = [FL.rot("FORMALIZAÇÃO — D2 Records 102/103/120/149: ícone 128 · pequeno 64×48 · cut-in (JP · EN · PT). Nada refeito (22/11).", 2600, FL.FB, 24),
         FL.rot("Medido: pequenos 102/103/120 = derivação documentada do 128 aprovado, 0 px de diferença; 149 = script próprio da arte do Mike. "
                "Cut-ins: arte = 128 aprovado (Δ médio 2,0–2,6 níveis, paleta P8); 'Pegou!' final aprovado.", 2600)]
    for k, nome in NOMES.items():
        linhas = []
        for tipo, rec, pref, e in (("128", f"image_ornament/ORN{k}.gim", "image_ornament", 2), ("64×48", f"image_main/ORN{k}.gim", "image_main", 3),
                                   ("cut-in", f"CUT_ORN{k}.gim", "image_cutin", 2)):
            p, r = cand(rec)
            cols = [FL.pilha([FL.rot(f"{t} {tipo} {e}×", 300), FF.comp(q).resize((Image.open(q).size[0] * e, Image.open(q).size[1] * e), Image.NEAREST)], 0)
                    for t, q in (("JP", B / f"jp/{pref}__{'CUT_' if tipo == 'cut-in' else ''}ORN{k}.gim.png"), ("EN", B / f"en/{pref}__{'CUT_' if tipo == 'cut-in' else ''}ORN{k}.gim.png"), ("PT", p))]
            linhas.append(FL.lado(cols, 10))
        P.append(FL.rot(f"ORN{k} — {nome} · estado: {MAN[('2', f'image_ornament/ORN{k}.gim')]['aprovacao_visual'][:110]}", 2600, FL.FB, 17))
        P.append(FL.lado(linhas, 40))
    o = ROOT / "traducao/PREPARACAO_FINAL_21NOV/folhas/FORMALIZACAO_5_cutins_102_103_120_149.png"; FL.pilha(P, 8).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
