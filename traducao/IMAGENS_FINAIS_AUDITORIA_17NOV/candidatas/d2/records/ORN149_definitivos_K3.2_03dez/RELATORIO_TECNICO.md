# ORN149 PODRE — relatório técnico da consolidação da matriz K3.2 (03/12)

**Estado.**
- **Matriz K3.2:** aprovada definitivamente pelo Mike em 03/12 como nova matriz artística do ORN149, no lugar da J. O trabalho
  artístico do ícone está encerrado.
- **Pequeno e cut-in:** derivados da K3.2 pelos métodos aprovados. São CANDIDATOS; nenhuma aprovação deles está registrada.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com os três formatos da J. A A3 não foi alterada.
- **PPSSPP não testado.**

Pastas e documentos:
- consolidação anterior (J, formalizada no 22NOV_ao): `../ORN149_definitivos_J_03dez/`, intocada;
- este relatório segue o formato do da J;
- histórico completo J → K3.2: §8;
- métodos novos para reuso: `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §5;
- plano da formalização: `PREPARACAO_FORMALIZACAO.md`.

## 1. Arquivos (0444)

| arquivo | estado | dim. | cores | transp. | cor transparente | bytes | sha256 | md5 |
|---|---|---|---|---|---|---|---|---|
| `ORN149_ornament.png` | **matriz K3.2 APROVADA** (cópia byte a byte) | 128×128 | 256 | 2930 | (255,255,255,0) | 23067 | ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855 | 176641e30ca0b90020081c66e1f058a6 |
| `ORN149_main.png` | derivado CANDIDATO | 64×48 | 238 | 1094 | (238,0,0,0) | 5470 | bf7ecc83a6b0edc63c99699390757924f5ca18e198f3d8d8627034a3b3d4c569 | 71e91f1be0a15ea99d7200ae58eaf67c |
| `CUT_ORN149.png` (A) | derivado CANDIDATO, candidata principal | 128×128 | 256 | 2266 | (221,0,0,0) | 22470 | f798e840d0806292af8fadac3748cd55d0068cfc431c7b9406a32e2a02aee742 | 29c72474e295865b95267acf7e00f0ab |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental documentada | 128×128 | 256 | 2266 | (221,0,0,0) | 22472 | a28a45fef08041cf1a06a2f8ccec869d4f22a5260efdb60e195ee97f932c12cd | cdc4d561fa67b0afebf5ecc9699a5edf |

- **Matriz.** Origem: `../podre_lettering_K3.2_03dez/K3.2/ORN149_ornament_K3.2.png`. Não foi regerada, reamostrada, requantizada nem
  filtrada.
- **Derivados.** Origem: `../podre_derivados_K3.2_03dez/` (script `podre_derivados_K3_2_03dez.py`). O pequeno e o cut-in A são
  **idênticos pixel a pixel** (0 px) às simulações da K3.2 que o Mike viu na rodada K3.2 e na conferência.

## 2. Auditoria técnica (`conferencia_tecnica.json`, `resumo_ok = true`; script `scripts/conferir_ORN149_definitivos_K3_2_03dez.py`)

Somente leitura. Não houve rodada artística nova.

| ponto | resultado |
|---|---|
| Identidade da matriz | sha256 e md5 completos conferidos; bytes idênticos à origem |
| Dimensões, paleta, transparência | 128×128 / 64×48 / 128×128; 256 / 238 / 256 cores; 1 cor transparente por arquivo, igual à do arquivo J do mesmo formato (canônica) |
| Alfa | 0–255 nos três. O alfa do pequeno é subconjunto do alfa do pequeno EN, e a paleta também é subconjunto da EN |
| Ciclo GIM formato 5 (P8) | idêntico nos 4 arquivos (ícone, pequeno, A, B) |
| Lettering | Personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22 **byte a byte iguais à J**; tudo fora das regiões do lettering igual à J; P igual à J (sobreposição 0, folga 0,88 px). 0 brancos soltos, 0 buracos de 1 px, 0 picos de luminância, 0 componentes brancos < 6 px. Vãos iguais aos da rodada |
| Canais vermelhos | ícone × "K3.2 antes dos canais" difere **só** nos 5 px corrigidos, cada um com o valor registrado. As outras **79 ocorrências** de canal (boca do canal 55, fio largo 17, transição de contorno 7) estão **iguais ao estado anterior** (transparências naturais do vórtice preservadas; alfa 0–190). No cut-in A, os 5 px continuam contorno vermelho (α 221–255); as 79 ficam a ≤ 4,0 do ícone (pré-mult.) |
| Borda vermelha cabeça–P | 15 linhas conferidas, 0 falhas no ícone e no cut-in A |
| Personagem e caveira no ícone | idênticas à J |
| Pequeno | colunas 48–63 transparentes. **1 componente visível** (α > 8) e 0 px soltos. Dois px de α 1 em (6,47) e (8,47) são herdados da base EN do método dos Records: estão iguais no pequeno EN e no pequeno J formalizado |
| Cut-in A e B | 0 px de vermelho do fundo antigo; "Pegou!" opaco idêntico ao cut aprovado; camada do Pegou com 1 componente, 0 px soltos, 0 rosados (R−GB máx. 2,42); PNG isolado = camada |
| Cut-in A × composição exata | média 0,72, máx. 18,4. Por região: personagem 0,67/18,2 · caveira 0,61/10,7 · zona do Pegou 2,44/18,4 · Pegou opaco 0,09/4,0 · resto 0,58/18,0. Fora da zona do Pegou × matriz: máx. 18,0 (J 17,0) |
| B | difere de A **só** em 4 dos 6 px de sombra; mesma paleta de A |

Ajuste de critério durante a auditoria:
- A 1ª execução contou como "soltos" os px visíveis com α > 0 e marcou 2 px no pequeno.
- São os dois px de α 1 herdados da base EN, invisíveis.
- O critério passou a ser α > 8, e esses px ficam listados à parte (`px_alfa_baixo_soltos_herdados_do_EN`).
- O JSON da 1ª execução foi refeito pelo mesmo script. Nenhum PNG mudou.

**Pré-validação para o `VALIDACAO_TECNICA.tsv`** (`preparacao_formalizacao/prevalidacao_tecnica.json`): mesmas métricas da formalização,
só leitura, nada gravado na tabela.

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico |
|---|---|---|---|---|---|---|---|---|---|
| ícone K3.2 | sim | 0–255 | 256 | 5 | 0 | 10108 (J 10111) | 3 (J 2) | 0 | OK |
| pequeno K3.2 | sim | 0–255 | 238 | 5 | 0 | 3016 (J 3024) | 0 (J 0) | 0 | OK |
| cut-in A K3.2 | sim | 0–255 | 256 | 5 | 0 | 15064 (J 15064) | 4 (J 3) | 0 | OK |

Os "isolados" são ruído de paleta invisível, o mesmo tipo já examinado na J:
- (15,60), (33,70) e (50,75): (255,252,252) no lugar do branco puro (diferença 3), dentro de letra branca;
- cut-in (37,17): (41,26,29) num fundo uniforme da mesma cor (JP 50,26,29), exatamente como na J.

Nada foi corrigido: corrigir isso seria criar alteração sem necessidade.

## 3. Matriz K3.2: medidas definitivas

| letra | altura | largura | incl. ° | traço p50 | topo / base | ângulo no vórtice | contraforma px² |
|---|---|---|---|---|---|---|---|
| P | 32,75 | 19,0 | 21,1 | 4,78 | 7,25 / 40,0 | 93,6° | 45,8 |
| O | 21,75 | 15,75 | 24,6 | 4,14 | 19,75 / 41,5 | 71,6° | 57,4 |
| D | 29,75 | 16,88 | 10,3 | 4,50 | 17,38 / 47,12 | 51,9° | 76,4 |
| R | 25,0 | 16,38 | 10,6 | 4,00 | 37,5 / 62,5 | 23,9° | 17,6 |
| E | 28,25 | 18,5 | 19,7 | 4,19 | 47,5 / 75,75 | 5,7° | — |

**Especificação.** É a K3 com o D alterado:
- D: `s 1,10 · asp 1,25 · th 8 · base 47,0 · peso 4,6 · alvo_menor 2,1`;
- O: s 1,03 · asp 1,15 · th 2 · base 41,5 · peso 3,95;
- R: s 1,06 · asp 1,15 · th 5,43 · base 62,5 · peso 3,9;
- E: s 0,96 · asp 1,34 · th −4 · base 75,5 · peso 4,25;
- P: o da J, idêntico.

**Hierarquia P/D.** Altura do D 0,908 da do P, traço 0,941, área 0,895. Na J o D tinha 0,85 da altura do P; na K3.1, 0,98.

**Ondulação radial.** Passos 22°, 20°, 28° e 18°.

**Espaçamento óptico no ícone** (menor distância / vão médio, px):

| | P–O | O–D | D–R | R–E | amplitude dos menores |
|---|---|---|---|---|---|
| J | 1,70 / 4,57 | 1,98 / 3,41 | 1,67 / 3,57 | 1,46 / 3,89 | 0,52 |
| **K3.2** | 1,86 / 4,48 | 1,98 / 3,38 | 1,90 / 3,35 | 1,67 / 4,05 | **0,31** |
| ROTTEN | 1,96 / 3,44 | 2,02 / 3,50 | 1,90 / 3,73 | 1,59 / 2,36 | (E–N 0,79) |

Valores com 3 casas decimais em `parametros/medidas_matriz_K3.2.json`.

**Centro e proximidade.**
- Miolo (y 42–77, x 82–114): massa de letra **353,0 px²** (J 196,7). Brancos: 309 px no ícone e 310 no cut-in.
- D–caveira **3,01 px** (J 6,8; K3.1 1,9; ROTTEN O 3,97 / R 4,55).
- R–mão **2,37 px** (J 8,6; ROTTEN R 1,88 / E 2,43).
- O–caveira 3,62.

**Contorno.**
- Anel vermelho de 1,5–3 px em volta das letras: 51,6 % opaco (579 px).
- O vermelho (239,0,0,255) está presente.
- Diferença para a J: 1928 px, todos dentro das regiões do lettering.

## 4. Pequeno 64×48 (candidato)

Método aprovado, sem ajuste novo (`METODO…` §2):
1. pequeno base pelo método dos Records, com base, paleta e enquadramento EN;
2. redução em luz linear, usada só como referência;
3. refino **localizado**: os valores da redução linear entram só no miolo dos traços (cobertura ≥ 0,65 em [0:80, 50:128]).

| | K3.2 | J (formalizado) |
|---|---|---|
| px do miolo refinado / trocados pelo refino | 149 / 116 | 145 / 107 |
| cores | 238 (⊂ paleta EN) | 235 |
| px ≠ pequeno J | 387 | — |
| brancura no vão P–O / O–D / D–R / R–E (**maior = mais fechado**) | 106,5 / 132,8 / 78,1 / 137,7 | 94,6 / 130,5 / 122,3 / 107,6 |
| idem, base sem refino | 106,5 / 126,0 / 76,7 / 134,6 | — |
| miolo das letras P O D R E | 211,4 / 185,5 / 191,1 / 190,9 / 196,0 | 212 / 187 / 194 / 179 / 188 |
| ROTTEN (EN, no jogo): R–O / O–T / T–T / T–E / E–N | 117,3 / 168,5 / 131,8 / 153,6 / 161,5 | |

- **Comparação com a simulação apresentada:** idêntico pixel a pixel (0 px).
- **Pior vão:** 137,7, a 31 pontos do pior do ROTTEN (168,5) e a 48–74 do miolo das letras.
- **D–R:** ver §6.2. A diferença desse vão é contraste por fase da grade, não largura. Por decisão do Mike, nada foi alterado.

## 5. Cut-in 128×128 (A candidata principal; B experimental)

**Método.** A camada LIMPA do "Pegou!" (`camada_pegou.npz`, sha256 3ea7cb81…, sem alteração) é recomposta sobre a matriz:
`cut_pm = Pegou_pm + (1 − α)·matriz_pm`.
- Os opacos do Pegou são os bytes do cut aprovado.
- Quantização `paleta_refinada`, com 49 cores fixas dos opacos e 207 vagas; erro médio 0,71.
- Tipografia, posição, tamanho, gradiente, contorno branco e sombra cinza do "Pegou!" ficam exatamente os da camada aprovada.

**A × J.**
- 2404 px diferem. A matriz mudou O, D, R, E e 5 px de canal; o resto é requantização da paleta do cut-in.
- Os mapas mostram a diferença concentrada no lettering, mais ruído de paleta disperso abaixo de 18,4 do exato.

**Os 6 px de sombra — comparação reconfirmada** (`medidas.json → comparacao_AB_seis_px`; folha `K3.2_deriv_6b`):

| px (y,x) | camada limpa | mediana dos cut-ins com fundo vazio | cut aprovado | A | B | experimental |
|---|---|---|---|---|---|---|
| (127,57) | 80,7 | 79,0 | 86 | 81 | 50 | 58 |
| (119,125) | 126,5 | 124,5 | 126 | 128 | 114 | 110 |
| (117,126) | 125,4 | 124,0 | 126 | 128 | 114 | 110 |
| (127,67) | 68,5 | 65,0 | 69 | 81 | 50 | 58 |
| (127,68) | 31,0 | 26,0 | 25 | 25 | 25 | 19 |
| (87,127) | 29,5 | 25,0 | 25 | 25 | 25 | 19 |

Soma das |Δα| nos 6 px:

| régua | A | B |
|---|---|---|
| ao cut aprovado | **21** | 79 |
| à mediana dos cut-ins de fundo vazio | **26,5** | 65,5 |
| à camada limpa | **27,4** | 83,6 |

- **Idêntico à J.** Os 6 px ficam fora das letras e a sombra é a mesma camada.
- **A fica mais perto nas três réguas.** B difere de A em 4 px: os dois últimos caem no mesmo cinza 25 da paleta.
- **B** = só alternativa experimental documentada.
- Nenhuma correção forçada.

## 6. Pontos analisados nesta etapa

### 6.1 Correção da interpretação da métrica de vãos (errata registrada nas rodadas K e K3.1)
- "Brancura no vão" = G·α/255 do pequeno no ponto médio do menor segmento entre duas letras vizinhas. Escala 0–255; **maior = mais
  fechado**.
- Na rodada K eu li a escala ao contrário e disse que a K3 tinha "a melhor separação no pequeno". Isso estava errado: a K3 tinha os vãos
  O–D e D–R mais fechados.
- A errata está em `podre_lettering_K_03dez/ERRATA_03dez.md` e em `podre_lettering_K3.1_03dez/LEIA-ME.md` §3. O LEIA-ME original da rodada
  K foi preservado.

### 6.2 Espaçamento do pequeno pelo perfil completo (`parametros/podre_lettering_K3.2_conferencia_03dez__perfis.json`)
A métrica antiga lê um único ponto. O perfil mede o vão inteiro.

| K3.2 (px do pequeno) | P–O | O–D | D–R | R–E |
|---|---|---|---|---|
| distância geométrica | 0,70 | 0,74 | 0,71 | 0,63 |
| largura a meia profundidade | 1,05 | 0,84 | 0,92 | 0,96 |
| profundidade | 101 | 105 | 129 | 75 |

- O D–R **não é mais largo**: tem a mesma distância geométrica e a mesma largura visual.
- Ele é só mais escuro, porque cai alinhado com uma coluna de pixels da grade (fase da grade).
- Referências de largura: J 0,84–0,96 · K3.1.1 0,82–1,09 · ROTTEN 0,82–1,06.
- O Mike conferiu as folhas e decidiu **não alterar o D–R** por causa dessa diferença de contraste.

### 6.3 Classificação dos canais e critério de correção (`canais_podre_03dez.py`)
A régua vem do ROTTEN, medida na mesma geometria: largura w = d1 + d2.
- w < 3 px → α ≥ 191;
- 3 ≤ w < 4 → α ≥ 104;
- w ≥ 4 → fios transparentes naturais.

Classes, na ordem:

| classe | condição | ação |
|---|---|---|
| antisserrilhado | cobertura de letra > 0,02 | preserva |
| quantização | \|α − α calculado\| > 16 | corrige para o calculado |
| boca do canal | componente de α < 128 (8-conexo) alcança w ≥ 4,5 ou 2ª letra > 4 px | preserva |
| fio largo | w ≥ 4 | preserva |
| transição de contorno | α ≥ mínimo do ROTTEN − 24 | preserva |
| descontinuidade | filete presente, abaixo da faixa | corrige |
| furo | sem filete, w < 4, abaixo da faixa | corrige |

- **Correção:** média ponderada por alfa dos vizinhos de contorno vermelho puro (R ≥ 200, G e B ≤ 16, α ≥ 128), levada à cor existente mais
  próxima (sem cor nova).
- **K3.2:** 5 correções:

  | px | classe | α antes → depois | cor depois |
  |---|---|---|---|
  | (23,70) | descontinuidade | 112 → 251 | (239,0,0,251) |
  | (26,67) | furo | 8 → 221 | (239,0,0,221) |
  | (26,68) | descontinuidade | 103 → 236 | (243,0,0,236) |
  | (29,84) | descontinuidade | 109 → 254 | (241,0,0,254) |
  | (36,82) | furo | 48 → 241 | (239,0,0,241) |

- Depois da correção: boca do canal 55, fio largo 17, transição 7, **0 defeitos**.
- A J, pela mesma régua, teria 4 descontinuidades: (23,70), (28,83), (29,83) e (51,106). Ficam só registradas; a J não foi tocada.

## 7. Folhas (`folhas/`; cópias em `IF/folhas/`)

| folha | conteúdo |
|---|---|
| `K3.2_deriv_1` | JP × EN × J × K3.2: ícone, pequeno e cut-in A, a 1× nos 4 fundos e a 3× em cada fundo |
| `K3.2_deriv_2` / `_3` | ícone / cut-in a 6× nos 4 fundos (JP × EN × J × K3.2) |
| `K3.2_deriv_4` | pequeno: JP × EN × J × base × linear (descartado) × K3.2; 6×, letras 12×/24×, mapas |
| `K3.2_deriv_5` | cut aprovado × J × A × B; 1×, 3×, 6×, região do Pegou; mapas |
| `K3.2_deriv_6a` / `_6b` | Pegou isolado (A e B, 4 fundos); os 6 px a 24× com o alfa escrito |
| `K3.2_deriv_7` | detalhes JP × EN × J × K3.2: lettering, P × personagem, rosto, fumaça, pé do P, junções, mão e caveira |
| `K3.2_deriv_8` | **derivados J × K3.2 lado a lado** (ícone, pequeno, cut-in A) com os mapas de diferença |
| `K3.2_deriv_9` | **espaçamento** (pares a 24× no ícone e no cut-in), **ocupação do miolo**, **canais vermelhos** (5 correções a 12× e 16×: antes × depois, ícone × cut-in) |
| `K3.2_deriv_10` | pequeno J × K3.2: 1×, 6× nos 4 fundos, letras 12×/24×, mapa |
| `K3.2_deriv_11` | **tabela técnica definitiva** |
| `K_1`–`K_8`, `K3.1_1`–`_9`, `K3.2_1`–`_9`, `K3.2_conferencia_1`–`_7` | folhas das rodadas K, K3.1, K3.2 e da conferência (sem alteração) |

PNGs nativos: os canônicos na raiz; as versões intermediárias em `camadas/` (K1, K2, K3, K3.1, K3.1.1, K3.2 antes dos canais).
Mapas de diferença em `mapas/`.

## 8. Evolução J → K3.2 (03/12, noite)

### 8.1 Ponto de partida e intenção do Mike
- A J (família condensada) foi aprovada e formalizada no 22NOV_ao, com o ícone, o pequeno e o cut-in A.
- Depois disso o Mike enviou um retoque (`referencias/mike/ORN149_retoque_K_Mike_03dez.png`, md5 0a2d9b39…). A intenção declarada era
  **preencher o miolo**, o vazio entre o lettering, a mão e a caveira, com espaçamento óptico coerente e o ROTTEN original como referência.
- No retoque, P e O ficam iguais e D, R e E descem (D ≈ +4,5 px, R ≈ +3,5, E ≈ +2,5).

### 8.2 Rodada K: K1, K2, K3 (`podre_lettering_K_03dez/`)
Método:
- mesmo render da J (base do anexo 25, uma reamostragem por letra);
- P idêntico à J;
- regiões protegidas byte a byte iguais;
- `layout_miolo`: letras a ≥ 1,25 px da personagem e da caveira, acima de y 77.

| | ideia | miolo px² | menores P–O/O–D/D–R/R–E |
|---|---|---|---|
| K1 | retoque à risca | 275,6 | 1,70/1,86/1,74/1,25 |
| K2 | arco até a mão, D alto | 366,5 | 1,88/2,13/1,94/1,68 |
| K3 | O mais alto, D e R maiores | 341,5 | 1,86/2,14/1,90/1,67 |

- Uma 1ª passada saiu com o espaçamento fora do padrão do ROTTEN e foi preservada como rascunho (`_v1_rascunho`).
- **K3 escolhida pelo Mike.** Ficou um resíduo: o px (23,70), α 112, que lia como ponto escuro no canal P–O.

### 8.3 K3.1 — correção do (23,70)
- Correção só desse px: média dos vizinhos do próprio canal, levada à cor existente → (239,0,0,251).
- 1 px de diferença para a K3.
- A **auditoria estrita** dos canais achou 17 px de α < 128 em canais (J 8, EN 3). Ficaram para etapa própria.
- A métrica do pequeno foi esclarecida e corrigida (§6.1).

### 8.4 Auditoria dos canais → K3.1.1
- Os 17 px foram classificados um a um pela régua do ROTTEN (§6.3): 6 bocas de canal (fios do vórtice), 3 transições de contorno e
  **8 defeitos reais** (5 descontinuidades e 3 furos).
- A varredura completa da K3.1 deu 49 bocas, 16 fios em canal largo, 10 transições e os mesmos 8 defeitos.
- K3.1.1 = K3.1 + 8 correções; letras idênticas à K3.1.
- Três versões intermediárias foram descartadas:
  - margem 24 ausente: um α 190 era "corrigido";
  - vizinhos rosados entravam na média;
  - 4-conexidade cortava o fio diagonal em (63,103).

  Estão em `historico/…tar` → `_descartados_scratchpad_03dez/`.

### 8.5 K3.2 — refino do D
- Pedido do Mike: D discretamente menor (29,5–30,5 px), mantendo o centro, o respiro da caveira, o protagonismo do P, a ondulação e o
  espaçamento ROTTEN.
- Foram medidas 12 variantes de D e 5 alvos de espaçamento (`parametros/podre_lettering_K3.2_03dez__medidas.json`).
- Escolha: D 29,75 px (91 % do P), base 47,0, alvo O–D 2,1. Com isso:
  - caveira a 3,0 px;
  - menores todos dentro da faixa do ROTTEN, amplitude 0,31;
  - miolo 353 px².
- O alvo 1,85 foi descartado porque fechava o O–D do pequeno (144,8).
- Canais: 5 correções pela mesma regra; o (23,70) dá a mesma cor da correção manual da K3.1.

### 8.6 Conferência e escolha definitiva
- Folhas de leitura JP × EN × J × K3.1.1 × K3.2 e o perfil completo dos vãos do pequeno (§6.2).
- O Mike **aprovou definitivamente a K3.2** em 03/12, no lugar da J. A aprovação inclui:
  - desenho, tamanhos, posições, inclinações, pesos e contraformas;
  - a hierarquia P/D;
  - a ondulação radial e o espaçamento óptico;
  - a ocupação do centro e a proximidade da mão e da caveira;
  - os espaços negativos;
  - as 5 correções de canal e os fios do vórtice preservados;
  - a decisão de não alterar o D–R.

### 8.7 Esta consolidação
- Derivados gerados com o mesmo código da J (`podre_derivados_F1_03dez.py`, sem alteração; só as constantes mudam).
- Auditoria, folhas e documentação feitas.
- Plano de substituição no manifesto **preparado, não executado**.

## 9. Limitações e decisões
- **Isolados da pré-validação:** os 3–4 px "isolados" são ruído de paleta de diferença 3, o mesmo tipo da J. Não foram corrigidos.
- **Pequeno:** D–R mais escuro por fase da grade (§6.2), sem alteração por decisão do Mike. Os dois px de α 1 da coluna 47 vêm da base EN.
- **Cut-in:** a requantização a 256 cores espalha diferenças ≤ 18,4 do exato por toda a imagem, como na J.
- **Hashes em `historico/INDICE_HISTORICO.tsv`:** o tar da J (33 MB) não foi duplicado; ele já contém as consolidações anteriores e
  fica no lugar.
- **Métodos novos sem aplicação retroativa:** canais e `layout_miolo` não foram aplicados a outros Records, nem à J ou ao D1.
- **PPSSPP:** não testado.
