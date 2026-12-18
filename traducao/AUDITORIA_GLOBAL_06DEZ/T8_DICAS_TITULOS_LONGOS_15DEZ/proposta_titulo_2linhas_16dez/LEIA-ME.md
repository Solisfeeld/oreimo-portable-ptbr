# T-8: nova proposta, título em 2 linhas a 0,82 (16/12/2026, noite)

* **Pedido:** `AG/PROMPT_MIKE_16DEZ_T8_NOVA_PROPOSTA_TITULO_2_LINHAS.md`. A alternativa C não foi aprovada.
* **Só simulação visual e análise técnica.** Nada alterado: EBOOT, fontes, arquivos oficiais, manifesto e ISOs intactos. Sem PPSSPP e sem ISO.
* **O T-8 continua PENDENTE.**
* Script: `AG/scripts/t8_proposta_titulo_2linhas_16dez.py SAIDA` (só lê). Medidas em `medidas_proposta_2linhas.json`.

## 1. Layout proposto

| Item | Proposta |
|---|---|
| Título | Sempre a **0,82**. Os 5 longos vão em 2 linhas, com **28 px** entre as linhas (24 × 0,82 / 0,7, a entrelinha da descrição na proporção da escala). Os outros títulos continuam em 1 linha. |
| Descrição | Sempre a **0,7**, com 24 px entre as linhas. Começa **28 px abaixo** só quando o título tem 2 linhas. O espaço entre a última linha do título e a primeira da descrição fica **igual ao do layout original do jogo (uma linha em branco)**. Páginas com título de 1 linha não mudam de posição. |
| Quebras da descrição | Naturais, pela regra do projeto: cada linha leva o maior trecho que couber, evitando só preposição ou artigo no fim e expressão partida. Recalculadas para a nova área: as linhas 1–3 ficam ao lado do ícone (limite de 360 u, o mesmo da AG06, validado no jogo) e as linhas 4–6 ficam abaixo dele. O parágrafo com linha em branco do No. 64 (antes do ※) foi preservado. |
| Texto | **Idêntico ao vigente**, palavra por palavra (o script confere). Só mudam as quebras. |
| Ícone, selo, rodapé e fundo | Reais, das capturas da entrega. Posição (296, 40), 128×128, acabamento original. |

**Quebras dos títulos**
* No. 08, 18, 46 e 64: as mesmas da diagramação aprovada em 16/12.
* **No. 06: quebra nova, para a sua conferência.** Fica "Cachoeira casamenteira / do Kiyomizu-dera". A quebra gulosa deixaria a preposição "do" no fim da 1ª linha. A folha de 15/12 não tinha esse título por causa do erro "2536".

**O título aparece em todas as páginas da entrada.** Por isso a proposta vale para as 9 páginas das 5 entradas:
* No. 06: págs. 1–3;
* No. 08: págs. 1–2;
* No. 18: págs. 1–2;
* No. 46;
* No. 64.

## 2. Verificações (as 9 páginas)

* **Área do ícone (de x 292 até a borda do ícone, y 40–167):** 0 px de título e 0 px de descrição em todas as páginas. O critério é estrito: qualquer tinta conta.
* **Rodapé (y ≥ 244):** 0 px em todas.
  - A maior extensão é a das págs. No. 08/1 e No. 64 (6 linhas), com a última tinta em y 242.
  - O simulador foi alinhado às linhas reais medidas no teste em memória (y 105–117, 129–141 … 225–237); a 6ª linha da proposta corresponde a y 229–241 no jogo.
  - Com qualquer alfa, sobram 4 e 7 px de borda suavizada nessas duas páginas.
* **Títulos:** a 2ª linha termina em y 85–88, e a descrição começa em y 109.
* **Correção da simulação anterior:** a descrição simulada ficava 2 px abaixo do jogo. Isso foi corrigido nesta folha.

## 3. Folhas

* `FOLHA_T8_proposta_2linhas_JP_EN_PT_vigente_proposta_1x.png`: resolução nativa.
  - Colunas: JP original (simulação), EN original (simulação, fonte do patch EN), PT-BR vigente (**captura real**) e nova proposta (simulação).
* `FOLHA_T8_proposta_2linhas_2x_No06/08/18/46/64.png`: as mesmas 4 colunas ampliadas 2×, sem suavização (vizinho mais próximo).
* `FOLHA_T8_proposta_2linhas_demais_paginas_1x.png`: as outras 4 páginas das mesmas entradas, vigente × proposta.
  - As págs. 2 dos No. 08 e 18 não têm captura do vigente.
* JP e EN são simulações sobre o fundo real, porque não há captura do D1 JP/EN dessas páginas. O título simulado foi validado nas capturas reais a 0,82 (`../simulacao_alternativa_C_16dez/FOLHA_T8_validacao_simulador_titulo_2x.png`).

## 4. Análise técnica: título em 2 linhas só na página de Dicas

**Fatos já comprovados** (teste em memória de 16/12 e investigação de 16/12; nada foi repetido):
1. A palavra-chave é **uma única string**, usada na página de Dicas, na Lista O.R.E. e na barra da janela de Record.
2. A rotina do título (e a da linha da lista) desenha uma linha só. A rotina da descrição é outra e quebra no `_`.
3. O **U+000A** (a quebra `\n`) é **ignorado, com largura zero**, no título e na Lista O.R.E. Na barra do Record ele não foi testado; lá só foi testado o `_`.
4. As posições e escalas da página de Dicas vêm do `envpsp`, como valores únicos da tela (título 55, 42, 0,82; descrição 56, 80, 0,7, 24).

**Viabilidade**
* Só mudar o texto não basta: hoje nenhuma rotina do título quebra a linha.
* **Um patch localizado é viável em princípio**, porque o fato 3 permite um separador invisível nas outras telas:
  1. **Texto (`envpsp`):** inserir U+000A depois do espaço, no ponto da quebra (por exemplo, "Quanto mais chance␠\nde vencer, melhor").
     - Na Lista O.R.E. o U+000A não aparece e o espaço fica: o texto sai como hoje.
     - Na barra do Record o comportamento deve ser o mesmo, mas **isso precisa ser confirmado**.
  2. **EBOOT, só na rotina que monta a página de Dicas:**
     - trocar a chamada que desenha o título por um pequeno trecho novo, que divide a string no U+000A e desenha cada linha com a rotina atual de 1 linha, na mesma escala 0,82 e com 28 px entre as linhas;
     - somar 28 px × (linhas do título − 1) ao y da descrição.
     - O trecho novo precisa de espaço livre no EBOOT (o `eboot_pt.py` já aplica patches desse tipo: fonte, larguras).
  3. **Efeito no resto:**
     - as rotinas da Lista O.R.E., da barra do Record e das outras telas não seriam tocadas;
     - os outros 59 títulos do D1 não têm U+000A e ficam idênticos;
     - o D2 não precisa do patch (nenhum título longo).
* **Variante mais leve:** título com 24 px entre as linhas (entrelinha mais apertada, cerca de 9 px de vão entre as linhas do título) e a descrição deslocada pelo `_` inicial, que já foi validado no jogo. Assim o EBOOT só mudaria no desenho do título. Ela não foi simulada; a proposta simulada usa 28 px.

**O que falta para confirmar** (cada passo depende da sua autorização):
* (a) Localizar no EBOOT a rotina da página de Dicas: a chamada do título e o y da descrição.
  - A análise estática desta noite não basta para isso. O EBOOT é C++, e uma pista testada foi descartada: o valor gravado repetidamente em 0x0027E820 é o estado de tratamento de exceções, não o caractere de quebra.
  - O caminho mais seguro é um ponto de parada de leitura no PPSSPP, na string do título, com a página de Dicas aberta.
* (b) Teste em memória do U+000A na barra do Record e em qualquer outra tela que mostre a palavra-chave.
* (c) Patch numa ISO de teste e conferência no PPSSPP:
  - as 9 páginas;
  - a Lista O.R.E. e a barra do Record;
  - uma amostra das outras páginas;
  - regressões.

**Risco:** médio. São alterações de código no EBOOT em 2 pontos, mais um trecho novo, só no D1. O texto das outras telas não muda, desde que (b) confirme o comportamento na barra do Record.
