# T-8 — Teste temporário em memória no PPSSPP (16/12/2026, 15h06–16h46)

Para: Mike. Pedidos: `AG/PROMPT_MIKE_16DEZ_T8_AUTORIZACAO_TESTE_MEMORIA.md` e `AG/PROMPT_MIKE_16DEZ_T8_RETOMADA_TESTE_MEMORIA.md`.
**T-8 continua PENDENTE.** Nada foi alterado de forma permanente:
- EBOOT, arquivos do jogo, fontes, manifesto e ISOs: intactos. A ISO entregue do D1 foi só lida (md5 1ea0b2ba… antes e depois).
- Cartão isolado: igual ao backup depois de cada sessão (sha256 de todos os arquivos).
- Configuração isolada: devolvida a software 1×.
- Memória: restaurada byte a byte nas 5 sessões. Os registros estão em `t8_memoria_original_RESTAURADO.json` de cada sessão; a
  conferência dá 0 diferente em todas, e as páginas restauradas são idênticas às originais (0 px).

## 1. Resultado em uma frase
A **descrição** reproduz a diagramação aprovada; o **título em duas linhas não é possível pelo texto**. A rotina do título não quebra
linha com nenhum código, e a mesma string aparece na Lista O.R.E. e na barra de seleção antes do USAR?, onde o `_` fica visível.

## 2. O que foi feito (as 5 etapas registradas)
1. **Save:** o save existente do cartão isolado (espaço 1, partida "if · A Kirino malvada") dá acesso às páginas do No. 06, 08, 18,
   22, 46 e 64 pela Lista O.R.E. (L). Backup do cartão antes de tudo: `build/checkpoints/T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`.
2. **ISO:** `entrega/Oreimo_Disco1_PTBR.iso`, só leitura.
3. **Memória:** script `AG/scripts/t8_teste_memoria_16dez.py`.
   - Como o jogo guarda os textos: cada texto do envpsp é uma string UTF-16 apontada por um objeto de 3 ponteiros (início, fim,
     capacidade). A palavra-chave tem uma cópia-mestre e cópias montadas para a lista.
   - Títulos: um espaço trocado por `_` (mesmo tamanho), no próprio lugar.
   - Descrições: o texto da folha aprovada com `_` no início. Quando não cabia, foi gravado no espaço de uma descrição de outra
     entrada que não é aberta no teste (2533, 2613, 2717, 2623), e só os ponteiros mudaram.
   - O script guarda os bytes originais antes de escrever e restaura conferindo byte a byte.
4. **Capturas:** cada página em software 1× (capturas da API) e em OpenGL 2× (quadros do vídeo). Medidas com a máscara de tinta
   "com texto − sem texto" na mesma tela (sessão 4).
5. **Outras telas:**
   - Lista O.R.E.: nas mesmas capturas.
   - Barra da seleção antes do USAR?: partida normal desde o Novo jogo até a janela de Record do `BKIR_0058A` (bloco 82). Para poder
     repetir sem rejogar, o jogo foi salvo antes, no espaço 6 do cartão isolado (bloco 81); esse estado ficou guardado em
     `build/checkpoints/T8_16dez_slot6_BKIR0058A_bloco81`, e o cartão foi restaurado do backup.
   - Nessa partida, a janela só oferece o O.R.E. 21 ("Tratar como estranho"); o No. 22 não foi obtido. Por isso a barra foi testada
     com a palavra-chave que ela exibe, trocando o 1º espaço por `_` (sonda do mecanismo, também restaurada).

Sessões em `testes/visuais/T8_16dez/`: s01 (páginas sw1x), s02 e s03 (janela de Record), s04 (repetição + máscaras), s05 (OpenGL 2×).
Na s02, a tecla R avançou a fala e fechou a janela sem usar o Record; a s03 repetiu o percurso com o save antes da janela.
As capturas `NAO_ALVO_lista_da_partida_*` da s03 são de outras páginas e não entram nas medidas: na partida nova a Lista O.R.E. tem só
o que essa partida obteve.

## 3. Resultados

### 3.1 Título em duas linhas — NÃO suportado (limitação técnica)
| código gravado no lugar do espaço | página das Dicas | Lista O.R.E. |
|---|---|---|
| `_` (U+005F, o que quebra a descrição) | desenha "_" e fica em 1 linha | desenha "_" |
| `＿` (U+FF3F, a quebra das falas) | desenha um sublinhado largo, 1 linha | idem |
| quebra real (U+000A) | ignorada: "chancede", 1 linha | idem |

- Mesmo resultado em software 1× e em OpenGL 2×.
- A rotina que desenha o título (e a linha da lista) só desenha uma linha. A rotina da descrição é outra e quebra no `_`.
- **Efeitos colaterais:**
  - a Lista O.R.E. mostra "No. 08 Quanto mais chance_de vencer, melhor";
  - a barra antes do USAR? mostra "Tratar_como estranho".
  - A palavra-chave é uma string só, usada nas três telas.

### 3.2 Descrição uma linha abaixo — SUPORTADO
- O `_` no início vira uma linha vazia: o texto desce exatamente 24 px.
- As quebras da folha aprovada são respeitadas.
- No jogo, as linhas começam em y 105, 129, 153, 177, 201 e 225; na simulação, em 104, 128, 152… O fim de cada linha difere poucos
  px (`linhas_descricao_jogo_x_simulacao.json`).

### 3.3 Medidas (máscara de tinta real, software 1×; área do ícone = x 296–440, y 40–170, a mesma da simulação; rodapé = y ≥ 244)
| página | descrição na área do ícone | título na área do ícone (em 1 linha, com o "_") | rodapé | última linha de tinta (y) |
|---|---|---|---|---|
| No. 08 (2542) | 0 | 269 px | 0 | 237 (simulação 241) |
| No. 18 (2578) | 0 | 593 px | 0 | 188 |
| No. 22 (2593) | 0 | 0 (vai até x 292) | 0 | 213 |
| No. 46 (2670) | 0 | 200 px | 0 | 213 |
| No. 64 (2728) | 0 | 598 px | 0 | 213 |

- **Página 2542 e rodapé:** a última tinta fica em y 237, 7 px acima do rodapé (na simulação, 3 px). Nada encosta.
- O pontilhado é só guia das folhas; não existe no jogo.

### 3.4 Achados sobre a própria folha aprovada
- **"2536" não é um título.** No jogo, a página da folha "2536 + descrição 2538" é a página 3 de 3 do No. 06.
  - O título de todas as páginas de uma entrada é a palavra-chave. Nesse caso é "Cachoeira casamenteira do Kiyomizu-dera" (2534),
    que na entrega vai até x≈339 (passa da borda x 296).
  - "Um dos lugares aonde Manami quer ir na viagem escolar." (2536) é a descrição da página 1.
  - A folha de 06/12 escolheu o "título" por uma regra automática (o token anterior sem quebra), que errou nas entradas com várias
    páginas. A folha de 15/12 herdou isso.
- **No. 22 (2593) na entrega não invade a área:** o título vai até x≈288 (amarelo) / 292 (com contorno). A medida estimada de 06/12
  ("até x≈296") era da simulação.
- **Títulos na entrega** (fim do amarelo):
  - acima de x 296: No. 06 x 339, No. 08 x 320, No. 18 x 360, No. 46 x 313, No. 64 x 358;
  - abaixo: No. 22 x 288.
- A regra automática pode ter deixado passar outros títulos reais longos nas entradas com várias páginas. Isso não foi levantado
  (seria uma análise nova, não pedida).

## 4. Limitação (registrada antes de qualquer outra proposta, como pedido)
- A diagramação aprovada não pode ser reproduzida só com texto: o título não quebra linha no jogo.
- Para ter 2 linhas, seria preciso mudar a rotina do título no EBOOT. Isso:
  - afetaria todas as páginas e também a Lista O.R.E. e a barra de seleção, que usam a mesma string;
  - está fora do que foi autorizado ("não altere globalmente o EBOOT").
- **Nenhuma alternativa foi proposta nem aplicada.**
- A parte da descrição (`_` inicial + quebras da folha) funciona e não toca em mais nada.

## 5. Arquivos
- `FOLHA_T8_paginas_entrega_memoria_simulacao_sw1x.png`: por página, entrega | memória | memória + guias | tinta real | simulação aprovada.
- `FOLHA_T8_efeitos_colaterais_lista_titulo_barra_sw1x.png`: lista, os 3 códigos no título e a barra antes do USAR? (×2, sem suavização).
  O marcador "NOVO"/"+" da lista muda porque a página já tinha sido aberta na mesma sessão.
- `gl2x/FOLHA_T8_paginas_entrega_memoria_gl2x.png` + os 10 quadros PNG + `quadros_gl2x.json`.
  - Vídeo: `build/ppsspp/config/ppsspp/PSP/VIDEO/NPJH50568_2026-12-16_16-36-38.avi`.
  - O áudio gravado junto (WAV, sem uso no teste) foi apagado.
- `medidas_teste_memoria.json`, `linhas_descricao_jogo_x_simulacao.json`, `geracao.log`.
- Scripts:
  - `AG/scripts/t8_teste_memoria_16dez.py` (aplicar / sonda / vazio / restaurar / conferir);
  - `AG/scripts/t8_folha_teste_memoria_16dez.py`;
  - `AG/scripts/t8_quadros_gl2x_16dez.py`.
