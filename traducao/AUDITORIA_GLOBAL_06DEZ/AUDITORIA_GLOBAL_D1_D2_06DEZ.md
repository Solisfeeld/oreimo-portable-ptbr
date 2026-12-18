# Auditoria global D1/D2 — etapa D (06/12/2026)

> **Atualização 06/12, noite (etapa E):** AG11/D-A6 resolvidos por importação oficial autorizada (ST rev1; NÃO é aprovação editorial); P07 corrigido nos arquivos oficiais (extrator 104 + 18 falas, revisão do Mike pendente); AG06 com proposta completa (E4); AG15 novo (título do PARAM.SFO). Detalhes: `PF/CHECKPOINT_06DEZ_ETAPA_E.md` e `OCORRENCIAS_06DEZ.tsv`.
> **07/12, 00h:** AG15 DECIDIDO (PARAM.SFO em JP); conferência textual, estados de cobertura, indicadores (`INDICADORES_D1_D2_07DEZ.md`), plano da ISO D2 pós-A6 e auditoria de armazenamento (`ESPACO_06DEZ/`) prontos; nada executado além de leitura.
> **07/12, 01h:** camadas 1–2 do plano de espaço executadas (16,10 GiB; livre 20,95 GiB; `ESPACO_06DEZ/EXECUCAO_07DEZ/`); 43 sem ST ≈ rev1 (`INVESTIGACAO_43_SEM_ST_07DEZ.md`, proposta não aplicada); ORN149: falta só a avaliação visual do Mike (`ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md`). Próximo: E5.
> **07/12, tarde:** ISO experimental do D2 com o lote E5 gerada e testada no jogo (`ISO_EXP_D2_07DEZ/LEIA-ME.md`); P10 e P05 corrigidos no jogo (aprovação: Mike); P01/P06 decididos (mantidos como no JP); AG16–AG19 em OCORRENCIAS; conferência: `CONFERENCIA_MIKE_07DEZ/`.

**Escopo:** pedido do Mike (prompt V4 de 04/12 e complementos de 06/12). Auditoria em modo de leitura dos dois discos, testes no PPSSPP
em ambiente isolado e candidatas em pastas separadas.

**Nada foi aplicado:**
- não houve alteração de ISO, manifesto, A3, executável, script de cena, arquivo vigente do D1 ou Record;
- nenhuma aprovação do Mike foi registrada.

Pasta da etapa: `traducao/AUDITORIA_GLOBAL_06DEZ/` (AG). Ocorrências: `OCORRENCIAS_06DEZ.tsv` (23 linhas). Matriz:
`COBERTURA_JOGO_D1_D2.tsv` (script `scripts/matriz_cobertura.py`).

## 1. Estado dos dois discos (medido em 06/12)

| | D1 (entregue, md5 53eab298…) | D2 (ISO de teste 22NOV_ap, md5 0bd94f1d…) |
|---|---|---|
| cenas | 299 | 269 (1 de depuração) |
| unidades de texto | 18.852 | 18.986 |
| com PT nos arquivos de cena | 18.852 | 16.419 (**2.567 vazias**: AG11) → **19.004 de 19.006 após 06/12, noite** (A6 importada + 18 falas 104; 2 sem PT = depuração) |
| estado ST | 18.852 `ok` | 16.378 `rev1`, **0 `ok`** |
| cenas citadas por testes automáticos (`testes/visuais`, checkpoints) | 34 | 7 (prólogo `_AKYO_0000A` + 6 pontuais) |
| falas com japonês remanescente na ISO | — | 18 (tipo 104, P07) + 2 kaomoji legítimos |

"Citada por teste" significa que o nome da cena aparece num log, relatório ou captura de teste automático. Não prova revisão visual de
todas as caixas. Também não exclui as conferências manuais do Mike, que não deixam registro nas pastas de teste.

## 2. Ocorrências desta etapa (resumo; detalhes no TSV e nos diagnósticos de cada pasta)

| id | onde | natureza | estado |
|---|---|---|---|
| P01/P06 | sg_start / sg_go (textura 40 declarada 64) | **original** (o JP mostra a mesma linha) | registro; correção opcional |
| P02/AG02 | os_icon USAR? | D2 sem defeito de altura; D1 entregue com 6 px × 7 | registro |
| P03/AG07 | os_icon SELECT → ESCOLHER | tradução (terminologia e acabamento) | **CAND3** N1/N2/N4 aguardam o Mike |
| P04 | EBOOT はい／いいえ | executável | confirmado no jogo; exige autorização |
| P05/AG01 | sg_new e outras 90 texturas | pipeline (RGB preto nos transparentes) | candidata de paleta (só simulação) |
| P07 | 18 falas tipo 104 do prólogo | pipeline (tipo não extraído) | **confirmado no jogo (ramo B)**; proposta textual pronta |
| P08 | faixa do Histórico (D2) | tradução (correção do D1 não propagada) | confirmado no jogo; proposta pronta |
| P09 | pulsação USOU!! | código (250 ms) e geometria = JP | **sem defeito técnico** |
| P10 | linha escura à direita do USOU!! pequeno | pipeline (transparentes pretos) | **confirmado no D2** (OpenGL 2×); a candidata corrige na simulação |
| P11/AG03 | modo pular/auto: base 1 px fora do ■ | tradução (herdada do D1) | candidatas D1/D2; AA e faixas conferidos |
| AG04 | os_icon do D1 entregue (acabamento antigo) | tradução (D1) | registro |
| AG05/AG09 | □ rosado no círculo do os_icon v6 (D2) | quantização | candidata `_circuloJP` |
| AG06 | Dicas O.R.E. por cima do ícone | **tradução** (JP 0 páginas, PT todas) | confirmado no jogo; proposta pronta |
| AG08 | datas AA/MM/DD | executável (ordem do JP) | decisão do Mike |
| AG10 | C lido como G no fundo branco | **original** (SELEGT no JP) | decisão do Mike |
| AG11 | 2.567 unidades vazias nos arquivos de cena do D2 (já traduzidas e auditadas; importação adiada) | fonte textual atrás da ISO | **RESOLVIDO 06/12, noite: importação oficial A6 (ST rev1; revisão editorial pendente)** |

**Critério pedido pelo Mike** ("não considerar correto só porque existe no JP"):
- **Originais com prejuízo baixo** (opcionais): P01/P06 e AG10.
- **Introduzidas pela tradução ou pelo pipeline** (devem ser corrigidas): P03, P05, P07, P08, P10, P11, AG04, AG05 e AG06.
- **Decisões de política**: AG08 (datas) e P04 (executável).

## 3. Testes no PPSSPP desta etapa (todos em ambiente isolado; config devolvida a software 1×)

| sessão | ISO | modo | o que mostrou |
|---|---|---|---|
| s12 | D2 22NOV_ap | software 1× | percurso até o ORN149 (Record 10 → Sena → `_GSEN_0011A`), checkpoints slot01–04, Dicas No. 50 PT |
| s13 / s14 | D2 22NOV_ap / JP | OpenGL 2× (vídeo) | P05 (NEW × NOVO), P06, USOU!! sobre fundo preto |
| s15 | D2 22NOV_ap | OpenGL 2× | tentativa sem uso ("Novo jogo" por engano); nada salvo |
| s16 | D2 22NOV_ap | OpenGL 2× (vídeo) | **P10 sobre a parede clara** (janela 946) |
| s17 | D2 22NOV_ap | software 1× | janela 215 sem Record (ramo @309); nada salvo |
| s18 | D2 22NOV_ap | software 1× | **P07 ramo B** + Histórico; checkpoint **slot05** (@175) |
| s19 | D2 JP original | software 1× | **Dicas JP** No. 01/05/07/48/50 (regra do ícone) |

Checkpoints próprios: `build/checkpoints/D2_22NOV_ap_slot01…05_*`; cada um tem um META.md com o caminho e o modo de uso.
Saves pessoais: não tocados.

## 4. Cobertura: o que **não** foi visto nesta etapa
- **Telas:** Opções; Extras (álbum, Records, fluxograma); Conexão de dados; Instalar; finais e créditos; os indicadores de modo
  pular/auto (só medidos); os avisos `sg_systex` (só medidos).
- **Rotas do D2:** só o prólogo e o caminho até `_GSEN_0011A` foram percorridos no jogo nesta etapa.
- **Ramos do P07:** A (sem save do jogo anterior) e C (jogo completo). O C exige um save legítimo e não será fabricado.
- **Disco 1:** sem sessão nesta etapa. Auditoria só por arquivo (os_icon, sg_auto_skip, Dicas, P04, AG08).

## 5. Riscos
1. ~~**AG11:** um build novo do D2 a partir dos arquivos de cena provavelmente poria texto de reserva (EN) nas 2.567 unidades.~~ **[Corrigido em 06/12, noite: seria JP (--base-jp), medido; superado pela importação oficial — os oficiais reproduzem a F14.]** Não
   reconstruir o D2 por `construir.py` sem antes decidir a A6.
2. **Disco:** 3,5 GB livres (06/12, 19:45). O consumo recente é externo ao projeto. Uma ISO nova exige 1,7 GB. A pasta VIDEO do
   PPSSPP isolado ocupa 733 MB; o vídeo `NPJH50569_2026-12-06_19-05-03.avi` (s15, 17 MB) é descartável. Nada foi apagado.
3. **Dependências entre candidatas do os_icon:** a CAND3 (lettering) parte do v6; a candidata de paleta (P10) também. Elas precisam
   ser combinadas numa só candidata integrada depois das escolhas do Mike.
4. `ferramentas/tukkomi.py` corrige o contorno por padrão: um build do D1 precisa de `OREIMO_ANEL_LEGADO=1` (CLAUDE.md).

## 6. Decisões agrupadas para o Mike (nada aplicado)

| # | decisão | onde está o material |
|---|---|---|
| D-L1 | lettering do os_icon: N1, N2 ou N4 (ESCOLHER/USAR?) | `P03_P02_lettering_os_icon/candidatas_v21_06dez/LEIA-ME.md` |
| D-L2 | confirmar ESCOLHER (preferência registrada) | idem |
| D-L3 | círculos do JP no os_icon do D2 (□ rosado) | idem |
| D-L4 | abertura do C no fundo branco (comportamento do JP): manter? | idem §5 |
| D-P10 | paleta com transparentes brancos no os_icon (linha escura) | `P05_P09_P10_bordas_transparentes/` |
| D-P05 | paleta do sg_new (NOVO) | idem |
| D-P11 | indicadores de modo: candidatas D2 v2 e D1 recomposta | `P11_modo_pular/DIAGNOSTICO_P11.md` |
| D-P07 | extrair e traduzir as 18 falas do tipo 104 (muda o pipeline) | `P07_falas_tipo104/` |
| D-P08 | faixa do Histórico do D2 ("Trocar exibição" como no D1) | `P08_faixa_historico/` |
| D-AG06 | requebra das Dicas O.R.E. do D2 (4 curtas + 3 longas) | `AG06_dicas_sobre_icone/LEIA-ME.md` |
| D-P04 / D-AG08 | executável: はい／いいえ e formato de data | `P04_sim_nao/`, `AG08_formato_data/` |
| D-A6 | importar as 2.567 unidades para os arquivos de cena | `PF/INVENTARIO_A6_2567.tsv` — **DECIDIDA e executada em 06/12, noite (opção a)** |
| D-ISO | ISO de teste nova com as escolhas acima, para validar em software 1× e OpenGL 2× | — |
| D-D1 | reabertura do D1 (AG02/AG03/AG04/AG06/P11/P04) | — |
