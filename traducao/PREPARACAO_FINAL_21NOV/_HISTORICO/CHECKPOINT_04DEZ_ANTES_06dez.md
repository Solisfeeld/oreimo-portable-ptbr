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

---

# ETAPA B (04/12) — ISO de teste do D2 com o manifesto 22NOV_ap (AUTORIZADA pelo Mike em 04/12)

Autorização: gerar `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` pela A3 (`--disco 2 --hud --aplicar`, manifesto completo 22NOV_ap)
sobre a F14 (`build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`); validar; preparar o roteiro do PPSSPP para o Mike.
Restrições: não alterar PNGs da A27m4, manifesto 22NOV_ap, A3 (salvo necessidade comprovada + autorização), outros Records, D1; não
sobrescrever ISOs; não modificar a F14; não avançar em outras pendências. **O teste no PPSSPP é do Mike e NÃO foi realizado.**

| # | passo | estado | arquivos / evidência |
|---|---|---|---|
| B0 | Conferência inicial (manifesto, A3, PNGs, F14, espaço, documentos) | CONCLUÍDO | 22NOV_ap sha256 293772fa7f5b0c5e… ok; `PADRAO = "22NOV_ap"`; 3 PNGs sha256/md5 ok + SHA256SUMS da consolidação ok; F14 1.499.793.408 bytes, mtime 2026-11-10 13:21, **md5 363bddc769817c5024432f439ce62971, sha256 d731d2ebc596a42094e9e91ebbb49bb0c12e918332fc5a54ccd25378d8c11f26** (primeiro registro desses hashes); espaço livre 7,9 GB; destino e pasta de relatório inexistentes; documentos de continuidade no estado final da etapa A |
| B1 | Geração da ISO pela A3 | CONCLUÍDO | `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (1.705.205.760 bytes; cresce 205 MB sobre a F14 porque o iso_grow realoca arquivos que crescem) + `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap_recuperacao/`; relatório `ferramenta_a3/execucoes/04dez_D2_ISO_teste_ORN149_22NOV_ap/` (+ `.log`): modo aplicacao, 237 linhas, 232 entram, 5 fora, 371 RES.DAT, 4 first.dat, divergências [], OK; 8 arquivos ISO alterados = os mesmos da simulação (RES.DAT, first.dat, envpsp.dat, FONTE.PGF, ICON0 ×2, PIC1 ×2) |
| B2 | Validação técnica da ISO | CONCLUÍDO — ISO APTA para o teste do Mike | resumo `REC/ORN149_definitivos_A27m4_04dez/ISO_TESTE_D2_22NOV_ap.md`; v2 `ferramenta_a3/execucoes/04dez_validacao_ISO_D2_22NOV_ap_v2.md/.json` E1–E6 OK (v1 preservada: E3/E5 acusaram seekmap regenerado e bd_zano 32x120, ambos previstos pela A3 e conferidos na v2); complemento `04dez_complemento_validacao_ISO_D2_22NOV_ap.json` (0 OBJ alterados; G4 +5 explicado); `verificar_recursos_finais.py` original = refs do D1, não aplicável (log `…ORIGINAL_D1refs…`); wrapper D2 F14 × ISO iguais salvo o esperado (logs `…D2refs_F14.log`, `…D2refs_ISO_22NOV_ap.log`). ISO md5 0bd94f1dc7af0ccd9188523ae30e639b, sha256 a7e03d510409fdec897e9a9704b532838e0d377d053e38e3aeb6a396310a02f7; F14 inalterada |
| B3 | Roteiro do PPSSPP | CONCLUÍDO | `REC/ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md` §2 (ISO + hashes, configuração, roteiro cronológico com [script]/[jogo?], save states, capturas); backup `historico/ANTES_ISO_teste_22NOV_ap/` |
| B4 | Documentos de continuidade e prompt de retomada | CONCLUÍDO | STATUS, CLAUDE.md, PROMPT_RETOMADA_04DEZ, REPASSE_COMPLETO (ESTADO ATUAL, §3 comandos, §13), topo do INDICE_PENDENCIAS, HANDOFF (seção ★), DECISOES_MIKE (+1), INDICE_PAINEL, LEIA-ME da A3, LEIA-ME + ISO_TESTE_D2_22NOV_ap.md + PROCEDIMENTO da consolidação; scripts copiados; SHA256SUMS/MD5SUMS regenerados (451 arquivos, conferidos). Backups `PF/_HISTORICO/*ANTES_etapaB_iso*` e `historico/ANTES_ISO_teste_22NOV_ap/` |

Se a sessão cair durante B1: conferir se a ISO de saída existe e se o relatório da A3 (`ferramenta_a3/execucoes/04dez_D2_ISO_teste_ORN149_22NOV_ap/`)
diz "OK". ISO incompleta ou sem relatório OK = apagar SÓ essa ISO (é reprodutível) e regerar com o mesmo comando (ver B1).

**Estado final da etapa B (04/12, conferido):** ISO `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` APTA para o teste (md5
0bd94f1dc7af0ccd9188523ae30e639b); manifesto 22NOV_ap (293772fa…) e A3 (`PADRAO = "22NOV_ap"`) inalterados; 3 PNGs da A27m4 inalterados; F14
inalterada; `entrega/` intocada; nenhuma ISO apagada. Espaço livre: 6,3 GB.

**Próximo passo seguro:** aguardar o teste do Mike no PPSSPP (`PROCEDIMENTO_PPSSPP_ORN149.md` §2). Não há passo técnico pendente nesta
etapa. Registrar o resultado só quando o Mike trouxer (manifesto 22NOV_aq, coluna `ppsspp`, com autorização). Demais pendências (ORN120,
ORN126, bd_thelp01, 14 degraus) só com autorização.

---

# ETAPA C (04/12) — teste AUTÔNOMO do ORN149 no PPSSPP (AUTORIZADO pelo Mike em 04/12)

Autorização: rodar `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` no PPSSPP com automação, percorrer prólogo → Record 10 → rota da
Sena → `_GSEN_0011A`, capturar cut-in (bloco 143), pequeno (janela do bloco 172) e ícone principal (menu de Records), criar save states e
checkpoints próprios dessa ISO, montar folhas de comparação com os PNGs da A27m4. Restrições: não alterar ISO, PNGs, manifesto, A3, scripts
de cena, outros Records; não usar save states de ISOs antigas; não registrar aprovação visual do Mike.

| # | passo | estado | arquivos / evidência |
|---|---|---|---|
| C0 | Levantamento das ferramentas de automação disponíveis | EM ANDAMENTO (iniciado 04/12) | — |
