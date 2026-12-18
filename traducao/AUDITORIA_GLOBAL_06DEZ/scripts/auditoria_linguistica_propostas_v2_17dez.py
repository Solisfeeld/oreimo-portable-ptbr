#!/usr/bin/env python3
"""Auditoria linguística D1+D2 — etapa 2 (17/12/2026): propostas v2, organizadas por gravidade, com contexto (fala anterior e
seguinte). Parte da lista da etapa 1 (auditoria_linguistica_propostas_17dez.py, intacta) e aplica a revisão individual pedida
pelo Mike (item 7): retiradas, reformulações e acréscimos, cada um justificado. Só leitura: nada é aplicado.
Saída: AG/AUDITORIA_LINGUISTICA_17DEZ/etapa2/PROPOSTAS_v2.{tsv,md}"""
import csv, sys, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir, tradfile  # noqa: E402
spec = importlib.util.spec_from_file_location("e1", Path(__file__).with_name("auditoria_linguistica_propostas_17dez.py"))
e1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(e1)
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/etapa2"

RETIRADAS = {
 "L22a": "Conferida no contexto: a Saori passa ao assunto que motivou o encontro (o material). \"Mais importante, veja:\" é "
         "compreensível e não muda o sentido; trocar seria preferência estilística.",
 "L22d": "Conferida no contexto: a Manami diz que o arranhão dela não importa e que o mais importante é a Kirino estar bem. "
         "Aqui \"Mais importante\" é uso legítimo em PT (prioridade real), não decalque.",
}
MUDA = {  # id -> (PT proposto, justificativa nova ou None)
 "L21c": ("Oh! Não esperava menos de Kuroneko-shi, de 【Nível nacional】!", "Reformulada na etapa 2 (\"não se esperava\" ficava "
          "artificial). Ver L21a. O termo 【Nível nacional】 (O.R.E.) fica intacto."),
 "L22f": ("Chega de papo, vamos começar. O banquete demoníaco, mais escuro que as trevas da noite......", "O Kyousuke corta o "
          "cumprimento do outro jogador para começar o jogo: mudança de assunto, não prioridade. Ver L22b."),
 "L22j": (None, "O Kyousuke foge da acusação da Ayase mudando de assunto. Caso-limite: \"Mais importante\" também pode ser lido "
          "como ironia dele; se preferir, manter. Ver L22b."),
 "L22b": (None, "\"Mais importante,\" como conector solto decalca o inglês \"More importantly\" (それより/そんなことより = "
          "\"deixando isso de lado\"). Critério da etapa 2, fala a fala: só se propõe troca quando o que vem depois NÃO é "
          "apresentado como mais importante (simples mudança de assunto ou esquiva); quando há prioridade real ou a frase "
          "completa \"o mais importante é…\", mantém-se. Aqui \"ao que interessa\" já diz a prioridade: \"Mais importante\" "
          "fica redundante."),
}
ADD = [
 ("L21j", "1", "DSAO_0058T", 145, "MÉDIA", "decalque do inglês (さすが)", "Ngh!? Uma piada clássica dessas não cola mesmo com você...!",
  "JP 「さすが鉄板なネタじゃ通用しねーか……！」: o さすが elogia a esperteza da Saori (\"como era de esperar de você, uma piada "
  "batida não cola\"). \"Como esperado,\" decalca o inglês; \"…não cola mesmo com você\" põe o さすが no alvo certo."),
 ("L21k", "2", "_EMAN_0006A", 108, "MÉDIA", "decalque do inglês (やっぱり)", "Hum, tem lugar assim também? A Manami conhece tudo mesmo.",
  "JP 「やっぱり麻奈実は詳しいな」. \"Como esperado, a Manami…\" decalca o inglês; \"…mesmo\" é a forma natural de やっぱり."),
 ("L21l", "2", "_EMAN_0006A", 435, "MÉDIA", "decalque do inglês (やっぱり)", "Hum, tem lugar assim também? A Manami conhece tudo mesmo.",
  "Mesma fala em outro ramo (L21k)."),
 ("L21m", "2", "_EMAN_0018T", 129, "MÉDIA", "decalque do inglês (さすが)", "Achei que você tinha esquecido, mas você não falha, Kyou-chan.",
  "JP 「さすがだね、きょうちゃん」. \"…mas, como esperado, Kyou-chan.\" fica truncado e decalca o inglês."),
 ("L21n", "2", "_EMAN_0018T", 296, "MÉDIA", "decalque do inglês (さすが)", "Achei que você tinha esquecido, mas você não falha, Kyou-chan.",
  "Mesma fala em outro ramo (L21m)."),
 ("L22k", "2", "_CKUR_0000A", 180, "MÉDIA", "decalque do inglês (それより)", "Ei, ei, mudando de assunto~",
  "A Hinata (criança) só muda de assunto (resposta: \"Hm?\"). \"Mais importante~\" na boca dela soa traduzido. Ver L22b."),
 ("L22l", "2", "_EMAN_0028A", 103, "MÉDIA", "decalque do inglês (それより)",
  "Aff. ......Bom, foi graças ao vovô que deu pra viajar, então deixa pra lá. Enfim, toma, a lembrancinha.",
  "Mudança de assunto (entregar a lembrancinha), não prioridade. Ver L22b."),
 ("L22m", "2", "_EMAN_0028A", 321, "MÉDIA", "decalque do inglês (それより)",
  "Aff. ......Bom, foi graças ao vovô que deu pra viajar, então deixa pra lá. Enfim, toma, a lembrancinha.", "Mesma fala em outro ramo (L22l)."),
 ("L22n", "2", "_GSEN_0023A", 40, "MÉDIA", "decalque do inglês (それより)", "Ah, não, não, coisa minha! Mas, mudando de assunto, foi divertido, a montanha-russa!",
  "A Sena desconversa (\"coisa minha\") e muda de assunto. Ver L22b."),
 ("L35", "2", "_GSEN_0018A", 17, "BAIXA", "naturalidade", "Se bem que é da Kirino.",
  "JP 「桐乃のだけど。」 (EN \"It's Kirino's but whatever.\"), comentário do Kyousuke depois de oferecer emprestado o livro de "
  "ilustrações. \"Ele é da Kirino, mas.\" termina em \"mas.\", o que não é natural em PT; \"Se bem que…\" é o equivalente de だけど "
  "como ressalva final. (Achado na conferência da pontuação final.)"),
 ("L36a", "2", "_DSAO_0018A", 286, "MÉDIA", "terminologia (姉さん da Saori)", "N...... Nee-san!?",
  "A Saori (forma sem óculos, registro formal: ですわ) chama a irmã Kaori de 「姉さん」; EN \"Nee-san\". \"Mana\" é coloquial "
  "demais para ela e, no mesmo disco, é o apelido da Manami (まなちゃん → \"Mana-chan\", _BKIR_0029A/_BKIR_0031A). O projeto "
  "mantém os tratamentos de irmandade japoneses (Onii-chan, Aniki, Nee-sama da Tamaki, Ruri-nee). Alternativa: \"Irmã!?\"."),
 ("L36b", "2", "_DSAO_0033A", 54, "MÉDIA", "terminologia (姉さん da Saori)", "......Nee-san.", "Ver L36a."),
]
GRAV = [("SENTIDO", "Erros de sentido (fidelidade ao JP)"), ("TERMINOLOGIA", "Terminologia, tratamento e coerência de termos"),
        ("NATURALIDADE", "Naturalidade e decalques"), ("GRAMATICA", "Gramática e ortografia"), ("PONTUACAO", "Pontuação"),
        ("DIAGRAMACAO", "Diagramação (quebra de linha)")]
def grav(pid):
    b = pid.rstrip("abcdefghijklmn")
    return {"L01": "SENTIDO", "L23": "SENTIDO", "L24": "SENTIDO", "L28": "SENTIDO", "L29": "SENTIDO", "L10": "SENTIDO",
            "L25": "SENTIDO", "L09": "SENTIDO", "L26": "TERMINOLOGIA", "L27": "TERMINOLOGIA", "L36": "TERMINOLOGIA",
            "L06": "TERMINOLOGIA", "L07": "TERMINOLOGIA", "L08": "TERMINOLOGIA", "L13": "GRAMATICA", "L14": "GRAMATICA",
            "L16": "GRAMATICA", "L17": "GRAMATICA", "L02": "PONTUACAO", "L11": "PONTUACAO", "L12": "PONTUACAO", "L15": "PONTUACAO",
            "L19": "PONTUACAO", "L32": "PONTUACAO", "L34": "PONTUACAO", "L20": "DIAGRAMACAO"}.get(b, "NATURALIDADE")

def reservas():
    import re
    fora = {}
    for x in csv.DictReader(open(ROOT / "traducao/disco1/auditoria_fidelidade/ocorrencias.tsv", encoding="utf-8"), delimiter="\t"):
        if "FORA" in x["ESTADO"]: fora[("1", x["CENA"], int(x["IDX"]))] = "D1 FORA DO ESCOPO (conferência externa, 06/11)"
    return fora
def reserva(fora, d, c, e):
    import re
    if d == "1": return fora.get((d, c, e.idx), "")
    m = re.search(r"grupo: (G[23]) — ([^;|]*)", e.nt or "")
    return f"D2 A6 {m.group(1)} ({m.group(2).strip()})" if m else ""
def main():
    fora = reservas()
    P = []
    for p in e1.P:
        if p[0] in RETIRADAS: continue
        if p[0] in MUDA:
            novo, j = MUDA[p[0]]; p = list(p); p[6] = novo or p[6]; p[7] = j or p[7]; p = tuple(p)
        P.append(p)
    P += ADD
    cache, linhas, prob = {}, [], []
    for pid, d, c, i, pri, cl, novo, just in P:
        if (d, c) not in cache:
            es = [e for e in tradfile.parse(ROOT / f"traducao/disco{d}/cenas/{c}.txt")[1] if e.pt]
            cache[(d, c)] = es
        es = cache[(d, c)]; k = next((n for n, e in enumerate(es) if e.idx == i), None)
        if k is None: prob.append(f"{pid}: unidade inexistente"); continue
        e = es[k]; fala = e.kind != "narracao"
        L0, L1 = construir.layout(e.pt, fala), construir.layout(novo, fala)
        w1 = max(construir.width(x, fala) for b in L1 for x in b)
        ok = len(L1) <= len(L0) and all(len(b) <= 3 for b in L1) and w1 <= construir.MAX_WIDTH
        lay = f"caixas {len(L0)}→{len(L1)}; linhas {'/'.join(str(len(b)) for b in L0)}→{'/'.join(str(len(b)) for b in L1)}; larg. máx. {w1}" + ("" if ok else " ⚠")
        if not ok: prob.append(f"{pid}: {lay}")
        if novo == e.pt: prob.append(f"{pid}: igual ao vigente")
        ctx = lambda x: f"@{x.idx} {x.speaker_jp or '(narração)'}: JP {x.jp} | PT {x.pt}"
        linhas.append(dict(id=pid, gravidade=grav(pid), reserva_revisao=reserva(fora, d, c, e), prioridade=pri, classe=cl, disco=d, cena=c, idx=i,
                           locutor=e.speaker_jp or "(narração/aviso)", ST=e.st, JP=e.jp, EN=(e.en[0] if e.en else ""),
                           PT_vigente=e.pt, PT_proposto=novo, contexto_anterior=ctx(es[k-1]) if k else "",
                           contexto_seguinte=ctx(es[k+1]) if k+1 < len(es) else "", layout_proposto=lay, justificativa=just))
    ordem = {g: n for n, (g, _) in enumerate(GRAV)}; pri = {"ALTA": 0, "MÉDIA": 1}
    linhas.sort(key=lambda x: (ordem[x["gravidade"]], pri.get(x["prioridade"], 2), x["id"]))
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "PROPOSTAS_v2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t"); w.writeheader(); w.writerows(linhas)
    md = ["# Auditoria linguística D1+D2 — propostas v2 por gravidade (17/12/2026; NADA APLICADO)", "",
          f"{len(linhas)} propostas (etapa 1: 70; retiradas {len(RETIRADAS)}; acrescentadas {len(ADD)}; reformuladas "
          f"{sum(1 for k, v in MUDA.items() if v[0])}). Cada item tem JP, EN, PT vigente, PT proposto, a fala anterior e a seguinte, "
          "a justificativa e a simulação do layout (construtor oficial, 480 u, até 3 linhas por caixa).", "",
          "As 60 propostas de pontuação final estão à parte em `PONTUACAO_FINAL_CLASSIFICADA.tsv` (dependem da norma do "
          "`NORMA_PONTUACAO_TRAVESSAO.md`).", "", "## Resumo", "", "| Gravidade | Propostas | ALTA | MÉDIA | BAIXA |", "|---|---|---|---|---|"]
    for g, nome in GRAV:
        xs = [x for x in linhas if x["gravidade"] == g]
        md.append(f"| {nome} | {len(xs)} | {sum(x['prioridade']=='ALTA' for x in xs)} | {sum(x['prioridade']=='MÉDIA' for x in xs)} | "
                  f"{sum(x['prioridade'].startswith('BAIXA') for x in xs)} |")
    md += ["", "## Retiradas na etapa 2 (conferência individual)", ""] + [f"- **{k}**: {v}" for k, v in RETIRADAS.items()] + [""]
    for g, nome in GRAV:
        md += [f"## {nome}", ""]
        for x in (y for y in linhas if y["gravidade"] == g):
            md += [f"### {x['id']} — D{x['disco']} `{x['cena']}`@{x['idx']} — {x['classe']} — prioridade {x['prioridade']}", "",
                   f"- Locutor: {x['locutor']} (ST {x['ST'] or '—'})"] + ([f"- ⚠ Unidade em reserva de revisão: {x['reserva_revisao']}. A proposta é só objetiva (pontuação/grafia/termo); a revisão de conteúdo continua reservada."] if x['reserva_revisao'] else []) + [f"- JP: {x['JP']}", f"- EN: {x['EN']}",
                   f"- PT vigente: {x['PT_vigente']}", f"- **PT proposto: {x['PT_proposto']}**",
                   f"- Antes: {x['contexto_anterior']}", f"- Depois: {x['contexto_seguinte']}",
                   f"- Justificativa: {x['justificativa']}", f"- Layout do proposto: {x['layout_proposto']}", ""]
    (OUT / "PROPOSTAS_v2.md").write_text("\n".join(md), encoding="utf-8")
    import collections
    print("em reserva:", [(x['id'], x['reserva_revisao'][:12]) for x in linhas if x['reserva_revisao']])
    print(len(linhas), collections.Counter(x["gravidade"] for x in linhas), "problemas:", prob or "nenhum")
main()
