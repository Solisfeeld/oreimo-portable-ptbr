# D1 CG201A: comparação antes da reconstrução (22/11)

Só diagnóstico. Nada foi reconstruído, as CG301A–CG312A não foram tocadas e as medidas são só leitura.

- Script: `scripts/cg201a_d1_comparacao.py`
- Medidas: `candidatas/_CG201A_D1/medidas_comparacao.json`
- Folhas: `folhas/CG201A_D1_comparacao_1_geral_e_faixas.png`, `_2_diferencas_e_texto.png`, `_3_glifos_8x.png`

## Uso no jogo (correção da auditoria)

**A CG201A é exibida.**

- O bloco 212 (posição 6 = índice 209 de `image_event` = CG201A) aparece no início de 7 cenas de abertura de rota: GIFG_0000A, HKYM_0000E, IYAN_0000E, JROC_0000E, KIFK_0000A, LAKA_0000 e MGIM_0000.
- Há 7 cópias da textura nas pastas dessas cenas, mais a global: 8 ocorrências.
- A primeira verificação só tinha olhado o bloco 213.

## O que existe

| | Origem | Conteúdo |
|---|---|---|
| CG201A JP (D1) | md5 de pixels 3ad9fafa | "Changing Perspective" / "Another Story if route", faixas verdes |
| CG201A EN (D1) | = JP | o EN não mexeu |
| CG201A PT atual | = JP na entrega de 01/11 e na candidata de 13/11 | **não há PT** |
| CG302A JP (D2) | md5 60af52a7 | o mesmo texto, faixas laranja |
| CG302A PT aprovada | `CG302A_pt_APROVADA_maiusculas_V1_21nov.png` (c216d5ce) | "Mudança de Perspectiva" / "História Alternativa" |

## Medidas D1 × D2 (JP)

| Aspecto | Resultado |
|---|---|
| Dimensões | 512×272 nos dois |
| Alfa | máscara idêntica: 8.064 px transparentes (coluna da direita), 0 px diferentes |
| Paleta | 255 cores em cada; paletas próprias |
| Fundo fora das faixas (logotipo-marca-d'água) | 502 px diferentes, no máximo 6 níveis: ruído de paleta P8; a arte é a mesma |
| Geometria das faixas | mesmas linhas (superior y 213–232, inferior 229–250). Bordas diagonais diferem 1–2 px (D1 sup termina em x 265/270 nas linhas 213/215, D2 em 267/271; D1 inf começa em x 313 na linha 249, D2 em 311), longe do texto |
| Estrutura e cor da faixa | mesma forma, borda superior clara, linha mais escura e antisserrilhado (diferença média de cobertura 0,012). Só a cor muda: verde no D1, laranja no D2. 92,5 % dos pixels seguem uma correspondência de cor única |
| Faixa superior | uniforme na horizontal (0 de variação por linha nos dois) |
| Texto inglês | **a mesma camada:** mesmos glifos e mesmas posições (deslocamento 0 em todas as palavras), correlação do branco 0,99 |
| Sombra | mesmo deslocamento (+1, +1) e mesma intensidade (s = 0,394 × 0,396 sup.; 0,386 × 0,379 inf.). O tom é o da própria faixa escurecida: verde-escuro no D1, marrom no D2 |
| Antisserrilhado | mesmos níveis intermediários; diferenças só de paleta |
| O que a CG302A aprovada mudou no D2 | 2.782 px, todos em x 88–472 e y 217–247; 0 px fora das faixas |

## Conclusão: reaproveitar × adaptar

**Pode ser reaproveitado diretamente da CG302A aprovada** (é a mesma fonte, no mesmo lugar, nos dois discos):

- as camadas de **cobertura do branco** dos glifos aprovados, com as edições já aprovadas:
  - o P de "Perspective" e o A de "Another" (maiúsculas autênticas);
  - ç, ó;
- o **espaçamento e o kerning** aprovados:
  - superior: e␣P vão visual 5, Pe 1, u-d −1, d-e +1;
  - inferior: a␣A 5, Al 1, i-a +1, n-a +1;
- a **capitalização** "Mudança de Perspectiva" / "História Alternativa";
- o **alinhamento:** superior pela direita, terminando em x 249; inferior pela esquerda, a partir de x 321;
- a **geometria da sombra** (+1, +1). A intensidade medida no D1 é a mesma do D2.

**Precisa ser feito sobre o original do D1** (não é recolorir a CG302A):

- o **fundo limpo das faixas** sob o texto inglês, reconstruído com os próprios pixels do D1:
  - faixa superior: perfil vertical exato por linha, porque a faixa é uniforme na horizontal;
  - faixa inferior: mesmo procedimento da família CG30x, com atenção ao início diagonal;
- a **cor B(y)** de cada linha e o **tom da sombra**, tirados do verde do D1;
- a **paleta P8** do próprio D1;
- todos os pixels fora da região do texto (logotipo, bordas diagonais, coluna transparente) **byte a byte do D1**;
- a conferência final:
  - lado a lado com a CG302A aprovada (mesma tipografia) e com a CG201A JP (mesma arte);
  - ciclo GIM 0 px;
  - alfa = JP.

## Proposta (aguarda a sua autorização)

1. Fundo limpo do D1, com folha de conferência a 4× e 8×.
2. Composição "Mudança de Perspectiva" / "História Alternativa" com as camadas e posições aprovadas da CG302A, cor e sombra do D1.
3. Candidata única para avaliação, sem nenhuma variante tipográfica nova. Se você quiser outra escolha visual, ela entra como variante.

A CG302A aprovada e as demais CG30x são só lidas.
