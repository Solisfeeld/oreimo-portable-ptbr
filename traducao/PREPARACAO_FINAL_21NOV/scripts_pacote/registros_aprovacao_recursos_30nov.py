#!/usr/bin/env python3
"""Atualiza os registros (criado 30/11) depois da aprovação de recursos quaisquer formalizada numa nova revisão do manifesto: registro de aprovações, handoff (seção no
topo, tabela de manifestos, §9), STATUS, DECISOES, índice e LEIA-ME da A3; backups em PF/_HISTORICO (recusa sobrescrever).
Uso: registros_aprovacao_recursos_30nov.py ANT SHA_ANT NOVA SHA_NOVA RES_D1 AG_D1 RES_D2 AG_D2 TESTES "rótulo" "próximo" "folha do próximo" "simulação" D|recurso [...]"""
import csv, io, os, shutil, sys
DATA = os.environ.get("OREIMO_DATA", "30/11")      # data da aprovação (padrão 30/11)
from pathlib import Path

R = Path("/home/mike/Documentos/Oreimo"); PF = R / "traducao/PREPARACAO_FINAL_21NOV"; IFp = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; H = PF / "_HISTORICO"
ant, sha_ant, nova, sha_n, r1, a1, r2, a2, testes, rot, prox, folha_prox, sim = sys.argv[1:14]; itens = [a.split("|", 1) for a in sys.argv[14:]]
r1, a1, r2, a2 = map(int, (r1, a1, r2, a2))
ARQS = {IFp / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv": "REGISTRO_APROVACOES_ICONES_SELOS_22nov", PF / "HANDOFF_COMPLETO_22NOV.md": "HANDOFF_COMPLETO_22NOV",
        PF / "DECISOES_MIKE_22NOV.tsv": "DECISOES_MIKE_22NOV", R / "STATUS.md": "STATUS", PF / "PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md": "INDICE_PAINEL_29NOV",
        PF / "ferramenta_a3/LEIA-ME.md": "LEIA-ME"}
for src, nome in ARQS.items():
    dst = H / f"{nome}_ANTES_{nova}{src.suffix}"; assert not dst.exists(), dst; shutil.copy2(src, dst); dst.chmod(0o444)
pc = lambda a, b: f"{100 * a / b:.1f}".replace(".", ",")
FORM = int(os.environ.get("OREIMO_FORMALIZACAO", "8"))      # derivados que só faltam formalizar (D2); 02/12: 8 → 4 (ORN102/103 formalizados)
f1, f2 = r1 + 5, r2 + 13; p1, p2 = f1 + a1, f2 + a2 + FORM
PROG = f"D1 {pc(f1, 347)} % / {pc(p1, 347)} %; D2 {pc(f2, 251)} % / {pc(p2, 251)} %; total {pc(f1 + f2, 598)} % / {pc(p1 + p2, 598)} %"
TAB = f"""| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 347 | 251 | 598 |
| Resolvidos (aprovados) | {r1} | {r2} | {r1 + r2} |
| Mantidos por decisão | 5 | 13 | 18 |
| Aguardam aprovação visual | {a1} | {a2} | {a1 + a2} |
| Só formalização | 0 | {FORM} | {FORM} |
| Correções / envios / traduções faltantes | 0 | 0 | 0 |
| Decisões restantes | 1 | 4 | 5 |
| **% feito** | **{pc(f1, 347)} %** ({f1}) | **{pc(f2, 251)} %** ({f2}) | **{pc(f1 + f2, 598)} %** ({f1 + f2}) |
| **% pronto** | **{pc(p1, 347)} %** ({p1}) | **{pc(p2, 251)} %** ({p2}) | **{pc(p1 + p2, 598)} %** ({p1 + p2}) |"""
man = {(r["disco"], r["recurso"]): r for r in csv.DictReader(io.StringIO((IFp / f"MANIFESTO_IMAGENS_FINAIS_{nova}.tsv").read_text(encoding="utf-8")), delimiter="\t")}
rg = IFp / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv"; rg.chmod(0o644); t = rg.read_text(encoding="utf-8")
L = [[DATA, f"{rec} ({rot})", f"D{d}", f"{man[(d, rec)]['destino_integracao'][:80]}", man[(d, rec)]["candidata_escolhida"], man[(d, rec)]["md5"], man[(d, rec)]["sha256"],
      f"APROVADO (definitivo, Mike {DATA}); manifesto {nova}", "ENCERRADO"] for d, rec in itens]
rg.write_text(t.rstrip("\n") + "\n" + "\n".join("\t".join(c) for c in L) + "\n", encoding="utf-8"); rg.chmod(0o444)
h = PF / "HANDOFF_COMPLETO_22NOV.md"; t = h.read_text(encoding="utf-8")
i0 = t.index("\n## ★"); estrelas = t[i0 + 4:t.index(" ", i0 + 4)]
lista = ", ".join(f"D{d} {r}" for d, r in itens)
sec = f"""
## {estrelas}★ {DATA} — {rot} APROVADO; MANIFESTO {nova} (VIGENTE); {prox} em avaliação — LER PRIMEIRO
* **{rot} APROVADO** ({lista}) — encerrado. Manifesto **{nova}** (`IF/MANIFESTO_IMAGENS_FINAIS_{nova}.tsv`, sha256 {sha_n}, 0444; `IF/scripts/manifesto_aprovar_recursos.py`).
  A3 `PADRAO = "{nova}"` (`sincronizar_manifesto.py`); testes {testes} (`execucoes/testes_a3_{nova}.log`); {sim}.
* {prox}: `{folha_prox}` (aguarda avaliação).
* **Progresso**: {PROG}.
"""
t = t[:i0] + sec + t[i0:]
i_ = t.index(f"| **{ant} (VIGENTE, "); d_ant = t[i_:t.index(")", i_)].rsplit(", ", 1)[1]
lk = f"| **{ant} (VIGENTE, {d_ant})** | **{sha_ant}** |"; assert t.count(lk) == 1
i = t.index(lk); j = t.index("\n", i)
t = t[:i] + t[i:j].replace(lk, f"| {ant} ({d_ant}) | {sha_ant} |") + f"\n| **{nova} (VIGENTE, {DATA})** | **{sha_n}** | = {ant[-1]} + {rot} aprovado |" + t[j:]
s9 = "\n## 10. ZIP de pendências"; t = t.replace(s9, f"\n**Atualizado em {DATA} — {rot} aprovado (manifesto {nova})**:\n\n{TAB}\n" + s9, 1); h.write_text(t, encoding="utf-8")
s = R / "STATUS.md"; t = s.read_text(encoding="utf-8"); i = __import__("re").search(r"^> \*\*\d\d/\d\d/2026", t, 8).start()
s.write_text(t[:i] + f"> **{DATA}/2026 ({rot} aprovado):** {rot} APROVADO; manifesto **{nova}** (sha256 {sha_n[:8]}…); A3 padrão, testes {testes}, simulação OK. {prox} em avaliação. "
             f"Progresso: {PROG}.\n" + t[i:], encoding="utf-8")
d_ = PF / "DECISOES_MIKE_22NOV.tsv"; t = d_.read_text(encoding="utf-8")
L = [[DATA, f"{rot} — APROVAÇÃO", f"aprovo definitivamente {rot}", f"manifesto {nova}; A3; testes {testes}; {sim}", f"IF/MANIFESTO_IMAGENS_FINAIS_{nova}.tsv", "APROVADO; ENCERRADO"],
     [DATA, f"{prox} — apresentação", "comparação JP × EN × PT para avaliação", "folha enviada", folha_prox, "aguarda avaliação do Mike"]]
d_.write_text(t.rstrip("\n") + "\n" + "\n".join("\t".join(c) for c in L) + "\n", encoding="utf-8")
ix = PF / "PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md"; t = ix.read_text(encoding="utf-8")
t = t.replace(f"Manifesto vigente: **{ant}**", f"Manifesto vigente: **{nova}** ({DATA}; = {ant[-1]} + {rot}). Antes: **{ant}**", 1)
ix.write_text(t.rstrip("\n") + f"\n\n### {DATA} — {rot} APROVADO (manifesto {nova})\n* {rot}: ENCERRADO. Progresso: {PROG}.\n", encoding="utf-8")
lm = PF / "ferramenta_a3/LEIA-ME.md"; t = lm.read_text(encoding="utf-8")
lm.write_text(t.rstrip("\n") + f"\n\n### {DATA} — manifesto {nova} ({rot})\n\"{nova}\" (sha256 {sha_n}); `PADRAO = \"{nova}\"`. testes {testes}; {sim}. Nenhuma ISO gravada.\n", encoding="utf-8")
print("ok", PROG)
