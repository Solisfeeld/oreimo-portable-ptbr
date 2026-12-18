# T-5 — novo critério: diálogos em PT com fonte padrão de 100 % — levantamento e comparações (17/12/2026)

- **Pedido:** `AG/PROMPT_MIKE_17DEZ_T5_NOVO_CRITERIO_ESCALA_100.md`. As alternativas anteriores (¶, escala menor) foram **não aprovadas**.
- **Escopo:** só os diálogos.
- **Nada foi alterado** (falas, construtor, EBOOT, menus, Dicas, recursos gráficos) e **nenhuma ISO foi construída**.
- **Estado:** T-5 pendente, aguardando o Mike.

Scripts (só leitura):
- `AG/scripts/t5_levantamento_escalas_17dez.py`: levantamento + simulação da quebra a 100 %.
- `AG/scripts/t5_comparacoes_escala_17dez.py`: folhas.
- `AG/scripts/t5_simular_caixas_17dez.py`: motor de simulação calibrado nas capturas reais.

## 1. Levantamento das escalas ｛N：…｝ (JP, EN e PT, dois discos)

| | D1 | D2 |
|---|---|---|
| JP (OBJ originais) | **nenhum diálogo** (único bloco: 「ほげほげ」 de teste na cena de depuração `AASTARTPOINT`, fora do jogo) | **368 falas** (blocos de diálogo, tipo 100), **575 trechos**, 77 escalas diferentes, de 40 % a 300 % |
| EN (OBJ da tradução inglesa) | igual ao JP (só o bloco de teste) | 367 falas, 529 trechos: a tradução inglesa manteve as escalas |
| PT (arquivos de cena oficiais) | **0** | **as mesmas 368 falas**, 575 trechos (nenhuma fala com escala só no JP ou só no PT) |

- **Fora dos diálogos não há nenhuma escala** (menus, Dicas, interface, imagens usam outros recursos). A padronização fica, por si só,
  limitada aos diálogos.
- 135 cenas do D2; 24 das 368 falas são narração.
- **Listas completas:**
  - `UNIDADES_PT.tsv`: as 368 falas com JP, EN, PT vigente, PT a 100 %, escalas, caixas, linhas, largura e marcas;
  - `OBJ_JP_EN_blocos.tsv`: todo bloco JP/EN com escala;
  - `RESUMO.json`.

**Distribuição no JP do D2** (trechos):

| Tipo | Trechos | Escalas |
|---|---|---|
| Ampliação | 426 | as mais comuns: 150 % (117), 125 % (105), 120 % (54), 110 % (30), 200 % (27), 130 % (21), 135 % (15), 140 % (11); também 104–195 e 300 |
| Redução | 142 | as mais comuns: 80 % (26), 75 % (21), 70 % (11), 90 % (8), 85 % (7); de 40 % a 99 % |
| 100 % explícito | 7 | só dentro das sequências graduais |

**Por fala:**
- 294 só ampliam;
- 53 só reduzem;
- 19 em sequência gradual (tamanho que cresce ou diminui letra a letra);
- 2 mistas.
- O trecho ampliado cobre a fala inteira em 271 falas e só uma parte em 97.

## 2. Finalidade no original (pelo texto JP e pelo contexto)

- **Ampliação = grito, exclamação, ênfase, impacto.** 261 dos 426 trechos ampliados têm ！ ou ？.
  - Exemplos: 「瀬菜ちゃんをやれるわけがあるかあああ！！」, 「なんだって！？」, 「マジで！？」.
  - Números e telas de efeito: dano do minijogo de luta ("280", "999"), 「完！！」 = "FIM!!", 「50倍」.
- **Redução = murmúrio, aparte, voz baixa, tosse.**
  - Exemplos: 「……最後だけ違う」, 「……たぶん」, 「げほっ……げほっ……」.
  - 24 trechos começam com …… ou parêntese.
- **Gradual = voz que cresce ou some.**
  - Exemplos: 「ヤバイ｛110：ヤバイ｝｛120：ヤバイ｝…」 (crescendo); 「｛150：え｝｛145：え｝…｛95：え｝！？」 (decrescendo);
    「お兄さんは……」 indo de 98 % a 50 % (fala que vai sumindo).
  - Também a fala "tremida" do `_CKUR_0013A`@89 (tamanhos alternados 120/85/110/70…, deboche).

**Como aparece no jogo original.**
- O jogo JP usa a fonte do sistema: carrega `libfont.prx`, fonte `jpn0.pgf`.
- As folhas mostram o JP **simulado**:
  - fonte `jpn0.pgf`, na escala 0,75 medida numa captura JP real (s60, D1);
  - geometria da caixa medida nas capturas reais do D2: linhas fixas, o trecho ampliado cresce para baixo e o reduzido fica no alto
    da linha.
- **Não há captura do JP original nessas falas.** Isso exigiria jogar o disco JP até cada cena; não foi feito.
- **Redução não validada no jogo:** não há captura com escala menor que 100 % para validar o comportamento.

## 3. Simulação da padronização em 100 % (fonte atual, quebra do construtor vigente)

Para cada uma das 368 falas, o PT a 100 % = o PT vigente sem os comandos ｛N：｝. O texto, a pontuação, as quebras manuais ＿ e as
caixas ¶ ficam iguais.

| Verificação | Resultado |
|---|---|
| Caixas | **nenhuma caixa nova, nenhuma a menos**: 366 falas 1 → 1, 2 falas 2 → 2. A estrutura (blocos, vozes, comandos, animações, ritmo) não muda. |
| Largura | **0 linhas acima de 480** |
| Altura | **todas as caixas passam ao padrão normal** (até 3 linhas a 100 %): os cortes do AG22 desaparecem (§5) |
| Linhas | 338 iguais; 22 com uma linha a menos (o texto ampliado encolhe); 8 com uma linha a mais (reduções que voltam a 100 %, sempre dentro da mesma caixa) |
| Espaçamento | 0 espaços duplos; as falas graduais viram palavras normais ("Hããããããããããã!?", "Q-qu-qu-qu-quê!", "hehehehe") |

## 4. Problemas da padronização (para decisão)

1. **Quebras manuais ＿.** Em 30 falas, uma ＿ manual deixa de ser necessária a 100 % (a palavra seguinte caberia na linha).
   - **27 delas repetem a quebra do JP** (frases separadas, mensagens de batalha "ATAQUE DE…!＿…SOFREU … DE DANO!", o grito partido
     "Gyaaaa…＿…aaaah!!" do `_KIFK_0029A`@186). Recomendo mantê-las: é a estrutura do original.
   - **3 têm ＿ a mais que o JP**, postas por causa da ampliação. Recomendo tirar a ＿ que sobra, conforme a regra das 480 unidades:
     - `_FAYA_0006G`@73: "Chegou a Lovely My Angel＿Ayase-tan!!" (JP sem ＿);
     - `_GSEN_0027E`@80: "Não tem como eu entrar＿na Bandai Namco Games"＿FIM!! (JP com 1 ＿; o PT tem 2);
     - `_KIFK_0015A`@108: "Drooooooooooooooga～～～～～～～＿～～～～～～～!" (JP com 1; o PT tem 2).
2. **Efeitos que dependem do tamanho e se perdem (aviso, não defeito; o Mike já aceitou a perda da ênfase):**
   - as 19 falas graduais;
   - as 2 mistas, entre elas a fala "tremida" do `_CKUR_0013A`@89;
   - as 53 reduções de murmúrio e aparte.
   - O texto continua com reticências, letras repetidas e pontuação, que carregam parte do efeito.
   - Nenhuma reformulação está sendo proposta.

## 5. Casos do AG22 a 100 %

Todos passam ao padrão normal: até 3 linhas a 100 %, sem trecho ampliado na 3ª linha.
- **Os 7 já conhecidos:** `_GSEN_0025A`@20, `_JDAI_0003A`@254/@528, `_FAYA_0030A`@130, `_GSEN_0016A`@57, `_CKUR_0017B`@84,
  `_GSEN_0027E`@80.
- **3 que o levantamento novo achou** (3ª linha ampliada hoje): `_CKUR_0010A`@77, `_GSEN_0025A`@85 ("SOFREU 280 DE DANO"),
  `_KIFK_0015A`@108.

## 6. Comparações visuais (`folhas/`)

Cada exemplo mostra o JP original, o PT vigente e o PT padronizado em 100 %. São simulações sobre um fundo de referência único (a
caixa do `_FAYA_0030A`, limpa por inpaint, com o nome de cada locutor redesenhado). Quando existe, a **captura real** do PT vigente
no jogo entra como faixa extra.
- **`T5E_AG22_01.png` e `T5E_AG22_02.png`:** os 10 casos do AG22 (§5), com as capturas reais disponíveis (7).
- **`T5E_escalas_01.png` … `_06.png`:** um exemplo de **cada uma das 77 escalas** do JP (34 falas; as graduais cobrem várias escalas
  de uma vez), mais exemplos de ＿ dispensável.
- O índice está em `EXEMPLOS.tsv`.
- **Limites da simulação:** posição ±3 px e tamanho ±2 %; o fundo não é o cenário de cada fala. A conferência real fica para a ISO de
  teste consolidada.

## 7. Se o Mike aprovar a padronização

- **Arquivos de cena oficiais do D2:**
  - retirar os comandos ｛N：｝ do PT das 368 falas e só isso: JP, EN, vozes, comandos e estrutura ficam intactos;
  - nas 3 falas do §4.1, tirar também a ＿ a mais, se aprovado;
  - backup antes.
- **Validação em memória:**
  - os OBJ das 135 cenas, com os mesmos blocos e tipos;
  - as mesmas caixas (366 1→1, 2 2→2);
  - nenhum ｛N：｝ nos diálogos PT.
- **Registro e proteção:**
  - registro em `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv` (elo EDIT do `teste_estado_d2_pos_A6.py`);
  - regressão nova: diálogo PT sem escala;
  - cópia protegida e reserva do 22NOV_aq.
- **O D1 não muda:** não tem escala em diálogo.
- **Conferência visual:** na ISO de teste consolidada do D2 (amostra das folhas + os 10 do AG22). Nenhuma ISO própria.
