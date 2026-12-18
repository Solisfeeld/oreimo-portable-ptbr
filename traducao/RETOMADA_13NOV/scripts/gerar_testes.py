#!/usr/bin/env python3
"""Retomada 13/11: gera TESTES_DISCO1.tsv a partir das execuções em testes/inspecao_d1r/execucoes e das verificações
de arquivo (evidencias/). As conclusões visuais (leitura das capturas) vêm de _trabalho/conferencia_visual.tsv, escrita à
mão depois de abrir cada captura; nada aqui marca uma cena como validada sem captura ou trilha."""
import csv
import json
from pathlib import Path

P = Path("/home/mike/Documentos/Oreimo")
A = P / "traducao/RETOMADA_13NOV"
EX = P / "testes/inspecao_d1r/execucoes"
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t")) if Path(f).exists() else []
vis = {r["execucao"]: r for r in rd(A / "_trabalho/conferencia_visual.tsv")}
linhas = []
# verificações de arquivo (reproduzidas nesta sessão)
for nome, alvo, res, ev in [
    ("estrutura (estrutura_d1.py)", "entrega", "4 campos de Record divergentes (BKIR_0107A op.2 destino; CKUR_0178A, EMAN_0015A, EMAN_0041A contagem); 702 1.189 OK, 1400 588 OK; 50 continuações", "evidencias/estrutura_entrega.tsv"),
    ("estrutura (estrutura_d1.py)", "candidata 10/11", "0 divergências; 10 textos ≠ entrega", "evidencias/estrutura_candidata_1011.tsv"),
    ("estrutura (estrutura_d1.py)", "candidata 13/11", "0 divergências (702 1.189, 1400 588, 1301 308); 50 continuações; 11 textos ≠ entrega (exatamente as correções)", "evidencias/estrutura_candidata_retomada.tsv"),
    ("arquivos internos (comparar_isos.py)", "entrega × candidata 13/11", "só RES.DAT e first.dat diferem; 14 cenas (11 texto + 3 só Record)", "evidencias/comparacao_entrega_x_retomada.txt"),
    ("arquivos internos (comparar_isos.py)", "candidata 10/11 × 13/11", "só RES.DAT e first.dat; 1 cena (AKYO_0145A)", "evidencias/comparacao_1011_x_retomada.txt"),
    ("texto da ISO × fonte, unidade a unidade", "entrega e candidata 13/11", "18.852/18.852 iguais à fonte (entrega × cenas oficiais; candidata × cenas da candidata)", "INVENTARIO_DISCO1.tsv"),
    ("verificar.py (raiz isolada)", "candidata 13/11", "0 problemas; 299 cenas, 0 pendentes", "candidata/build_candidata_retomada.log"),
    ("teste_quebra.py (raiz isolada)", "candidata 13/11", "73.916/73.916 OK", "(saída no terminal desta sessão)"),
    ("verificar_recursos_finais.py --base-jp", "candidata 13/11", "15/17: C1 e M1 falham por linha de base antiga (regra antiga do 1301 em chave(); manifesto = entrega aprovada). Expectativas NÃO alteradas", "evidencias/recursos_finais_retomada.txt"),
    ("reprodução da entrega a partir das fontes oficiais", "entrega", "byte a byte (md5 53eab298…) — documentado em 10/11, não repetido", "../disco1/auditoria_final_integridade/evidencias/reproducao_iso_entrega.txt"),
]:
    linhas.append({"teste": nome, "alvo": alvo, "execucao": "", "iso_sha256": "", "resultado": res, "conferencia_visual": "",
                   "savedata_projeto": "", "base": "reproduzido nesta sessão" if "documentado" not in res else "documentado", "evidencia": ev})
for d in sorted(EX.iterdir()):
    rel = d / "relatorio.json"
    cart = (d / "cartoes.txt").read_text() if (d / "cartoes.txt").exists() else ""
    sd = "INALTERADO" if "projeto (build/ppsspp): INALTERADO" in cart else ("ALTERADO" if "ALTERADO" in cart else "?")
    if not rel.exists():
        linhas.append({"teste": "PPSSPP", "alvo": d.name, "execucao": str(d.relative_to(P)), "iso_sha256": "", "resultado": "sem relatório",
                       "conferencia_visual": "", "savedata_projeto": sd, "base": "INCONCLUSIVO", "evidencia": ""})
        continue
    r = json.loads(rel.read_text())
    iso = (d / "iso.sha256").read_text().strip()[:16] if (d / "iso.sha256").exists() else ""
    res = f"fim={r.get('fim')}; {len(r['caixas'])} caixas capturadas; trocas={[(t['de'], t['para']) for t in r['trocas_de_cena']]}; escolhas={[(e['cena'], e['bloco_da_escolha'], e['bloco_depois']) for e in r['escolhas']]}"
    v = vis.get(d.name, {})
    linhas.append({"teste": "PPSSPP (perfil descartável build/ppsspp_d1r)", "alvo": v.get("alvo", d.name), "execucao": str(d.relative_to(P)),
                   "iso_sha256": iso, "resultado": res, "conferencia_visual": v.get("conclusao", "não conferida"),
                   "savedata_projeto": sd, "base": v.get("estado", "INCONCLUSIVO"), "evidencia": v.get("capturas", "")})
with open(A / "TESTES_DISCO1.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(linhas)
print(len(linhas))
