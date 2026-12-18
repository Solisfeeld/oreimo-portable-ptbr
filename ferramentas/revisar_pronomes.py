#!/usr/bin/env python3
"""Lista unidades traduzidas com risco de pronome/sujeito/gênero errado (para revisão humana).

Sinais (cada unidade pode ter vários):
  P3   PT tem pronome de 3ª pessoa (ele/ela/dele/dela/-lo/-la/lhe...) e o JP não tem
       referente explícito (彼, 彼女, あいつ, こいつ, そいつ, 奴, あの子, nomes...);
  GEN  gênero do pronome no PT diverge do EN (he/she) ou do ES (él/ella);
  PL   PT com eles/elas/deles... e EN sem they/them/their, ou o inverso;
  CONC adjetivo/particípio de 1ª pessoa com gênero diferente do locutor
       ("obrigado" na boca da Kirino, "fiquei cansada" na do Kyousuke).
Não é um verificador automático de erro: é uma lista do que conferir contra o JP e o contexto.

Uso: python3 ferramentas/revisar_pronomes.py [--cena AKYO_0000A ...] [--disco 1] [--tsv saida.tsv]
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

PT_M = re.compile(r"\b(ele|eles|dele|deles|nele|neles|o|os)\b", re.I)
PT_F = re.compile(r"\b(ela|elas|dela|delas|nela|nelas)\b", re.I)
PT_3 = re.compile(r"\b(ele|ela|eles|elas|dele|dela|deles|delas|nele|nela|neles|nelas|lhe|lhes)\b"
                  r"|\w-(lo|la|los|las)\b", re.I)
PT_PL = re.compile(r"\b(eles|elas|deles|delas|neles|nelas)\b", re.I)
EN_M = re.compile(r"\b(he|him|his|himself)\b", re.I)
EN_F = re.compile(r"\b(she|her|hers|herself)\b", re.I)
EN_PL = re.compile(r"\b(they|them|their|theirs|themselves)\b", re.I)
ES_M = re.compile(r"\b(él|ellos)\b", re.I)
ES_F = re.compile(r"\b(ella|ellas)\b", re.I)
JP_REF = re.compile(r"彼|あいつ|こいつ|そいつ|奴|やつ|ヤツ|あの子|この子|その子|あの人|この人|その人|"
                    r"桐乃|黒猫|沙織|麻奈実|あやせ|加奈子|京介|親父|お袋|父|母|赤城|瀬菜|ブリジット|"
                    r"妹|兄|先輩|後輩|お兄|兄貴|彼女|女|男|少女|少年|子")


FEM = {"桐乃", "黒猫", "沙織", "麻奈実", "あやせ", "加奈子", "瀬菜", "ブリジット", "佳乃", "日向", "珠希",
       "フェイト", "メルル", "母", "お袋", "保健の先生", "沙織（素顔）"}
MASC = {"京介", "大介", "赤城", "御鏡", "ロック", "父", "親父"}
# 1ª pessoa + adjetivo/particípio (tô cansado, fiquei preocupada, obrigado...)
CONC = re.compile(r"\b(obrigad[oa]s?)\b|\b(tô|estou|tava|estava|fico|fiquei|sou|era|ando|me sinto|me senti)"
                  r"\s+(muito\s+|tão\s+|meio\s+|super|bem\s+|mais\s+|todo\s+|toda\s+)?(\w+?(ad|id)[oa])\b", re.I)


def conc(e):
    spk = e.speaker_jp or ("京介" if e.type == 100 else None)   # narração = Kyousuke
    if spk not in FEM and spk not in MASC:
        return []
    out = []
    for m in CONC.finditer(e.pt):
        w = (m.group(1) or m.group(4) or "").lower()
        if spk in FEM and w.endswith(("o", "os")) or spk in MASC and w.endswith(("a", "as")):
            out.append(f"CONC({w})")
    return out


def flags(e):
    pt, jp = e.pt, e.jp
    en = " ".join(e.en)
    es = " ".join(e.es)
    out = []
    if PT_3.search(pt) and not JP_REF.search(jp):
        out.append("P3")
    pm = bool(re.search(r"\b(ele|eles|dele|deles|nele|neles)\b", pt, re.I))
    pf = bool(PT_F.search(pt))
    if (pm and not pf and EN_F.search(en) and not EN_M.search(en)) or \
       (pf and not pm and EN_M.search(en) and not EN_F.search(en)):
        out.append("GEN(EN)")
    if (pm and not pf and ES_F.search(es) and not ES_M.search(es)) or \
       (pf and not pm and ES_M.search(es) and not ES_F.search(es)):
        out.append("GEN(ES)")
    if bool(PT_PL.search(pt)) != bool(EN_PL.search(en)) and (PT_PL.search(pt) or EN_PL.search(en)):
        out.append("PL")
    return out + conc(e)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--disco", default="1")
    ap.add_argument("--cena", nargs="*")
    ap.add_argument("--tsv")
    ap.add_argument("--so", help="só estes sinais (ex.: GEN)")
    a = ap.parse_args()
    files = sorted((ROOT / "traducao" / f"disco{a.disco}" / "cenas").glob("*.txt"))
    if a.cena:
        files = [f for f in files if f.stem in a.cena]
    rows = []
    for f in files:
        scene, ents = tradfile.parse(f)
        for e in ents:
            if not e.pt:
                continue
            fl = flags(e)
            if a.so:
                fl = [x for x in fl if x.startswith(a.so)]
            if fl:
                rows.append((scene, e, fl))
    for scene, e, fl in rows:
        print(f"{scene} @{e.idx} [{','.join(fl)}] {e.speaker_jp or 'narr.'}")
        print(f"   JP: {e.jp}\n   EN: {' / '.join(e.en)}\n   ES: {' / '.join(e.es)}\n   PT: {e.pt}")
    if a.tsv:
        with open(a.tsv, "w", encoding="utf-8") as fh:
            fh.write("cena\tidx\tsinais\tlocutor\tjp\ten\tes\tpt\n")
            for scene, e, fl in rows:
                fh.write("\t".join([scene, str(e.idx), ",".join(fl), e.speaker_jp or "",
                                    e.jp, " / ".join(e.en), " / ".join(e.es), e.pt]) + "\n")
    print(f"{len(rows)} unidades para conferir")


if __name__ == "__main__":
    main()
