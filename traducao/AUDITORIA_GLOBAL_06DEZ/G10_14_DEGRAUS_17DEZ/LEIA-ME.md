# G-10 — 14 degraus pontuais em balões de réplica do D2 — para decisão do Mike

> **17/12: APROVADO pelo Mike** (`AG/PROMPT_MIKE_17DEZ_G10_APROVACAO_BOTOES_PAUSA_PENDENTE.md`): as 14 candidatas, somente leitura (`SHA256SUMS.txt`), reservadas para o 22NOV_aq (14 linhas do D2). Os botões do menu de pausa do minijogo NÃO fazem parte deste item (pendência separada, G-12/AG20).

Iniciado em 17/12, depois da aprovação do G-9 (`AG/PROMPT_MIKE_17DEZ_G9_APROVACAO_BD_THELP01.md`). Só material existente;
**nada aprovado, aplicado ou construído.**

## O que é
* Defeito encontrado em 01/12 na conferência dos 91 balões do D2: um "degrau" pontual em **14 balões já aprovados**. É um salto
  vertical de 12–21 níveis de cor no miolo translúcido, na fronteira texto/miolo e nas bordas de espinho e cauda, maior que o da
  referência (saída do tukkomi sem P8).
* Candidatas de 01/12, geradas por `IF/scripts/degraus_pontuais_01dez.py`: degradê de referência mais desvio local; na borda da arte,
  coluna de 3 px com o RGBA do JP; paleta existente, sem acúmulo de erro. Em 01/12 as 5 regressões gráficas passaram.
* Cada candidata muda **só 1 a 11 pixels** da versão hoje no manifesto (48 px nos 14). Lista com linha do 22NOV_ap, região e hashes
  em `CANDIDATAS_14_DEGRAUS.tsv`.
* Conferências posteriores:
  * E12 (07/12): transparentes brancos como no JP; franja igual à do PT atual; nada a corrigir.
  * 17/12: nenhum dos 14 balões está entre as 53 correções E5 do G-1, ou seja, não há conflito com aprovação anterior.
* Na pasta das candidatas, o `KIFK_0030TA_final_01dez.png` **não** faz parte do G-10: ele já está no manifesto (linha 578, 22NOV_al).

## Balões
BKIR_0004TB, CKUR_0001TC, CKUR_0009TC, CKUR_0016TC, EMAN_0018TB, EMAN_0023TB, FAYA_0005TB, FAYA_0009TB, GSEN_0001TA, GSEN_0005TA,
GSEN_0005TC, IYAM_0003TA, KIFK_0028TB, KIFK_0033TA.

## Folha (existente)
`AG/CONFERENCIA_MIKE_07DEZ/itens/10_14_degraus/DEGRAUS_PONTUAIS_D2_14_01dez.png` (= `IF/folhas/DEGRAUS_PONTUAIS_D2_14_01dez.png`):
para cada balão, o trecho do degrau em JP | ANTES (manifesto) | DEPOIS (candidata), ampliado 12× e 24×.

## Opções
* **Aplicar:** as 14 linhas do D2 no 22NOV_aq passam a apontar para as candidatas (somente leitura). Conferência no PPSSPP na ISO de
  teste consolidada, por amostra.
* **Não aplicar:** ficam os degraus; registra-se a decisão.

Análise técnica (não é aprovação): a correção é mínima e local, e aproxima o miolo do degradê do JP. Em 1× a diferença é praticamente
imperceptível; ela só aparece na ampliação.
