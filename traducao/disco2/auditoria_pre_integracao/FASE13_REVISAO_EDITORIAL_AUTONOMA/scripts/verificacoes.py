#!/usr/bin/env python3
"""Fase 13: verificações OBJETIVAS automáticas das 2.610 (JP × PT), somente leitura.

Cada verificação produz evidência registrável por unidade; os "sinais" são bandeiras de ATENÇÃO para a leitura (podem ser
falso-positivos: p.ex. じゃない retórico sem "não" no PT). Não decidem nada sozinhas.

  codigos     ｛N：｝, ①…⑳, ♪, 【】 com a mesma contagem no JP e no PT; 「」 não aparece no PT
  glifos      todo caractere do PT existe na fonte do jogo (tabela de avanço do construtor)
  truncamento PT começa com "..." e o JP não começa com …… (marca dos resumos de 08/11)
  nomes       nome próprio do JP (nomes.tsv + lista de personagens) tem a romanização no PT
  honorificos さん/ちゃん/くん/様/氏/先輩/たん colados a nome → -san/-chan/-kun/-sama/-shi/-senpai/-tan no PT
  negacao     JP com negação (ない/ません/ず/ぬ/なかった/まい…) e PT sem não/nem/nunca/nada/ninguém/sem/jamais/nenhum
  pergunta    JP com ？ e PT sem "?"
  numeros     algarismos do JP presentes no PT (algarismo ou por extenso de 0–20)
  risada      ｗ no JP → "k" no PT (GLOSSARIO §1b)
  glossario   termos do GLOSSARIO presentes no JP → forma esperada no PT
  variantes   mesmo JP com PT diferente (nas 2.610 e contra as cenas já traduzidas do Disco 2)
  caixas      nº de caixas e maior largura pelo layout do construtor da raiz F11
Saídas: _trabalho/verificacoes_2610.tsv, _trabalho/variantes.tsv
"""
import collections
import csv
import glob
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
F13 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build/fase11/raiz/ferramentas"))
import construir  # noqa: E402
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 8)
NOMES = {}
for p in (ROOT / "traducao/nomes.tsv", ROOT / "traducao/disco2/nomes.tsv"):
    for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"):
        if len(r["jp"]) >= 2 and re.fullmatch(r"[぀-ヿ一-鿿]+", r["jp"]) and r["pt"][:1].isupper() \
                and " " not in r["pt"] and r["pt"] not in ("Irmãzinha", "Presidente", "Enfermeira", "Aluna", "Aluno",
                                                            "Segurança", "Cliente", "Maid", "Otaku", "Atendente", "Turista",
                                                            "Funcionário", "Mulher", "Mordomo", "Fotógrafo", "Garota",
                                                            "Comentarista", "Todos", "Vovô", "Vovó", "Pestinha"):
            NOMES[r["jp"]] = r["pt"]
NOMES.update({"高坂": "Kousaka", "田村": "Tamura", "槇島": "Makishima", "新垣": "Aragaki", "来栖": "Kurusu",
              "五更": "Gokou", "ルリ": "Ruri", "御鏡": "Mikagami", "三浦": "Miura", "櫻井": "Sakurai", "秋美": "Akimi",
              "きょうちゃん": "Kyou-chan", "せなちー": "Senachi", "ゲー研": "clube de games"})
NOMES.pop("ゲー研")
HON = {"さん": "-san", "ちゃん": "-chan", "くん": "-kun", "君": "-kun", "様": "-sama", "さま": "-sama", "氏": "-shi",
       "先輩": "-senpai", "たん": "-tan", "殿": "-dono"}
NEG_JP = re.compile(r"(?:な(?:い|く|かっ|きゃ|け|さ)|ません|ぬ|ず(?![っつ])|ねえ(?![ぞよ])|ねぇ(?!よ)|まい|無理|無い|ないで|なし)")
NEG_PT = re.compile(r"\b(?:não|nem|nunca|nada|ninguém|sem|jamais|nenhum|nenhuma|tampouco|negativo|nah|nada)\b", re.I)
GLOS = [("人生相談", r"conselho de vida"), ("腐女子", r"fujoshi"), ("ゲー研", r"clube de games|clube"), ("エロゲ", r"eroge"),
        ("ギャルゲ", r"galge"), ("オタク", r"otaku"), ("シスコン", r"siscon"), ("ブラコン", r"brocon"), ("抱き枕", r"dakimakura"),
        ("メイド喫茶", r"maid café|maid"), ("神ゲー", r"jogo divino"), ("地味子", r"Sem-graça"), ("留学", r"intercâmbio"),
        ("レコード", r"Record"), ("セクハラ先輩", r"Veterano do Assédio"), ("同志", r"camarada"), ("変態", r"pervertid|tarad"),
        ("小学生", r"primário|criança|pirralh"), ("中学", r"fundamental|ginásio"), ("高校", r"ensino médio|colégio|escola"),
        ("スイーツ", r"patricinha"), ("ＢＬ", r"BL"), ("メルル", r"Meruru"), ("コミケ", r"Comiket"), ("厨二|中二", r"chuuni"),
        ("リア充", r"vida resolvida"), ("妹ゲー", r"irmãzinha"), ("妹モノ", r"irmãzinha")]
NUM_EXT = {0: "zero", 1: "um|uma|primeir", 2: "dois|duas|segund", 3: "três|terceir", 4: "quatro|quart", 5: "cinco|quint",
           6: "seis|sext", 7: "sete|sétim", 8: "oito|oitav", 9: "nove|non", 10: "dez|décim", 11: "onze", 12: "doze",
           13: "treze", 14: "catorze|quatorze", 15: "quinze", 16: "dezesseis", 17: "dezessete", 18: "dezoito",
           19: "dezenove", 20: "vinte"}
CODIGOS = [r"｛\d+：", r"[①-⑳]", r"♪", r"【", r"】"]
EXC_RETIC = ("Então o coração da Kuroneko-shi",)


def norm_num(s):
    return s.translate(str.maketrans("０１２３４５６７８９", "0123456789"))


def checar(jp, pt, fala):
    ev, sin = [], []
    for c in CODIGOS:
        a, b = len(re.findall(c, jp)), len(re.findall(c, pt))
        if a or b:
            (ev if a == b else sin).append(f"código {c.strip(chr(92))}: JP {a} × PT {b}")
    if "「" in pt or "」" in pt:
        sin.append("「」 no PT")
    fora = sorted({ch for ch in pt if ch not in construir.ADVANCE and ch not in "＿¶"})
    (sin if fora else ev).append(f"glifos fora da fonte: {''.join(fora)}" if fora else "glifos: todos na fonte")
    if pt.lstrip("「").startswith("...") and not jp.lstrip("「").startswith("……") and not pt.startswith(EXC_RETIC):
        sin.append("PT começa com '...' sem …… no JP (marca de truncamento)")
    for j, p in NOMES.items():
        if j in jp:
            if re.search(re.escape(p), pt, re.I):
                ev.append(f"nome {j}→{p}")
            else:
                sin.append(f"nome {j} sem '{p}' no PT")
    for m in re.finditer(r"(" + "|".join(map(re.escape, NOMES)) + r")(さん|ちゃん|くん|君|様|さま|氏|先輩|たん|殿)", jp):
        h = HON[m.group(2)]
        (ev if h.lower() in pt.lower() else sin).append(f"honorífico {m.group(0)} → {h}" + ("" if h.lower() in pt.lower() else " AUSENTE"))
    if NEG_JP.search(jp):
        (ev if NEG_PT.search(pt) else sin).append("negação no JP" + (" ↔ PT com negação" if NEG_PT.search(pt) else " e PT sem palavra negativa"))
    if "？" in jp or "?" in jp:
        (ev if "?" in pt else sin).append("pergunta JP" + (" ↔ PT '?'" if "?" in pt else " e PT sem '?'"))
    for n in set(re.findall(r"\d+", norm_num(re.sub(r"｛\d+：", "", jp)))):
        v = int(n)
        ok = n in pt or (v in NUM_EXT and re.search(NUM_EXT[v], pt, re.I))
        (ev if ok else sin).append(f"número {n}" + ("" if ok else " ausente no PT"))
    if "ｗ" in jp:
        (ev if re.search(r"k{1,}", pt) else sin).append("ｗ→k" if re.search(r"k+", pt) else "ｗ no JP sem 'k' no PT")
    for j, p in GLOS:
        if re.search(j, jp):
            (ev if re.search(p, pt, re.I) else sin).append(f"termo {j}→{p.split('|')[0]}" + ("" if re.search(p, pt, re.I) else " ausente"))
    try:
        cx = construir.layout(pt, fala)
        ev.append(f"layout: {len(cx)} caixa(s), {sum(len(c) for c in cx)} linha(s), maior {max(construir.width(l, fala) for c in cx for l in c)} u")
    except Exception as e:  # noqa: BLE001
        sin.append(f"layout falhou: {e}")
    return ev, sin


def main():
    base = list(csv.DictReader(open(F13 / "_trabalho/base_2610.tsv", encoding="utf-8"), delimiter="\t"))
    # variantes: mesmo JP, PT diferente (nas 2.610 e contra as cenas já traduzidas da raiz F11)
    por_jp = collections.defaultdict(set)
    for p in sorted(glob.glob(str(ROOT / "build/fase11/raiz/traducao/disco2/cenas/*.txt"))):
        for u in tradfile.parse(p)[1]:
            if u.pt and u.jp and len(u.jp) > 3:
                por_jp[u.jp].add((Path(p).stem, u.idx, u.pt))
    out, var = [], []
    for r in base:
        fala = bool(r["locutor_jp"])
        ev, sin = checar(r["jp"], r["pt"], fala)
        outros = [x for x in por_jp.get(r["jp"], set()) if (x[0], str(x[1])) != (r["cena"], r["idx"])]
        dif = [x for x in outros if x[2] != r["pt"]]
        if outros:
            (sin if dif else ev).append(f"variantes do mesmo JP: {len(outros)}" + (f", {len(dif)} com PT diferente" if dif else ", todas iguais"))
            for x in dif:
                var.append([r["cena"], r["idx"], r["escopo"], r["jp"], r["pt"], f"{x[0]}@{x[1]}", x[2]])
        out.append({"cena": r["cena"], "idx": r["idx"], "escopo": r["escopo"], "evidencia_objetiva": " | ".join(ev),
                    "sinais_de_atencao": " | ".join(sin), "n_sinais": len(sin)})
    with open(F13 / "_trabalho/verificacoes_2610.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    with open(F13 / "_trabalho/variantes.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["cena", "idx", "escopo", "jp", "pt", "outra_unidade", "pt_outra"])
        w.writerows(var)
    c = collections.Counter()
    for o in out:
        for s in o["sinais_de_atencao"].split(" | "):
            if s:
                c[re.sub(r"[:\d].*", "", s)[:40]] += 1
    print("unidades com sinal:", sum(1 for o in out if o["n_sinais"]), "de", len(out))
    for k, v in c.most_common(25):
        print(v, k)
    print("variantes divergentes:", len(var))


if __name__ == "__main__":
    main()
