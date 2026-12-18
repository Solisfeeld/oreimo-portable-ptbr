#!/usr/bin/env python3
"""Confere um TSV devolvido pela tradução externa contra o TSV ENVIADO (só leitura; não grava nada).

Detecta: linhas duplicadas (mesma cena+idx), linhas omitidas ou acrescentadas, JP/identificador alterado (tradução na
unidade errada), colunas protegidas modificadas, códigos técnicos do JP ausentes no texto novo, aspas de CSV e 「」.
Serve para os dois discos:
  Disco 2 (planilhas de revisão):  coluna de texto novo = pt;  chaves = cena, idx
  Disco 1 (ocorrencias.tsv):       coluna de texto novo = PT_CORRIGIDO;  chaves = CENA, IDX

Uso: python3 ferramentas/conferir_devolucao.py ENVIADO.tsv DEVOLVIDO.tsv
Saída: relatório; código 1 se houver erro. Depois, no Disco 2, rode também `humana_disco2.py validar DEVOLVIDO.tsv
--provisorias` (confere JP contra o arquivo de cena, códigos e caixas).
"""
import collections
import csv
import re
import sys

COD = re.compile(r"｛\d+：|①|♪")


def ler(arq):
    texto = open(arq, encoding="utf-8").read().lstrip("﻿")
    linhas = texto.splitlines()
    return linhas[0].split("\t"), list(csv.DictReader(linhas, delimiter="\t", quoting=csv.QUOTE_NONE))


def main(enviado, devolvido):
    cab_e, env = ler(enviado)
    cab_d, dev = ler(devolvido)
    d1 = "PT_CORRIGIDO" in cab_e
    kc, ki, kt, kj = ("CENA", "IDX", "PT_CORRIGIDO", "JP") if d1 else ("cena", "idx", "pt", "jp")
    editaveis = {"MOTIVO", "CLASSIFICACAO", "ESTADO", "PT_CORRIGIDO"} if d1 else {"pt", "estado", "observacoes"}
    erros, avisos = [], []
    if cab_d != cab_e:
        erros.append(f"cabeçalho diferente do enviado: faltam {sorted(set(cab_e) - set(cab_d))}, sobram {sorted(set(cab_d) - set(cab_e))}")
    chave = lambda r: (r.get(kc, ""), r.get(ki, ""))  # noqa: E731
    cont = collections.Counter(chave(r) for r in dev)
    for k, n in cont.items():
        if n > 1:
            erros.append(f"{k[0]} @{k[1]}: linha duplicada ({n}×)")
    pe, pd = {chave(r): r for r in env}, {chave(r): r for r in dev}
    for k in pe.keys() - pd.keys():
        erros.append(f"{k[0]} @{k[1]}: linha omitida na devolução")
    for k in pd.keys() - pe.keys():
        erros.append(f"{k[0]} @{k[1]}: linha acrescentada (não estava no envio)")
    for k in pe.keys() & pd.keys():
        a, b = pe[k], pd[k]
        if a.get(kj) != b.get(kj):
            erros.append(f"{k[0]} @{k[1]}: JP diferente do enviado (unidade trocada ou JP editado)")
        for c in cab_e:
            if c not in editaveis and c in b and a.get(c) != b.get(c) and c != kj:
                erros.append(f"{k[0]} @{k[1]}: coluna protegida '{c}' foi alterada")
        novo = b.get(kt, "")
        if novo:
            if sorted(COD.findall(novo)) != sorted(COD.findall(a.get(kj, ""))):
                erros.append(f"{k[0]} @{k[1]}: códigos do JP ausentes ou diferentes no texto novo")
            if "「" in novo or "」" in novo:
                erros.append(f"{k[0]} @{k[1]}: texto novo com 「」")
            if novo.startswith('"') and novo.endswith('"') and '""' in novo:
                erros.append(f"{k[0]} @{k[1]}: aspas de CSV (salve sem delimitador de texto)")
            if not d1 and b.get("estado") not in ("AGUARDANDO REVISÃO", "APROVADA"):
                avisos.append(f"{k[0]} @{k[1]}: pt preenchido com estado '{b.get('estado')}'")
            if not d1 and b.get("estado") == "APROVADA":
                avisos.append(f"{k[0]} @{k[1]}: veio APROVADA da IA (a aprovação é só do revisor humano)")
    preenchidas = sum(1 for r in dev if r.get(kt))
    print(f"enviadas: {len(env)}; devolvidas: {len(dev)}; com texto novo: {preenchidas}; erros: {len(erros)}; "
          f"avisos: {len(avisos)}")
    for x in erros + avisos:
        print("  ", x)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
