#!/usr/bin/env python3
"""Prepara (NÃO executa) a importação das 2.610 traduções do Disco 2 no formato de humana_disco2.py.

Lê (somente leitura): a cópia de trabalho TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv, os arquivos de cena
(JP e contexto, via humana_disco2.linha) e a saída da auditoria em modo trabalho (COBERTURA_AUDITORIA.tsv +
lotes/correcoes_a_confirmar.tsv). Grava só na pasta de saída (nova ou vazia):
  IMPORTACAO_D2_2610_AGUARDANDO.tsv  colunas = humana_disco2.CAMPOS (as 25 que o importador lê) + 4 colunas extras
                                     (o importador as ignora: usa só cena, idx, jp, pt, estado, observacoes)
  RESUMO.json

Nenhuma linha sai APROVADA: todas ficam "AGUARDANDO REVISÃO" — o importador só grava linhas APROVADA, então este
arquivo, como está, não importa nada. A aprovação é do Mike (trocar `estado` para APROVADA linha a linha).
Colunas extras: situacao_integracao (VERIFICADA / CORRECAO_AGUARDANDO_DECISAO / SEM_REVISAO_LINGUISTICA),
estado_linguistico, fontes_revisao, validacao_tecnica.

Uso: python3 ferramentas/preparar_importacao_d2.py --auditoria DIR_DA_AUDITORIA_TRABALHO --lotes DIR_LOTES --saida DIR
"""
import argparse
import collections
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
import construir  # noqa: E402
import humana_disco2 as hd  # noqa: E402
import auditoria_pre_integracao_d2 as A  # noqa: E402

EXTRAS = ["situacao_integracao", "estado_linguistico", "fontes_revisao", "validacao_tecnica"]
VERIFICADA = {"REVISADA_FIEL", "REVISADA_FIEL_NOTA"}


def tsv(p):
    t = Path(p).read_text(encoding="utf-8").split("\n")
    cab = t[0].split("\t")
    return [dict(zip(cab, ln.split("\t"))) for ln in t[1:] if ln]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--auditoria", required=True, help="pasta da auditoria rodada com --consolidado trabalho")
    ap.add_argument("--lotes", required=True, help="pasta de lotes da mesma execução")
    ap.add_argument("--saida", required=True)
    a = ap.parse_args()
    out = Path(a.saida).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"pasta de saída não está vazia (não sobrescrevo): {out}")
    est = json.loads((Path(a.auditoria) / "ESTATISTICAS.json").read_text(encoding="utf-8"))
    assert est["texto_auditado"]["arquivo"].endswith(A.TRAB.name), "a auditoria indicada não é a da cópia de trabalho"
    assert est["texto_auditado"]["sha256"] == A.sha(A.TRAB), "a cópia de trabalho mudou depois da auditoria: rode de novo"
    cob = {(r["cena"], r["idx"]): r for r in tsv(Path(a.auditoria) / "COBERTURA_AUDITORIA.tsv")}
    corr = {(r["cena"], r["idx"]) for r in tsv(Path(a.lotes) / "correcoes_a_confirmar.tsv") if r["conjunto"] == "2610"}
    cab, rows = A.tsv_bruto(A.TRAB)
    assert cab == A.COLS and len(rows) == 2610 and set(cob) == {(r[0], r[1]) for r in rows}
    nomes = construir.load_names(disco="2")
    cenas = {}
    linhas, cont = [], collections.Counter()
    for r in rows:
        cena, idx, pt = r[0], r[1], r[5]
        # mesma regra do importador (humana_disco2._conferir): escape CSV = "…" com "" dentro; fala citada "…" é válida
        assert pt.strip() and not (len(pt) > 1 and pt[0] == pt[-1] == '"' and '""' in pt), \
            (cena, idx, "pt vazio ou com escape CSV na cópia de trabalho")
        if cena not in cenas:
            cenas[cena] = tradfile.parse(A.CENAS / f"{cena}.txt")[1]
        ents = cenas[cena]
        i = next(n for n, e in enumerate(ents) if str(e.idx) == idx)
        d = hd.linha(cena, ents, i, nomes, {}, pt, hd.AGUARDANDO)   # reserv={}: não esvazia o pt nem força PENDENTE
        assert d["pt"] == pt and d["estado"] == hd.AGUARDANDO and d["jp"] == ents[i].jp
        c = cob[(cena, idx)]
        el = c["estado_linguistico"]
        if el in VERIFICADA and (cena, idx) not in corr:
            sit = "VERIFICADA"
        elif el == "NAO_ANALISADA":
            sit = "SEM_REVISAO_LINGUISTICA"
        else:
            sit = "CORRECAO_AGUARDANDO_DECISAO"
        d.update(situacao_integracao=sit, estado_linguistico=el, fontes_revisao=c["fontes_revisao"],
                 validacao_tecnica=c["validacao_estrutural"])
        cont[sit] += 1
        linhas.append(d)
    out.mkdir(parents=True, exist_ok=True)
    arq = out / "IMPORTACAO_D2_2610_AGUARDANDO.tsv"
    campos = hd.CAMPOS + EXTRAS
    for d in linhas:
        for k in campos:
            v = str(d.get(k, ""))
            assert "\t" not in v and "\n" not in v and "\r" not in v, (d["cena"], d["idx"], k)
    with open(arq, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", lineterminator="\n", extrasaction="ignore",
                           quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(linhas)
    # releitura pelo leitor do próprio importador
    lidas = hd._ler(arq)
    ok = (len(lidas) == 2610 and all(x["pt"] == y["pt"] and x["jp"] == y["jp"] and x["estado"] == hd.AGUARDANDO
                                      for x, y in zip(lidas, linhas)) and not hd._aprovadas(arq))
    resumo = dict(arquivo=str(arq.relative_to(ROOT)) if arq.is_relative_to(ROOT) else str(arq), sha256=A.sha(arq), linhas=len(linhas),
                  chaves_distintas=len({(d["cena"], d["idx"]) for d in linhas}),
                  fonte=str(A.TRAB.relative_to(ROOT)), fonte_sha256=A.sha(A.TRAB),
                  estado=dict(collections.Counter(d["estado"] for d in linhas)), aprovadas=0,
                  situacao_integracao=dict(cont),
                  releitura_pelo_importador_ok=ok,
                  observacao="nenhuma linha APROVADA: `humana_disco2.py importar` não grava nada com este arquivo")
    (out / "RESUMO.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
