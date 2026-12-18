# T-8: investigação técnica limitada dos 5 títulos longos do D1 (16/12/2026, noite)

* **Pedido:** `AG/PROMPT_MIKE_16DEZ_T8_INVESTIGACAO_TITULOS_LOCALIZADA.md`.
* **Investigação só estática.** Nenhuma alteração: nada no PPSSPP, nenhum envpsp, EBOOT, fonte, título ou ISO.
* **Medidas reais:** `revisao_diagnostico_16dez/LEIA-ME.md` §3.
* **Descrições:** o deslocamento de 24 px validado está preservado e não é afetado por nada abaixo.
* **O T-8 continua PENDENTE.**

## 1. Onde o jogo define o layout da página de Dicas

O layout fica no **`envpsp.dat`, que é dado e não o EBOOT**, e é idêntico no D1 (tokens 2799–2813) e no D2 (tokens 2854–2868):

| Elemento | Tokens D1 | Valor |
|---|---|---|
| ícone: x, y, largura, altura | 2799–2802 | 296, 40, 128, 128 |
| título: x, y, **escala** | 2803–2805 | 55, 42, **0,82** |
| descrição: x, y, escala, entrelinha | 2808–2813 | 56, 80, 0,7, 24 |

* A escala 0,82 é exatamente a que o ajuste da revisão anterior tinha encontrado nas capturas reais. Isso confirma a métrica usada na tabela.
* **Os parâmetros são únicos para a tela inteira**: valem para os 64 títulos do D1. Não existe parâmetro por entrada.

## 2. Existe ajuste individual por título sem EBOOT, sem fonte e sem encurtar?

**Não foi encontrado nenhum mecanismo localizado e seguro.**

| Possibilidade | Resultado |
|---|---|
| Comando de escala `｛N：texto｝` das falas, usado dentro do título | Nenhuma string do `envpsp` (JP e EN, D1 e D2) usa esse comando. No EBOOT decifrado não há nenhuma comparação com ｛ ou ： em UTF-16 (0xFF5B/0xFF1A) ou Shift-JIS. O comando é do motor de cenas, não do texto do `envpsp`. Mesmo que a página aceitasse o comando, a mesma string aparece na Lista O.R.E. e na barra da janela de Record. O teste de 16/12 mostrou que essas telas desenham os códigos literalmente (o `_`), então o comando apareceria escrito lá. |
| Espaços mais estreitos (diminuir o espaçamento) | Insuficiente mesmo no limite teórico de espaço com largura zero, o que também destruiria a leitura. O ganho máximo é 9 px no No. 06, 16 no 08, 19 no 18, 19 no 46 e 25 no 64, contra excedentes de 49, 30, 71, 23 e 67 px. |
| Título em 2 linhas | Não suportado (teste em memória de 16/12). |
| Escala 0,82 do título (token 2805) | Muda o tamanho, mas é **global**: altera os 64 títulos, não só os 5 (ver alternativa A). |

## 3. Alternativas disponíveis (nenhuma executada)

Escala necessária para cada título caber até x 292, a partir das medidas reais:

| No. | Excedente | Escala necessária | Tamanho relativo |
|---|---|---|---|
| 06 | 49 px | 0,679 | 83 % |
| 08 | 30 px | 0,728 | 89 % |
| 18 | 71 px | 0,630 | 77 % |
| 46 | 23 px | 0,747 | 91 % |
| 64 | 67 px | 0,639 | 78 % |

**A. Reduzir a escala global do título (token 2805, só dado)**
* Para nenhum título encostar no ícone, todos os 64 títulos do D1 cairiam de 0,82 para cerca de 0,63, ou seja, 23 % menores e menores que a própria descrição (0,7).
* Não é individual e muda a estética de todas as páginas.
* Há um precedente de risco: no Histórico, escalas diferentes da original fizeram o PPSSPP ficar muito lento (FORMATOS §6b). Precisaria de teste.

**B. Mudar a posição do ícone (tokens 2799–2800, só dado, global)**
* Para a direita: a folga até a seta da página é de cerca de 30 px, o que não basta para os excedentes de 49 a 71 px.
* Para baixo, até liberar a linha do título (y ≥ 60): o ícone passaria a cobrir mais uma linha da descrição. Isso obrigaria a refazer a diagramação já validada das descrições, o que conflita com o pedido de preservá-la.
* As duas opções mudam a composição original de todas as páginas.

**C. EBOOT: escala automática só para o título que não cabe** (exige autorização para alterar o EBOOT)
* Na rotina que desenha o título da página de Dicas, se a largura passar de 237 px, a escala seria reduzida só para aquela string: escala = 0,82 × 237 / largura.
* Os outros 59 títulos e as outras telas ficariam como estão.
* Os 5 títulos ficariam entre 77 % e 91 % do tamanho atual, sem distorção horizontal. Nos No. 18 e 64 (77–78 %) o tamanho fica perto do limite de "encolher demais" da regra das imagens; avaliar na simulação.
* A Lista O.R.E. e a barra do Record não mudam.
* É a única opção encontrada que é de fato localizada, mas exige mudar o EBOOT: análise da rotina, patch e testes no PPSSPP.

**D. EBOOT: título em 2 linhas só na página de Dicas** (exige autorização para alterar o EBOOT)
* Faria a rotina do título quebrar em `_`, como a da descrição. A diagramação em 2 linhas já foi aprovada visualmente.
* O `_` continuaria aparecendo na Lista O.R.E. e na barra do Record, a menos que essas rotinas também fossem alteradas, ou que a página de Dicas recebesse uma string própria. É mais trabalho e mais risco que a C.

**E. Redação mais curta** (decisão editorial; vetada por enquanto)
* Fica registrada só como alternativa.

## 4. Resumo

* Com as restrições atuais (sem EBOOT, sem fonte, sem encurtar), **não há solução localizada**.
* A única solução localizada que preserva os textos completos é a **C**, que depende da sua autorização para alterar o EBOOT.
* As alternativas só de dado (A e B) são globais e mudam a estética de todas as páginas.
