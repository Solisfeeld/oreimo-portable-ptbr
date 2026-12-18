# T-8 — Análise técnica da diagramação aprovada (16/12/2026, 00h20–00h50)

Para: Mike. Pedido: `../PROMPT_MIKE_16DEZ_G8_APROVACAO_ORN149_T8_DIAGRAMACAO.md`. **Diagramação aprovada visualmente pelo Mike em 16/12**
(folha `SIM_titulos_longos_D1_diagramacao_15dez.png`, md5 e9228f43…). O T-8 continua **pendente até a validação no PPSSPP**. Nada foi
aplicado: nenhum envpsp, EBOOT, fonte, manifesto ou ISO foi alterado. Esta análise é só estática (leitura dos dados); nada rodou no PPSSPP.

## 1. O que a diagramação aprovada exige do jogo
1. **Título em 2 linhas** (quebras naturais fixas da folha): uma quebra dentro da string da palavra-chave (token do envpsp: 2536, 2542,
   2578, 2593, 2670, 2728), com a 2ª linha 28,6 px abaixo (entrelinha da descrição × escala do título: 24 × 0,81/0,68).
2. **Descrição uma linha (24 px) abaixo**, com as mesmas quebras de hoje.
3. **Pontilhado:** é só desenho do simulador (`t8_…_layout_15dez.py` / `e4_simulacao_dicas.py`); não existe em nenhum dado do jogo, nada
   a fazer para ele não aparecer.
4. Tudo **só nas 6 páginas**, por texto, sem tocar no EBOOT, na fonte ou nas outras páginas.

## 2. O que os dados já mostram
| exigência | evidência estática | situação |
|---|---|---|
| descrição 24 px abaixo | `_` é quebra de linha nas descrições O.R.E. (FORMATOS §7). O **próprio JP** usa linhas vazias: D1 2720 = `…赤城の夢らしい。____※『はじめから』…` (3 linhas vazias seguidas; 7 linhas no total). | Viável **por texto**: um `_` no início da descrição de cada uma das 6 páginas. Falta confirmar no jogo que um `_` **no início** da string (o JP só tem no meio) também vira linha vazia e não é descartado. |
| título em 2 linhas | Nenhuma das 58 palavras-chave do D1 tem `_`, em JP, EN ou PT. Não há prova de que a rotina do título trate o `_`, nem de qual entrelinha ela usa. | **Não comprovado.** Só o jogo responde. |
| quebra só nas Dicas | A string do título é a **mesma** palavra-chave do envpsp. Ela pode ser desenhada em outro lugar: a escolha da palavra-chave no sistema O.R.E. (SELECT/USAR?, "← → escolhe", STATUS) e, sem confirmação, as barras de escolha `sg_3sentaku`/`sg_6sentaku` (FORMATOS §7, "a confirmar"). As falas 【…】 das cenas são cópias próprias no OBJ e não mudam. | **Risco:** se a string aparecer em outra tela, o `_` quebra lá também. Precisa ser visto no jogo. |
| rodapé (2542) | Descrição com 6 linhas + 1 vazia = 7 linhas, o máximo usado pelo JP (2720). Na simulação, a última tinta fica em y 241 e o rodapé começa em y 244. | Viável se o jogo desenhar a 7ª linha como na simulação; conferir na captura. |
| ícone | Na simulação, 0 px de texto dentro da área x 296–440, y 40–170 nas 6 páginas. | Conferir na captura do jogo (mesma máscara de tinta). |

## 3. Verificação proposta (sem ISO) — **AUTORIZADA pelo Mike em 16/12, ≈00h30** (`../PROMPT_MIKE_16DEZ_T8_AUTORIZACAO_TESTE_MEMORIA.md`), para depois do horário permitido e só com a autorização de retomada; inclui todas as telas que reutilizam as palavras-chave e a restauração de tudo no fim
No PPSSPP isolado, com a **ISO do D1 entregue só para leitura** e o cartão isolado (save com a Lista O.R.E. completa, ex.
`build/checkpoints/D1_ROTAS_11dez_album_completo`; **conferir antes** que as 6 páginas existem nele):
1. abrir a Lista O.R.E. e **gravar na RAM** as strings modificadas das 6 páginas (título com `_` nas quebras aprovadas; descrição com `_`
   no início). É o mesmo método já usado para a largura do Histórico (FORMATOS §6b, token 4017). Nada é gravado em disco nem no cartão;
2. capturar as 6 páginas em software 1× e OpenGL 2×; medir a tinta na área do ícone e no rodapé com a máscara do simulador; comparar com a
   folha aprovada (posição da 2ª linha do título e da descrição);
3. abrir a escolha de palavra-chave (SELECT/USAR?) e uma escolha com barras, para ver se a mesma string aparece com a quebra;
4. conferir o cartão depois da sessão (sha256) e restaurá-lo se houver autossalvamento.
Requisitos: um PPSSPP por vez; fora da janela 00h45–07h00. Se a string não puder ser gravada com segurança na RAM, a alternativa é uma ISO
de inspeção, que **só com a sua autorização** (hoje: nenhuma ISO).

## 4. Se aparecer limitação
Nenhuma alternativa é proposta antes do resultado. Se o título não aceitar `_`, ou se a quebra aparecer em outra tela, eu informo a
limitação com as capturas, antes de qualquer outra solução, como você pediu. Mudança global no EBOOT, na fonte ou no layout das outras
páginas está fora de questão.

## 5. Observação sobre o disco
As 6 páginas são do **D1**. Aplicar exige mexer no envpsp do D1 e fazer um novo build do D1, o que só acontece com a sua autorização
(como o G-3 e o G-5 do D1).

## 6. Resultado do teste no PPSSPP (16/12, 15h06–16h46) — detalhes em `teste_memoria_16dez/LEIA-ME.md`
- Descrição com `_` no início: **funciona** (linha vazia, 24 px abaixo, quebras da folha respeitadas; 0 px na área do ícone; rodapé 0).
- Título em 2 linhas: **não suportado** (`_`, U+FF3F e U+000A testados; a rotina do título desenha uma linha só).
- A mesma string aparece com o `_` visível na Lista O.R.E. e na barra de seleção antes do USAR? (confirmado nas duas).
- A página "2536" da folha é a página 3 do No. 06; o título real é 2534. O No. 22 não invade a área na entrega (x≈288–292).
