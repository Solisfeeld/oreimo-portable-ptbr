# T-8: revisão do diagnóstico dos títulos das Dicas (16/12/2026)

* **Pedido:** `AG/PROMPT_MIKE_16DEZ_T8_REVISAO_DIAGNOSTICO_TITULOS.md`.
* **O que não foi feito:** nenhuma captura nova, nenhum teste em memória repetido, nenhuma ISO, nenhuma mudança de tradução, fonte ou EBOOT.
* **Fontes usadas:** só as capturas e ferramentas que já existiam. As capturas são as das sessões 1 e 4 do teste em memória,
  `testes/visuais/T8_16dez/`, e a do No. 50 do D2 da AG06.
* **Estado:** **o T-8 continua PENDENTE até a decisão do Mike.**
* **Deslocamento da descrição em 24 px:** foi validado no jogo e continua preservado como solução (`../teste_memoria_16dez/LEIA-ME.md`).

## 1. Correção da identificação na folha original (15/12)

* A página "2536" da folha **não é um título**. O token 2536 é a descrição da página 1 do **No. 06**, e a página mostrada na folha (descrição 2538) é a **página 3/3** do No. 06.
* O título que o jogo mostra nas **3 páginas** do No. 06 é a palavra-chave **2534** "Cachoeira casamenteira do Kiyomizu-dera".
* Causa do erro: a regra automática de 06/12 ("token anterior sem `_` = título") falha nas entradas com várias páginas.
* **No. 22 (2593) não invade.** Na captura real da entrega o título termina em x 290, antes do limite de x 292. A simulação de 15/12 tinha superestimado a largura.
* Comparação: `FOLHA_T8_erro_2536_folha_x_jogo.png` (folha aprovada × captura real da entrega).

## 2. Levantamento dos dois discos

A lista O.R.E. foi percorrida no `envpsp.dat` JP dos dois discos:

| Disco | Entradas | Páginas | Tokens da lista |
|---|---|---|---|
| D1 | 64 | 87 | 2516–2730 |
| D2 | 56 | 78 | 2584–2773 |

* O título de cada página é a palavra-chave da entrada. As capturas confirmam isso nas 3 páginas do No. 06.
* Resultado completo: `LEVANTAMENTO_TITULOS_DICAS_D1_D2.tsv` e `levantamento.json`.
  - Colunas: nº, token, páginas, JP, EN, PT, classe, fim x, largura disponível, largura ocupada, excedente, tinta na área reservada, px sobre a arte do ícone, e as páginas e linhas de descrição que invadem (dado da AG06).

**Área do ícone, medida no jogo**

* O ícone é desenhado em 128×128 com o canto em (296, 40) em todas as páginas.
* O título começa em x 55. **A largura disponível é de 238 px** (x 55–292, com 4 px de folga antes do ícone).
* Há duas medidas de invasão:
  - **excedente** = px além de x 292;
  - **sobre a arte** = px do título sobre os texels visíveis do ícone daquela entrada.

**Métrica dos títulos**

* **Medida real (entrega do D1):** máscara "entrega × sem texto" da sessão 4, contorno incluído. É a medida usada na tabela da seção 3.
  - O No. 06 não tem captura "sem texto". Para ele foi usado o fim do amarelo na sessão 1 mais 2 px de contorno; nos 5 casos com máscara essa diferença foi de 1 a 3 px.
* **D1 sem captura:** modelo glifo a glifo, escala 0,82, avanço do espaço 1,8 px menor que o da fonte.
  - Ajustado nos 5 títulos medidos, com erro de −1,3 a +1,4 px.
  - O simulador de 15/12 (escala 0,81) superestimava os títulos do D1 em 7 a 16 px.
  - Por isso, qualquer fim a até 5 px de x 292 é marcado como LIMÍTROFE.
* **D2:** calibração da E4 (0,81), conferida na captura real do No. 50 do D2. O fim do amarelo cai em x 192 tanto na captura quanto no simulador.

**Resultado dos títulos**

* **D1: 5 títulos invadem** (No. 06, 08, 18, 46 e 64), todos com captura real.
  - O No. 22 fica abaixo do limite (real x 290; o modelo dá 288, LIMÍTROFE).
  - Os seguintes terminam em x 280 (No. 41) e x 275 (No. 43), pelo modelo.
* **D2: nenhum título invade.** O maior termina em x 281 (No. 43), 11 px antes do limite. Depois vêm x 267 (No. 34) e x 249 (No. 51).
  - A métrica do D2 foi conferida em uma única captura real.

## 3. Casos afetados (D1, medidas reais da entrega)

| No. | Token | Págs. | JP | EN | PT-BR | Disponível | Ocupada | Excedente | Sobre a arte | Invade? |
|---|---|---|---|---|---|---|---|---|---|---|
| 06 | 2534 | 3 | 清水寺の縁結びの滝 | The Marriage Waterfall of Kiyomizu-dera | Cachoeira casamenteira do Kiyomizu-dera | 238 | 287 (x 55–341) | **49** | n/d (modelo ≈ 55) | SIM |
| 08 | 2542 | 2 | 勝率は高い方がいい | Increase Our Chances of Victory | Quanto mais chance de vencer, melhor | 238 | 268 (x 55–322) | **30** | 1 | SIM |
| 18 | 2578 | 2 | 老舗和紙店のあぶらとり紙 | Renowned Shop's Oil-Absorbing Sheets | Papel absorvente da tradicional loja de washi | 238 | 309 (x 55–363) | **71** | 0 | SIM |
| 46 | 2670 | 1 | 仏の顔も三度まで | To Try the patience of a Saint | Nem Buda aguenta mais de três vezes | 238 | 261 (x 55–315) | **23** | 6 | SIM |
| 64 | 2728 | 1 | 俺の妹がこんなに可愛いわけがない | My Little Sister Can't Be This Cute | Não tem como minha irmã ser tão fofa assim | 238 | 305 (x 55–359) | **67** | 554 | SIM |
| 22 | 2593 | 1 | 兄だろ？ | The Older Brother! | Irmão mais velho da Kirino, não é? | 238 | 236 (x 55–290) | 0 | 0 | NÃO (fora da lista) |

* Os 5 títulos passam da área reservada, mas só o **No. 64** cobre de fato a arte de forma visível (554 px sobre o lettering 俺の妹が…).
  - No. 46: 6 px sobre a cabeça do Buda.
  - No. 08: 1 px.
  - No. 18: 0 px, porque o título passa só pela parte transparente do ícone.
  - No. 06: só o modelo, ≈ 55 px sobre o telhado do templo.
* **EN:** lido do `envpsp.dat` do EN pelo número da entrada. A coluna `en` do `envpsp.tsv` do D1 está **desalinhada** dentro da lista O.R.E., porque o EN tem outras contagens de páginas e os tokens se deslocam; por exemplo, o token 2542 aparece como "School Trip".
  - Só o levantamento foi corrigido; o `envpsp.tsv` não foi alterado.
  - O EN é só referência; o build usa só JP e PT.

## 4. Títulos × descrições (problemas distintos)

| | Títulos (linha única, não quebra) | Descrições (quebram em `_`) |
|---|---|---|
| D1 | **5 entradas** (6, 8, 18, 46, 64) | 62 entradas / 79 páginas / 238 linhas invadem a área do ícone sem o deslocamento (AG06) |
| D2 | **0** | 55 entradas / 77 páginas / 283 linhas (AG06) |
| Solução técnica conhecida | nenhuma validada: **o jogo não aceita título em 2 linhas** (teste de 16/12: o `_` aparece literalmente, e também na Lista O.R.E. e na barra antes do USAR?) | deslocamento de 24 px com `_` inicial, **validado no jogo** em 5 páginas (0 px de tinta na área do ícone e no rodapé) |

* As descrições são resolvidas por texto, no `envpsp`, sem mudar o EBOOT.
* Os títulos não têm solução por texto. As alternativas que restam (texto mais curto, fonte menor, mudança no EBOOT) estão **fora do que foi autorizado** e dependem da decisão do Mike.

## 5. Comparações visuais

* `FOLHA_T8_titulos_reais_D1_entrega.png`: os 6 casos do D1 em captura real da entrega (sw1x).
  - Magenta tracejado: ícone 128×128 em (296, 40). Linha ciano: x 292.
  - À direita, o título ampliado 2× (vizinho mais próximo, sem perda), com as medidas.
* `FOLHA_T8_erro_2536_folha_x_jogo.png`: a página "2536" da folha de 15/12 × a página real (No. 06, pág. 3/3).
* Para o D2 não há folha de casos, porque não há nenhum título afetado.

## 6. Reprodução

```bash
python3 traducao/AUDITORIA_GLOBAL_06DEZ/scripts/t8_levantamento_titulos_16dez.py traducao/AUDITORIA_GLOBAL_06DEZ/T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez
python3 traducao/AUDITORIA_GLOBAL_06DEZ/scripts/t8_folha_revisao_titulos_16dez.py traducao/AUDITORIA_GLOBAL_06DEZ/T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez testes/visuais/T8_16dez/s01_entrega_sw1x testes/visuais/T8_16dez/s04_entrega_sw1x_mascaras
```

Os dois scripts só leem: tradução, envpsp, ícones JP e capturas. `casos_D1_medidos.json` guarda os números da tabela da seção 3.

## 7. Processos residuais (pedido de 16/12)

* A tarefa de espera de 16/12 (laço `until` cujo marcador de fim não apareceu) foi encerrada e registrada no relatório anterior.
* Regra adotada daqui em diante:
  - todo script de espera tem limite de tempo (`timeout N` ou laço com contador) e condição de saída também para falha ou morte do processo esperado;
  - antes de dizer "nada em andamento", conferir os processos e **todas as tarefas em segundo plano do Agent Map**.
* Nesta revisão todos os comandos rodaram em primeiro plano com `timeout 300`. Nenhuma tarefa em segundo plano foi criada.
