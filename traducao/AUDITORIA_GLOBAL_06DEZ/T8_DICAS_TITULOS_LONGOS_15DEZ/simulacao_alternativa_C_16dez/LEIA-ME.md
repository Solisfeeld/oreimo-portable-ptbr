# T-8: simulação visual da alternativa C (16/12/2026, noite)

* **Pedido:** `AG/PROMPT_MIKE_16DEZ_T8_SIMULACAO_ALTERNATIVA_C.md`.
* **Só simulação.** Nada alterado: EBOOT, fontes, textos, manifesto e ISOs intactos. Sem PPSSPP, sem captura nova.
* **O T-8 continua PENDENTE.**
* Script: `AG/scripts/t8_simulacao_alternativa_c_16dez.py SAIDA` (só lê).

## Folhas

* `FOLHA_T8_alternativa_C_JP_EN_PT_vigente_PT_C_1x.png`: os 5 títulos, em tamanho 1:1 (480×272).
  - Colunas: JP original (simulação), EN original (simulação), PT-BR vigente (**captura real**) e PT-BR com a alternativa C (simulação).
* `FOLHA_T8_alternativa_C_titulos_ampliados_2x.png`: título ampliado 2×, sem perda (vizinho mais próximo).
  - Colunas: vigente (real), C "motor estimado" e C "redução uniforme". Serve para a conferência da legibilidade dos No. 18 e 64.
* `FOLHA_T8_validacao_simulador_titulo_2x.png`: título real × título simulado, ambos a 0,82.

## Como foi montado

* **Fundo, ícone, selo "página" e rodapé:** reais, das capturas "sem texto" da sessão 4 do teste em memória.
  - O fundo é idêntico pixel a pixel entre as páginas.
  - Onde o ícone da entrada não estava na captura (No. 06; colunas EN dos No. 08 e 18), o ícone JP 128×128 foi composto em (296, 40) sobre o fundo recuperado. Teste deixando uma captura de fora: erro médio de 0,08 a 0,28 (escala 0–255).
* **Descrições PT corrigidas:**
  - No. 08, 18, 46 e 64: as **reais** do teste em memória (24 px abaixo; 0 px no ícone e no rodapé).
  - No. 06, pág. 3: a descrição 2538 da folha aprovada, simulada (escala 0,68 calibrada), porque não há captura dessa página corrigida. A simulação também não tem tinta na área do ícone nem no rodapé.
* **Título da alternativa C:** escala individual, a maior com a tinta do título (sombra incluída) terminando até x 290, que dá 2 px de folga antes de x 292.
  - Centro vertical mantido.
  - Fonte, cor (250, 249, 25) e sombra preta em (+1, +1) iguais às do vigente; texto completo.

| No. | Vigente (real) | C, motor estimado | C, redução uniforme |
|---|---|---|---|
| 06 | 0,82 → x 341 | 0,666 (81 %) → x 284 | 0,664 (81 %) → x 290 |
| 08 | 0,82 → x 322 | 0,736 (90 %) → x 289 | 0,723 (88 %) → x 290 |
| 18 | 0,82 → x 363 | 0,650 (79 %) → x 290 | 0,629 (77 %) → x 290 |
| 46 | 0,82 → x 315 | 0,749 (91 %) → x 288 | 0,746 (91 %) → x 290 |
| 64 | 0,82 → x 359 | 0,626 (76 %) → x 287 | 0,634 (77 %) → x 290 |

Nas duas leituras da C, a tinta do título na área do ícone (de x 292 em diante) é **0 px** nos 5 casos.

## As duas leituras da C (limitação da simulação)

**"Motor estimado"**
* Cada letra é posicionada em pixel inteiro, com o avanço arredondado.
* É o modelo que melhor reproduz as capturas reais a 0,82: erro médio de 6,6 a 16,2 por título, contra 12,0 a 15,0 do uniforme.
* Nas escalas menores, ele deixa o espaçamento **irregular** (por exemplo, "Bud a", "d e"). **Se o jogo fizer o mesmo, isso acontecerá no jogo.**

**"Redução uniforme"**
* A linha inteira é reduzida de uma vez, com espaçamento regular.
* É o resultado ideal, possível se o patch posicionar as letras com precisão sub-pixel.

**Só o teste no PPSSPP de uma versão com o patch diria qual das duas é a real** (exige autorização para alterar o EBOOT).

## JP e EN

* Não há capturas do D1 JP/EN dessas páginas. As duas colunas são simulações sobre o mesmo fundo real, com os parâmetros de layout do jogo, que são iguais no JP e no EN (título 0,82; descrição 0,7, que no simulador corresponde a 0,68).
* JP: mesma fonte.
* EN: a fonte do patch EN (`font.pgf`), sem calibração por captura. O EN tem 1 página por entrada.
* No EN simulado, os títulos dos No. 06 (x 334) e 18 (x 326) também passariam de x 292.
