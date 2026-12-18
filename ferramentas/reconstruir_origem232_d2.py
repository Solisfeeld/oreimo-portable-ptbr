#!/usr/bin/env python3
"""Reconstrução DOCUMENTADA (não restauração) do humana/ORIGEM_TRADUCOES_232.tsv do Disco 2.

O arquivo original foi excluído de propósito pelo Mike (07/11/2026) e NÃO é recriado com o nome original. Este script
reexecuta a lógica de consolidar_232_disco2.main() — sem alterá-la — com as DUAS saídas desviadas:
  FINAL  → pasta temporária (só para provar, byte a byte, que as entradas preservadas reproduzem o FINAL oficial; apagada)
  ORIGEM → <saída>/ORIGEM_TRADUCOES_232_RECONSTRUIDO.tsv
e confere cada uma das 232 linhas contra a evidência independente gravada enquanto o original existia
(testes/auditoria_d2/base_original/CONFERENCIA_232.tsv, gerada pela auditoria que lia o original).

Saídas novas (a pasta precisa não existir ou estar vazia):
  ORIGEM_TRADUCOES_232_RECONSTRUIDO.tsv   mesmo esquema do original (13 colunas)
  PROVENIENCIA_CAMPOS.tsv                 de onde sai cada campo e se foi conferido contra evidência do original
  VALIDACAO_POR_CHAVE.tsv                 conferência individual das 232 chaves
  VALIDACAO.json                          resumo + SHA-256 das entradas antes/depois

Uso: python3 ferramentas/reconstruir_origem232_d2.py [--saida DIR]
"""
import argparse
import contextlib
import hashlib
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import consolidar_232_disco2 as c232  # noqa: E402
import auditoria_pre_integracao_d2 as A  # noqa: E402

PADRAO = ROOT / "traducao" / "disco2" / "auditoria_pre_integracao" / "reconstrucao_origem232"
EVID = ROOT / "testes" / "auditoria_d2" / "base_original" / "CONFERENCIA_232.tsv"
ORIGINAL = c232.H / "ORIGEM_TRADUCOES_232.tsv"

PROV = [  # campo, fonte, situação da recuperação
    ("cena", "lacunas (pt-br vazio) de TRADUCOES_CONSOLIDADAS_DISCO2_2610_RECUPERADAS.tsv",
     "RECUPERADO E CONFERIDO: conjunto de chaves = evidência base_original/CONFERENCIA_232.tsv"),
    ("idx", "idem", "RECUPERADO E CONFERIDO (idem)"),
    ("fontes_encontradas", "log do notebook (.ipynb) + xlsx + FRESCURA.tsv",
     "RECALCULADO das fontes preservadas pela regra do consolidador; sem evidência independente do valor original"),
    ("pt_notebook", "log do notebook + FRESCURA.tsv", "RECALCULADO (idem); sem evidência independente"),
    ("pt_revisada_xlsx", "xlsx", "RECUPERADO E CONFERIDO: = coluna versao_excel da evidência, nas 232 chaves"),
    ("pt_frescura_tsv", "FRESCURA.tsv",
     "RECUPERADO E CONFERIDO: = coluna versao_frescura da evidência, nas 232 chaves"),
    ("fonte_utilizada", "regra de escolha do consolidador",
     "RECALCULADO; CONFERIDO INDIRETAMENTE: o PT escolhido reproduz o FINAL oficial byte a byte"),
    ("versoes_alternativas", "xlsx × FRESCURA.tsv",
     "parte do Excel RECUPERADA E CONFERIDA (= relacao_excel_frescura da evidência); demais partes recalculadas"),
    ("problemas_alinhamento", "reservadas.tsv × FRESCURA.tsv × xlsx",
     "RECALCULADO das fontes preservadas; sem evidência independente"),
    ("problemas_tecnicos", "conferir_codigos (determinístico) + humana_disco2._conferir sobre os arquivos de cena "
     "ATUAIS e o construir/quebra ATUAIS",
     "RECALCULADO COM O ESTADO ATUAL: os avisos de caixa podem diferir do original se cenas/layout mudaram; "
     "NÃO VERIFICÁVEL contra o original"),
    ("problemas_tecnicos_alternativa_xlsx", "conferir_codigos sobre a versão xlsx",
     "RECALCULADO (determinístico); sem evidência independente"),
    ("revisao_humana", "texto fixo do consolidador + observacoes do FRESCURA.tsv + códigos",
     "RECALCULADO (determinístico); é um rótulo de procedência, NÃO um parecer de revisão"),
    ("pt_alternativa_xlsx", "xlsx (texto integral)",
     "RECUPERADO: texto integral da célula do xlsx; consistência com a evidência via versao_excel"),
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tsv(p):
    t = Path(p).read_text(encoding="utf-8").split("\n")
    cab = t[0].split("\t")
    return cab, [dict(zip(cab, ln.split("\t"))) for ln in t[1:] if ln]


def grava(p, cab, linhas):
    with open(p, "w", encoding="utf-8", newline="") as fh:
        fh.write("\t".join(cab) + "\n")
        for ln in linhas:
            vals = [str(x) for x in ln]
            assert all("\t" not in v and "\n" not in v for v in vals)
            fh.write("\t".join(vals) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default=str(PADRAO))
    a = ap.parse_args()
    out = Path(a.saida).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"pasta de saída não está vazia (não sobrescrevo): {out}")
    if ORIGINAL.exists():
        raise SystemExit(f"{ORIGINAL} existe: esta ferramenta só serve para a ausência do original")
    out.mkdir(parents=True, exist_ok=True)
    entradas = [c232.BASE, c232.RES, c232.NB, c232.XLSX, c232.FRES, c232.FINAL, A.COPIA, EVID]
    h0 = {str(p.relative_to(ROOT)): sha(p) for p in entradas}

    rec = out / "ORIGEM_TRADUCOES_232_RECONSTRUIDO.tsv"
    final_oficial, origem_oficial = c232.FINAL, c232.ORIGEM
    with tempfile.TemporaryDirectory() as td:
        regen = Path(td) / "FINAL_regenerado.tsv"
        c232.FINAL, c232.ORIGEM = regen, rec
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                c232.main()
        finally:
            c232.FINAL, c232.ORIGEM = final_oficial, origem_oficial
        rel = json.loads(buf.getvalue())
        final_igual = regen.read_bytes() == final_oficial.read_bytes()
        sha_regen = sha(regen)

    cab, rows = tsv(rec)
    _cab_e, ev = tsv(EVID)
    evk = {(r["cena"], r["idx"]): r for r in ev}
    fr = {(r["cena"], r["idx"]): r for r in A.dict_bruto(c232.FRES)}
    xl_ = c232.ler_xlsx(c232.XLSX)
    xl = {(d["cena"], d["idx"]): d for d in (dict(zip(xl_[0], r)) for r in xl_[1:])}
    fin = {(r[0], r[1]): r for r in A.tsv_bruto(c232.FINAL)[1]}
    por_chave, falhas = [], []
    for r in rows:
        k = (r["cena"], r["idx"])
        e = evk.get(k)
        rel_x = r["versoes_alternativas"].split(" | ")[0].replace("Traducao_PT-BR_REVISADA_com_cena_idx: ", "")
        if not rel_x.startswith(("DIFERENTE", "mesmo texto", "idêntica")):
            rel_x = "nenhuma"
        chk = dict(
            chave_na_evidencia=e is not None,
            pt_revisada_xlsx=e is not None and (r["pt_revisada_xlsx"] == "sim") == (e["versao_excel"] == "SIM"),
            pt_frescura_tsv=e is not None and (r["pt_frescura_tsv"] == "sim") == e["versao_frescura"].startswith("SIM"),
            relacao_excel=e is not None and rel_x == e["relacao_excel_frescura"],
            derivacao_da_auditoria=e is not None and A.relacao_excel_frescura(
                fr.get(k, {}).get("pt", ""), xl.get(k, {}).get("pt-br", "")) == e["relacao_excel_frescura"],
            pt_alternativa_xlsx=r["pt_alternativa_xlsx"] == xl.get(k, {}).get("pt-br"),
            pt_escolhido_no_final=r["fonte_utilizada"].startswith(c232.N_NB) and
            fin[k][5] == fr.get(k, {}).get("pt"),
        )
        bad = [c for c, v in chk.items() if not v]
        falhas += [f"{k[0]}@{k[1]}: {c}" for c in bad]
        por_chave.append([k[0], k[1]] + ["SIM" if v else "NÃO" for v in chk.values()] +
                         ["OK" if not bad else "FALHA: " + ", ".join(bad)])
    nomes_chk = list(chk)
    grava(out / "VALIDACAO_POR_CHAVE.tsv", ["cena", "idx"] + nomes_chk + ["resultado"], por_chave)
    grava(out / "PROVENIENCIA_CAMPOS.tsv", ["campo", "fonte", "situacao"], PROV)
    assert [p[0] for p in PROV] == cab, (cab, [p[0] for p in PROV])

    h1 = {str(p.relative_to(ROOT)): sha(p) for p in entradas}
    v = dict(
        resultado=("RECONSTRUÇÃO PARCIAL VERIFICADA — não é recuperação integral: não há cópia nem hash do original; "
                   "os campos marcados RECALCULADO saem das fontes preservadas pela mesma regra, sem prova de que o "
                   "valor original era idêntico; problemas_tecnicos depende do estado atual das cenas/layout"),
        nome_original_recriado=False,
        linhas=len(rows), chaves_distintas=len({(r["cena"], r["idx"]) for r in rows}),
        esquema=cab, colunas=len(cab),
        chaves_iguais_evidencia=set(evk) == {(r["cena"], r["idx"]) for r in rows},
        final_regenerado_identico_ao_oficial=final_igual, sha256_final_regenerado=sha_regen,
        validacao_consolidador=rel["validacao"],
        chaves_ok=sum(x[-1] == "OK" for x in por_chave), falhas=falhas,
        entradas_intactas=h0 == h1, sha256_entradas=h1,
        sha256_reconstruido=sha(rec),
    )
    (out / "VALIDACAO.json").write_text(json.dumps(v, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({x: v[x] for x in ("linhas", "chaves_distintas", "chaves_iguais_evidencia",
                                        "final_regenerado_identico_ao_oficial", "chaves_ok", "entradas_intactas")},
                     ensure_ascii=False))
    for f in falhas[:30]:
        print("FALHA", f)
    return 1 if falhas or not final_igual or h0 != h1 else 0


if __name__ == "__main__":
    sys.exit(main())
