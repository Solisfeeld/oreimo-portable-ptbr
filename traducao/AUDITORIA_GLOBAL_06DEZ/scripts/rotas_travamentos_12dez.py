#!/usr/bin/env python3
"""§7 do complemento de 12/12: estatística dos travamentos a partir dos registros existentes (só leitura).
Para cada sessão de piloto (testes/visuais/etapaE_*/s*/piloto_log.tsv): disco, se terminou em erro de tempo
(TimeoutError no log do lote), último evento (cena@bloco), tempo de jogo até ali e tipo do último evento.
Uso: rotas_travamentos_12dez.py SAIDA_DIR"""
import sys, re, glob, os, collections
raiz = "testes/visuais"
saida = sys.argv[1]
erros = {}
for lg in glob.glob(f"{raiz}/etapaE_*/lote_*.log"):
    for ln in open(lg, errors="replace"):
        m = re.search(r"ERRO piloto (testes/visuais/\S+?)/[^/ ]+\.json -> \"(\w+)", ln)
        if m:
            erros[m.group(1)] = (m.group(2), os.path.basename(lg))
linhas = []
for pl in sorted(glob.glob(f"{raiz}/etapaE_*/s*/piloto_log.tsv")):
    ses = os.path.dirname(pl)
    ev = [l.rstrip("\n").split("\t") for l in open(pl, errors="replace") if l.strip()]
    if not ev:
        continue
    ult = ev[-1]
    cena = bloco = ""
    for e in reversed(ev):
        if len(e) >= 4 and e[2].startswith("_") or (len(e) >= 4 and re.match(r"[A-Z]{4}_\d{4}", e[2] or "")):
            cena, bloco = e[2], e[3]
            break
    t = ult[0].strip()
    disco = "2" if (cena.startswith("_") or "_d2" in ses) else "1"
    tipo_erro, lote = erros.get(ses, ("", ""))
    linhas.append((ses, disco, tipo_erro or "-", lote, t, ult[1] if len(ult) > 1 else "", cena, bloco))
os.makedirs(saida, exist_ok=True)
with open(f"{saida}/sessoes_piloto.tsv", "w") as f:
    f.write("sessao\tdisco\terro\tlote\tt_ultimo_evento_s\ttipo_ultimo_evento\tcena\tbloco\n")
    for l in linhas:
        f.write("\t".join(l) + "\n")
tot = collections.Counter(l[1] for l in linhas)
err = [l for l in linhas if l[2] != "-"]
print("sessões de piloto:", len(linhas), dict(tot), "| com erro de tempo:", len(err),
      dict(collections.Counter(l[1] for l in err)))
print("tipo do último evento nas com erro:", dict(collections.Counter(l[5] for l in err)))
ts = sorted(float(l[4]) for l in err if re.match(r"^[\d.]+$", l[4]))
if ts:
    print("tempo de jogo até o travamento (min): mín %.1f, mediana %.1f, máx %.1f" % (ts[0]/60, ts[len(ts)//2]/60, ts[-1]/60))
pos = collections.Counter(f"{l[6]}@{l[7]}" for l in err)
print("posições repetidas:", {k: v for k, v in pos.items() if v > 1})
print("saída:", f"{saida}/sessoes_piloto.tsv")
