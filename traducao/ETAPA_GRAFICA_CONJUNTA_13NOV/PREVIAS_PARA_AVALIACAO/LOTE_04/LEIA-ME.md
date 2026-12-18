# Lote 4 — decisões do lote 3 aplicadas e primeiro levantamento das interfaces

Propostas em cópia isolada. Nada integrado, nenhuma ISO oficial alterada, nenhuma imagem aprovada.
Este lote fecha os Grupos A e B, entrega a primeira correção do Grupo F e traz o diagnóstico dos Grupos C, D, E e G,
que ainda **não** foram corrigidos.

## Grupo A — carimbos dourados (v11)

| Arquivo | O que mostra |
|---|---|
| `A1_carimbos_dourados_v11_P3_Medium.png` | Os 7: JP, PT anterior e v11 |
| `A2_contorno_e_sombra_zoom_JP_x_PT.png` | Contorno e sombra em zoom 10×: JP, PT anterior, v10 e v11, com o perfil medido |
| `A3_Medium_x_Bold_480x272_simulacao.png` | Medium × Bold a 1× sobre uma captura real (simulação, não é captura do jogo) |
| `A4_ponta_P3_nos_4_carimbos_de_explosao.png` | A ponta na opção P3 nos 4 carimbos de explosão |

- **P3** como candidata principal: nome 3 px abaixo; em "Nem pensar!!" a frase desce 5 px. A ponta aparece nos quatro
  e o nome não encosta na frase. P1 e P2 ficam só como referência (v10).
- **Medium**, frases em 31 e "Kyousuke" em 26, sem exceções e sem escalas por frase.
- **Sombra refinada.** Opacidade do marrom a 3, 4 e 5 px da letra, no lado direito:

  | | 3 px | 4 px | 5 px |
  |---|---|---|---|
  | JP | 1,00 | 0,35 | 0,01 |
  | v10 (lote 3) | 0,83 | 0,47 | 0,14 |
  | v11 | 0,92 | 0,42 | 0,07 |

  Ainda não é idêntico: a 3 px a v11 fica um pouco abaixo do JP.
- **Medium × Bold em 480×272:** Medium continua legível a 1× nos sete; os traços são mais finos que no Bold, sem perda
  de leitura. Não voltei ao Bold.
- Não testado no PPSSPP: nenhuma cena conhecida exibe estes carimbos.

## Grupo B — balões brancos de réplica

| Arquivo | O que mostra |
|---|---|
| `B1_baloes_D2_PPSSPP_anel_e_miolo.png` | Capturas reais do Disco 2: candidata F14 × anel laranja × anel + miolo |
| `B2_baloes_D1_PPSSPP_miolo.png` | Capturas reais do Disco 1: antes × miolo com degradê contínuo |

- **Anel laranja:** mantido nos 61 balões do Disco 2.
- **Miolo com degradê contínuo:** preparado nos 323 balões dos dois discos. No jogo o balão aparece pequeno e a
  diferença é sutil; a comparação ampliada está na prévia `C1` do lote 3.
- **"Era só vir como Bajeena":** interpretação confirmada (as referências em inglês e espanhol também dizem "como
  Bajeena"). Balão em `RECURSOS_CORRIGIDOS/imagens/baloes_texto_proposto/`; fala @100 em
  `PROPOSTAS_TEXTO/_DSAO_0003T.txt` (diferença de uma linha em `_DSAO_0003T.diff`). A cena oficial não foi alterada.
  O balão novo foi visto no jogo; a fala nova não, porque isso exigiria reconstruir a cena.

**Balões realmente vistos no jogo** (os demais só foram conferidos nos arquivos):

| Disco | Balão | Texto | Anel | Miolo |
|---|---|---|---|---|
| 2 | CKUR_0005TA | Concordo | sem anel (texto dentro do balão) | visto |
| 2 | CKUR_0005TB | Vamos numa loja de eletrônicos? | visto | visto |
| 2 | CKUR_0005TC | Eu pago | sem anel | visto |
| 2 | DSAO_0003TA | Por que você fugiu? | visto | visto |
| 2 | DSAO_0003TB | Era só vir de/como Bajeena | visto | visto |
| 2 | GSEN_0013TA | Ah, chega, para com isso!! | visto | não |
| 2 | GSEN_0013TB | Gosta de alguém? | visto | não |
| 2 | GSEN_0013TC | Essa é a parte principal? | visto | não |
| 1 | TKA0056A | Não vou amarelar! | — (verde, já correto) | visto |
| 1 | TKA0056B | Direta demais! | — | visto |
| 1 | TKA0056C | Não me chama de desvantagem! | — | visto |
| 1 | TKA0056D | Para com isso! | — | visto |

Ou seja: 6 dos 61 balões com anel corrigido foram vistos no jogo e 55 só nos arquivos; do miolo, 9 dos 323 foram
vistos no jogo (5 do Disco 2 e 4 do Disco 1).

## Grupo F (parte) — "modo pular", "modo auto", "pular e auto" do Disco 2

| Arquivo | O que mostra |
|---|---|
| `F1_auto_pular_D2_JP_anterior_corrigido.png` | JP, PT anterior e corrigido, ampliados |

- **Traço preto:** em cada aba, na faixa do texto, a segunda linha estava totalmente transparente; por ela se via o
  jogo, como um traço escuro.
- **Linha branca interrompida:** a linha branca do topo tinha sido repetida uma linha abaixo, só na faixa do texto.
- **Degradê:** o laranja da aba, que no JP clareia linha a linha, tinha virado três faixas.
- **Correção:** a base passa a ser o JP do Disco 2; só as letras mudam. Fora das letras, 0 pixels diferem do JP além
  dos que apagam o texto japonês. Nada foi copiado do Disco 1.
- Não testado no PPSSPP.

## Diagnóstico dos grupos ainda não corrigidos

**Grupo E — botões de menu.** Na candidata do Disco 2 os botões **já usam as cores do Disco 2 japonês**: rosa no
estado selecionado (240,157,193 contra 241,158,194 do JP) e, no menu de pausa, pincelada preta. A folha com botões
verdes no Disco 2 que você enviou é de uma versão anterior. No Disco 1, o verde do estado selecionado está um pouco
diferente do JP (108,202,24 contra 90,213,0). A espessura das letras fica a 1 px da do JP (haste de 3–4 px contra 3);
o que pesa é a fonte condensada preenchendo a pincelada e a troca das duas linhas do JP por uma palavra grande.

**Grupo F — `bd_smenu.gim`.** No Disco 1 o JP não tem ornamentos e o PT segue o mesmo estilo. No Disco 2, a candidata
**ainda contém a arte japonesa**, com os nomes em kanji: a versão em texto simples da sua folha é um rascunho que não
entrou. Falta escrever os nomes no estilo do Disco 2, preservando os ornamentos.

**Grupo G — Escolha / Usar / Usou.** Os dois discos têm as mesmas seis células, com as cores trocadas entre si
(Disco 1: escolha verde, usar laranja; Disco 2: escolha laranja, usar verde). As traduções correspondem ao JP:
SELECT → "ESCOLHA" (convite a escolher), SET? → "USAR?" (pergunta) e SET!! → "USOU!!" (ação concluída). No JP as
letras são brancas com contorno colorido, soltas sobre o ícone; no PT as sete letras de "ESCOLHA" ficaram tão juntas
que o contorno se fundiu numa faixa, daí o aspecto de etiqueta.

**Grupo D — resultados de missão.** No Disco 2 o JP usa um letreiro inclinado, com traço pesado e contorno colorido,
diferente do Disco 1. O PT do Disco 2 reaproveita a fonte reta do Disco 1 com brilho rosa ou azul. Precisa ser
refeito.

**Grupo C — "Pegou!".** Ainda não levantado neste lote.

## Arquivos

- Carimbos: `RECURSOS_CORRIGIDOS/imagens/d1d2_s2_t00K_v11M_p3.png` (principal) e `…_v11B_p3.png` (comparação).
- Abas do Disco 2: `RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png`.
- Fala proposta: `PROPOSTAS_TEXTO/_DSAO_0003T.txt` e `.diff`.
