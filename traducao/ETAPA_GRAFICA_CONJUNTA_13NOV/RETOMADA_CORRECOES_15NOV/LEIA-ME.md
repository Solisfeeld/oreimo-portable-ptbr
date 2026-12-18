# Retomada de 15/11 — correções gráficas finais

Cópias isoladas. Nada foi integrado e nenhuma imagem está aprovada. As versões anteriores continuam em
`../RECURSOS_CORRIGIDOS/imagens/` e em `_intermediarias/`. O manifesto (`../MANIFESTO_CANDIDATAS.tsv`) já aponta
para as versões desta pasta.

Arquivos protegidos, conferidos antes de começar e sem alteração:

| Arquivo | Hash |
|---|---|
| Entrega do Disco 1 | md5 53eab298… |
| Candidata D1 | md5 9158d9c2… |
| Candidata F14 do Disco 2 | sha256 d731d2eb… |

O SAVEDATA do projeto ficou INALTERADO em todas as execuções. As ISOs de teste temporárias foram apagadas.

## 1. Extras — Disco 2 (`recursos/d2_et_icon_v4.png`, `d2_et_icon2_v4.png`)

- **Causa:** na v1, o 1º rótulo estava centrado 6,5 px à direita do bloco amarelo e saía 5 px dele. Os outros
  estavam no centro do rótulo JP, até 2 px fora. Os ícones JP também não estão exatamente no centro do bloco.
- **Medição:** no PPSSPP, o seletor tem 62 px e a textura é desenhada em (78, 178).
- **Correção:** ícones JP deslocados por inteiro (sem reamostragem) e rótulos centrados no bloco. Todos ficam no
  corpo 7,25, o mesmo dos rótulos do Disco 1.
- **TROCA-ROUPA / QUEBRA-BLOCOS (v4, compactação adicional pedida):** espaçamento −0,6 px e letras a 86 % da largura;
  largura de 49 para 44 px, com 9 px de folga de cada lado do bloco. O corpo 7,25 foi mantido.
- **Regra única:** nenhum rótulo passa de 44 px. FLUXOGRAMA recebe −0,36 px de espaçamento; os rótulos curtos não
  mudam.
- **Alternativas guardadas:** B (corpo 6,9, menos condensado) e a v3 (49 px).
- **Alternativa guardada:** três linhas, sem condensar nada.
- **No jogo:** R15 com a v3 e R15b com a v4. Nas 6 opções, na ida e na volta, o ícone fica centrado e os rótulos
  ficam dentro do bloco (folha `comparacoes/1b`).
- **Disco 1 (decisão do Mike: mesmo padrão do Disco 2) — `recursos/d1_et_icon_v4.png`:**
  - ícones JP deslocados por inteiro para o centro do seletor (+2 / 0 / 0 / +1 / +1 px);
  - mesma regra de 44 px num seletor também de 62 px: FLUXOGRAMA passa de 47 para 44 px (espaçamento −0,36);
  - ÁLBUM, MÚSICAS, CENAS e LISTA O.R.E. já atendiam e não mudaram; cores do Disco 1 mantidas;
  - folha `comparacoes/1c`; visto no jogo no R15d: o seletor acompanha as 5 opções e todos os rótulos ficam dentro
    dele (folha `T1`).

## 2. HUD do minijogo — Disco 2 (`recursos/d2_bd_gbg_v3.png`, `d2_bd_sbg_v3.png`, `d2_bd_zano_v1.png`)

- **"bloco":** no singular, como decidido.
- **「残」:** são vidas. O contador começa em 3, perde 1 a cada bola que cai e a partida acaba em 0. O "left" do
  inglês quer dizer "restantes".
- **Composição:** "vidas" pequeno (M+ Rounded Bold), na horizontal, à esquerda do número e dentro do círculo, como
  o "left" do inglês.
- **Número:** os dígitos foram deslocados 1 px para a direita, que é toda a folga da célula. A posição da célula na
  tela é decidida pelo programa do jogo.
- **No jogo:** a versão final foi vista no R15c com 3, 2, 1 e 0 vidas: rótulo dentro do círculo, sem encostar no
  número.
- **Disco 1 (mesmo padrão) — `recursos/d1_bd_gbg_v3.png`, `d1_bd_zano_v1.png`:**
  - "bloco" no singular; "vidas" na horizontal à esquerda do número;
  - o círculo do Disco 1 é menor e deixa 16 px, por isso o rótulo vai em corpo 6,8 (Disco 2: 7,6);
  - alternativa guardada: "vidas" a 90°, corpo 10 (`d1_bd_gbg_v3_alt_vertical.png`);
  - o minijogo do Disco 1 não abre pelo jogo: conferido só em simulação, com os dígitos reais capturados no Disco 2
    (mesmo motor e mesma textura de dígitos) — folha `comparacoes/2c`.

## 3. CG312A — título do Daisuke (`recursos/d2_CG312A_v4.png`)

- **Texto:** "Kousaka / Daisuke" · CONSELHOS DE VIDA · NA BASE DA PORRADA, a sua redação.
  - 人生相談 = conselhos de vida; ぼっこぼこ = na base da porrada.
  - O 室 ("sala") fica de fora, assim como o inglês o trocou por "house".
  - O nome segue a ordem do JP e do inglês. "Daisuke Kousaka" está pronta como alternativa (v3).
- **Nome:** os próprios pixels do letreiro inglês, sem o "'s", na mesma posição e em duas linhas.
- **Título:** traço engrossado até o peso do inglês (hastes 10 px contra 8; horizontais 11 contra 11), com menos
  tinta rala, para ficar preto cheio.
- **Pendente:** à direita do nome fica um espaço vazio onde o inglês tem "BASHING".
- **No jogo:** não alcançado.

## 4. ESCOLHA / USAR? / USOU!! (`recursos/d1_os_icon_v3.png`, `d2_os_icon_v3.png`)

- **Textos mantidos:**
  - SELECT aparece quando há escolha disponível → ESCOLHA;
  - SET? é a pergunta antes de aplicar → USAR?;
  - SET!! confirma a ação → USOU!!.
- **Altura:** ESCOLHA tem 7 linhas (o SELECT do JP tem 6) e USAR? tem 7, como SET?.
- **v3:** sombra na cor da sombra real do JP de cada disco (no Disco 1 a de ESCOLHA estava clara e esverdeada) e
  cantos da plaquinha suavizados como no JP.
- USOU!! não foi tocado.

## 5. Nomes do `bd_smenu` (sem alteração)

- **Corpo e cor:** um corpo por disco e a cor do JP em todos os nomes, inclusive Ayase (245,51,60).
- **Disco 2:** o "Sena" é branco porque o JP do Disco 2 já é branco.
- **"???":** os pixels do JP, nos dois discos.

## 6. Emblema LUTAR / DEFENDER — só os Records 153 e 154 do Disco 2 (`recursos/emblema/`)

- **Arquivos:** 3 texturas por emblema (ícone 128×128, ícone pequeno 64×48 e cut-in com "Pegou!").
- **Intactos:** ORN155 (ひっさつわざ), o Record 54 e todos os outros ícones e selos.
- **Texto:** たたかう = LUTAR e ぼうぎょ = DEFENDER, os nomes que estes Records já têm no texto do jogo e nas falas
  da cena.
- **Alternativa:** "ATACAR" está pronta. Na mesma cena, ATACAR traduz outra palavra (こうげき).
- **Desenho (v2):** letras de pixel com 16 px de altura (a v1 tinha 14, a altura do kana); moldura, sombra e
  transparência do JP.
- **No jogo:** a v2 (16 px) foi vista no R15c nos dois cut-ins, legível e centrada.
- **Cut-ins:** refeitos depois com o "Pegou!" v4, na mesma fonte da série.

## 7. "Pegou!" — v4: composição da v2 com a fonte do desenho do "Get!" (`recursos/pegou_v4/`)

- **Decisão do Mike:** a base é a v2 (composição e "g" compacto). A v3 fica como alternativa.
- **Fonte:** comparei 14 fontes arredondadas livres pela sobreposição de "Get!" desenhado na mesma caixa.
  - Nunito Black: 0,742 · Nunito ExtraBold: 0,738 · Fredoka Bold: 0,704.
  - M+ Rounded Black (v2/v3): 0,525.
- **v4:** a mesma composição da v2 (caixa do "Get!", "g" compacto, contorno, degradê, sombra e brilho de cada ícone),
  em Nunito Black. O "e" ganha o olho e a barra do "e" japonês; terminais e "!" em gota ficam da mesma família. O
  CUT_ORN47 do Disco 1 continua preservado.
- **Reaproveitar o "e" original:** investigado e descartado.
  - No recorte das letras do "Get!", o "e" está colado ao "G".
  - As seis letras de "Pegou!" têm de caber na largura das quatro de "Get!", o que estreita cada letra para ~60 %.
  - Um "e" copiado precisaria ser espremido (deixaria de ser o original) e destoaria do P, do "o" e do "u".
- **Limite que fica:** o "e" japonês é largo (~28 px) e o nosso, estreito (~15 px). A diferença vem da largura
  disponível, não do desenho. Ficar mais perto exigiria alargar a palavra além da caixa do "Get!", o que muda a
  composição da v2 (alternativa a decidir).
- **Folhas:** `comparacoes/6b` (Get! × v2 × v3 × v4: letras sem efeitos e com efeitos) e `6c` ("e" e "g" a 8×).
- **No jogo (R15d):** visto nos dois discos (CUT_ORN01 do Disco 1; cut-in LUTAR do Disco 2), legível, sem corte e sem
  letras encostando (folhas `T2`, `T3`). Os ícones pequenos LUTAR/DEFENDER também aparecem na janela de escolha.

## Comparações (`comparacoes/`)

| Folha | O que mostra |
|---|---|
| `1a`, `1b`, `1c` | Extras (`1b`: Disco 2 no jogo, v1 × v3 × v4; `1c`: Disco 1) |
| `2a`, `2b`, `2c` | HUD do minijogo (`2c`: Disco 1, simulação) |
| `3a`, `3b`, `3c` | CG312A: inteira, nome e traços |
| `4a` | Botões ESCOLHA / USAR? / USOU!! |
| `5a` | Emblema LUTAR / DEFENDER |
| `T1`, `T2`, `T3` | Capturas reais do PPSSPP: Extras do Disco 1 v4; "Pegou!" v4 nos dois discos com o emblema |
| `6a`, `6b`, `6c` | "Pegou!" (v2 × v3; Get! × v2 × v3 × v4; "e" e "g" a 8×) |

Testes: `../TESTES_PPSSPP.tsv` (R15_*).

## Situação da validação (manifesto com 499 linhas, coluna `ppsspp`)

| Situação | Linhas | Exemplos |
|---|---|---|
| Visto no PPSSPP, o próprio arquivo | 19 | Extras dos dois discos, HUD do Disco 2 e dígitos, emblema LUTAR/DEFENDER (ícone, ícone pequeno e cut-in), os 7 nomes e os botões do minijogo do Disco 2, "Missão Iniciada!"/"Fracassada!" |
| Só em imagem; o grupo tem amostra vista no jogo | 439 | balões (13 vistos), cut-ins "Pegou!" (CUT_ORN01, 153 e 154 vistos) |
| Só em simulação | 5 | HUD do Disco 1 e letreiros/menus do minijogo do Disco 1 |
| Não alcançado ou não testável no jogo | 35 | CG226B, CG312A, cartões dos Cenários extras, carimbos, "Missão Cumprida!"/"Completa!", minijogo do Disco 1 |

Arquivos protegidos conferidos de novo em 16/11, sem alteração:

| Arquivo | Hash |
|---|---|
| Entrega do Disco 1 | md5 53eab298… |
| Candidata D1 | md5 9158d9c2… |
| Candidata F14 | sha256 d731d2eb… |

O SAVEDATA do projeto também ficou INALTERADO. Nenhuma ISO temporária desta retomada ficou no disco.

## HUD do minijogo — Disco 1, v5 (16/11, correção do Mike: "vidas" do tamanho do 残; o número diminui)

* `recursos/d1_bd_gbg_v5.png` + `recursos/d1_bd_zano_v3.png` (script `scripts/hud_d1_v5.sh`).
* "vidas": horizontal, M+ Rounded Bold (família de "bloco"), base na linha do 残 (y 191), x 438–457 / y 183–190
  (残 JP: x 440–451 / y 181–191); letras a 80 % da largura para caber. Não chega aos 11 px do kanji: com 11 px a
  palavra mede 27–36 px e o círculo só tem 32 px nessa altura, sem sobrar lugar para o número.
* Número: algarismos do bd_zano a 47 % (7×9 px), alinhados à direita da célula (tela x 462–468) e pela base com "vidas"; 4 px de folga.
* Folha: `comparacoes/H2_HUD_D1_JP_v3_v4_v5_capturas.png` (JP, v3, v4, v5 × 3/2/1/0 simulados; capturas reais H16 = v4, H17 = v5).
* Situação: validação automatizada no PPSSPP (motor do D2, texturas do D1); **aguarda o comentário do Mike** — não aprovado.

## HUD do minijogo — Disco 1, rodadas v6 → v9 (16/11)

* "vidas" FIXA desde a v6 (aprovada pelo Mike): `recursos/d1_bd_gbg_v6.png` (M+ Rounded Medium 10 = especificação de
  "bloco", −0,3 px, x 437–459, corpo y 186–190; md5 f15ad6a0…). Script `scripts/hud_d1_v6.sh`.
* Como o motor desenha os números (medido, erro 0): contador azul = `bd_blno.gim` (10 células 10×12, 0–9) em x 402/412/422,
  y 164; vidas = `bd_zano.gim` (6 células 16×20, 0–5) em x 453, y 176. Texturas separadas, iguais nos dois discos, só no
  HUD. Posições no EBOOT (criptografado) → só se mexe DENTRO das células.
* Contador azul: `recursos/d1_bd_blno_v2.png` — glifos JP idênticos, todos 1 px à direita (busca exaustiva das 24 192
  combinações: nenhuma melhora o espaçamento relativo sem piorar outro par; +1 px centra o conjunto em "bloco":
  desvio médio 1,35 → 0,51 px). Espaços de 1 px entre algarismos de 9 px (0/4/5/7) vêm do desenho JP + célula de 10 px.
  Script `scripts/digitos_hud_d1_v8.py`.
* Vidas: `recursos/d1_bd_zano_v9.png` — algarismos JP do 残 reduzidos a 7×16 (x 462–468, y 180–195), traço reforçado
  0,25 px, centro em y 188 = eixo de "vidas"; alternativa `d1_bd_zano_v9_alt_14px.png` (7×14). Largura máxima 7 px:
  "vidas" fixa termina em 459 e a célula, em 468.
* Recusadas (em `_intermediarias/digitos_v7/`): algarismos redesenhados por fonte / com colunas removidas
  (`*_ALTERADA_recusada.png`) — o Mike pediu o desenho original JP.
* Folhas: `comparacoes/H3…` (v6), `H4a/b/c` (glifos JP restaurados), `H5a/b/c` (balão vermelho v9, 0–5, nativo, capturas).
* Situação: validação automatizada no PPSSPP (H20); **aguarda o comentário do Mike** — não aprovado.

## HUD do minijogo — Disco 1, candidata v12 do balão vermelho (16/11) — PROVISÓRIA, aguarda o Mike

* Arquivos: `recursos/d1_bd_gbg_v12.png` (fundo + "bloco" + "vidas") · `recursos/d1_bd_blno_v2.png` (contador azul, glifos
  JP +1 px — sem mudança nesta rodada) · `recursos/d1_bd_zano_v10.png` (número). Scripts `scripts/hud_d1_v12.sh`,
  `scripts/hud_d1_v11.sh` (gera o zano v10), `scripts/medidas_hud_d1.py`, folhas `scripts/folha_hud_d1_v12.py`.
* Posições reais (captura × simulação, diferença ≤ 1): célula das vidas x 452–467, y 176–195 (antes se supunha 453);
  contador azul em x 402/412/422, y 164. Vermelho do círculo começa em x 435 na faixa de "vidas".
* "vidas": M+ Rounded 1c corpo 10 (mesma altura), base 191, espaçamento −0,45 px, compactada a 84 % na horizontal;
  peso Bold para manter a espessura visual (peso do corpo 52,0 × 50,5 da v10). x 438–456, 1 px entre as letras.
* Número: desenho JP do 残 7×16, traço reforçado 0,25 px, centro y 188 (eixo de "vidas"); 1, 2 e 3 deslocados por
  inteiro para que todos comecem em x 461.
* Medidas (todos os estados 0–5; 3/2/1/0 confirmados na captura H24): borda → "vidas" 3 px; "vidas" → número 4 px.
* Folhas: `comparacoes/H8a` (JP × v10 × v12, 0–5, com medidas), `H8b` (1× real e 2×), `H8c` (capturas reais medidas).
* Superadas (mantidas): v10 (`d1_bd_gbg_v10.png`, `d1_bd_zano_v9.png`), v11 A/B/C (`d1_bd_gbg_v11_*.png`).
* Largura dos algarismos (pedido do Mike: alargar só para a direita): IMPOSSÍVEL sem alterar o executável — prova H23
  (`comparacoes/H9a`): com uma bd_zano de 32 px, o jogo desenha só as colunas 0–15 (col 15 em x 467) e descarta o resto,
  sem esticar. Borda esquerda fixa em x 461 (4 px depois de "vidas") → máximo 7 px, que o 0 já ocupa. v12 mantida sem
  mudança; comparação dos algarismos com o JP em `comparacoes/H9b`.

## HUD do minijogo — Disco 1, v13: área de desenho do número AMPLIADA (16/11) — EXPERIMENTAL, aguarda o Mike

* **Causa do limite de 16 px**: o retângulo do número das vidas vem de uma tabela de layout em `USRDIR/envpsp.dat`
  (int32 LE), lida no boot pela rotina em 0x089D76xx (D2) e copiada para a .bss (0x08A9A0FC): registro das vidas
  `452, 176, 16, 20` (x, y, largura, altura); o seguinte, `422, 164, 10, 12, 10`, é o contador azul (separado). O sprite
  é um quad largura×altura em (x, y) com u = largura / largura da textura — por isso a textura de 32 px sozinha não
  mudava nada (H23) e mudar o objeto já criado também não (I2). Provas: I1 (lista da GE), I3 (tabela na RAM 16→24 →
  24 colunas desenhadas 1:1), I4 (ponto de parada de escrita → envpsp.dat). Nada no executável.
* **Patch experimental** (`patches/envpsp_hud_vidas_v13.md`, `scripts/iso_teste_envpsp.py`): largura 16 → 24 (4 bytes),
  mesmo registro nos dois discos (JP e PT); x, y, altura e contador azul inalterados; só em ISOs de teste.
* **Textura**: `recursos/d1_bd_zano_v13.png` (32×120): algarismos JP do 残 reduzidos proporcionalmente a 12×16 (o 0 e o
  3: 11×16; o 4: 12×16), x 461–472, y 180–195 (centro 188); "vidas"/margens da v12 sem mudança (fundo `d1_bd_gbg_v12.png`).
* **Medidas**: borda → "vidas" 3 px; "vidas" → número 4 px (todos); margem direita mínima até o fim do vermelho 1–6 px
  (1 px só no canto da base do 2 e do 4, onde o círculo se curva); nenhum pixel fora do círculo.
* **Teste H25** (minijogo do D2 com as texturas do D1 + envpsp.dat do D2 com o mesmo registro): 3/2/1/0 vistos;
  captura = simulação (≤ 1); contador azul idêntico à v12; pausa idêntica. 4 e 5: só simulação.
* **Limitações**: o minijogo do Disco 1 não abre pelo jogo — o patch do D1 é o MESMO registro, nos mesmos bytes, no
  envpsp.dat do D1 (JP 0xF4FF; PT de entrega 0x1A03D), mas não foi visto rodando no D1. Integração (construir.py, que
  reconstrói o envpsp.dat) NÃO feita — depende de autorização.
* Folhas: `comparacoes/H10a` (JP × v12 × v13, 0–5, áreas de desenho), `H10b` (0–3 ampliados: JP × v12 × v13),
  `H10c` (1× nativo e 2×), `H10d` (capturas reais v12 × v13). v9, v10 e v12 preservadas.

## HUD do minijogo — Disco 1, v14: margens simétricas no balão vermelho (16/11) — EXPERIMENTAL, aguarda o Mike

* Pedido: 3 px entre a borda interna vermelha e "vidas" e 3 px entre o algarismo e a borda, medidos LINHA A LINHA.
* `recursos/d1_bd_zano_v14.png` (32×120; script `scripts/hud_d1_v14.py --alt 14`): algarismos JP do 残 numa caixa
  comum 11×14 (mesma escala para todos; proporção do JP + 1 px), y 181–194 (centro 188 = eixo de "vidas"), borda
  esquerda visível em x 461. Com 16 px de altura o contorno do círculo na linha 195 (vermelho até 472) obrigaria o 2
  (base reta) e o 4 (haste até embaixo) a ficar com 9–10 px contra 11 do 0 — desenho desigual; alternativa guardada:
  `recursos/d1_bd_zano_v14_alt16.png`.
* Fundo/"vidas" = v12 (`d1_bd_gbg_v12.png`), contador azul `d1_bd_blno_v2.png`, envpsp.dat 452,176,24,20 (v13) — sem mudança.
* Medidas (ponto mais próximo de cada lado; `comparacoes/H11b`): borda → "vidas" 3 px; "vidas" → número 4 px;
  número → borda: 0, 2, 4, 5 = 3 px; 3 = 4 px (mesma escala dos demais); 1 = 8 px (estreito, não alargado).
* Teste H26: 3/2/1/0 vistos, captura = simulação (≤ 1); contador azul intacto; 4 e 5 só simulação.
* Folhas: `comparacoes/H11a` (v13 × v14, 0–5, margens marcadas), `H11b` (tabela), `H11c` (1× e 2× com o JP), `H11d` (capturas).

## HUD do minijogo — Disco 1, v15: "vidas" menos comprimida (16/11) — EXPERIMENTAL, aguarda o Mike

* `recursos/d1_bd_gbg_v15.png` (script `scripts/hud_d1_v15.sh`): "vidas" = v14 com compactação 84 % → 91 % (Bold, corpo 10,
  espaçamento −0,45, base 191 iguais) → x 438–457 (20 px), 1 px entre as letras; número (`d1_bd_zano_v14.png`) e
  envpsp.dat (452,176,24,20) iguais à v14.
* Alturas medidas (≥ 40 % de branco): "bloco" y 156–162 (7 linhas), corpo 158–162 (5); "vidas" y 184–190 no "d"
  (7 linhas; pingo do i em 183), corpo 186–190 (5) — iguais (mesmo corpo 10) já na v14; a menor presença vinha da
  compactação. Centro vertical de "vidas" inalterado.
* Medidas: borda → "vidas" 3 px; "vidas" → número 3 px (x 458–460) em 0–5; número → borda: 3 px (0, 2, 4, 5), 4 (3), 8 (1).
* Teste H27: 3/2/1/0, captura = simulação (≤ 1), "bloco" e contador azul intactos. Folhas `comparacoes/H12a–d`.

## HUD do minijogo — Disco 1, v16: "bloco" com o mesmo tratamento de "vidas" (16/11) — EXPERIMENTAL, aguarda o Mike

* Medição (≥ 40 % de branco sobre o fundo; `comparacoes/H13a`): "bloco" y 156–162 (7 linhas), corpo 158–162 (5);
  "vidas" y 184–190 no "d" (7; pingo do i em 183), corpo 186–190 (5) → alturas REAIS iguais; diferença óptica.
* Pedido do Mike para esse caso: comprimir "bloco" também. `recursos/d1_bd_gbg_v16.png` (script `scripts/hud_d1_v16.sh`;
  opções novas `--bloco-fonte/--bloco-espaco/--bloco-escala` em `scripts/refazer_hud_minijogo.py`, padrão = comportamento
  anterior): "bloco" M+ Rounded Bold, corpo 10, espaçamento −0,45, largura 91 % (o mesmo de "vidas"), centro x 418,
  base 163 → x 407–428 (22 px; era 406–429, 24 px), mesma altura. Difere da v15 só em x 406–430, y 155–163.
* "vidas", número (`d1_bd_zano_v14.png`), contador azul (`d1_bd_blno_v2.png`), círculos e envpsp.dat (24 px): iguais à v15.
* Sem teste no PPSSPP nesta rodada (simulação calibrada pela captura: diferença ≤ 1 em H24–H27). Folhas `comparacoes/H13a–c`.

## HUD do minijogo — Disco 1, contador azul v17 e v18 (16/11) — EXPERIMENTAIS, aguardam o Mike

* Registro do contador azul no envpsp.dat (logo depois do das vidas): x do ÚLTIMO dígito, y, largura, altura, PASSO
  (original 422,164,10,12,10) — confirmado no jogo pela H28 (passo 11 → células 402/413/424, captura = simulação).
* v17 (`recursos/d1_bd_blno_v3.png`, `scripts/hud_d1_v17.py`): glifos JP intactos alinhados pelo centro de massa
  (1 −1, 7 +1), passo 11, registro 424,164,10,12,11 → centros a 11 px; vãos 2–7 px. Folhas `comparacoes/H14a–c`.
* v18 (`recursos/d1_bd_blno_v4.png`, `scripts/hud_d1_v18.md`): pedido "1 px exato entre todos os pares" é IMPOSSÍVEL com
  o desenho intacto (passo fixo; larguras 0/4/5/7 = 9, 2/6/8/9 = 8, 3 = 7, 1 = 4). O mais perto: passo 10, 1 −1 e 2 +1 na
  célula, registro 423,164,10,12,10 (células 403/413/423): 000 = 1/1, 083 = 2/2, 101 = 4/3, 100 = 4/1, 061 = 2/3, 010 = 3/4,
  001 = 1/3; nos 2000 pares: 1 px 32 %, 2 px 44 %, 3–6 px 24 %. Sem teste próprio no PPSSPP (passo original; só x muda;
  simulação validada). Folhas `comparacoes/H15a` (zoom com medidas) e `H15b` (1× e 3×).

## Contador azul — v19 recusada; posicionamento variável avaliado; v18 testada (16/11)

* v19 (`d1_bd_blno_v5.png`, 8 px iguais, passo 9) e alternativa W9 (`d1_bd_blno_v5_alt_W9.png`): RECUSADAS pelo Mike (o 1
  com pé e o 3 alargado mudaram a fonte). Mantidas só como registro; não reaproveitar.
* Posicionamento variável por algarismo (diagnóstico I5): os 3 algarismos são objetos persistentes (0x08AE9350 + n·0x44,
  x 422/412/402) preenchidos UMA vez, na criação, por cópia de um modelo (0x088AE324–0x088AE35C); a cada quadro o desenho
  só lê o x fixo. Dar a cada algarismo um x conforme o valor exigiria CÓDIGO NOVO no executável (calcular as larguras dos
  3 algarismos e regravar o x a cada mudança de valor) — dezenas de instruções num PRX relocável (espaço livre +
  relocações), sem como ver o resultado no minijogo do D1. Não implementado (instrução do Mike: apresentar antes).
* Candidata mantida: v18 (`d1_bd_blno_v4.png` — algarismos do JP; envpsp.dat azul 423,164,10,12,10), agora testada
  no PPSSPP (H30): capturas medidas no quadro = simulação. Folhas `comparacoes/H17a` (capturas medidas) e `H17b` (1× e 3×).

## Números conferidos com o JP + tratamento de "bloco"/"vidas" padronizado nos dois discos (16/11) — aguarda o Mike

* Conferência pixel a pixel (`scripts/conferir_numeros.py`, folha `comparacoes/H18a`):
  - D1 contador azul v18 (`d1_bd_blno_v4.png`): os 10 algarismos IDÊNTICOS ao JP (pixels e alfas); só o 1 (−1 px) e o 2 (+1 px)
    mudam de lugar na célula. Mantido.
  - D1 vidas v14 (`d1_bd_zano_v14.png`): desenho JP REDUZIDO (14×19 → 11×14; correlação 0,89–0,97 com o JP reduzido) — a
    escala que cabe no balão. Mantido.
  - D2 contador azul: textura JP original (sem candidata). D2 vidas (`d2_bd_zano_v1.png`): IDÊNTICOS ao JP, deslocados 1 px.
* Família visual de "bloco"/"vidas" (balões circulares com rótulo + contador): D1 `bd_gbg` (já na v16) e D2 `bd_gbg` =
  `bd_sbg` (mesma imagem no JP: partida e escolha de personagem). D1 `bd_sbg` é só um degradê verde, sem texto. Ficam de
  fora (outra direção de arte/função): letreiros de missão, menus de pausa/título, nomes da escolha, ajuda, réplicas, carimbos.
* D2 v4 (`recursos/d2_bd_gbg_v4.png` = `d2_bd_sbg_v4.png`, `scripts/hud_d2_v4.sh`): "bloco" e "vidas" em M+ Rounded Bold,
  espaçamento −0,45 px, largura 91 %, com a altura e a posição do D2 v3 ("bloco" corpo 10, centro 418, x 407,4–428,6;
  "vidas" corpo 7,6, fim 451,5, x 436,2–451,5). Arte pastel e números do D2 intactos; difere da v3 só nos rótulos.
* Teste H31 (minijogo do próprio D2): escolha de personagem e partida vistas; real = simulação. Folhas `comparacoes/H18b–d`.

## HUD do minijogo — Disco 2, v5: os dois balões refinados como no Disco 1 (16/11) — EXPERIMENTAL, aguarda o Mike

* Medido no JP do D2: círculo laranja x 435–474 (linhas 183–190; 436–473 em 180–182 e 191–193), lilás x 398–437 (centro 418);
  envpsp.dat do D2 com a MESMA tabela (registro das vidas 452,176,16,20 em 0x1B5EF na F14; contador azul 422,164,10,12,10).
  Algarismos JP do D2 idênticos aos do D1 (bd_zano e bd_blno).
* Balão "vidas" (`recursos/d2_bd_gbg_v5.png` = `d2_bd_sbg_v5.png`, `scripts/hud_d2_v5.sh`; número `d2_bd_zano_v2.png`,
  `scripts/hud_d1_v14.py --alt 14 --disco2`): "vidas" corpo 7,6 → 10 (= "bloco"), Bold −0,45 91 %, x 438–457; número =
  algarismos JP reduzidos 11×14 (y 181–194, centro 188), início x 461, margem direita ≥ 3 px medida linha a linha na borda
  LARANJA do D2; área de desenho 24 px (envpsp.dat do D2: vidas 452,176,24,20). Medidas: borda→"vidas" 3; "vidas"→número 3;
  número→borda 3 (0, 2, 3, 4, 5), 7 (1). v4: 1 │ 1 │ 6–10.
* Balão "bloco" (`d2_bd_blno_v1.png`): algarismos JP do D2 INTACTOS, 1 −1 px e 2 +1 px na célula (= v18 do D1); envpsp.dat
  do D2 azul 423,164,10,12,10 (células 403/413/423). "bloco" = v4 (Bold 10, −0,45, 91 %, centro 418).
* Alturas: corpo das letras 5 linhas nas duas palavras (v4: "vidas" 4). Teste H32 (minijogo do próprio D2): escolha e
  partida; captura = simulação. Folhas `comparacoes/H19a–e`. Patch do envpsp.dat do D2: mesmos bytes do D1 (ver
  `patches/envpsp_hud_vidas_v13.md`) + registro azul 422 → 423.
* Ajuste após a conferência: o 3 de `d2_bd_zano_v2.png` gerado para o D2 tinha correlação 0,85 com o JP reduzido (subpixel
  diferente); foi trocado pelo 3 da v14 do D1 (correlação 0,89; margem direita 4 px na borda laranja do D2). Agora os 6
  algarismos das vidas do D2 = desenho JP reduzido (0,89–0,98). Retestado na H33.

## "Pegou!" — propostas tipográficas v5 (16/11) — AMOSTRA (3 cut-ins), aguarda a escolha do Mike

* Referências do Mike identificadas por sobreposição (silhueta de "Pegou"): ref. A ≈ Rubik 600–700 (0,77) / Fredoka 600
  estreita (0,76); ref. B ≈ Nunito 800 (0,74). Proximidade de cada fonte com o "Get!" JP (preenchimento verde): Nunito
  800 0,733 · Nunito 900 (v4) 0,710 · Fredoka 700 0,673 · Rubik 700 0,586 · M+ Black 0,493 → a Nunito segue a melhor base.
* O "Get!" JP tem contraste alto (hastes ≈ 10 px, horizontais ≈ 4 px no "e"); a Nunito Black tem 1,33.
* Propostas (`scripts/pegou_v5.py`, sobre o gerador aprovado `scripts/refazer_pegou.py`, que ganhou as fontes
  nunito800/fredoka/rubik; a v4 sai idêntica): 2 v4 Nunito Black · 3a Rubik 700 · 3b Fredoka 700 estreita · 4 Nunito 800
  · 5 COMBINADA: "e" e "!" recortados do próprio "Get!" japonês (máscara do CUT_ORN05 ampliada 8× e suavizada) e "o" feito
  do bojo do "e" japonês (contorno espelhado, miolo paralelo: hastes 10 px, horizontais 4 px), P/g/u da Nunito 900.
  Mesmo encaixe, "g" compacto, contorno, sombra, degradê. CUT_ORN47 não é gerado (correção manual preservada).
* Amostras em `_intermediarias/pegou_v5/<proposta>/D1|D2/` (D1 CUT_ORN05, CUT_ORN10; D2 CUT_ORN113). Folhas
  `comparacoes/H20a` (3 contextos, 3×), `H20b` (1×), `H20c` (só o desenho das letras, 6×). Nada propagado aos 121 recursos.
* Combinada CORRIGIDA ("combinada2", `scripts/pegou_v5.py --proposta combinada2`; amostras em `_intermediarias/pegou_v5/combinada2/`):
  - diagnóstico (máscara final 1× do CUT_ORN05): a extração do "e" (30×31) e do "!" (11×44, haste + ponto) estava correta;
    os defeitos vinham do encaixe na caixa do "Get!" (palavra comprimida ~0,57 na horizontal): o "e" 17×29 ficava com hastes
    ~6 px e horizontais ~4 px, pixels fracos ligando a barra à perna na fenda de 1 linha e o início da perna como um bloco
    solto; o "!" ficava 6×40 (proporção 0,15; JP 0,25);
  - correção (ponto de extensão `GANCHO_LETRA` em `scripts/refazer_pegou.py`, padrão = sem efeito): na camada 4× das letras,
    só os componentes do "e" e do "!" são trocados — "e" = desenho JP redesenhado na mesma caixa, alinhado à grade de 1×,
    horizontais afinados 0,82 px de cada lado (contraste ≈ 2:1), fenda de uma linha limpa; "!" = JP em escala igual nos
    dois eixos (10×40), mesma altura e borda esquerda (+3 px à direita), vão de 1 linha, ponto 10×10;
  - P, g, o, u: camada das letras idêntica (0 pixels diferentes fora do "e"/"!"); a imagem final só varia pela paleta de
    256 cores (diferença média 0,35–1,16 nível fora do "e"/"!").
  - Folhas `comparacoes/H21a` (3 contextos 3× + 1×), `H21b` ("e" pixel a pixel), `H21c` ("!" pixel a pixel).

## "Pegou!" — combinadas DESCARTADAS; volta à v4; opções A e B (16/11) — amostra, aguarda o Mike

* Combinada e combinada corrigida (glifos recortados do "Get!"): recusadas pelo Mike; mantidas só como registro.
* Causa das deformações: o gerador encaixa a palavra na largura do "Get!" (caixa 101 px) → compressão horizontal de 59 %
  (v4) da Nunito Black. Novo parâmetro `--alarga L,R` em `scripts/refazer_pegou.py` (padrão 0,0 = v4, reproduzida idêntica:
  0 pixels diferentes): a área da palavra cresce 7 px de cada lado (contorno a 3–4 px das bordas do cut-in; sombra dentro).
* Opção A (`_intermediarias/pegou_v6/opcaoA_nunito_alarga7/`): Nunito Black (v4), compressão 59 % → 67 %; mesmos
  contorno, sombra, degradê, "g" compacto; "!" da própria fonte.
* Opção B (`_intermediarias/pegou_v6/opcaoB_fredoka_alarga7/`): Fredoka 700 no corte estreito (eixo de largura 75 — a
  fonte arredondada e pesada mais próxima da referência A), compressão só 85 % (desenho quase natural).
* Folhas `comparacoes/H22a` (1× nativo, avaliar primeiro), `H22b` (3 contextos 3×), `H22c` (letras sem efeitos 6×).
  Amostra só de 3 cut-ins (D1 05, D1 10, D2 113); 121 recursos e CUT_ORN47 intocados.

## "Pegou!" — referências 1 e 2 + NOVA candidata (16/11) — amostra, aguarda o Mike

* Referência 1 (imagem do Mike): estilo de letreiro pesado, traço levemente modulado, terminais abertos; SEM correspondência
  convincente nas fontes disponíveis (melhor: Fredoka 0,63; Lilita One 0,53) — não identificada.
* Referência 2: silhueta mais próxima entre as disponíveis = Nunito Black (0,73), mas os terminais são cortados e o "!"
  afunila (grotesca/humanista negrita) — NÃO é a mesma fonte; não identificada. Serve de referência de proporção natural.
* NOVA candidata (`_intermediarias/pegou_v7/nova_nunito_a90/`): Nunito Black, área +7 px/lado, altura 90 % do "Get!" na
  mesma linha de base (`--altura 0.9`, novo em `scripts/refazer_pegou.py`; 1,0 = v4) → compressão 75 % (D2 78 %), maiúscula
  35 px (v4 38,9). Alternativa não mostrada: 85 % (79 %, maiúscula 33 px — pequena demais perto do "Get!").
* Correções no gerador (afetam só o que for gerado de novo; os arquivos preservados não mudam): (1) cor pré-multiplicada
  limitada à transparência; (2) proteção contra o quantizador de 256 cores mapear um pixel para cor muito errada
  (diferença > 60 → cor mais próxima da mesma paleta). Achado: a v4 PRESERVADA do CUT_ORN05 tem 18 pixels assim, entre eles
  um pixel BRANCO opaco dentro do "g" (x 64, y 102); a nova candidata tinha 5 pixels magenta perto do "!" — corrigidos.
  v4 com altura 1,0 e sem alargamento continua reproduzindo idêntica no CUT_ORN10 e no CUT_ORN113.
* Folhas `comparacoes/H23a` (1× primeiro), `H23b` (3×), `H23c` (referências + letras sem efeitos 6×).

## "Pegou!" — referência "Peguei!" (verde) + NOVA candidata v8 (16/11) — amostra, aguarda o Mike

* Análise da referência "Peguei!" (preenchimento verde): cobertura de tinta 0,49 (Fredoka 0,45; Nunito Black 0,40),
  hastes ≈ 20 % da altura, miolos pequenos (7 % da tinta), minúsculas com 0,77 da maiúscula (Fredoka 0,72, Nunito 0,71,
  Baloo 2 0,79), letras redondas e LARGAS (palavra 4,6× mais larga que alta; "e" 53×46), terminais arredondados, "!" em
  cunha com ponto redondo. Família visual mais próxima: Fredoka 700 (e, u, ! afunilado) e Baloo 2 800 (altura das minúsculas).
  O que separa v4/A/B da referência: compressão artificial (afina as hastes verticais) e minúsculas menores.
* NOVA (`_intermediarias/pegou_v8/fredoka_min107_a95/`; `scripts/pegou_v5.py --proposta v8 --minusculas 1.07
  --largura-fredoka 75 --alarga 7,7 --altura 0.95`): Fredoka 700 no corte ESTREITO desenhado (eixo de largura 75 — estreita
  sem afinar as hastes), minúsculas e/g/o/u ampliadas POR IGUAL ×1,07 (proporção 0,77 da referência; nada de engrossar),
  P e ! intactos, altura 95 % do "Get!" na mesma linha de base, área +7 px/lado → compressão só 86 % (D2 90 %), maiúscula 34,5 px.
* Folhas `comparacoes/H24a` (1× primeiro), `H24b` (3×, com a referência), `H24c` (letras sem efeitos 6×), `H24d` (palavra 8×).

## "Pegou!" v9 — lettering a partir do desenho do Mike no Figma (16/11) — amostra, aguarda o Mike

* Referência: `_trabalho/pegou_v5/ref4_figma_mike.png` ("Peguei!", P 88 px de altura, minúsculas ≈ 64 px).
* `scripts/pegou_v9.py` (SEM fonte): P, e, g, u e ! = os contornos do próprio desenho (preenchimento verde extraído com a
  transição suave da borda como alfa, só a vizinhança de cada letra — nada do contorno branco/sombra); "o" (não existe no
  desenho) construído a partir do "u" dele (metade esquerda espelhada → curva de baixo completa sem o esporão; curva de baixo
  espelhada para cima → topo), herdando hastes, curvatura e miolo; posições verticais e espaçamento do desenho. A palavra
  substitui `palavra()` no gerador aprovado (encaixe, contorno, sombra, degradê do jogo; proteções de cor/paleta).
* Encaixe: área +7 px/lado, altura 95 % do "Get!" → compressão 86 % (D2 90 %), maiúscula 35 px; margens 2–4 px; sem pixels
  magenta. Amostras `_intermediarias/pegou_v9/figma_a95/` (D1 05, D1 10, D2 113).
* Folhas `comparacoes/H25a` (1× primeiro), `H25b` (3×, com o desenho), `H25c` (letras sem efeitos), `H25d` (u, e, g, o, ! no
  jogo × no desenho). Nenhum dos 121 cut-ins regenerado; CUT_ORN47 intocado; v4 e versões anteriores preservadas.

## "Pegou!" v10 — só o "o" refeito pela referência nova do Mike (16/11) — amostra, aguarda o Mike

* Referência: `_trabalho/pegou_v5/ref5_pegou_mike.png` (210×74, "Pegou!" ajustado pelo Mike). A segunda imagem enviada
  (`ref5_pegou_mike_ctx.png`) é a v9 do CUT_ORN10 com moldura — interior idêntico à v9, não traz "o" novo.
* `scripts/pegou_v10.py`: o "o" da ref5 (preenchimento verde, alfa suave), ampliado ×16, simetria esquerda/direita, contornos
  externo e miolo vetorizados e suavizados (Fourier, 10 harmônicos), rasterizado na escala do desenho do Figma (×1,93, medida
  por "u" e "P"), base/topo alinhados ao "u". Centrado no espaço do "o" da v9 (vãos g–o / o–u 5 → ≈4 px do desenho; ref5 mede
  4,7) e espaçamento fixo = o da v9 (0) → P, e, g, u, ! nas mesmas posições, mesma compressão (86 % D1 / 90 % D2).
* `scripts/pegou_v10_so_o.py`: fora do "o" a imagem é a v9 pixel a pixel; dentro da mancha do "o" (x 67–94), pixels da saída
  bruta mapeados para a paleta da própria v9 (erro médio 1,3–2,7). Mudados: 419 / 420 / 246 px; 0 fora da zona.
* Amostras `_intermediarias/pegou_v10/final/` (D1 05, D1 10, D2 113); bruta em `_intermediarias/pegou_v10/o_ref5/`.
* Folhas `comparacoes/H26a` (1×: ref nova × v9 × v10), `H26b` (ampliado), `H26c` (e, g, o, u, ! sem efeitos), `H26d`
  (palavra sem efeitos v9 × v10). Nenhum dos 121 cut-ins regenerado; CUT_ORN47 intocado; v9 e anteriores preservadas.

## "Pegou!" v11 — palavra inteira na medida da ref5 + posição pelo centro visual do "Get!" (16/11) — amostra, aguarda o Mike

* A imagem reenviada pelo Mike é idêntica à ref5. Diagnóstico (÷ altura do P): na ref5 as letras são as do Figma em escala
  uniforme (IoU 0,92) + o "o" novo; a v10 espremia a palavra a 86 % (D2 90 %) → letras estreitas, hastes finas, palavra
  3,51 × a altura (ref5 3,91).
* `scripts/ajuste_letras_ref5.py`: cada letra de alta resolução (Figma; "o" da v10) ajustada à letra da ref5 (escala h/v +
  posição subpixel, mínimos quadrados): P 1,046/0,977 · e 0,948/0,950 · g 0,989/0,961 · o 1,006/1,012 · u 0,967/0,957 ·
  ! 0,985/0,897 (IoU 0,89–0,98) → `_intermediarias/pegou_v11/ajuste_ref5.json`. Assim e/g/o/u com a mesma altura (0,70 do P)
  apoiados na linha de base, "!" na altura do P, perna do g 0,22, vãos da ref5 (e–g aberto só o necessário p/ 1 px a 1×).
* `scripts/pegou_v11.py` (modo ref5): encaixe SEM compressão na largura da v9 (caixa do Get! + 7 px/lado) → P 28,5 px,
  palavra 35,5 px de altura (v10: 35 / 43; Get! 44). Posição: centro visual (x = média do meio da caixa com o centroide;
  y = centroide) igual ao do Get! de cada cut-in, em ¼ px.
* Posição medida (`scripts/posicao_v10_v11.py`, máscara exata da letra): Get! JP verde margens 12/15, centro visual 63,06–63,08;
  laranja 13/14, 63,81. v10: verde −1,13/−1,16 px (margens 5/8), laranja −1,00 px (6/7). v11: +0,29/+0,26 e −0,16 px
  (margens 7/7 e 7/6), vertical ±0,1 px.
* Amostras `_intermediarias/pegou_v11/ref5_c1.0/` (principal). Comparação interna (não apresentada): `c1.0` e `c0.93` (vãos do
  Figma, sem ajuste por letra). 0 pixels magenta. Folhas `comparacoes/H27a` (1×), `H27b` (3×), `H27c` (letras), `H27d`
  (palavra sem efeitos). Nenhum dos 121 regenerado; CUT_ORN47 intocado; versões anteriores preservadas.

## "Pegou!" v12 — desenho-mestre único: altura do "Get!", largura única (16/11) — amostra, aguarda o Mike

* Medição (só leitura) do "Get!" JP em todos os cut-ins (`scripts/medir_get_todos.py` → `_intermediarias/pegou_v12/get_d{1,2}.json`):
  D1 63 × letra 101 × 44 px (59 em y 77–121, 4 em 81–125); D2 56 × 101 × 43 px (y 80–123; 117/118/137 com máscara contaminada
  pela arte laranja — conferir na propagação). Contorno 2 px; sombra dx 2, dy 2 em todos.
* Largura-mestre: letra entre x 2 e x 124 (contorno + sombra dentro do quadro) e centro visual no do "Get!" → 118 px.
  Altura-mestre: 44 px (P topo → pé do g). Com as proporções da ref5, 44 px pediriam 142 px de largura.
* `scripts/pegou_v12.py`: mestre em alta resolução (16×) a partir das letras da v11 (ajuste à ref5); P, e, g, o, u condensadas
  à mão por morfologia (largura × c, espessura das hastes preservada em 50 % → hastes 7 px, miolos 4–5 px a 1×), "!" intacto;
  vãos mínimos (1,6 px); c = 0,837 por busca até 118 × 44 px exatos a 1×. Mestre rasterizado UMA vez (1× e 4×) e só
  transladado em px inteiros por cut-in (camada da letra idêntica, conferido valor a valor). Posição: mesma faixa vertical do
  "Get!"; x pelo centro visual, com ajuste de −1 px escolhido pela medida pixel a pixel (`--ajuste-x 5:-1,10:-1,113:-1`).
  Alternativas internas (não apresentadas): `a0.75`, `a1.0` (miolos quase fechados).
* Medida pixel a pixel nas PNGs finais (`scripts/medir_png_letreiro.py`, `_intermediarias/pegou_v12/medidas_*.json`).
* Amostras `_intermediarias/pegou_v12/final/`; folhas `comparacoes/H28a` (1×), `H28b` (3×), `H28c` (palavra sem efeitos),
  `H28d` (letras). Nenhum dos 121 regenerado; CUT_ORN47 intocado; v11 e anteriores preservadas.

## "Pegou!" v13 — ajuste fino da v12: espaçamento pelo contorno, 115 px, posição pela massa da letra (16/11) — aguarda o Mike

* `scripts/pegou_v13.py` (importa a v12; mesmo desenho, mesma altura 44 px, hastes 50 %): letras encostadas pela menor
  distância entre as FORMAS (linha a linha, 1,6 px a 1×) em vez de entre as caixas → some o vão sob o bojo do P, distribuição
  uniforme; largura 118 → 115 px (−2,5 %: 2 px do espaçamento, 1 px das letras, c 0,837 → 0,832).
* Posição: massa (centroide) do preenchimento, sem contorno e sem sombra, = massa do preenchimento do "Get!" (x); mesma faixa
  vertical do "Get!" (y). Medido pixel a pixel nas PNGs (`medir_png_letreiro.py`, agora com "massa x"): v12 estava −1,28/−1,41
  (verde) e −1,37 (laranja) px; v13 −0,01/−0,08 e −0,06 px. Camada da letra idêntica nos três (conferida valor a valor);
  PNG: 115/115/116 px (o 116 = 1 pixel de borda do "!" com 45 % de cobertura contado pela cor no laranja claro).
* Amostras `_intermediarias/pegou_v13/final/`; folhas `comparacoes/H29a` (1×), `H29b` (3×), `H29c` (sem efeitos v12 × v13).
  Nada propagado; CUT_ORN47 intocado; v12 e anteriores preservadas.

## "Pegou!" — ESCOLHA VISUAL DO MIKE (16/11): "v12 atual" (não a v13) — registrado, sem integração

* Cópia congelada: `_intermediarias/pegou_ESCOLHIDA_v12_atual/` (= `_intermediarias/pegou_v12/final/` das folhas H28/H29,
  com scripts, ajuste, `ESCOLHA.md` e `MD5SUMS`). PNG: D1 CUT_ORN05 8fbe83d4…, CUT_ORN10 af3c9b47…, D2 CUT_ORN113 a7da1765….
* Trabalho no "Pegou!" encerrado provisoriamente. v13 preservada como histórico. Nada propagado; CUT_ORN47 intocado.

## Extras dos dois discos — conferência tipográfica dos rótulos (16/11) — diagnóstico + candidata v5 do D2, aguarda o Mike

* Medidas nas texturas (`scripts/medir_extras.py`, `medir_extras_linhas.py` → `_intermediarias/extras_diag/medidas.tsv`) e nas
  capturas reais (JP: X1/X1b/X2 com as ISOs JP só lidas; PT v4: R15d/R15b; v5: X3b).
* Todos os rótulos PT: M PLUS Rounded 1c Medium, corpo 7,25, maiúsculas 6 px, marrom do JP, centrados no seletor
  (D1 ±0,5 px; D2 −0,5 px em todos). Regra de largura (≤ 44 px): FLUXOGRAMA só espaçamento −0,36 (47,2 → 44; 95 %) nos dois
  discos; ÁLBUM, MÚSICAS, CENAS, LISTA O.R.E., CENÁRIOS/EXTRAS sem compressão. Coerentes; preservados.
* Desvio encontrado (só D2): TROCA-ROUPA/QUEBRA-BLOCOS v4 = espaçamento −0,6 E letras a 85,6 % (76,8 % da largura natural)
  → letras a 0,24 px (demais 0,6–0,95; FLUXOGRAMA 0,36) e hastes 14 % mais finas; e as 2 linhas (também CENÁRIOS/EXTRAS) a
  1 px uma da outra (JP: 2 px).
* Candidata `recursos/d2_et_icon_v5.png`, `d2_et_icon2_v5.png` (`scripts/extras_d2_v5.py --trk -0.3`): mesma largura (44 px),
  corpo e fonte; espaçamento −0,3 e letras a 80,6 % com a espessura das hastes mantida → 0,48 px entre letras; 2ª linha
  +1 px (2 px entre linhas como no JP; 2 px até a borda do seletor). Só esses rótulos mudam (467 / 605 px); resto idêntico.
  No jogo (X3b): 6 opções, ida e volta, tudo dentro do seletor. et_icon2 (7º ícone) não alcançável no jogo — só textura.
* Observação sem correção: os rótulos PT são mais leves e ~1 px mais baixos que o katakana JP (6 × 7–8 px) — tratamento
  uniforme nos dois discos, aprovado em 31/10 no D1; não mexido.
* Folhas `comparacoes/E1a` (D1 1×), `E1b` (D1 4×), `E2a` (D2 1×: JP × v4 × v5), `E2b` (D2 4×). D1 sem candidata (nada a corrigir).

## CG312A v5 — lettering do Figma do Mike, no tamanho dele, integrado ao papel (16/11) — amostra, aguarda o Mike

* Referência: `_trabalho/cg312a/ref_figma_mike_16nov.webp` (1787×898): "Kousaka Daisuke, NA PORRADA:" / "SALA DE CONSELHOS" /
  "DE VIDA". v4 e anteriores preservadas.
* Escala SEM palpite: o papel da referência é o do jogo — casamento da textura com a arte EN (banda 1–5 px, letras e áreas
  brancas mascaradas): correlação 0,556 na escala 0,2585 (jogo→Figma ×3,868), deslocamento (9,75; 8,25); JP e EN têm o
  mesmo papel (|dif| média 0,49 fora dos textos). As áreas brancas do Figma não entram (só a tinta é extraída).
* `scripts/cg312a_v5.py`: tinta extraída em resolução total (cobertura pela luminância; fibras do papel removidas por
  histerese); 3 grupos; SÓ translação: conjunto +8 →, −2 ↑ (margens 37/38 como no EN 35/37; vertical equilibrada), cabeçalho
  +6 de recuo (EN +8, JP +22); redução por área; papel = JP fora do texto JP, EN onde só o JP tinha texto, reconstrução só
  onde os dois tinham; falhas de pincel seco nas pontas das hastes/braços (força 0,45, riscos na inclinação das hastes,
  contorno intacto; cabeçalho sem falhas); tinta preta como nos originais; paleta P8 do JP.
* Caixas (cobertura ≥ 0,5): cabeçalho 226×19, SALA DE CONSELHOS 405×78, DE VIDA 178×82 — IDÊNTICAS às do Figma convertido
  (só a posição muda). `_intermediarias/cg312a_v5/medidas_caixas.tsv`, `d2_CG312A_v5.json`.
* Candidata `recursos/d2_CG312A_v5.png`; variantes internas: `_intermediarias/cg312a_v5/sem_ajuste.png` (posição exata do
  Figma, sem falhas), `seco0.png` (posição ajustada, sem falhas). Folhas `comparacoes/H30a` (1×), `H30b` (alinhamento),
  `H30c` (traços). No jogo: a CG312A não é alcançável pelo roteiro atual (como antes) — não testada no PPSSPP.

## CG312A v6 — só o cabeçalho: "NA PORRADA:" maior, na base de "Kousaka Daisuke," (16/11) — amostra, aguarda o Mike

* Medido nos originais (px do recurso): JP 高坂大介 ≈ 22–23 × ぼっこぼこ ≈ 31–33 (1,42×); EN "Kousaka/Daisuke's" maiúsculas 14
  em 2 linhas × "BASHING" ≈ 30–32 (2,3× por linha). Nos dois: mesma base embaixo, a parte grande cresce para cima.
  v5 (Figma): K 12 × N 16 (1,33×), "NA PORRADA:" 3 px abaixo da base de "Kousaka".
* `scripts/cg312a_v6.py` (a v5 com só o cabeçalho trocado): "NA PORRADA:" inteiro × 1,25 por igual na alta resolução do
  Figma, apoiado na base de "Kousaka Daisuke," (intacto), vão entre as partes × 1,25. Medido a 1×: K 12, N 19 (1,58×);
  base K 57 / N 58. Cabeçalho 226×19 → 255×25 (x 42–297, y 37–62). SALA DE CONSELHOS / DE VIDA idênticas à v5
  (2462 px mudados, todos em x 158–296, y 36–59).
* `recursos/d2_CG312A_v6.png`; folhas `comparacoes/H31a` (1×), `H31b` (cabeçalhos 4×). v5 preservada.

## CG312A v7 — cabeçalho inteiro +10 % (16/11) — amostra, aguarda o Mike

* `scripts/cg312a_v7.py`: o cabeçalho da v6 ampliado por igual × 1,10 na alta resolução do Figma, ancorado no início de
  "Kousaka" e na base comum (cresce para cima e para a direita; base e espaço até o SALA mantidos).
* Medido a 1×: K 12 → 13 px, N 19 → 20 px (relação 1,58 → 1,54; nominal igual); bases K 57 / N 58 como na v6;
  cabeçalho 255×25 → 280×28, x 42–322 (EN 43–320), y 35–63. SALA DE CONSELHOS / DE VIDA idênticas (4410 px mudados, só no
  cabeçalho, x 42–322, y 34–63).
* `recursos/d2_CG312A_v7.png`; folhas `comparacoes/H32a` (1×), `H32b` (cabeçalhos 4×). v6 e v5 preservadas.

## CG312A — ESCOLHA DO MIKE (16/11): v7 (`recursos/d2_CG312A_v7.png`, md5 abaixo) — preservada, sem integração; sem mais alterações
e21d35fd1a04b605b97a7f7411d4df57  RETOMADA_CORRECOES_15NOV/recursos/d2_CG312A_v7.png

## Botões Iniciar / Ajuda / Sair (bd_tmenu, minijogo) — Discos 1 e 2 — v2 (16/11), aguarda o Mike

* Ocorrências: `image_block/title/bd_tmenu.gim` nos dois discos (título do minijogo; coluna esquerda = normal branco,
  direita = selecionado verde no D1 / rosa no D2). Nenhum outro recurso traz esses botões (bd_pmenu é outro conjunto:
  Continuar/Personagens/Título/Próximo/Repetir, outro estilo — fora desta rodada).
* Diagnóstico (`scripts/medir_tmenu.py`, `_intermediarias/tmenu/medidas_antes.tsv`; capturas X4 JP e L8/L8b PT):
  - JP = TIPO B (reto) nos 2 discos e nas 2 cores: legendas Start/Help/Exit com base a 0° ± 2°, traço de スタート horizontal;
    o jogo (JP e PT) desenha o botão como na textura, sem rotação. A mancha é a mesma pincelada (mais larga à esquerda,
    afinando à direita, eixo ≈ +4°), igual no JP e no PT.
  - PT atual (entrega D1 / F14 D2) e v1: palavra GIRADA +1,2° / +3,9° / −3,0° (medida de 23/10 no formato dos caracteres) →
    texto torto sobre a mancha reta. Largura: Iniciar 52–56 × スタート 66–67; Ajuda 46–49 × ヘルプ 56; Sair 31–35 × やめる 55.
  - Legendas inglesas do JP saíam pela borda da mancha; pintadas de preto, deixavam saliências em forma de letra.
  - Nenhum caso TIPO A (inclinado) encontrado.
* `scripts/tmenu_v2.py` → `recursos/d1_bd_tmenu_v2.png`, `d2_bd_tmenu_v2.png`: mancha JP (texto JP repintado na cor da mancha;
  12/16 px de saliência removidos; contorno pontilhado do D2 intacto — texto JP identificado pela diferença entre as
  colunas branca e colorida); palavra RETA, Barlow Condensed ExtraBold, maiúscula 17 px, haste 4 px (como a v1); largura =
  a do japonês do disco: Iniciar 66/67 (espaçamento +0,6–0,7, letras ×1,10–1,11), Ajuda 56 (+0,61, ×1,07), Sair 54
  (+2,0, ×1,40 — o mais alargado); letras alargadas com a haste mantida; centro = meio da mancha nas faixas do texto;
  mesma geometria nas 2 colunas; cores do JP (D1 branco 252 / verde 90,213,0; D2 branco 255 / rosa 241,158,194); P8 ≤ 256.
* No jogo: Disco 2 (X5) com Iniciar/Ajuda/Sair selecionados. Disco 1: minijogo sem acesso — só textura.
* Folhas `comparacoes/B1a`, `B1b` (D1 textura 1× e 3×), `B2a`, `B2b` (D2), `B2c`, `B2d` (D2 no jogo 1× e 3×). v1 e
  anteriores preservadas.

## Botões Iniciar / Ajuda / Sair (bd_tmenu) — v3 (16/11): fonte natural, mancha JP recuperada — aguarda o Mike

* v2 não aprovada (letras alargadas, "Sair" ×1,40, parecia outra fonte). v1 e v2 preservadas.
* `scripts/tmenu_v3.py` → `recursos/d1_bd_tmenu_v3.png`, `d2_bd_tmenu_v3.png`:
  - Texto: Barlow Condensed ExtraBold (a fonte da v1), SEM escala horizontal; maiúscula 17 → 19 px (+12 %, corpo 27);
    espaçamento extra só até +0,8 px; larguras naturais: Iniciar 66 (+0,48/+0,65 px; JP 66/67), Ajuda 56 (+0,09; JP 56),
    Sair 42 (+0,8; JP 55 — mais curto, como pedido); alturas 20 / 25 (com o j) / 20 px; traço 3–4 px como o JP; reto;
    centro no meio visual da mancha; nenhuma letra fora da mancha (0 px). Mesma geometria nas duas colunas; cores do JP.
  - Mancha: as 3 manchas JP de cada disco são a mesma pincelada deslocada (IoU 0,99; D1 (2,−3),(1,−1); D2 (0,−3),(0,−1)).
    Cada botão mantém os próprios pixels; só os pixels que eram texto JP recebem o pixel real da mesma posição da
    pincelada nos outros dois botões (D1 3934 / D2 4050 px), ou a cor da mancha onde os três tinham texto (interior);
    nenhuma morfologia. Fora do texto JP: 0 px mudados. Entre as manchas: 17/28 → 17/9 (D1) e 17/26 → 7/7 px (D2).
    Saliências de letra removidas: 42 / 50 px (onde as outras manchas mostram transparência). Nenhum transparente → opaco.
* No jogo: Disco 2 (X6). Disco 1: só textura. Folhas `comparacoes/B1a_v3`, `B1b_v3`, `B2a_v3`, `B2b_v3`, `B2c_v3`,
  `B2d_v3`, `B3_v3_manchas`.

## Botões Iniciar / Ajuda / Sair — v4 (16/11, alternativa histórica) e ESCOLHA DO MIKE: v3

* v4 (`scripts/tmenu_v4.py`, `recursos/d{1,2}_bd_tmenu_v4.png`): contornos da v3 afinados letra a letra (traço 3,0–3,5 px,
  ocupação 0,34–0,39 como o JP), maiúscula 20 px, miolo do a aberto; fora das letras idêntica à mancha da v3 (paleta montada
  com as cores fixas). Não aprovada — guardada só como alternativa. Teste X7/X7b (D2).
* **ESCOLHIDA (Mike, 16/11): v3** — `recursos/d1_bd_tmenu_v3.png` e `recursos/d2_bd_tmenu_v3.png` (cópia congelada com
  scripts e MD5SUMS em `_intermediarias/tmenu_ESCOLHIDA_v3/`):
  - 32b5d53a7425c9175ca578e0647b2c29  d1_bd_tmenu_v3.png
  - 1438cdd8292fe06108bde004ce4ab555  d2_bd_tmenu_v3.png
  Sem integração. Assunto Iniciar/Ajuda/Sair encerrado provisoriamente.
  Observação técnica (sem alteração, pela escolha): na v3 do D2 a quantização deslocou a transparência levíssima do fundo
  (alfa ≈ 3 → 16 em ~20 mil px, invisível a olho); se um dia for desejado, dá para restaurar esses valores sem tocar
  nas letras nem nas manchas.

## Diagnóstico (16/11) — família de botões com mancha de pincel: bd_pmenu (Continuar / Personagens / Título / Próximo / Repetir)

Só leitura; nada alterado. `scripts/medir_pmenu.py` (→ `_intermediarias/pmenu_diag/diagnostico.txt`), `folha_pmenu_diag.py`.
* Recursos: `image_block/game_sharing/bd_pmenu.gim` nos dois discos (256×280: 5 linhas × 2 colunas). Contextos: pausa do
  minijogo (Continuar/Personagens/Título; visto no jogo: X4 JP, L8c PT) e menus de fim de fase (Próximo, Repetir — não
  capturados; só textura). Estados: normal = mancha BRANCA com texto VAZADO (os 2 discos); selecionado = D1 mancha BRANCA +
  verde, D2 mancha PRETA + rosa (diferença real do JP entre os discos; o PT segue). PT atual = v1 (RECURSOS_CORRIGIDOS,
  só as cores mudaram em relação à entrega/F14).
* Manchas: mesma pincelada (IoU 0,98–0,99 após translação) em Iniciar, Ajuda, Sair, Título, Próximo, Repetir; Continuar
  0,96–0,97 e Personagens 0,95 (sem o texto) — mesma família, pequenas diferenças de borda; D1 × D2 0,94–0,99.
  PT v1 × pincelada de referência (v3 recuperada): 0 px de saliência; entalhes de 3–23 px na borda de baixo (onde estavam
  as legendas inglesas). Contorno fora do texto = JP (0–14 px).
* Texto PT (v1): Anton (não a fonte do bd_tmenu v3), reto, centrado (±1,5 px), mesma geometria nas 2 colunas (mesma máscara);
  maiúscula 15–17 px × katakana 20–21 px e × Iniciar/Ajuda/Sair v3 19 px; traço 3 px (JP 2,8–3,0). Larguras PT × JP:
  Continuar 60–61 × つづける 73–74; Personagens 82–83 × キャラ選択 92; Título 33–35 × タイトル 65–67; Próximo 51 × 次へ 40–42;
  Repetir 44–45 × リトライ 62. Nenhuma letra deformada. Personagens no estado normal encosta nas bordas da mancha (como o JP).
* Folhas: `comparacoes/P1a`, `P1b` (D1 1× e 3×), `P2a`, `P2b` (D2), `P3a` (silhuetas), `P3b` (PT × referência), `P4`
  (pausa no jogo, D2).

## bd_pmenu — "Continuar" v2 (16/11): escala e peso da legenda inglesa "Continue" — aguarda o Mike

* Referência de tamanho = a legenda inglesa "Continue" do JP (não o katakana). Medido (`scripts/medir_continuar.py`, coluna
  selecionada): Continue D1/D2 — maiúscula 15/14 px, altura-x 12/11, haste 4/3 px, 7 letras com vão ~1 px, cobertura
  0,56–0,59. "Continuar" v1 — maiúscula 15, altura-x 12 (= a escala do inglês: NÃO aumentar), haste 3, letras encostadas
  (o negrito 0,25 fechava os vãos), pingo do i fundido à haste ("ContInuar"), cobertura 0,64–0,65.
* `scripts/pmenu_continuar_v2.py` → `recursos/d{1,2}_bd_pmenu_v2.png`: o MESMO gerador da v1 (confere: reproduz a v1 com 0 px de
  diferença), Anton 16, mesma base e centro, reto; SÓ "Continuar": espaçamento −0,1 → +1,1 px, negrito 0,25 → 0,40 e pingo do
  i separado (vão ≥ 1,2 px). Resultado: maiúscula 14–15, altura-x 12, haste 4, 9 letras com vão 1,0 px, cobertura 0,57–0,60,
  largura 61 → 71 px (cabe na mancha; vazado com todas as letras visíveis). Linhas 1–4 (Personagens/Título/Próximo/Repetir)
  idênticas à v1 byte a byte; manchas sem alteração (entalhes de 6/15 px na borda de baixo não tocados).
* No jogo: Disco 2 (X8, pausa). Disco 1: só textura. Folhas `comparacoes/C1` (1×), `C2` (4×), `C3` (Continue × Continuar
  8×), `C4` (jogo).

## bd_pmenu v3 (16/11): o tratamento do "Continuar" nas 5 palavras, SEM diminuir a fonte — aguarda o Mike

* Pedido do Mike: mesmo refinamento do Continuar em Personagens/Título/Próximo/Repetir; régua = legenda inglesa de cada botão
  (Chara select, Title, Next, Retry); NÃO reduzir a fonte para caber — o texto pode passar da mancha, como no original.
  (1ª tentativa com Personagens em corpo 14,5 para caber: DESCARTADA, em `_intermediarias/pmenu/*_DESCARTADA_*`; teste X9.)
* `scripts/pmenu_v3.py` → `recursos/d{1,2}_bd_pmenu_v3.png`: mesmo gerador da v1 (reproduz a v1 com 0 px), Anton corpo 16 em
  TODAS, espaçamento −0,1 → +1,1, negrito 0,25 → 0,40, pingos e acentos (i, í, ó) separados (≥ 1,2 px). Continuar = v2 (0 px de
  diferença). Estado SELECIONADO: a parte da letra fora da mancha passa a ser desenhada na cor do texto (o gerador antigo só
  recoloria a mancha e cortava a letra) — só onde a palavra passa (Personagens: 125–127 px). Estado NORMAL (vazado): fora da
  mancha não há onde vazar — no Personagens ~112 de 942 px (haste do P e fim do s) não aparecem (como o "Chara select" do JP).
* Medido (`scripts/medir_pmenu_legendas.py` → `_intermediarias/pmenu/medidas_v3.txt`), selecionado:
  - Personagens 94–95 px, maiúscula 14, haste 4–4,5, 10 blocos, vão 1,0, cobertura 0,53–0,57 (Chara select: 89–94, 14–15, 3,
    vão 1,25–1,5, 0,50–0,52; v1: 82, letras grudadas, 0,59);
  - Título 41 px, maiúscula 14 (T; 16–17 com o acento), haste 3, vão 1,5–1,7, cobertura 0,49–0,52 (Title: 31–32, 14, 4, 0,62;
    v1: 34–35, grudado, 0,62–0,67);
  - Próximo 59 px, 14, haste 3–3,5, 7 letras, vão 1,17, cobertura 0,51–0,54 (Next: 30–32, 14, 4, 0,58–0,66; v1: 51, grudado, 0,61);
  - Repetir 52 px, 14, haste 4, 7 letras, vão 1,0, cobertura 0,55–0,56 (Retry: 37–38, 14, 4, 0,55; v1: 45, 2 blocos, 0,59).
* Manchas: as da v1 (= JP), sem alteração. No jogo: Disco 2 (X10, pausa; Continuar selecionado, Personagens/Título no normal).
  Disco 1: só textura. Folhas `comparacoes/M1a`, `M1b` (D1 1× e 3×), `M2a`, `M2b` (D2), `M3` (legenda × PT, 8×), `M4` (jogo).
* Decisão pendente do Mike: Personagens no estado normal ("ersonagens" a 1× — a haste do P sai da mancha branca).

## bd_pmenu — DECISÕES DO MIKE (16/11) e conferência final do conjunto de 5 botões

* **Personagens APROVADO** (aprovação visual da candidata experimental; NÃO autoriza integração) exatamente como na v3, nos
  dois discos — inclusive com ~12 % das letras fora da mancha branca no estado normal (vazado), como o "Chara select" do JP.
  Decisão registrada: NÃO é pendência; não diminuir a fonte, não comprimir, não reduzir o espaçamento, não aumentar a mancha,
  não deslocar o texto.
* Regra para os 5 botões: não reduzir/comprimir para caber na mancha; ultrapassagem e o corte do vazado são aceitos.
* Conferência de Título/Próximo/Repetir na v3: Anton, corpo 16, espaçamento +1,1, negrito 0,40, retos, sem escala horizontal
  (o arquivo da v3 = o gerador com esses parâmetros, 0 px). Defeito encontrado e corrigido (único ajuste): o acento do í de
  "Título" encostava na ponta da barra do T e na haste (o vão de ~1,4 px caía entre duas linhas de pixel). Correção mínima:
  vão alinhado à grade de 1× — uma linha vazia entre acento e haste e uma coluna vazia entre acento e o T (a barra do T fica
  1 px mais curta). Só a linha do Título mudou (21 px por disco); Continuar = v2, Personagens/Próximo/Repetir idênticos.
  A v3 antes desse ajuste está em `_intermediarias/pmenu/d{1,2}_bd_pmenu_v3_antes_acento.png`.
* Medidas finais (selecionado; `_intermediarias/pmenu/medidas_v3_final.txt`): maiúscula 14 px nas 5; haste 3–4,5; vão
  1,0–1,5; cobertura 0,49–0,60 (legendas inglesas: maiúscula 14–15, haste 3–4, cobertura 0,50–0,66).
* **CONJUNTO ESCOLHIDO (candidata, sem integração): bd_pmenu v3** — cópia congelada em `_intermediarias/pmenu_ESCOLHIDA_v3/`:
  - 843e9905efeeaaed6c5c195fb3a82e56  d1_bd_pmenu_v3.png
  - d8695a3bcdfdfc4fd6431067cbed56af  d2_bd_pmenu_v3.png
* No jogo: Disco 2 (X11): pausa com Continuar selecionado e Personagens/Título no normal. Personagens/Título SELECIONADOS,
  Próximo e Repetir (menus de fim de fase) e todo o Disco 1: conferidos SÓ NA TEXTURA. Folhas `comparacoes/M1a`, `M1b`,
  `M2a`, `M2b`, `M3`, `M4`.

## Menu principal (sg_title_select, Discos 1 e 2) — DIAGNÓSTICO 16/11 (nada modificado; aguarda o Mike)

* Regra do Mike (complemento 16/11): NÃO inclinar nem rotacionar as palavras PT; texto reto; o contorno branco dos estados sem
  mancha é parte importante do original.
* Estados (grade fixa 6 linhas × 4 colunas; iguais em D1 e D2; D1 × D2 só muda a cor da coluna 2; EN = JP, 0 px):
  - col 0 normal: SEM mancha — preto + contorno branco;
  - col 1 selecionado: COM mancha preta — letras brancas;
  - col 2: COM mancha — letras verdes (D1) / laranja (D2); não aparece só navegando (provável confirmação; não testado);
  - col 3 desativado (só Continuar): SEM mancha — cinza 192 + o mesmo contorno branco. No jogo: D2 JP mostra つづきから
    desativado (sem save do D1); D1 mostra normal.
* Contorno branco (perfil de alfa pela distância à letra; `_intermediarias/titulo_diag/`): JP 252 → 237 → 108 → 5 (≈1 px
  sólido + 1 px suave, sem brilho/sombra), igual nos estados 0 e 3 e nos 2 discos. PT atual: 240 → 214 → 116 → 36 → 5,
  ou seja, mesma largura, um pouco menos opaco e com anel cinza fraco a ~3 px. O PT respeita o contorno (pequenas diferenças).
  No jogo o fundo do menu é branco: o contorno só se vê onde o rótulo passa sobre a ilustração (Conexão/データ連動, Extras/おまけ).
* Inclinação: casamento das células da textura com as capturas T1 (`scripts/casar_titulo.py`; varredura de −15 a +15° e escala de
  0,95 a 1,05): todas as células casam com ângulo 0°, escala 1,00 e correlação 0,93–1,00 (D1 e D2, JP e PT; estados 0, 1 e 3).
  Os rótulos ficam parados entre os quadros (só a ilustração anima). → O motor NÃO gira nem escala: a inclinação do JP está
  DESENHADA na textura (letras e manchas). O PT atual foi GIRADO de propósito (`imagens_texto.tela_titulo`,
  ANG = −2,1 / +2,1 / +10,9 / −4,6 / +2,1 / +1,0° nos 4 estados) → inclinação indevida pela regra nova, D1 e D2.
* Tamanho: PT usa corpo 18 em TODOS os itens = o menor dos "maiores que cabem" (limitado por Continuar; Extras/Opções caberiam
  26). Altura da maiúscula ≈ 12 px; JP: kana ≈ 20 px, legenda inglesa ≈ 11 px.
* Folhas: `comparacoes/D1_titulo_textura_D{1,2}_1x`, `D2_titulo_estados_D{1,2}_3x`, `D3_titulo_contorno_8x`,
  `D4_titulo_jogo_D{1,2}`. Capturas: `testes/inspecao_grafica/execucoes/T1_titulo_d{1,2}_{jp,en,pt}`.

## Menu principal — 17/11: v2a REJEITADA; v3 = PT anterior restaurado + refino (Continuar, Instalar, Extras; D1 e D2)

* v2a (texto reto a 0°, letras desenhadas por outro pipeline a 8× com peso por direção): **REJEITADA pelo Mike** (mudou a
  aparência da fonte e tirou a inclinação). Só histórico: `_intermediarias/titulo_v2/d{1,2}_titulo_v2a_REJEITADA.png` e
  `titulo_v2_REJEITADA.py`. Decisão do Mike: a inclinação de cada rótulo (como no JP) FAZ PARTE da composição — mantê-la.
* Versão recuperada = PT anterior (ISO entregue no D1 / F14 no D2 = `_trabalho/png/d{1,2}/pt`, conferido 0 px), feita por
  `imagens_texto.tela_titulo`: M PLUS Rounded 1c Black, corpo 18, linha a 1× pelo Pillow, girada (ANG −2,1 / +10,9 / −4,6°).
  `scripts/titulo_v3.py` refaz esse pipeline (conferência: as máscaras das 3 palavras saem IGUAIS às anteriores, 0 px) e só:
  1. ESPAÇAMENTO por par (o Pillow põe cada letra em pixel inteiro → ajustes de −2 a 0 px por par): distância mínima entre
     contornos o mais perto de 1,0 px, nunca < 0,6. Vãos ópticos finais ≈0,7–1,4 px (anterior 1,1–2,9; legendas EN
     0,53–0,60 → ≈0,6–0,7 na escala do PT). Larguras: Continuar 91→84, Instalar 73→66, Extras 57→54 px (caixa da tinta).
  2. PESO: mantido (haste/altura-x do anterior 0,38–0,39 × EN 0,33–0,38; o afinamento testado deixava as letras leves).
  3. CONTORNO (estados normal e desativado): disco de 1,5 px a partir da forma nítida da letra → perfil 255/243/105/1
     (JP 253/237/108/5; desativado 255/235/87/0 × JP 250/226/88/3), sem anel cinza (paleta P8 = a do PT anterior + cores do
     JP; o anterior tinha só brancos fracos acinzentados, origem do anel).
  4. POSIÇÃO igual na tela nos 4 estados (= centro do rótulo JP, que no JP não se move; o anterior andava até 2,5 px).
* Mancha JP: 0 px alterados fora da letra (todas as diferenças nos estados com mancha ficam a ≤2 px da tinta da letra).
  Linhas Novo jogo / Opções / Conexão e o resto da textura: 0 px. Todos os estados presentes (Continuar 4, Instalar 3, Extras 3).
* Candidata: `recursos/d1_sg_title_select_v3.png` (0a295791…), `recursos/d2_sg_title_select_v3.png` (4fdd8162…).
  Folhas `comparacoes/V1…V5`. Teste no jogo: T2_titulo_v3_d{1,2}.

## 17/11 — menu principal no jogo (capturas reais) + "USOU!!" grande v4 (referência do Mike)

* Menu principal: capturas reais do PPSSPP já existentes (T1: JP e PT anterior; T2: v3), sem novo teste. Folhas
  `comparacoes/W1_menu_jogo_D{1,2}_1x` (tela inteira, cada opção selecionada), `W2_menu_jogo_D{1,2}_zoom` (cada opção normal ×
  selecionada, 3×), `W3_menu_posicoes.txt` (posição na tela por estado, calculada com o canto da célula medido no jogo).
  v3: Continuar/Instalar/Extras não andam ao selecionar (≤0,5 px, como o JP); anterior: até 3 px. Opções (ainda não refeita)
  anda 2–2,5 px; Novo jogo e Conexão ≤1,5. Disco 2: Continuar só desativado (sem save do D1).
* "USOU!!" grande (os_icon.gim, x 0–39, y 202–235): referência do Mike `_intermediarias/usou/referencia_mike_17nov.png`
  (captura ~4,88× do ícone do D2 sobre cinza 96) reconstruída a 1× (`referencia_1x.png`). `scripts/usou_v4.py`: só os 57 px em
  que a referência difere da v3 são trocados — primeiro U (1 px à esquerda, braço esquerdo de 3 px como o direito, base nova)
  e a linha que separa o ponto da barra nas duas exclamações. D2 = referência (resíduo ≤3/255); D1 = as mesmas edições nas
  cores da paleta do D1 (cinza da sombra fraca exato da referência; explosão do D1 intacta). Fora do ícone grande: 0 px.
  Candidatas `recursos/d1_os_icon_v4.png` (18141b65…), `recursos/d2_os_icon_v4.png` (ac205259…); v3 preservada.
  Folhas `comparacoes/U1…U4`. Não testado no PPSSPP nesta rodada (L6b: no D2 a captura do os_icon = textura).

## 17/11 — menu principal v5: espaçamento óptico nas 6 opções + inclinação das legendas inglesas (D1 e D2)

* Pedido do Mike: rever o espaçamento de TODAS as opções (o "õe" de Opções encostava — no anterior as letras chegavam a se
  sobrepor —, o ç ficava isolado, ritmo irregular) e usar a inclinação da LEGENDA INGLESA de cada botão.
* `scripts/titulo_v4.py` (6 opções): mesmo pipeline do anterior (conferência: ≤7/255, invisível; Opções 15 só no ponto
  em que õ e e se sobrepunham), mas cada letra é ampliada 4× separadamente (ponto flutuante) e posicionada em ¼ px antes da
  rotação — o pipeline já ampliava a linha 4× para girar, então não há reamostragem extra. Por par: contato (menor
  distância na faixa da altura-x), área (distância média, teto 3 px) e vão óptico G = média dos dois; ajuste que deixa
  G ≈ 1,70 px com contato ≥ 1,10 e, na altura inteira (acentos, til, cedilha), ≥ 0,75. Espaço entre palavras = o da fonte.
  Resultado: G 1,59–1,98 px em todos os pares (anterior 0,89–3,00); contato ≥ 1,25 px (anterior até 0,25).
  Tabela par a par: `comparacoes/Y4_espacamento.tsv`.
* Ângulos das legendas (`scripts/angulo_legendas.py`; base pelos pés das letras e perfil, concordam em ≤0,4°; as legendas
  são GIRADAS — hastes e horizontais inclinam juntas, não é itálico): Continue −4,0°, Initial start +2,0°, Install +12,7°,
  Omake −10,1°, Option +3,4°, Data Integration +2,0° (D1 = D2). `scripts/titulo_v5.py`: parâmetro de rotação calibrado até
  o PT medido pelo mesmo método bater (≤0,15°): −4,0 / +2,1 (o anterior já batia) / +12,9 / −10,45 / +3,75 / +1,9.
* v5: a mesma palavra nos estados (deslocamento ≤0,5 px; anterior até 3 px), 0 corte, mancha/contorno/cores = v3.
  Candidata: `recursos/d1_sg_title_select_v5.png` (158449c1…), `recursos/d2_sg_title_select_v5.png` (f9919b14…);
  v4 (`recursos/*_v4.png`, ângulos antigos) e v3 preservadas. PPSSPP: T3 (v4) e T4 (v5).
  Folhas: `comparacoes/Y1_menu_jogo_D{1,2}_1x`, `Y2_menu_jogo_D{1,2}_zoom` (4×, quadros estáveis), `Y3_titulo_v5_angulos`,
  `Y4_espacamento.tsv`, `Y5_posicoes.txt`. Limitações: confirmação (verde/laranja) não aparece só navegando — conferida na
  textura; Continuar no D1 não aparece desativado e no D2 só aparece desativado.

## 17/11 — menu principal v6: inclinação pelas LINHAS VERMELHAS do Mike (6 opções, D1 e D2)

* v5 não aprovada visualmente. Referência: `_intermediarias/titulo_v6/linhas_mike_17nov.png` (linhas desenhadas pelo Mike
  sobre a coluna JP da prévia 5×). Ângulos extraídos dos pixels vermelhos (+ = sobe para a direita): Continuar −3,55 ·
  Novo jogo +1,80 · Instalar +11,62 · Extras −10,44 · Opções +4,14 · Conexão +2,05.
* Medida revista: SÓ a linha de base real (pés das letras; rejeita descendentes j/g/p/ç; acentos não entram). Base das
  legendas EN: −3,95 / +1,94 / +12,56 / −10,03 / +3,57 / +2,04 — as linhas do Mike diferem disso em 0,0–0,4°, exceto Instalar
  (0,94°) e Opções (0,57°). v5 (base PT): −3,99 / +2,11 / +12,59 / −10,47 / +3,46 / +1,83.
* `scripts/titulo_v6.py`: kerning, fonte, corpo, contorno, manchas e centragem = v5; rotação calibrada até a base PT bater
  com a linha do Mike: parâmetros −3,52 / +1,69 / +11,74 / −10,45 (Extras = v5, que já batia: 0 px de diferença) / +4,57 /
  +2,07. Base medida na textura: −3,55 / +1,80 / +11,58 / −10,49 / +4,11 / +2,06; NAS CAPTURAS do PPSSPP (T5b, selecionado):
  −3,59 / +1,74 / +11,70 / −10,47 / +4,09 / +1,99–2,06 (`comparacoes/Z3_angulos_no_jogo.txt`).
* Estados: mesma geometria; deslocamento entre estados ≤0,5 px (`Z4_posicoes_v6.txt`); 0 corte; fora da grade 0 px.
  Candidata `recursos/d1_sg_title_select_v6.png` (83c62652…), `recursos/d2_sg_title_select_v6.png` (7ea686c4…); v5 e
  anteriores preservadas; 1ª v6 (Extras −10,36) em `_intermediarias/titulo_v6/antes_extras_v5/`.
  Folhas: `Z1_titulo_v6_linhas_D{1,2}` (prova com as linhas sobrepostas), `Z2_1_menu_jogo_D{1,2}_1x`, `Z2_2_menu_jogo_D{1,2}_zoom`.

## 17/11 — ESCOLHA / USAR? (os_icon v5)

* Pedido do Mike: ESCOLHA no tamanho do SELECT, USAR? no tamanho do SET? com o "?" do SET?, borda de 1 px (laranja/verde).
  Referência dele (`_intermediarias/escolha/referencia_mike_17nov.png`) = ampliação 3× da prévia do lote 6 (ESCOLHA 6 linhas
  ~26 px; USAR? 7 linhas ~21 px). O texto continua "ESCOLHA" (o da referência e do glossário); o Mike escreveu "ESCOLHER"
  no pedido — perguntado na apresentação.
* `scripts/os_icon_v5.py` (base = v4, com o USOU!! do Mike): faixas dos rótulos voltam ao JP do disco; ESCOLHA = glifos 6×3
  do traço do SELECT (refazer_os_icon.G6), 27 px (SELECT 25); USAR = G7 (7×3) + "?" copiado pixel a pixel do SET? JP do disco
  (x25–30, com tons intermediários, plaquinha e sombra), 20 px (SET? 19); borda de 1 px na cor da plaquinha JP linha a linha,
  sombra e cantos como a v3. Fora das faixas dos rótulos: = v4 (USOU!! intacto). Cores da plaquinha seguem cada disco
  (D2: SELECT laranja / SET? verde; D1: trocadas, como no JP).
* Candidata `recursos/d1_os_icon_v5.png` (5cabe1b2…), `recursos/d2_os_icon_v5.png` (d46c6fc9…). Folhas `comparacoes/E1–E3`.
  Não testado no PPSSPP (L6b: no D2 a captura do os_icon = textura pixel a pixel).

## 17/11 — ESCOLHA / USAR? v6 (v5 REJEITADA: menor/comprimida, "?" copiado borrado, borda com cantos semitransparentes)

* v5 movida para `_intermediarias/escolha/d{1,2}_os_icon_v5_REJEITADA.png` (só histórico; `scripts/os_icon_v5.py` mantido).
* Anatomia do JP: SELECT 6 linhas, letras de 3–4 px (S/L/T 3, E/C 4); SET? 7 linhas, TODAS as letras de 4 px; traço de 1 px,
  1 px entre letras; "?" 4×7 (barra, gancho, diagonal, vão, ponto). A v5 usava 3 px em tudo (por isso menor e mais fraca).
* `scripts/os_icon_v6.py` (base v4; USOU!! intacto; fora das faixas dos rótulos = v4): glifos desenhados à mão, branco puro,
  na largura de letra do original — ESCOLHA 6 linhas (E/C/O/H/A 4 px, S/L 3 px) = 32 px (SELECT 25); USAR? 7 linhas, 4 px por
  letra = 24 px (SET? 19); "?" redesenhado no traçado do SET? (sem copiar pixels); borda de 1 px OPACA na cor sólida da
  plaquinha JP do disco, cantos externos recortados (sem semitransparência); sombra do JP (1,1).
  Medidas (`comparacoes/F5_os_icon_v6_medidas.txt`): altura = original (6 / 7 linhas); largura média/letra ESCOLHA 3,71 px
  (SELECT 4,20 com as hastes fracas do JP contando como letra; v5 3,00), USAR? 4,00 (SET? 4,00; v5 3,20).
* Candidata `recursos/d1_os_icon_v6.png` (71b04f0e…), `recursos/d2_os_icon_v6.png` (09e96f2a…). Folhas `comparacoes/F1–F4`.
  Não testado no PPSSPP.

## CG312A v8 — hierarquia do cabeçalho + "NA PORRADA" sem dois-pontos (17/11) — amostra, aguarda o Mike

* Base = v7 (escolha do Mike; reproduzida byte a byte pelo pipeline, md5 e21d35fd…). Só o cabeçalho muda.
* Medido (altura útil por linha, % da linha do título; `scripts/medir_cg312a_hierarquia.py`): JP 高坂大介 29 % · ぼっこぼこ 39 %
  (1,35×; traços 4,4 / 7,2 px; cabeçalho = 62 % da largura do título); EN Kousaka/Daisuke's 28 % por linha (2 linhas) ·
  BASHING 58 % (69 %); v7 18 % · 30 % (1,62×; 70 %).
* Base da decisão: o JP (mesma estrutura do PT — uma linha, as duas partes na mesma base); o EN empilha o nome em 2 linhas,
  estrutura que o pedido não autoriza. Tamanhos entre a v7 e o JP, porque o texto PT é bem mais longo (nas proporções exatas
  do JP o cabeçalho ficaria da largura de "SALA DE CONSELHOS").
* `scripts/cg312a_v8.py`: na alta resolução do Figma, dois-pontos removidos (x ≥ 929 da ref; o ponto de baixo encosta no pé
  do "A", fronteira na coluna de tinta mínima 928); "Kousaka Daisuke," × 1,50 e "NA PORRADA" × 1,62 (relativos ao Figma;
  v7 1,10 / 1,375) na base comum, início do K fixo, vão × 1,62.
  Resultado: nome 25 % · destaque 35 % (1,39×), traços 4,4 / 7,2 px (= JP), cabeçalho 346 px = 87 % do título, x 42–388,
  y 31–65; folga até "SALA" ≈ 9 px. 6541 px mudados, todos em x 41–388, y 30–65; abaixo de y 66: 0 px.
* `recursos/d2_CG312A_v8.png` (5c63d1b9…); `_intermediarias/cg312a_v8/` (cobertura, json). Folhas `comparacoes/I1` (1×),
  `I2` (2×), `I3` (cabeçalhos 4×). v7 preservada. Não alcançável no PPSSPP pelo roteiro atual (como antes).

## CG312A v9 — só o paralelismo do cabeçalho (17/11) — amostra, aguarda o Mike

* v8 aprovada na direção (proporção, sem ':'); o Mike viu o vão entre "NA PORRADA" e "SALA DE CONSELHOS" abrir de um lado.
* Medido (scripts `paralelismo_cg312a.py`, `vao_cg312a.py`, `folha_cg312a_v9.py`): "SALA DE CONSELHOS" é horizontal (envelope do
  topo −0,6…+0,4° conforme a janela, mediana −0,23°; base +0,20°); "Kousaka Daisuke," +0,02° (1×); "NA PORRADA" +0,58° (1×) e
  com a base 1,7 px (início) a 3,4 px (fim) ACIMA do prolongamento da base de "Kousaka" → o vão abria 4,0 px para a direita.
  A quebra vem do lettering do Figma (o NA já subia levemente) ampliada na v6–v8.
* `scripts/cg312a_v9.py`: só "NA PORRADA" girado −0,50° em torno do início da sua base e descido 1,8 px (6,9 px da ref) até a
  base de "Kousaka Daisuke," (mesma base, como no JP e no EN). Resultado (1×): pé do NA +0,01°, do Kousaka +0,02°; desvio entre
  as bases +0,03 px (início) / +0,07 px (fim); pé do cabeçalho inteiro +0,10° × topo do SALA −0,23° → vão 23,0 / 23,9 / 24,9 px
  (v8: 22,9 / 24,9 / 26,9); folga mínima até o título 7,0 px (= v8). Tamanho, desenho, proporção: = v8 (3148 px mudados, todos
  em "NA PORRADA", x 216–388, y 30–61; "Kousaka" e linhas grandes: 0 px).
* `recursos/d2_CG312A_v9.png` (13c9aee4…); v8 preservada. Folhas `comparacoes/J1` (1×), `J2` (2×), `J3` (guias 4×).

## CG312A v10 — cabeçalho pelas LINHAS VERMELHAS do Mike (17/11) — amostra, aguarda o Mike

* v9 não aprovada. Referência: `_intermediarias/cg312a_v10/linhas_mike_17nov.png` = a v9 em 1:1, deslocada 1 px para cima
  (registro: erro médio 1,0). Linhas no recurso: superior 62,5 (x 0) → 59,7 (x 480); inferior 70,4 → 78,1. A inferior
  acompanha o ponto mais alto de cada palavra do título (SALA 71 / DE 74 / CONSE 77 / LHOS 76 × linha 71,6 / 72,7 / 74,4 / 76,5):
  o topo de "SALA DE CONSELHOS" desce ~0,92° para a direita — por isso o cabeçalho reto da v9 (pés 56–57) deixava o vão abrir.
* `scripts/cg312a_v10.py`: o CABEÇALHO INTEIRO (as duas partes juntas, na base comum da v9) girado −0,919° (= a inclinação da linha
  inferior) em torno do meio do cabeçalho e descido 4,7 px, com a base passando pela linha superior no meio (x 215 → y 61,2).
  Respingos de "SALA" que a v5 tinha agrupado com o cabeçalho (2 componentes abaixo da base, ref y > 205) ficam onde estão.
  Pés: Kousaka 58 (+2) · Daisuke, 60 (+4) · NA 62 (+5) · PORRADA 63 (+7); vão até o topo das letras do título (sem respingos)
  13 / 14 / 15 / 13 px (v9 15 / 18 / 20 / 20; v8 15 / 18 / 22 / 23). Folga mínima até o título com respingos 3,2 px.
  Título: 0 px alterados (nada mudou com y ≥ 67); 7063 px mudados, todos no cabeçalho (x 41–388, y 33–66).
* `recursos/d2_CG312A_v10.png` (ebe48cb6…); v7, v8, v9 preservadas. Folhas `comparacoes/L1` (1× sem guias, com a referência)
  e `L2` (3×, v9 × v10 com as linhas do Mike como desenhadas, pés e vãos).
