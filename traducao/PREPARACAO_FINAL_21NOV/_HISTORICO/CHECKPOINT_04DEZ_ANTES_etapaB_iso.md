# CHECKPOINT 04/12/2026 — aprovação definitiva do ORN149 A27m4 e formalização no 22NOV_ap

Registro passo a passo, atualizado ao fim de cada passo. Se a sessão cair, o próximo agente retoma pelo primeiro passo que não está
"CONCLUÍDO". Nunca marcar como concluído um passo em andamento.

Estado de cada passo: CONCLUÍDO / EM ANDAMENTO / NÃO INICIADO.

| # | passo | estado | arquivos / evidência |
|---|---|---|---|
| 0 | Aprovação definitiva do Mike (04/12): A27m4 nos 3 formatos, cut-in A; B só experimental; fim de toda intervenção gráfica no ORN149 | CONCLUÍDO (decisão do Mike) | mensagem do Mike de 04/12; hashes conferidos (sha256 e md5 dos 3 PNGs = os da tabela abaixo) |
| 1 | Backups dos documentos de continuidade | CONCLUÍDO | `PF/_HISTORICO/*_ANTES_repasse_04dez.md` |
| 2 | Documentos de retomada: `PROMPT_RETOMADA_04DEZ.md` (raiz), `PF/REPASSE_COMPLETO_PROJETO_04DEZ.md`, este checkpoint, CLAUDE.md (estado + regra de documentação contínua) | CONCLUÍDO (versão pré-formalização; será atualizada no passo 8) | — |
| 3 | Registro da aprovação na consolidação + conhecimento consolidado | CONCLUÍDO | `ORN149_definitivos_A27m4_04dez/APROVACAO_DEFINITIVA_04DEZ.md`; `PF/CONHECIMENTO_ORN149_04DEZ.md` |
| 4 | Manifesto 22NOV_ap (só linhas 482/550/551) + comparação ao × ap | CONCLUÍDO | `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv` sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b (0444, 578 linhas); script `IF/scripts/manifesto_ORN149_22nov_ap.py`; comparação `IF/COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.md/.tsv` (`scripts/comparar_manifestos_22nov_ao_ap.py`): só 482/550/551 alteradas, 18 células, pendentes D2 5 → 5; 22NOV_ao intocado |
| 5 | A3: `MANIFESTOS["22NOV_ap"]`, `PADRAO = "22NOV_ap"` (backup antes) | CONCLUÍDO | backup `ferramenta_a3/execucoes/sobrepor_manifesto_ANTES_22NOV_ap.py.txt`; diff = só a entrada 22NOV_ap + PADRAO; PENDENTES_LISTA sem mudança |
| 6 | Testes: testes_a3 (32/32), 5 regressões, simulação ORN149 isolada (3/4), D2 completo `--hud` (232/5/371) | CONCLUÍDO (tudo = esperado) | `ferramenta_a3/execucoes/`: `testes_a3_22NOV_ap.log` 32/32; `teste_{anel_continuo,faixa_branca,fundo_bordas,residuo_verde,acabamento_contorno}_22NOV_ap.log` 5 OK (91 balões); `04dez_D2_ORN149_22NOV_ap_simulacao/` 3/0/4, divergências []; `04dez_D2_completo_hud_22NOV_ap_simulacao/` 237 linhas, 232 entram, 5 fora, 371 RES.DAT, 4 first.dat, divergências []; `04dez_comparacao_simulacoes_22NOV_ao_x_ap.md/.json` (script `IF/scripts/comparar_simulacoes_ORN149_22nov_ao_ap.py`): só linhas 482/550/551 e as 4 entradas do ORN149 mudam; ciclo GIM 0 px nos 3; nenhum outro Record mudou |
| 7 | VALIDACAO_TECNICA.tsv (+3 linhas), registros (STATUS, HANDOFF, DECISOES_MIKE, REGISTRO_APROVACOES, painel, LEIA-ME A3), DECISOES_IMAGENS | CONCLUÍDO | VALIDACAO_TECNICA +3 linhas (255/238/256 cores, ciclo 0, OK; backup `IF/_historico_validacao/VALIDACAO_TECNICA_ANTES_22NOV_ap.tsv`; `IF/scripts/validacao_tecnica_ORN149_22nov_ap.py`); registros via `PF/scripts_pacote/registros_aprovacao_ORN149_22nov_ap.py` (backups `PF/_HISTORICO/*_ANTES_22NOV_ap.*`): REGISTRO_APROVACOES +3, HANDOFF (seção ★ no topo, tabela de manifestos, progresso), STATUS, DECISOES_MIKE +2, INDICE_PAINEL, LEIA-ME da A3; DECISOES_IMAGENS +1 (backup `IF/_historico_validacao/DECISOES_IMAGENS_ANTES_22NOV_ap.tsv`) |
| 8 | FORMALIZACAO_22NOV_ap.md, PPSSPP atualizado, documentos de continuidade finais | CONCLUÍDO | `ORN149_definitivos_A27m4_04dez/`: FORMALIZACAO_22NOV_ap.md (novo), PROCEDIMENTO_PPSSPP (caminho + confirmado por script × não verificado no jogo), LEIA-ME/PREPARACAO/RELATORIO com nota de estado (originais em `historico/ANTES_formalizacao_22NOV_ap/`), scripts copiados, SHA256SUMS/MD5SUMS regenerados (444 arquivos, conferidos); CLAUDE.md, PROMPT_RETOMADA_04DEZ, REPASSE_COMPLETO (ESTADO ATUAL, §3, §6, §13), topo do INDICE_PENDENCIAS, nota SUPERADO em REPASSE_IA_01DEZ e PROMPT_RETOMADA_01DEZ (backups `_HISTORICO/*_ANTES_final_ap*`) |

**Arquivos aprovados (conferidos em 04/12 antes de qualquer operação):**
`traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/`

| arquivo | sha256 | md5 |
|---|---|---|
| ORN149_ornament.png | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 |
| ORN149_main.png | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 | eaed456c47452b35974f5909804d2f78 |
| CUT_ORN149.png (A) | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d | 6673d48b1ed5edb743ca553751499d0f |

**Estado final (04/12, conferido):** manifesto vigente **22NOV_ap** (sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b), A3 `PADRAO = "22NOV_ap"`; 22NOV_ao intocado; SHA256SUMS das consolidações A27m4, A27m3, A27m2, J e K3.2 ok; nenhuma ISO gerada; `entrega/` intocada.

**Próximo passo seguro:** nenhum passo deste checkpoint está pendente. Os próximos (ISO de teste D2, PPSSPP do ORN149, ORN120, ORN126, bd_thelp01, 14 degraus) dependem de autorização do Mike — perguntar antes.

**Antes do passo 4:** manifesto vigente 22NOV_ao (sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d), A3 `PADRAO = "22NOV_ao"`.
**Não autorizado nesta etapa:** ISO, build, PPSSPP, ORN120, ORN126, D1, qualquer alteração gráfica.
