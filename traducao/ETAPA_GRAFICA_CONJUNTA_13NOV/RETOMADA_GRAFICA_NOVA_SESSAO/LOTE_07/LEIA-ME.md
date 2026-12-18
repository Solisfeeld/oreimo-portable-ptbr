# Lote 7 — ajustes do lote 6 e resultados de missão do Disco 2

Propostas em cópia isolada. Nada integrado, nenhuma ISO oficial alterada, nenhuma imagem aprovada.

## `bd_smenu.gim` do Disco 1 — candidata principal

| Arquivo | O que mostra |
|---|---|
| `A4_bd_smenu_D1_candidata_principal.png` | JP, PT atual e a candidata principal (proposta 1), a 4× |

A proposta 1 reúne o que você pediu: Mincho com maiúsculas de 18 px, "???" do JP pixel a pixel, os 4 pixels de Ayase
removidos e as faixas na mesma ordem e posição. As cores dos oito nomes são idênticas às do JP do Disco 1, inclusive
Ayase (245,51,60); por isso o Disco 1 não precisou de ajuste de cor. As alternativas anteriores estão preservadas.

## `bd_smenu.gim` do Disco 2 — opção B (v3B)

| Arquivo | O que mostra |
|---|---|
| `A1_bd_smenu_D2_v1B_x_v3B.png` | JP, B anterior (v1B) e B corrigido (v3B), sobre cinza e sobre branco |
| `A2_bd_smenu_D2_Ayase_cor.png` | Faixa de Ayase a 10× (JP, anterior, corrigido) e amostras de cor |
| `A3_bd_smenu_D2_cores_dos_nomes.png` | Cor de cada um dos sete nomes: JP, anterior, corrigido |

- **Pontos rosa:** a maior parte vinha da minha simulação do lote 6, não da textura. A área branca do fundo `bd_sbg`
  é transparente (alfa 0), e os pixels quase transparentes do brilho apareceram ali com a cor cheia. A mesma coisa
  acontecia na coluna JP. Na textura havia, sim, 113 pixels rosa fracos (alfa ≤ 24) longe dos nomes, restos do brilho
  dos kanji; esses foram removidos. Arabescos, asas e brilho dos nomes não perderam nenhum pixel.
- **Cor de Ayase:** estava rosada (246,103,111) em vez do vermelho do JP (245,51,60). A cor tinha sido tirada pela
  média das letras japonesas, incluindo as bordas suavizadas, que clareiam a média; nos traços finos de あやせ o
  efeito foi maior. Agora cada nome usa a cor dominante do miolo das letras JP.
- **Outros nomes:** o mesmo desvio, menor, existia em Kirino, Kuroneko, Saori, Manami e Sena, e foi corrigido do
  mesmo jeito; Kanako já estava certa (prévia A3).
- **"???":** idêntico ao JP.

## "ESCOLHA" no PPSSPP

| Arquivo | O que mostra |
|---|---|
| `C1_ESCOLHA_PPSSPP_v1_x_v2.png` | Capturas reais: antes, v1 e v2, a 1× e com ampliação inteira de 8× |

- **Correção do lote 6:** o jogo não suaviza o ícone. Comparada à textura, a captura é idêntica pixel a pixel (erro
  médio 0) e o ícone é desenhado em 1:1. O "borrado" que relatei veio da ampliação de 1,5× que usei na prévia, que
  repete pixels de forma irregular.
- **Problema real:** legibilidade no tamanho nativo. São 7 letras de 3 px de largura e 6 de altura, e O, H e A quase
  não se distinguem.
- **v2:** letras de 7 linhas, com O, H e A de 4 px de largura. O rótulo fica com 30 px, 1 px a mais de cada lado na
  plaquinha, e cabe na célula. Contorno próprio e sombra seguem o JP. O texto não mudou.
- **v2 no PPSSPP (execução `L6b_icones_v2`, Disco 2, `_GSEN_0025A`):** tela capturada nas três situações; a
  captura confere com a textura. Em C1, compare a 1× (tamanho real) as três colunas. É validação técnica minha, não
  aprovação visual. O Disco 1 usa o mesmo desenho (cores do seu JP) e não foi testado no PPSSPP.
- **"USAR?"** continua da v1: contorno, sombra e cores conferidos iguais aos do JP de cada disco.
- **"USOU!!"** está preservado (sua edição de 25/10).

## "Missão Cumprida!" e "Missão Fracassada!" do Disco 2 — v2 (tipografia de "Success!"/"Failure!")

| Arquivo | O que mostra |
|---|---|
| `B1_bd_mclear_JP_anterior_proposto.png`, `B1_bd_mlost_…` | JP, PT anterior e a proposta nova (3×, fundo escuro) |
| `B2_bd_mclear_zoom_letras_e_brilho.png`, `B2_bd_mlost_…` | "Success!"/"Failure!" do JP ao lado do PT, mesmo recorte, a 6× |
| `B3_bd_mclear_480x272_simulacao.png`, `B3_bd_mlost_…` | Tela inteira em 480×272 (1×): JP, anterior e proposta |

- **Direção seguida:** a referência tipográfica é a linha inglesa do próprio JP. As duas propostas anteriores
  (pincel inclinado e arredondada) foram descartadas e não aparecem mais; os arquivos estão em `_descartadas/`.
- **A fonte do JP:** "Success!"/"Failure!" é uma sans-serif ultrapesada, com miolos pequenos e ponto de exclamação
  em gota. O desenho é muito próximo da Gill Sans Ultra Bold, uma fonte comercial que não existe no sistema nem tem
  licença livre. Por isso medi 13 fontes pesadas livres. Cada uma escreveu "Success!" e "Failure!" na mesma altura de
  maiúscula do JP, e comparei a sobreposição com as letras originais (IoU, de 0 a 1), a largura e a quantidade de tinta.
  Seguem as medidas que ficaram registradas; nenhuma das outras fontes testadas passou da Bowlby One:

  | Fonte (OFL) | IoU médio | "Success!": largura (JP 175 px) / tinta | "Failure!": largura (JP 159 px) / tinta |
  |---|---|---|---|
  | **Bowlby One** | **0,53** | 184 px / 0,98× | 141 px / 0,87× |
  | Chango | 0,44 | 189 px / 0,91× | 168 px / 0,89× |
  | Titan One | 0,44 | 147 px / 0,75× | 119 px / 0,66× |
  | Coiny | 0,43 | 166 px / 0,74× | 134 px / 0,68× |
  | Rammetto One | 0,42 | 156 px / 0,80× | 127 px / 0,68× |
  | M+ Rounded 1c Black | 0,38 | 148 px / 0,63× | 127 px / 0,60× |
  | Anton | 0,31 | 107 px / 0,57× | 78 px / 0,46× |
  | Knewave | 0,29 | 114 px / 0,44× | 96 px / 0,43× |

  A Bowlby One ficou bem à frente: mesmo peso (tinta quase igual), miolos fechados e terminais retos como no JP.
  A diferença que sobra está no "!" (barra reta em vez de gota) e no "a" de dois andares. Licença OFL; arquivo e
  licença em `fontes_experimentais/`.
- **Texto e composição:** "Missão" em cima e "Cumprida!"/"Fracassada!" embaixo, as duas linhas na mesma fonte,
  com maiúsculas de 23 px, sem inclinação (o "Success!" do JP é reto), alinhadas à esquerda em x = 11 como o JP.
  Nada foi espremido nem distorcido. "Fracassada!" vai até x = 243 de 256 e o brilho cabe inteiro na textura.
- **Efeitos:** letras brancas. O brilho usa o alfa por distância medido em volta da linha inglesa do JP, a cor rosa
  (mclear) ou azul (mlost) e o degradê horizontal do JP, mais forte à esquerda. Apliquei um ajuste de 0,5 px para o
  perfil coincidir com o do JP. Alfa junto da letra: 226/181/143/101 (JP 223/172/137/100). As cores foram levadas à
  paleta do JP (P8, 256 cores), com codificação sem perda conferida.
- **B3 é simulação:** a posição real na tela é desconhecida, porque o minijogo está fora do alcance dos roteiros.
  Centralizei o recurso sobre o fundo do minijogo (`bd_gbg`). **Não testado no PPSSPP.**
