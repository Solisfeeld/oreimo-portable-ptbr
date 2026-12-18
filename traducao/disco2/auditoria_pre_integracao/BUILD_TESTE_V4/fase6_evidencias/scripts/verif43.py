"""Fase 6 — verificação estrutural das 43 entradas V4 na ISO V4 (somente leitura).
Para cada entrada: bloco JP@idx -> bloco(s) V4 por alinhamento estrutural (não pelo índice cru),
texto = tradução final aprovada (normalizado), largura de linha, nº de linhas/caixas,
locutor, saltos/janelas da cena remapeados. Saída: TSV no stdout."""
import csv, re, sys
from pathlib import Path
from analise_offset import load, analisar, ISO_JP, ISO_V4, ROOT
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir
from oreimo_script import split_speaker

TAB = ROOT / "traducao/disco2/auditoria_pre_integracao/REAVALIACAO_CRITICA_V4/TRADUCOES_FINAIS_PROPOSTAS_CORRIGIDA.tsv"
rows = list(csv.DictReader(open(TAB, encoding="utf-8"), delimiter="\t"))
rj, rv = load(ISO_JP), load(ISO_V4)
cache = {}
def norm(s):
    s = s.replace("＿", " ").replace("¶", " ")
    return re.sub(r"\s+", " ", s).strip()
names = construir.load_names(disco="2")
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["n", "cena", "idx", "classificacao", "idx_v4", "deslocamento", "n_caixas", "linhas_por_caixa",
              "larg_max", "locutor_jp", "locutor_v4", "locutor_ok", "texto_ok", "saltos_cena", "problemas_estrut", "texto_v4"])
for r in rows:
    cena, idx = r["cena"], int(r["idx"])
    if cena not in cache:
        cache[cena] = analisar(rj, rv, cena)
    oj, ov, mapa, extras, prob, saltos = cache[cena]
    j = mapa[idx]
    blocos = [j]
    k = j + 1
    while k in extras:
        blocos.append(k); k += 1
    bj = oj.blocks[idx]
    spk_jp, _ = split_speaker(bj.text) if bj.type == 100 else (None, bj.text)
    textos, spks, larg, nlin = [], set(), 0, []
    for b in blocos:
        t = ov.blocks[b].text
        s, body = split_speaker(t) if ov.blocks[b].type == 100 else (None, t)
        spks.add(s); textos.append(body)
        linhas = body.split("＿")
        nlin.append(len(linhas))
        if ov.blocks[b].type == 100:
            larg = max([larg] + [construir.width(l, s is not None) for l in linhas])
    esperado_spk = names.get(spk_jp, spk_jp) if spk_jp else None
    spk_ok = spks == {esperado_spk}
    final = r["traducao_final_proposta"]
    texto_ok = norm(" ".join(textos)) == norm(final)
    out.writerow([r["n"], cena, idx, r["classificacao"], "/".join(map(str, blocos)), j - idx, len(blocos),
                  "+".join(map(str, nlin)), larg, spk_jp or "(narr/título)", "|".join(str(s) for s in spks),
                  "OK" if spk_ok else "DIVERGE", "OK" if texto_ok else "DIVERGE", len(saltos), len(prob),
                  " ¶ ".join(textos)])
