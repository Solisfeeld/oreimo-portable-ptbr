#!/usr/bin/env python3
"""Regressão permanente da pontuação do L5 (norma do Mike de 17/12/2026; aplicada em 22/12/2026). Só leitura, sem arquivo do jogo.

Diálogos (tipos 100 e 104):
  R1 (D1 e D2) "......" dentro da frase ou no fim só quando o JP tem pausa longa (3 ou mais "…" seguidos);
  R2 (D1 e D2) "..." não abre a fala nem a frase seguinte (silêncio inicial = "......");
  V1 (D1 e D2) travessão colado entre dois textos ("palavra—continuação"): a pausa é " — ";
  V2 (D1 e D2) "palavra— continuação" só nas falas conferidas (palavra cortada ou correção);
  V3 (D1 e D2) retomada com espaço ("— Hã?") ou com "——" depois de frase;
  V4 (D1 e D2) "—." e o caractere "─" (U+2500);
  V5 (D1 e D2) "——" junto de texto só quando o JP tem traço longo (3 ou mais seguidos); com o travessão comum, "—";
  T1 (D1 e D2) títulos: "......" só quando o JP tem pausa longa; e o título da cena = a linha dele no envpsp.tsv (lote de 22/12);
  P1 (D1 e D2) cada fala dos registros editoriais de cena tem hoje o último PT aprovado.
As falas fora da regra estão uma a uma em testes/pontuacao_l5_excecoes.tsv, com o PT exato: se o texto mudar, a exceção deixa de valer.
As reticências do D1 (lotes E, F e G) e a regra V5 (lotes H e I) entraram em 23/12. Fora do alcance: o resto da interface.
Uso: python3 testes/teste_pontuacao_travessao_reticencias.py [--listar]"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

EXC = ROOT / "testes/pontuacao_l5_excecoes.tsv"
REG = {"1": ROOT / "traducao/disco1/APROVACOES_EDITORIAIS_D1_CENAS.tsv", "2": ROOT / "traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv"}


def ler(p):
    # sem interpretar aspas, como o teste_estado_d2_pos_A6.py
    return list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))


def pausas(t):
    for m in re.finditer(r"\.{3,}", t):
        a, b = t[:m.start()], t[m.end():]
        if not a.strip(" ＿¶\"“(«"):
            yield m.group(), "inicio"
        elif re.search(r"[.!?][)\"”]?[ ＿¶]*$", a):
            yield m.group(), "frase"
        else:
            yield m.group(), "dentro ou fim"


def violacoes(d, jp, pt):
    v = set()
    longa = re.search(r"…{3,}", jp)
    for g, pos in pausas(pt):
        if len(g) == 6 and pos == "dentro ou fim" and not longa:
            v.add("R1")
        if len(g) == 3 and pos != "dentro ou fim":
            v.add("R2")
    t = re.sub(r"^[\"“]", "", pt.replace("＿", " ").replace("¶", " "))  # aspas de abertura não contam
    if "─" in t or re.search(r"—\.(?!\.)", t):
        v.add("V4")
    if re.search(r"[^\s—]—+(?=[^\s—!?.,;:\"”~～①♪])", t):
        v.add("V1")
    if re.search(r"[^\s—]—+ +[^\s—]", t):
        v.add("V2")
    if re.match(r"—+ ", t) or re.search(r"[.!?…]\"? ——+[^\s—]", t):
        v.add("V3")
    if "——" in t and re.search(r"[^\s—!?.\"”]", t) and not re.search(r"[―─—]{3,}", jp):
        v.add("V5")
    return v


def carregar(tipos=(100, 104)):
    """{(disco, cena, idx): (JP, PT)}; tipos=None traz todos (títulos e mensagens incluídos)."""
    return {(d, f.stem, e.idx): (e.jp, e.pt) for d in "12" for f in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt"))
            for e in tradfile.parse(f)[1] if (tipos is None or e.type in tipos) and e.pt}


def conferir(falas, exc):
    """[(chave, regra, pt)] das violações sem exceção para o texto atual."""
    return [(k, r, pt) for k, (jp, pt) in falas.items() for r in sorted(violacoes(k[0], jp, pt)) if exc.get((*k, r)) != pt]


def main():
    falas = carregar()
    if "--listar" in sys.argv:
        for k, r, pt in conferir(falas, {}):
            print(*k, r, falas[k][0], pt, sep="\t")
        return 0
    exc = {(x["disco"], x["cena"], int(x["idx"]), x["regra"]): x["PT"] for x in ler(EXC)}
    falhas = 0

    def ok(c, m):
        nonlocal falhas
        print(("OK    " if c else "FALHA ") + m); falhas += not c

    ruins = conferir(falas, exc)
    ok(not ruins, f"{len(falas)} falas: nenhuma fora da norma sem exceção registrada {ruins[:5] or ''}")
    usadas = {(*k, r) for k, (jp, pt) in falas.items() for r in violacoes(k[0], jp, pt)}
    ok(set(exc) <= usadas, f"{len(exc)} exceções registradas, todas ainda necessárias {sorted(set(exc) - usadas)[:5] or ''}")
    todas = carregar(None)
    for d in "12":
        ult = {(d, x["cena"], int(x["idx"])): x["PT_depois"] for x in ler(REG[d])}
        dif = [k for k, pt in ult.items() if todas.get(k, ("", None))[1] != pt]
        ok(bool(ult) and not dif, f"D{d}: {len(ult)} falas dos registros editoriais com o último PT aprovado {dif[:5] or ''}")
    env = {"1": {}, "2": {}}
    # o envpsp.tsv é gravado com aspas de CSV (ferramentas/sincronizar_envpsp.py)
    for d in "12":
        for x in csv.DictReader(open(ROOT / f"traducao/disco{d}/sistema/envpsp.tsv", encoding="utf-8", newline=""), delimiter="\t"):
            if x["nt"].strip() == "título (= bloco da cena)":
                env[d].setdefault(x["jp"], set()).add(x["pt"])
    tit = {k: v for k, v in todas.items() if k not in falas}

    def ruim_t(jp, pt, d="2"):
        return ("......" in pt and not re.search(r"…{3,}", jp)) or (jp in env[d] and pt not in env[d][jp])
    ruins_t = [(k, v[1]) for k, v in tit.items() if ruim_t(*v, k[0])]
    ok(all(env.values()) and not ruins_t, f"D1 e D2: {len(tit)} títulos e avisos com a pontuação da norma e iguais ao envpsp {ruins_t[:4] or ''}")
    ok(ruim_t("デート……？", "Encontro......?") and ruim_t("デート……？", "Encontro?") and not ruim_t("デート……？", "Encontro...?"),
       "negativos: título com \"......\" ou diferente do envpsp acusado")
    # negativos: a regra tem de acusar cada forma errada e aceitar cada forma certa
    neg = [("2", "そう……だ", "É...... isso.", "R1"), ("2", "……うん", "...É.", "R2"), ("1", "ふう……。", "Ufa......", "R1"), ("1", "……", "...", "R2"), ("1", "で──見たの？", "E aí—você viu?", "V1"),
           ("2", "だが――今日は", "Só que— hoje, não.", "V2"), ("2", "――え？", "— Hã?", "V3"), ("2", "お待たせ。――上がれよ", "Desculpa. ——Entra.", "V3"),
           ("2", "さて──。", "Pronto—. Acabou.", "V4"), ("1", "────", "────", "V4"),
           ("2", "翌日――。", "No dia seguinte——.", "V4"),
           ("1", "翌日──", "No dia seguinte——", "V5"), ("2", "――どうぞ", "——Entre.", "V5"), ("2", "こいつ", "Será que ela——", "V5")]
    ok(all(r in violacoes(d, j, p) for d, j, p, r in neg), f"negativos: {len(neg)} formas erradas acusadas")
    pos = [("2", "……うん……", "......É..."), ("2", "彼は…………だ", "Ele...... foi."), ("1", "で──見たの？", "E aí — você viu?"), ("1", "……っ……", "......Ngh..."), ("1", "つか…………でもよ", "Mas...... mesmo assim."),
           ("2", "――え？", "—Hã?"), ("2", "きゃ――っ！", "Kyaaa—!"), ("2", "そうか。……じゃあ", "Entendi. ......Então vamos."), ("2", "お待たせ。――上がれよ", "Desculpa. —Entra."),
           ("2", "翌日――。", "No dia seguinte—"), ("1", "間があって────", "Depois de alguns instantes——"), ("2", "――――ッ！！", "——!!"), ("2", "――ッ！！", "——!!")]
    ok(not any(violacoes(d, j, p) for d, j, p in pos), f"positivos: {len(pos)} formas certas aceitas")
    k = next(iter(exc)); jp, pt = falas[k[:3]]
    ok(bool(conferir({k[:3]: (jp, pt + " x")}, exc)), "negativo: exceção não vale para outro texto")
    print(f"RESUMO: {'OK' if not falhas else str(falhas) + ' FALHA(S)'}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
