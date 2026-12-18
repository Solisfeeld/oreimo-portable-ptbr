#!/usr/bin/env python3
"""Auditoria linguística geral D1+D2 (17/12/2026; PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md §2) — etapa 1:
varredura automática de 100 % dos diálogos (tipos 100 e 104 com PT) dos arquivos de cena oficiais. Só leitura.

A varredura só APONTA candidatos; cada um é conferido contra o JP (e o contexto) antes de virar proposta. Nada é alterado.
Classes:
  GRAMATICA      padrões de erro comuns (mim + infinitivo, crase antes de pronome/masculino, "fazem X anos", "a gente vamos",
                 "há … atrás", "por que?" no fim, "porquê"/"por quê" mal usados, "Mais" por "Mas" etc.)
  GENERO_1P      1ª pessoa com adjetivo/particípio de gênero diferente do locutor (pelo nome JP do locutor; narração = Kyousuke)
  PONTUACAO      espaço antes de pontuação, 4–5 pontos, "…" da fonte, vírgula sem espaço, minúscula depois de "."/"!"/"?" isolados,
                 aspas ímpares, espaços duplos
  REPETICAO      palavra repetida ("de de", "que que"), fora de gagueira com hífen
  ORTOGRAFIA     palavra fora do dicionário pt_BR (aspell/hunspell pt_BR + /usr/share/dict/brazilian) — lista por frequência
  NOMES          formas com honorífico (Nome-san…) e variantes de grafia dos nomes
  ESCOLA         todas as falas com termos escolares no PT ou 小学/中学/高校/学年 no JP (coerência da terminologia)
Saída: AG/AUDITORIA_LINGUISTICA_17DEZ/varredura/{ACHADOS.tsv, ORTOGRAFIA.tsv, NOMES.tsv, ESCOLA.tsv, RESUMO.json}
"""
import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/varredura"
FEM = set("桐乃 黒猫 沙織 あやせ 加奈子 麻奈実 瀬菜 日向 珠希 佳乃 フェイト ブリジット きりりん くろにゃん 瑠璃 ルリ 星野くらら くらら 母 お母さん "
          "桐乃＆黒猫 女の子 女子 女性 女生徒 店員さん（女） 少女 メルル アルファ 槇島 ばじーな 加奈子＆ブリジット 沙織・バジーナ 赤城瀬菜 "
          "新垣あやせ 来栖加奈子 田村麻奈実 五更瑠璃 高坂桐乃 槇島沙織 伊織 フェイトさん 美咲 藤真美咲 熊谷 リア 真奈美".split())
MASC = set("京介 真壁 赤城 御鏡 大介 父 お父さん 部長 ロック 田村ロック 爺さん 店長 高坂京介 赤城浩平 御鏡光輝 真壁楓 男 男子 少年 "
           "ゲー研部長 三浦 三浦絃之介 ゲルゲルガー".split())
ADJ = (r"(cansad|preocupad|surpres|assustad|envergonhad|animad|ocupad|confus|nervos|sozinh|obrigad|apaixonad|chatead|irritad|"
       r"cert|errad|feliz|calm|tranquil|acostumad|convencid|decidid|esgotad|exaust|perdid|salv|ferrad|lascad|morto|mort|"
       r"emocionad|aliviad|desesperad|interessad|enganad|machucad|pront|curios|ansios|orgulhos|culpad|apavorad|chocad|"
       r"magoad|contente|satisfeit|obcecad|atrasad|enrolad|encrencad|perdoad|bêbad|doid|louc|maluc)")
GEN1P = re.compile(r"\b(?:[Ee]u|[Tt]ô|[Ee]stou|[Ff]iquei|[Ss]ou|[Ee]stava|[Tt]ava|[Ff]ico|[Mm]e sinto|[Mm]e senti|[Aa]ndo|[Vv]ou ficar)\s+"
                   r"(?:(?:tão|muito|meio|bem|super|mesmo|um pouco|totalmente|completamente)\s+)?" + ADJ + r"(o|a|os|as)\b")
GRAM = [
    ("mim + infinitivo", re.compile(r"\b(?:para|pra|pro) mim (?:fazer|ver|ir|dizer|falar|ficar|comprar|jogar|ler|pegar|ter|ser|"
                                    r"saber|levar|dar|usar|entender|conseguir|poder|escolher|ajudar|voltar|achar|trazer)\b", re.I)),
    ("crase antes de pronome/masculino", re.compile(r"\bà (?:ele|ela|eles|elas|você|vocês|mim|ti|isso|isto|aquilo|um|uma|cada|"
                                                     r"todos|todo|quem|nós|meu|seu|esse|este|aquele)\b", re.I)),
    ("haver/fazer tempo no plural", re.compile(r"\b(?:fazem|houveram|haviam) (?:\w+ )?(?:anos|dias|meses|semanas|horas|minutos|séculos)\b", re.I)),
    ("a gente + verbo no plural", re.compile(r"\ba gente (?:vamos|fomos|estamos|somos|temos|podemos|devemos|vimos|fizemos|"
                                             r"precisamos|queremos|sabemos|tínhamos|éramos|estávamos|ficamos)\b", re.I)),
    ("há … atrás", re.compile(r"\bhá (?:\w+ ){1,2}atrás\b", re.I)),
    ("por que no fim de pergunta", re.compile(r"\bpor que\s*[?!]", re.I)),
    ("porque/porquê em pergunta direta", re.compile(r"(?:^|[.!?…] |\")(?:Porque|Porquê)\b[^.!]*\?")),
    ("por quê antes de oração", re.compile(r"\b[Pp]or quê (?:você|ele|ela|eu|a gente|vocês|não|tá|é|isso|o |a |os |as |tem|foi|está|estava)\b")),
    ("Mais por Mas", re.compile(r"(?:^|[.!?] )Mais,")),
    ("senão/se não", re.compile(r"\bse não,|\bsenão (?:for|tiver|quiser|puder|der|fizer)\b", re.I)),
    ("mal/mau", re.compile(r"\b(?:muito|tão|nada) mau\b|\bmau (?:humorad|educad|feit)", re.I)),
    ("onde/aonde", re.compile(r"\baonde (?:está|fica|estão|tá|ficou|estava|mora)\b", re.I)),
    ("menas/seje/esteje/etc.", re.compile(r"\b(?:menas|seje|esteje|intertid\w*|excessão|previlégio|beneficiente|mendingo|cabeçário|"
                                          r"derrepente|concerteza|apartir|afim de|enchergar|asterístico|impecilho|metereolog\w*|"
                                          r"mortandela|bicabornato|meia (?:cansad|nervos|preocupad|confus|tont|sem graça)\w*)\b", re.I)),
    ("ter/haver: tem que/tem de (ok) × 'à fim'", re.compile(r"\bà fim\b", re.I)),
    ("vírgula entre sujeito e verbo curto", re.compile(r"^(?:Eu|Você|Ele|Ela|A gente|Nós|Isso), (?:sou|é|está|tá|vou|vai|foi|tenho|tem)\b")),
]
PONT = [
    ("espaço antes de pontuação", re.compile(r"\S [,;:!?](?![!?])|\S \.(?!\.)")),
    ("4 ou 5 pontos", re.compile(r"(?<!\.)\.{4,5}(?!\.)")),
    ("… da fonte (largo)", re.compile(r"…")),
    ("vírgula sem espaço", re.compile(r",(?=[A-Za-zÀ-ú])")),
    ("ponto sem espaço antes de maiúscula", re.compile(r"[a-zà-ú][.!?](?=[A-ZÀ-Ú][a-zà-ú])")),
    ("minúscula depois de . ! ? isolados", re.compile(r"(?<![.!?])[.!?](?![.!?]) +[a-zà-ú]")),
    ("espaços duplos", re.compile(r"\S  +\S")),
    ("travessão com espaço só de um lado", re.compile(r"\w— \w|\w —\w")),
]
REP = re.compile(r"\b(\w{1,})\s+\1\b", re.I)
SCHOOL_PT = re.compile(r"\b(fundamental|primário|primária|ensino médio|médio|ginásio|colegial|colégio|escola|série|"
                       r"\d+º ano|ano do|veteran\w*|calour\w*|universidade|faculdade|vestibular|formatura|"
                       r"aluno|aluna|alunos|alunas|estudante\w*)\b", re.I)
SCHOOL_JP = re.compile(r"小学|中学|高校|中坊|女子中|女子高|高等|学年|年生|先輩|後輩|受験|大学")
NOME_HON = re.compile(r"\b([A-ZÀ-Ú][a-zà-úō]+(?:-[a-zà-ú]+)?)-(san|chan|kun|senpai|sempai|sama|shi|tan|nee|nii|dono|chin|tti|cchi|"
                      r"oneesan|oniisan|neesan|niisan)\b")
NOMES_VAR = ["Kyousuke", "Kyosuke", "Kyōsuke", "Kousaka", "Kosaka", "Kōsaka", "Kirino", "Kiririn", "Kuroneko", "Kuro-neko", "Ruri",
             "Gokou", "Goko", "Gokō", "Saori", "Bajeena", "Bajiina", "Bajina", "Makishima", "Ayase", "Aragaki", "Kanako", "Kurusu",
             "Manami", "Tamura", "Sena", "Akagi", "Makabe", "Mikagami", "Hinata", "Tamaki", "Fate", "Feito", "Bridget", "Brigitte",
             "Burijitto", "Meruru", "Merle", "Kurara", "Hoshino", "Rock", "Rokku", "Kouhei", "Kohei", "Daisuke", "Yoshino",
             "Kyou-chan", "Kyouchan", "Aniki", "aniki", "Onii-chan", "onii-chan", "Nii-san", "nii-san", "Nee-san", "Onee-chan",
             "senpai", "Senpai", "sempai", "Sempai", "O.R.E.", "Record", "Records"]
WORD = re.compile(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)*")


def locutor_genero(e):
    s = (e.speaker_jp or "").strip()
    if e.type == 100 and not s:
        return "M"                       # narração = Kyousuke
    if s in FEM:
        return "F"
    if s in MASC:
        return "M"
    return "?"


def dicionario():
    pal = set()
    for p in ("/usr/share/dict/brazilian",):
        try:
            pal |= {l.strip().lower() for l in open(p, encoding="utf-8", errors="ignore") if l.strip()}
        except FileNotFoundError:
            pass
    return pal


def aspell_desconhecidas(palavras):
    p = subprocess.run(["aspell", "-d", "pt_BR", "--encoding=utf-8", "list"], input="\n".join(palavras), capture_output=True,
                       text=True)
    return set(p.stdout.split()) if p.returncode == 0 else None


def limpo(pt):
    return re.sub(r"｛[^：｝]*：|｝", "", pt).replace("＿", " ").replace("¶", " ")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    unidades, achados, escola, freq, onde = [], [], [], Counter(), defaultdict(list)
    nomes, hon = Counter(), Counter()
    for d in "12":
        for p in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt")):
            for e in tradfile.parse(p)[1]:
                if e.type not in (100, 104) or not e.pt:
                    continue
                pt = limpo(e.pt)
                u = dict(disco=d, cena=p.stem, idx=e.idx, locutor=e.speaker_jp or "(narração)", JP=e.jp.replace("\n", "＿"),
                         EN=(e.en[0] if e.en else "").replace("\n", "＿"), PT=e.pt, ST=e.st)
                unidades.append(u)

                def add(classe, det):
                    achados.append(dict(classe=classe, detalhe=det, **u))
                for nome, rx in GRAM:
                    for m in rx.finditer(pt):
                        add("GRAMATICA", f"{nome}: «{m.group(0)}»")
                g = locutor_genero(e)
                for m in GEN1P.finditer(pt):
                    suf = m.group(2)
                    if (g == "M" and suf.startswith("a")) or (g == "F" and suf.startswith("o")):
                        if not re.search(r"\b(?:ela|ele|você|a gente)\b", pt[max(0, m.start() - 15):m.start()], re.I):
                            add("GENERO_1P", f"locutor {g}: «{m.group(0)}»")
                for nome, rx in PONT:
                    for m in rx.finditer(pt):
                        add("PONTUACAO", f"{nome}: «{pt[max(0, m.start() - 12):m.end() + 12]}»")
                if pt.count('"') % 2:
                    add("PONTUACAO", "aspas \" em número ímpar")
                for m in REP.finditer(pt):
                    w = m.group(1).lower()
                    if w in ("ha", "he", "hi", "hu", "k", "kk", "la", "lá", "não", "sim", "é", "tá", "vai", "ei", "oi", "ah", "oh",
                             "uh", "eh", "hm", "hmm", "ufa", "puxa", "pera", "calma", "vem", "anda", "rápido", "isso", "muito",
                             "ahn", "hã", "ai", "ui", "ué", "bem", "pronto", "tchau", "olha", "chega", "vamos", "bom", "certo",
                             "nossa", "beleza", "ok", "obrigado", "obrigada", "desculpa", "quê", "mano", "aniki", "nee",
                             "senpai", "kirino", "kyousuke", "pervertido", "idiota", "mentira", "socorro", "espera", "corre"):
                        continue
                    add("REPETICAO", f"«{m.group(0)}»")
                if SCHOOL_PT.search(pt) or SCHOOL_JP.search(e.jp or ""):
                    escola.append(dict(termos_PT=";".join(sorted({x.lower() for x in SCHOOL_PT.findall(pt)})),
                                       termos_JP=";".join(sorted(set(SCHOOL_JP.findall(e.jp or "")))), **u))
                for w in WORD.findall(pt):
                    freq[w] += 1
                    if len(onde[w]) < 3:
                        onde[w].append(f"D{d} {p.stem}@{e.idx}")
                for m in NOME_HON.finditer(pt):
                    hon[m.group(0)] += 1
                for n in NOMES_VAR:
                    k = len(re.findall(r"(?<![\w-])" + re.escape(n) + r"(?![\w])", pt))
                    if k:
                        nomes[n] += k
    # ortografia
    dic = dicionario()
    cand = sorted({w for w in freq if w.lower() not in dic and not w.isupper()})
    desc = aspell_desconhecidas(cand)
    orto = [w for w in cand if desc is None or w in desc]
    campos = ["classe", "detalhe", "disco", "cena", "idx", "locutor", "ST", "JP", "EN", "PT"]
    with open(OUT / "ACHADOS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(achados)
    with open(OUT / "ESCOLA.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["termos_PT", "termos_JP", "disco", "cena", "idx", "locutor", "JP", "EN", "PT"],
                           delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(escola)
    with open(OUT / "ORTOGRAFIA.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("palavra\tocorrencias\texemplos\n")
        for x in sorted(orto, key=lambda x: (freq[x], x)):
            f.write(f"{x}\t{freq[x]}\t{'; '.join(onde[x])}\n")
    with open(OUT / "NOMES.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("forma\tocorrencias\n")
        for k, v in sorted(nomes.items(), key=lambda x: -x[1]):
            f.write(f"{k}\t{v}\n")
        f.write("\nhonorífico\tocorrencias\n")
        for k, v in sorted(hon.items(), key=lambda x: -x[1]):
            f.write(f"{k}\t{v}\n")
    resumo = dict(unidades=len(unidades), por_disco=Counter(u["disco"] for u in unidades),
                  achados=Counter(a["classe"] for a in achados),
                  achados_detalhe=Counter(a["detalhe"].split(":")[0] for a in achados),
                  escola=len(escola), ortografia_desconhecidas=len(orto),
                  ortografia_hapax=sum(1 for x in orto if freq[x] == 1))
    (OUT / "RESUMO.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
