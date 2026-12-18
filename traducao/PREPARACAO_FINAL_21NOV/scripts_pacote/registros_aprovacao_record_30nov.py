#!/usr/bin/env python3
"""Atualiza os registros (30/11) depois da aprovação de um Record do D2 formalizada numa nova revisão do manifesto: registro de aprovações, handoff (seção no topo,
tabela de manifestos e §9), STATUS, DECISOES, índice de pendências e LEIA-ME da A3. Faz os backups em PF/_HISTORICO (recusa sobrescrever).
Uso: registros_aprovacao_record_30nov.py K ANTERIOR SHA_ANT NOVA SHA_NOVA RESOLVIDOS_D2 AGUARDAM_D2 PROXIMO_K TESTES"""
import csv, io, shutil, sys
from pathlib import Path

R = Path("/home/mike/Documentos/Oreimo"); PF = R / "traducao/PREPARACAO_FINAL_21NOV"; IFp = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; H = PF / "_HISTORICO"
k, ant, sha_ant, nova, sha_n, res2, ag2, prox, testes = sys.argv[1:10]; res2, ag2 = int(res2), int(ag2)
PROX = f"ORN{prox}" if prox.isdigit() else prox
FOLHA_PROX = sys.argv[10] if len(sys.argv) > 10 else f"IF/folhas/RECORD_ORN{prox}_JP_EN_PT_30nov.png"
ARQS = {IFp / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv": "REGISTRO_APROVACOES_ICONES_SELOS_22nov", PF / "HANDOFF_COMPLETO_22NOV.md": "HANDOFF_COMPLETO_22NOV",
        PF / "DECISOES_MIKE_22NOV.tsv": "DECISOES_MIKE_22NOV", R / "STATUS.md": "STATUS", PF / "PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md": "INDICE_PAINEL_29NOV",
        PF / "ferramenta_a3/LEIA-ME.md": "LEIA-ME"}
for src, nome in ARQS.items():
    dst = H / f"{nome}_ANTES_{nova}{src.suffix}"; assert not dst.exists(), dst; shutil.copy2(src, dst); dst.chmod(0o444)
D1 = dict(res=335, man=5, ag=6, form=0, dec=1, esc=347); D2 = dict(res=res2, man=13, ag=ag2, form=8, dec=4, esc=251)
pc = lambda a, b: f"{100 * a / b:.1f}".replace(".", ",")
f1, f2 = D1["res"] + D1["man"], D2["res"] + D2["man"]; p1, p2 = f1 + D1["ag"] + D1["form"], f2 + D2["ag"] + D2["form"]
PROG = f"D1 {pc(f1, 347)} % / {pc(p1, 347)} %; D2 {pc(f2, 251)} % / {pc(p2, 251)} %; total {pc(f1 + f2, 598)} % / {pc(p1 + p2, 598)} %"
TAB = f"""| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 347 | 251 | 598 |
| Resolvidos (aprovados) | {D1['res']} | {D2['res']} | {D1['res'] + D2['res']} |
| Mantidos por decisão | 5 | 13 | 18 |
| Aguardam aprovação visual | {D1['ag']} | {D2['ag']} | {D1['ag'] + D2['ag']} |
| Só formalização | 0 | 8 | 8 |
| Correções / envios / traduções faltantes | 0 | 0 | 0 |
| Decisões restantes | 1 | 4 | 5 |
| **% feito** | **{pc(f1, 347)} %** ({f1}) | **{pc(f2, 251)} %** ({f2}) | **{pc(f1 + f2, 598)} %** ({f1 + f2}) |
| **% pronto** | **{pc(p1, 347)} %** ({p1}) | **{pc(p2, 251)} %** ({p2}) | **{pc(p1 + p2, 598)} %** ({p1 + p2}) |"""
man = {r["recurso"]: r for r in csv.DictReader(io.StringIO((IFp / f"MANIFESTO_IMAGENS_FINAIS_{nova}.tsv").read_text(encoding="utf-8")), delimiter="\t") if r["disco"] == "2"}
rg = IFp / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv"; rg.chmod(0o644); t = rg.read_text(encoding="utf-8")
L = [["30/11", n, "D2", f"RES.DAT {rec}", man[rec]["candidata_escolhida"], man[rec]["md5"], man[rec]["sha256"], f"APROVADO (definitivo, Mike 30/11); manifesto {nova}", f"Record ORN{k} ENCERRADO"]
     for rec, n in ((f"image_ornament/ORN{k}.gim", f"ORN{k} ícone"), (f"image_main/ORN{k}.gim", f"ORN{k} pequeno"), (f"CUT_ORN{k}.gim", f"CUT_ORN{k}"))]
rg.write_text(t.rstrip("\n") + "\n" + "\n".join("\t".join(c) for c in L) + "\n", encoding="utf-8"); rg.chmod(0o444)
h = PF / "HANDOFF_COMPLETO_22NOV.md"; t = h.read_text(encoding="utf-8")
i0 = t.index("\n## ★"); i1 = t.index("\n", i0 + 1); estrelas = t[i0 + 4:t.index(" ", i0 + 4)]
sec = f"""
## {estrelas}★ 30/11 — ORN{k} APROVADO; MANIFESTO {nova} (VIGENTE); {PROX} em avaliação — LER PRIMEIRO
* **Record ORN{k} APROVADO** (ícone, pequeno, cut-in) — encerrado. Manifesto **{nova}** (`IF/MANIFESTO_IMAGENS_FINAIS_{nova}.tsv`, sha256 {sha_n}, 0444; gerador
  `IF/scripts/manifesto_record_aprovado.py`, texto corrigido). A3 `PADRAO = "{nova}"` (`sincronizar_manifesto.py`), ORN{k} fora da `PENDENTES_LISTA`; testes {testes}
  (`execucoes/testes_a3_{nova}.log`); simulação `execucoes/simulacao_ORN{k}_D2_{nova}*`: 3 linhas PRONTO, 4 entradas; F14 intacta.
* {PROX}: `{FOLHA_PROX}` (aguarda avaliação).
* **Progresso**: {PROG}.
"""
t = t[:i0] + sec + t[i0:]
lk = f"| **{ant} (VIGENTE, 30/11)** | **{sha_ant}** |"; assert t.count(lk) == 1
i = t.index(lk); j = t.index("\n", i)
t = t[:i] + t[i:j].replace(lk, f"| {ant} (30/11) | {sha_ant} |") + f"\n| **{nova} (VIGENTE, 30/11)** | **{sha_n}** | = {ant[-1]} + Record ORN{k} aprovado |" + t[j:]
s9 = "\n## 10. ZIP de pendências"; assert t.count(s9) == 1
t = t.replace(s9, f"\n**Atualizado em 30/11 — ORN{k} aprovado (manifesto {nova})**:\n\n{TAB}\n" + s9, 1); h.write_text(t, encoding="utf-8")
s = R / "STATUS.md"; t = s.read_text(encoding="utf-8"); i = t.index("> **30/11/2026")
s.write_text(t[:i] + f"> **30/11/2026 (ORN{k} aprovado):** ORN{k} APROVADO (3 formatos); manifesto **{nova}** (sha256 {sha_n[:8]}…); A3 padrão {nova[-1]}, testes {testes}, simulação OK. "
             f"{PROX} em avaliação. Progresso: {PROG}.\n" + t[i:], encoding="utf-8")
d = PF / "DECISOES_MIKE_22NOV.tsv"; t = d.read_text(encoding="utf-8")
L = [["30/11", f"Record ORN{k} — APROVAÇÃO", f"aprovo definitivamente o ORN{k} nos três formatos", f"manifesto {nova}; A3 padrão; testes {testes}; simulação 3/3 PRONTO", f"IF/MANIFESTO_IMAGENS_FINAIS_{nova}.tsv", "APROVADO; ENCERRADO"],
     ["30/11", f"{PROX} (D2) — apresentação", "comparação existente para avaliação", "folha reenviada", FOLHA_PROX, "aguarda avaliação do Mike"]]
d.write_text(t.rstrip("\n") + "\n" + "\n".join("\t".join(c) for c in L) + "\n", encoding="utf-8")
ix = PF / "PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md"; t = ix.read_text(encoding="utf-8")
t = t.replace(f"Manifesto vigente: **{ant}**", f"Manifesto vigente: **{nova}** (30/11; = {ant[-1]} + ORN{k}). Antes: **{ant}**", 1)
ix.write_text(t.rstrip("\n") + f"\n\n### 30/11 — ORN{k} APROVADO (manifesto {nova})\n* ORN{k}: ENCERRADO. Progresso: {PROG}.\n", encoding="utf-8")
lm = PF / "ferramenta_a3/LEIA-ME.md"; t = lm.read_text(encoding="utf-8")
lm.write_text(t.rstrip("\n") + f"\n\n### 30/11 — manifesto {nova} (ORN{k})\n\"{nova}\" (sha256 {sha_n}) em `MANIFESTOS`; `PADRAO = \"{nova}\"`; ORN{k} fora da `PENDENTES_LISTA`. "
              f"testes {testes} (`execucoes/testes_a3_{nova}.log`); simulação `execucoes/simulacao_ORN{k}_D2_{nova}*`: 3 PRONTO, 4 entradas. Nenhuma ISO gravada.\n", encoding="utf-8")
print("ok", PROG)
