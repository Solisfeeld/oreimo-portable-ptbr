#!/usr/bin/env python3
"""Auditoria de fidelidade do Disco 2 — lista para CONFERÊNCIA EXTERNA as traduções do Claude que o Claude não revisa.

Decisão do Mike (04/11): as traduções românticas integradas antes do critério endurecido ficam PRESERVADAS (não se apagam),
mas não são aprovadas automaticamente. O Claude não faz revisão linguística de romance com personagem menor nem de romance
entre familiares; essas unidades vão para conferência externa. A seleção é mecânica (marcadores no JP da unidade, nas
rotas afetadas) e só registra identificadores: não copia nem altera o PT.

Saída: traducao/disco2/humana/auditoria_fidelidade.tsv (cena, idx, rota, gatilho, estado).
Uso: python3 ferramentas/auditoria_fidelidade_d2.py
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

CENAS = ROOT / "traducao" / "disco2" / "cenas"
SAIDA = ROOT / "traducao" / "disco2" / "humana" / "auditoria_fidelidade.tsv"
ESTADO = "CONFERÊNCIA EXTERNA — PT preservada, não aprovada"
# rotas com romance traduzido antes do critério endurecido (04/11): Kuroneko, Sena, Saori, epílogo da Kirino
ROTAS = {"_CKUR": "rota Kuroneko", "_GSEN": "rota Sena", "_DSAO": "rota Saori", "_BKIR": "rota Kirino (epílogo)"}
BKIR_EPILOGO = {"_BKIR_0032A", "_BKIR_0033A", "_BKIR_0034A", "_BKIR_0035A"}
MARCADORES = ["好き", "大好き", "愛し", "愛して", "キス", "ちゅー", "チュー", "口づけ", "唇", "付き合", "つきあ", "恋人", "彼女",
              "彼氏", "デート", "告白", "抱き", "抱いて", "胸", "おっぱい", "水着", "結婚", "惚れ", "ドキドキ", "膝枕", "手を繋",
              "手をつな", "恋", "いちゃ", "イチャ", "エッチ", "えっち", "夫婦", "新婚", "初夜"]
PAT = re.compile("|".join(map(re.escape, MARCADORES)))


def main():
    linhas = []
    for f in sorted(CENAS.glob("*.txt")):
        pref = f.stem[:5]
        if pref not in ROTAS or (pref == "_BKIR" and f.stem not in BKIR_EPILOGO):
            continue
        _, ents = tradfile.parse(f)
        for e in ents:
            if not e.pt or "tradução humana (importada" in (e.nt or ""):
                continue
            m = sorted(set(PAT.findall(e.jp)))
            if m:
                linhas.append(dict(cena=f.stem, idx=e.idx, rota=ROTAS[pref], gatilho="marcador no JP: " + "、".join(m),
                                   estado=ESTADO))
    with open(SAIDA, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["cena", "idx", "rota", "gatilho", "estado"], delimiter="\t",
                           lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(linhas)
    por = {}
    for r in linhas:
        por[r["rota"]] = por.get(r["rota"], 0) + 1
    print(f"{len(linhas)} unidades para conferência externa em {len({r['cena'] for r in linhas})} cenas -> {SAIDA}")
    print(por)


if __name__ == "__main__":
    main()
