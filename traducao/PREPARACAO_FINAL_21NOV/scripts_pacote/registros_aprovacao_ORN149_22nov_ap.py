#!/usr/bin/env python3
"""Registros da aprovação definitiva do Record ORN149 (PODRE), versão A27m4 — manifesto 22NOV_ap (04/12); substitui a J (22NOV_ao).
Mesma lógica de registros_aprovacao_ORN149_22nov_ao.py (backups em PF/_HISTORICO/*_ANTES_22NOV_ap, recusa sobrescrever), com os textos
ajustados ao caso real: o manifesto foi feito por IF/scripts/manifesto_ORN149_22nov_ap.py e a A3 editada à mão (com backup); não há
"próximo item apresentado" — o próximo passo é a ISO de teste + PPSSPP (não realizados). Atualiza: registro de aprovações, handoff (seção
no topo, tabela de manifestos, §9), STATUS, DECISOES_MIKE, índice do painel e LEIA-ME da A3.
  python3 registros_aprovacao_ORN149_22nov_ap.py"""
import csv, hashlib, io, re, shutil
from pathlib import Path

DATA = "04/12"; ANT, SHA_ANT = "22NOV_ao", "fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d"
NOVA, SHA_N = "22NOV_ap", "293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b"
R1, A1, R2, A2, FORM = 341, 0, 232, 0, 2     # sem mudança: o ORN149 já estava resolvido (J); a A27m4 troca o conteúdo das mesmas 3 linhas
ROT = "Record ORN149 PODRE — ícone (matriz A27m4), pequeno 64×48 e cut-in A"
ITENS = [("2", "image_ornament/ORN149.gim"), ("2", "image_main/ORN149.gim"), ("2", "CUT_ORN149.gim")]
CONS = "IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez"
TESTES = "32/32 + 5 regressões OK (91 balões)"
SIM = ("simulação D2 (F14) OK: ORN149 isolado 3 linhas/4 entradas; D2 completo --hud OK (232 entram, 5 fora, 371 entradas RES.DAT, 4 "
       "first.dat; = 22NOV_ao); comparação ao × ap: só as 3 linhas e as 4 entradas do ORN149 mudam; nenhuma ISO gravada")
PROX = ("ISO de teste D2 (A3 --aplicar sobre a F14) + teste do ORN149 no PPSSPP pelo Mike — aguardam autorização; depois pequeno + cut-in do "
        "ORN120, ORN126, bd_thelp01, 14 degraus")
PPSSPP = f"{CONS}/PROCEDIMENTO_PPSSPP_ORN149.md"

R = Path("/home/mike/Documentos/Oreimo"); PF = R / "traducao/PREPARACAO_FINAL_21NOV"; IFp = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; H = PF / "_HISTORICO"
assert hashlib.sha256((IFp / f"MANIFESTO_IMAGENS_FINAIS_{NOVA}.tsv").read_bytes()).hexdigest() == SHA_N
assert hashlib.sha256((IFp / f"MANIFESTO_IMAGENS_FINAIS_{ANT}.tsv").read_bytes()).hexdigest() == SHA_ANT
ARQS = {IFp / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv": "REGISTRO_APROVACOES_ICONES_SELOS_22nov", PF / "HANDOFF_COMPLETO_22NOV.md": "HANDOFF_COMPLETO_22NOV",
        PF / "DECISOES_MIKE_22NOV.tsv": "DECISOES_MIKE_22NOV", R / "STATUS.md": "STATUS", PF / "PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md": "INDICE_PAINEL_29NOV",
        PF / "ferramenta_a3/LEIA-ME.md": "LEIA-ME"}
for src, nome in ARQS.items():
    assert not (H / f"{nome}_ANTES_{NOVA}{src.suffix}").exists()
for src, nome in ARQS.items():
    dst = H / f"{nome}_ANTES_{NOVA}{src.suffix}"; shutil.copy2(src, dst); dst.chmod(0o444)
pc = lambda a, b: f"{100 * a / b:.1f}".replace(".", ",")
f1, f2 = R1 + 5, R2 + 13; p1, p2 = f1 + A1, f2 + A2 + FORM
PROG = f"D1 {pc(f1, 347)} % / {pc(p1, 347)} %; D2 {pc(f2, 251)} % / {pc(p2, 251)} %; total {pc(f1 + f2, 598)} % / {pc(p1 + p2, 598)} %"
TAB = f"""| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 347 | 251 | 598 |
| Resolvidos (aprovados) | {R1} | {R2} | {R1 + R2} |
| Mantidos por decisão | 5 | 13 | 18 |
| Aguardam aprovação visual | {A1} | {A2} | {A1 + A2} |
| Só formalização | 0 | {FORM} | {FORM} |
| Correções / envios / traduções faltantes | 0 | 0 | 0 |
| Decisões restantes | 1 | 4 | 5 |
| **% feito** | **{pc(f1, 347)} %** ({f1}) | **{pc(f2, 251)} %** ({f2}) | **{pc(f1 + f2, 598)} %** ({f1 + f2}) |
| **% pronto** | **{pc(p1, 347)} %** ({p1}) | **{pc(p2, 251)} %** ({p2}) | **{pc(p1 + p2, 598)} %** ({p1 + p2}) |"""
man = {(r["disco"], r["recurso"]): r for r in csv.DictReader(io.StringIO((IFp / f"MANIFESTO_IMAGENS_FINAIS_{NOVA}.tsv").read_text(encoding="utf-8")), delimiter="\t")}
# 1. registro de aprovações
rg = IFp / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv"; rg.chmod(0o644); t = rg.read_text(encoding="utf-8")
L = [[DATA, f"{rec} ({ROT})", f"D{d}", man[(d, rec)]["destino_integracao"][:80], man[(d, rec)]["candidata_escolhida"], man[(d, rec)]["md5"], man[(d, rec)]["sha256"],
      f"APROVADO (definitivo, Mike {DATA}); manifesto {NOVA}; PPSSPP não realizado", "ENCERRADO"] for d, rec in ITENS]
rg.write_text(t.rstrip("\n") + "\n" + "\n".join("\t".join(c) for c in L) + "\n", encoding="utf-8"); rg.chmod(0o444)
# 2. handoff
h = PF / "HANDOFF_COMPLETO_22NOV.md"; t = h.read_text(encoding="utf-8")
i0 = t.index("\n## ★"); estrelas = t[i0 + 4:t.index(" ", i0 + 4)]
lista = ", ".join(f"D{d} {r}" for d, r in ITENS)
sec = f"""
## {estrelas}★ {DATA} — {ROT} APROVADO DEFINITIVO; MANIFESTO {NOVA} (VIGENTE); ISO de teste + PPSSPP do ORN149 aguardam autorização — LER PRIMEIRO
* **{ROT} APROVADO** ({lista}) — trabalho artístico encerrado; o Mike escolheu o **cut-in A** (a variante B fica só como alternativa
  experimental documentada). **Substitui a J** (formalizada no 22NOV_ao); K3.2 aprovada e superada, nunca formalizada; A27m4 = composição
  tipográfica da J reposicionada (A27m2 aprovada artisticamente + 6 px de canal). Consolidação `{CONS}/` (`APROVACAO_DEFINITIVA_04DEZ.md`,
  `FORMALIZACAO_22NOV_ap.md`, RELATORIO_TECNICO). Conhecimento: `PF/CONHECIMENTO_ORN149_04DEZ.md`.
  Manifesto **{NOVA}** (`IF/MANIFESTO_IMAGENS_FINAIS_{NOVA}.tsv`, sha256 {SHA_N}, 0444; `IF/scripts/manifesto_ORN149_22nov_ap.py`); só as linhas
  482/550/551 mudaram (`IF/COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.md`).
  A3 `PADRAO = "{NOVA}"` (backup `execucoes/sobrepor_manifesto_ANTES_22NOV_ap.py.txt`); testes {TESTES} (`execucoes/testes_a3_{NOVA}.log`); {SIM}.
* **PPSSPP NÃO realizado**: procedimento em `{PPSSPP}` (`_GSEN_0011A`, bloco 143 = cut-in 49, bloco 144 = concessão do Record 49, logo após o @140).
* Próximo: {PROX}.
* **Progresso**: {PROG}.
"""
t = t[:i0] + sec + t[i0:]
i_ = t.index(f"| **{ANT} (VIGENTE, "); d_ant = t[i_:t.index(")", i_)].rsplit(", ", 1)[1]
lk = f"| **{ANT} (VIGENTE, {d_ant})** | **{SHA_ANT}** |"; assert t.count(lk) == 1
i = t.index(lk); j = t.index("\n", i)
t = t[:i] + t[i:j].replace(lk, f"| {ANT} ({d_ant}) | {SHA_ANT} |") + f"\n| **{NOVA} (VIGENTE, {DATA})** | **{SHA_N}** | = {ANT[-2:]} + {ROT} aprovado |" + t[j:]
s9 = "\n## 10. ZIP de pendências"; assert t.count(s9) == 1
t = t.replace(s9, f"\n**Atualizado em {DATA} — {ROT} aprovado (manifesto {NOVA})**:\n\n{TAB}\n" + s9, 1); h.write_text(t, encoding="utf-8")
# 3. STATUS
s = R / "STATUS.md"; t = s.read_text(encoding="utf-8"); i = re.search(r"^> \*\*\d\d/\d\d/2026", t, re.M).start()
s.write_text(t[:i] + f"> **{DATA}/2026 ({ROT} aprovado):** {ROT} APROVADO DEFINITIVO (cut-in A; B só experimental); manifesto **{NOVA}** "
             f"(sha256 {SHA_N[:8]}…); A3 padrão, testes {TESTES}, simulações OK (isolada 3/4; D2 --hud 232). PPSSPP não realizado "
             f"(procedimento pronto). Próximo: {PROX}. Progresso: {PROG}.\n" + t[i:], encoding="utf-8")
# 4. DECISOES_MIKE
d_ = PF / "DECISOES_MIKE_22NOV.tsv"; t = d_.read_text(encoding="utf-8")
L = [[DATA, f"{ROT} — APROVAÇÃO", "aprovo definitivamente a A27m4 nos três formatos (ícone, pequeno 64×48 e cut-in A); a B fica só como alternativa experimental "
      "documentada; trabalho gráfico do ORN149 encerrado, nenhuma nova intervenção autorizada; autorizo a formalização (substitui a J)",
      f"manifesto {NOVA}; A3; testes {TESTES}; {SIM}", f"IF/MANIFESTO_IMAGENS_FINAIS_{NOVA}.tsv", "APROVADO; ENCERRADO"],
     [DATA, "ORN149 — teste no PPSSPP", "preparar o procedimento; não declarar concluído sem execução real",
      "procedimento preparado (ponto de obtenção _GSEN_0011A blocos 143/144; janela 172 → 193); ISO de teste não gerada", PPSSPP,
      "NÃO REALIZADO; aguarda autorização da ISO e o teste do Mike"]]
d_.write_text(t.rstrip("\n") + "\n" + "\n".join("\t".join(c) for c in L) + "\n", encoding="utf-8")
# 5. índice do painel
ix = PF / "PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md"; t = ix.read_text(encoding="utf-8")
a = f"Manifesto vigente: **{ANT}**"; assert a in t
t = t.replace(a, f"Manifesto vigente: **{NOVA}** ({DATA}; = {ANT[-2:]} + {ROT}). Antes: **{ANT}**", 1)
ix.write_text(t.rstrip("\n") + f"\n\n### {DATA} — {ROT} APROVADO (manifesto {NOVA})\n* {ROT}: ENCERRADO (cut-in A). PPSSPP não realizado "
              f"(`{PPSSPP}`). Progresso: {PROG}.\n", encoding="utf-8")
# 6. LEIA-ME da A3
lm = PF / "ferramenta_a3/LEIA-ME.md"; t = lm.read_text(encoding="utf-8")
lm.write_text(t.rstrip("\n") + f"\n\n### {DATA} — manifesto {NOVA} ({ROT})\n\"{NOVA}\" (sha256 {SHA_N}); `PADRAO = \"{NOVA}\"`; "
              f"`PENDENTES_LISTA` sem mudança (o ORN149 já tinha saído no 22NOV_ao). testes {TESTES}; {SIM}. Nenhuma ISO gravada.\n", encoding="utf-8")
print("ok", PROG)
