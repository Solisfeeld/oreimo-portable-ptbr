# Lote 3 — carimbos dourados (v10), balões brancos de réplica e demais problemas

Propostas em cópia isolada. Nada integrado, nenhuma ISO oficial alterada, nenhuma imagem aprovada.
Os dois grupos seguem critérios separados: o que vale para os carimbos dourados não foi aplicado aos balões brancos.

## Grupo A — carimbos dourados `s2_t001–007`

| Arquivo | O que mostra |
|---|---|
| `A1_carimbos_dourados_JP_anterior_corrigido.png` | Os 7: JP, PT anterior, v10 Bold (proposta) e v10 Medium (alternativa) |
| `A2_contorno_das_letras_zoom_JP_x_PT.png` | Contorno das letras em zoom 10× e o perfil de opacidade do marrom, JP × PT |
| `A3a`–`A3d_ponta_P1_P2_P3_…png` | Ponta superior esquerda: P1, P2 e P3 nos 4 carimbos de explosão |
| `A4_legibilidade_480x272_simulacao.png` | Simulação a 1× sobre uma captura real (não é captura do jogo) |

**Tamanho.** Todas as frases em 31 e "Kyousuke" em 26, sem exceções, mesma família (M+ Rounded 1c).

**Espessura das letras.** Medido no JP: a haste tem 6–7 px numa frase de 49 px de altura (13 %) e 3–4 px no nome de
30 px. O PT anterior tinha 5 px em letras de ~24 px (20 %), por isso parecia pesado. A v10 usa o peso Bold (haste de
4 px); a alternativa Medium (3 px) é a que mais se aproxima da proporção do JP, mas fica mais fina na tela.

**Contorno (cor e acabamento).** No JP o contorno é o marrom (129,95,2) com 1 px cheio e uma franja suave de ~2 px;
os tons de "amarelo queimado" são esse marrom semitransparente sobre o balão. À direita e embaixo há uma sombra de
~1,5 px na frase e ~0,5 px no nome. O PT anterior tinha a mesma cor, mas borda dura, sem franja. A v10 reproduz o
perfil medido:

| Distância da letra | 1 px | 2 px | 3 px | 4 px |
|---|---|---|---|---|
| JP (lado esquerdo) | 0,97 | 0,75 | 0,30 | 0,07 |
| PT anterior | 0,93 | 1,00 | 0,45 | 0,02 |
| v10 | 0,88 | 0,67 | 0,30 | 0,06 |

Diferença que resta: a borda da sombra (lado direito) na v10 é mais suave que a do JP (0,84 / 0,50 / 0,15 contra
1,00 / 0,35 / 0,01 a 3–5 px). Posso afinar se você notar.

**Ponta superior esquerda.** A geometria é a medida no JP (ápice em (38,7; 20,0), vale em (70,6; 22,5)).
- **P1** — nome na posição anterior: a ponta fica atrás das letras.
- **P2** — nome 4 px abaixo: a ponta aparece; nome perto de "Nem pensar!!".
- **P3** — nome 3 px abaixo; em "Nem pensar!!" a frase desce 5 px e fica na mesma linha de base das outras três
  explosões. A ponta aparece e há folga entre nome e frase. As prévias A1 e A4 usam P3.

Os carimbos ovais não têm essa ponta e mantêm o nome onde estava.

**Legibilidade.** A 1× em 480×272 as frases em 31 ficam maiores que o texto dos diálogos. É simulação: nenhuma cena
conhecida exibe estes carimbos.

## Grupo B — balões brancos de réplica

| Arquivo | O que mostra |
|---|---|
| `B1_baloes_laranja_capturas_PPSSPP.png` | Capturas reais no PPSSPP, antes × depois, de 8 balões em 3 cenas do Disco 2 |
| `B2_traducao_Bajeena_proposta.png` | "Era só vir de Bajeena" × proposta "Era só vir como Bajeena" |

**Contorno laranja.** Visto no jogo: em 6 dos 8 balões capturados o anel passa de verde a laranja; os outros 2 têm o
texto dentro do balão e não mudam (controle). Fonte, tamanho (25 px), posição e contorno branco são os do estilo
próprio desses balões e não foram tocados. Os outros 55 balões corrigidos não foram vistos no jogo.

**Tradução.** Conferência de 333 linhas (242 do Disco 1, 91 do Disco 2) em `REVISAO_TRADUCAO_BALOES.tsv`:
318 conferem, 5 observações de nuance, 1 proposta e 9 sem conferência (balões do Disco 2 mantidos em japonês).
É conferência feita por IA, não revisão humana. No Disco 1, 24 casos duvidosos foram relidos na cena; os outros 218
foram conferidos pelo JP, pelo PT e pela nota da tabela, sem reler a cena inteira.

- **Proposta:** 「バジーナで来ればいいじゃん」 → "Era só vir como Bajeena". A fala seguinte ("naquele visual você fala
  normalmente, né?") mostra que で é "na caracterização de Bajeena". "Vir de Bajeena" não está errado, mas pode ser
  lido como lugar. Se aprovar, a fala @100 da cena precisa acompanhar; o arquivo de cena oficial não foi alterado.

## Grupo C — demais problemas

| Arquivo | O que mostra |
|---|---|
| `C1_G13_transicao_dura_baloes.png` | Transição dura no miolo dos balões: JP, PT anterior e alternativa corrigida |

**Transição dura (item 13 do lote 1).** É defeito da edição PT. No JP o miolo branco fica mais translúcido de cima
para baixo de forma contínua (~45 níveis de transparência); no PT são 5 a 8 níveis, com degraus visíveis. A
alternativa restaura só a transparência do miolo nos 323 balões; forma, borda, texto e cores não mudam. Não foi
testada no PPSSPP. O Disco 1 continua congelado até você decidir.

## Arquivos

- Carimbos: `RECURSOS_CORRIGIDOS/imagens/d1d2_s2_t00K_v10{B,M}_p{1,2,3}.png` (B = Bold, M = Medium).
- Balões com anel laranja: `…/baloes_d2_anel/`; com anel e miolo: `…/baloes_degrade/d1/` e `d2/`.
- Proposta de texto: `…/baloes_texto_proposto/DSAO_0003TB_como_v1.png`.
- Versões anteriores dos carimbos: `…/_superadas/`.
