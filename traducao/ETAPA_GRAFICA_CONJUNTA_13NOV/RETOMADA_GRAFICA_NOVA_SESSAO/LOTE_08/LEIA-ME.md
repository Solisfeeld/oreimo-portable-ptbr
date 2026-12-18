# Lote 8 — fim da etapa gráfica: Pegou!, menus, minijogo, Extras, CGs, cartões e letreiros de missão

Tudo em cópia isolada. Nada foi integrado, nenhuma ISO oficial foi alterada e nenhuma imagem está aprovada: são
candidatas provisórias para a sua avaliação geral. Onde há mais de uma solução, a lista completa está em
`ALTERNATIVAS_PARA_ESCOLHA.md`.

Critério usado a partir deste lote (sua orientação de 15/11): antes de traduzir uma imagem, comparar JP, EN e PT e
decidir pela função do texto — manter o japonês, seguir o inglês ou adaptar. As folhas mostram a coluna EN sempre
que a versão inglesa difere do JP.

## "Pegou!" — dois discos

| Arquivo | O que mostra |
|---|---|
| `P1_Pegou_JP_anterior_v2.png` | JP, PT anterior e v2 em 7 cut-ins dos dois discos (3×) |
| `P2_Pegou_zoom_g.png` | A letra "g" a 9×, antes e depois |
| `P3_Pegou_PPSSPP.png` | Capturas reais: Disco 1 (AKYO_0030A) e Disco 2 (_GSEN_0024A) |

- **Tradução:** mantida ("Pegou!", sua decisão de 25/10; o inglês deixou "Get!").
- **Defeito:** a descendente do "g" ocupava 91 das 388 unidades de altura da palavra; como a palavra inteira era
  encaixada na altura do "Get!", as outras letras ficavam com 76 % dessa altura.
- **v2:** a mesma letra da fonte, com a haste entre a barriga e o gancho encurtada e o gancho um pouco achatado
  (descendente de 58 unidades). As outras letras cresceram até a altura do "Get!". Contorno, sombra e degradê são
  os de cada "Get!", pelo gerador já aprovado.
- **Quantidade:** 63 no Disco 1 e 56 no Disco 2. O CUT_ORN47 do Disco 1 ficou de fora: é a sua edição pixel a pixel.
- **No jogo:** visto nos dois discos (3 cut-ins); os outros 116 foram conferidos em imagem.

## Botões do minijogo — dois discos

| Arquivo | O que mostra |
|---|---|
| `B1_bd_tmenu_JP_anterior_v1.png` | Iniciar / Ajuda / Sair: JP, anterior e v1, dois discos (2×) |
| `B1_bd_pmenu_JP_anterior_v1.png` | Continuar / Personagens / Título / Próximo / Repetir: idem |

- **Cores:** o verde selecionado do Disco 1 vinha de uma constante do gerador, (108,202,24), e não do JP, (90,213,0).
  No Disco 2 o rosa e o branco estavam 1–3 níveis fora. Agora são as cores exatas do JP de cada disco.
- **Peso:** no `bd_tmenu` o traço tinha 5 px; passou a 4 px, como o inglês do JP (mesma família, um peso abaixo).
- **`bd_pmenu`:** a tipografia que você pediu em 31/10 foi mantida; só as cores mudaram.
- **No jogo (Disco 2):** vistos os três botões do título, a pausa e o menu de derrota. "Próximo" não apareceu.
  O minijogo do Disco 1 não abre pelo jogo.

## HUD do minijogo — Disco 2

| Arquivo | O que mostra |
|---|---|
| `H1_HUD_minijogo_D2_zoom.png` | JP (captura real), EN, v1, v2 e a alternativa, a 6×, com os números reais do jogo |
| `H2_HUD_minijogo_D2_resolucao_real.png` | As mesmas versões na tela inteira, a 1× |

- **"bloco":** no singular, como você pediu. O original é "block", um rótulo de contador, não um plural.
- **"vidas":** girado 90° à esquerda do número, no lugar de 「残」. O jogo desenha o número em x 454–465, medido no
  PPSSPP; a palavra fica a 5 px dele, dentro do círculo. A versão padrão lê de baixo para cima; a alternativa, de
  cima para baixo.
- **Inglês:** manteve "block" e trocou 「残」 por "left".
- **Disco 1:** sem proposta. O minijogo dele não abre pelo jogo e o círculo é menor.
- **No jogo:** visto na rodada final, com "vidas" ao lado do número real (folha `T1`, ampliação embaixo).

## Rótulos dos Extras — Disco 2

| Arquivo | O que mostra |
|---|---|
| `X1_Extras_rotulos_D2.png` | JP, EN e v1 das duas texturas (2×) |

- Mesmo estilo dos rótulos do Disco 1. Os ícones são os pixels do JP.
- Novos: TROCA-ROUPA / QUEBRA-BLOCOS (termo do glossário) e CENÁRIOS / EXTRAS (termo do texto do Disco 2).
- No jogo: a versão de 6 ícones foi vista com a seleção passando por cada rótulo. A de 7 ícones só aparece com os
  Cenários extras liberados.

## Letreiros de missão — Disco 2

| Arquivo | O que mostra |
|---|---|
| `M1_missao_D2_JP_v3_v5_margem_e_medidas.png` | JP, v3 e v5 dos quatro letreiros (3×), com a guia da margem esquerda |
| `M2_missao_D2_medidas.tsv` | Medidas das letras e, separadas, do brilho |
| `M3_missao_D2_480x272_simulacao.png` | Tela inteira a 1×: JP em cima, v5 embaixo |

- **v5 (sua correção de orientação):** a composição da v3, com três ajustes.
  - "Missão" grande e idêntica nos quatro (213×42 px).
  - As quatro palavras de baixo no mesmo corpo, o que acomoda "Fracassada!" (vai de x 11 a 243). Sem escala
    horizontal e sem apertar o espaçamento.
  - A tinta das duas linhas começa em x 11 nos quatro, a margem do JP. As pontas direitas variam.
- **Altura do conjunto:** 70–74 px, contra 70–75 do JP. Brilho inteiro dentro da textura.
- **Guardadas:** v3, v4 (linhas da mesma altura, que você descartou) e v2.
- **No jogo:** "Missão Iniciada!" e "Missão Fracassada!" na v5 foram vistos na rodada final (folha `T1`). "Cumprida!" e "Completa!" exigem vencer a fase e não apareceram.

## Letreiros de missão — Disco 1

| Arquivo | O que mostra |
|---|---|
| `N1_missao_D1_JP_atual_reformatado.png` | JP, PT atual e PT reformatado (3×), com a guia da margem esquerda |
| `N2_missao_D1_medidas.tsv` | Medidas |
| `N3_missao_D1_480x272_simulacao.png` | Simulação a 1× |

- **Só a formatação mudou.** Fonte, branco, brilho e cores saem das mesmas funções do gerador aprovado.
- "Missão" maior (125×42 px) e igual nos quatro; palavra de baixo menor, no mesmo corpo nas quatro; tinta das duas
  linhas começando em x 11.
- Nada da tipografia ou dos efeitos do Disco 2 foi usado.
- Não testável no jogo: o minijogo do Disco 1 não abre. A N3 é simulação sobre fundo neutro.

## CG226B — 「大好き」 na foto da cabine (Disco 2)

| Arquivo | O que mostra |
|---|---|
| `C1_CG226B_JP_EN_anterior_candidata.png` | JP, EN usado como base, "Te amo!" (só comparação) e a candidata "Love" |
| `C1b_…vermelho.png`, `C1c_…rosa.png` | As duas inscrições ampliadas |

- **Sua decisão, só para este recurso:** manter o "Love" da versão inglesa.
- **Candidata:** a imagem japonesa inteira mais as duas áreas das inscrições vindas do inglês. Nenhuma letra foi
  desenhada de novo. Fora dessas áreas, e na transparência, é idêntica ao JP.
- **Reparos:** não foram necessários. Examinei o inglês de perto e não achei resíduos. Tentei trocar a arte que
  ele repintou pela arte da CG226A e o resultado piorou; descartei.
- **Observação:** no inglês a inscrição rosa desce na diagonal em dois níveis (LO acima, VE abaixo), acompanhando
  a diagonal do original. É a composição do inglês, não uma quebra feita por mim. A vermelha fica numa linha.
- **Contexto:** na cena _CKUR_0010A o diálogo não diz o que foi escrito na foto; a imagem é o desfecho.

## CG312A — título da rota do Daisuke (Disco 2)

| Arquivo | O que mostra |
|---|---|
| `C2_CG312A_JP_EN_v1.png` | JP, EN, PT v1 e a alternativa de fonte |

- O inglês traduziu o letreiro. PT v1: "De Kousaka Daisuke, na porrada: / SALA DE CONSELHOS DE VIDA".
- O texto é provisório. "Sala de conselhos de vida" já é o termo do Disco 2 para a sala do Kyousuke.
- O papel foi refeito com a textura da própria imagem. A fonte de pincel não tem toda a aspereza do sumi japonês.
- Alternativas: outra fonte (Sedgwick Ave) ou manter o japonês.

## Cartões dos Cenários extras — os01 a os07 (Disco 2)

| Arquivo | O que mostra |
|---|---|
| `O1_cartoes_JP_EN_anterior_candidata.png` | JP, EN, PT anterior (= JP), a tentativa rejeitada e a candidata (2×) |
| `O2_cartoes_zoom_nomes.png` | A região dos nomes a 4×: JP, EN e candidata |

- **Sua decisão:** reaproveitar os nomes da versão inglesa.
- **Candidata:** o cartão japonês inteiro mais só a coluna do nome vinda do inglês, sem redesenhar. Fora dessa
  coluna, idêntico ao JP.
- Os sete nomes conferem com o glossário.
- A tentativa com manchas fica só como registro, fora das candidatas.
- Os cartões bloqueados ("???") e o fundo ("Omake Scenario", inglês já no original) não mudam.

## Minijogo no PPSSPP (Disco 2)

| Arquivo | O que mostra |
|---|---|
| `T1_minijogo_D2_PPSSPP.png` | Capturas reais do percurso: título, Ajuda, seleção, fase, pausa, partida, derrota |

- O minijogo do Disco 2 abre pelos Extras desde a tela de título. Antes ele constava como inacessível.
- Isso permitiu ver no jogo: os botões, os sete nomes do `bd_smenu`, a Ajuda, o HUD, "Missão Iniciada!",
  "Missão Fracassada!" e o menu de derrota.
- São validações técnicas automatizadas, não aprovação sua.
