# T-5 — diálogos em PT a 100 % (APROVADO pelo Mike, 17/12/2026) — cópia protegida (somente leitura)

* **Decisão:** padrão definitivo da tradução brasileira nos dois discos: todo diálogo PT no tamanho normal (100 %), sem ampliação,
  redução nem efeito gradual ｛N：…｝, mesmo onde o JP e o EN usam escala.
  Pedido: `AG/PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md`.
* **Validação definitiva PENDENTE:** capturas reais na ISO de teste consolidada do D2, sem ISO própria: os 10 casos do AG22 e uma
  amostra das antigas ampliações, reduções e graduais, em sw 1× e OpenGL 2×.

## O que foi aplicado (só o D2; o D1 não tinha escala em diálogo)

* **368 falas em 135 arquivos de cena oficiais** (`traducao/disco2/cenas/`): os comandos ｛N：｝ foram retirados da linha PT e o
  texto de dentro ficou intacto.
* **Quebras ＿ retiradas: 2 das 3** apontadas no relatório.
  * `_FAYA_0006G`@73: "Angel＿Ayase" → "Angel Ayase" (linha de 359 u).
  * `_GSEN_0027E`@80: "entrar＿na" → "entrar na" (478 u).
  * **Mantida:** a ＿ do `_KIFK_0015A`@108, dentro de "Drooooooooooooooga～…". É a quebra do AG19 para palavra longa; sem ela a
    linha teria 486 u (> 480). O relatório de 17/12 a tinha classificado como "a mais que o JP" por engano.
  * As 27 que seguem o JP ficaram.
* **NT e ST:** NT acrescida em cada fala; ST inalterado (rev1/ok como antes; isto não é aprovação editorial do texto).
* **Backup:** `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T5_ESCALA_100_D2_17DEZ/` (135 arquivos).
* **Registro:** 368 linhas `T-5` em `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv` (elo EDIT do `testes/teste_estado_d2_pos_A6.py`).

## Validação (medida)

* **OBJ das 135 cenas montados em memória antes e depois:**
  * mesmos nº de blocos e tipos;
  * blocos não textuais (vozes, comandos, animações, saltos) byte a byte iguais;
  * 368 blocos de texto mudados, nenhum com ｛N：｝;
  * mesmas caixas extras e mesma reserva.
* **Layout das 368 falas:**
  * caixas iguais: 366 com 1 → 1 e 2 com 2 → 2;
  * até 3 linhas por caixa (271 com 1 linha, 83 com 2, 12 com 3, uma 2/2 e uma 3/1);
  * largura máxima 480 (limite 480);
  * nenhuma palavra órfã.
* **Testes:**
  * `testes/teste_estado_d2_pos_A6.py`: TUDO OK, com 370 EDIT e negativos de escala reinserida (ampliação e redução).
  * `testes/teste_area_segura_caixas.py`: 37.166/37.166 OK. As 4 exceções do D2 (linhas ampliadas de 485–489 u) deixaram de ocorrer e
    foram retiradas de `testes/area_segura_excecoes.tsv` (backup em H).
  * `ferramentas/verificar.py`: 0 problema no D1 e no D2.
  * **Regressão permanente nova:** `testes/teste_dialogos_escala_100.py`. Cobre os arquivos de cena e os OBJ montados dos dois discos;
    nos negativos, escala reinserida no PT e no OBJ e PT apagado com reserva JP. TUDO OK.
* **Regra antiga ("escalas do PT = do JP") trocada pela nova** em:
  * `testes/teste_estado_d2_pos_A6.py` (o elo EDIT aceita também unidade regularizada em 07/12, com a mesma regra do `v_estado`);
  * `ferramentas/verificar.py`, `ferramentas/auditoria_pre_integracao_d2.py` e `testes/teste_auditoria_d2.py`.
  * Backups `*_antes_T5_17dez*` em H.
* **Espaçamento ou quebra a rever (não alterados; são propostas na auditoria linguística):**
  * `_FAYA_0019A`@84 "Não dá, né—— !", com espaço antes do "!" (no JP ele separava o 「っ！」 a 200 %);
  * `_GSEN_0003A`@89 e `_JDAI_0007A`@122: quebra automática com "eu" no fim da linha.

## Arquivos

* `UNIDADES_APLICADAS.tsv`: as 368 falas, antes/depois, caixas, linhas, largura e linhas diagramadas.
* `RESULTADO_T5_APLICACAO.json`: resultado da aplicação.
* `CENAS_D2_SHA256_DEPOIS_T5.txt`: sha256 dos 135 arquivos de cena depois.
* `t5_aplicar_17dez.py` e `teste_dialogos_escala_100.py`: cópias.
* `SHA256SUMS.txt`
