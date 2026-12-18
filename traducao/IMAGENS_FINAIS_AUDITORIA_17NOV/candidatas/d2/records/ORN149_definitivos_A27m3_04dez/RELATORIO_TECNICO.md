# ORN149 PODRE — relatório técnico da consolidação da matriz A27m3 (04/12)

**Estado.**
- **A27m3** = a A27m2, aprovada artisticamente pelo Mike em 04/12, com **exatamente 5 px** de canal vermelho corrigidos (opção B, autorizada
  pelo Mike). Não houve nenhuma alteração artística.
- **A27m3, pequeno e cut-in:** CANDIDATOS. Aguardam a aprovação final do Mike; nenhuma aprovação está registrada.
- **A27m2** (`../ORN149_definitivos_A27m2_04dez/`), **K3.2** e **J:** preservadas e intocadas. A K3.2 não entra no manifesto.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com a J. A A3 não foi alterada.
- **PPSSPP não testado.**
- **Auditoria:** as mesmas **20 verificações** da A27m2, todas ok (**20/20**), mais **9/9** verificações da correção. Nenhum defeito concreto.

Documentos: métodos em `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` (§6.11 novo); plano da formalização em `PREPARACAO_FORMALIZACAO.md`; teste no
jogo em `PROCEDIMENTO_PPSSPP_ORN149.md`. Relatório da A27m2, com a auditoria que encontrou o defeito: `parametros/A27m2cons/` e `historico/`.

## 1. Arquivos (0444)

| arquivo | estado | dim. | cores | transp. | cor transparente | bytes | sha256 | md5 |
|---|---|---|---|---|---|---|---|---|
| `ORN149_ornament.png` | **matriz A27m3 CANDIDATA** (cópia byte a byte) | 128×128 | 255 | 2906 | (255,255,255,0) | 23217 | 84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90 | 871a5a95e091a44653685500787c518a |
| `ORN149_main.png` | derivado CANDIDATO | 64×48 | 238 | 1096 | (238,0,0,0) | 5500 | 48324bca3b1669b33954178ae9e244310cf9a872df0e7b7bbe3099ed26566991 | 5bbe0aee9d0e78a39611ff0e05883b94 |
| `CUT_ORN149.png` (A) | derivado CANDIDATO, candidata principal | 128×128 | 256 | 2233 | (221,0,0,0) | 22674 | 881069bf7bbd2904bd00975f36258e4d662212bf7cd8e3168d7bc45d603b3c60 | 80d7905ca887d24e0d7463d2bba1d70b |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental documentada | 128×128 | 256 | 2233 | (221,0,0,0) | 22674 | d20faf1a3868092752f31eee6548737e2118177708fb138ff8718c151ce91724 | 5e1a4da69435fd60f8e70a9ccf879ea0 |

**Origens.**
- **Matriz:** `../podre_lettering_J_A27m3_04dez/A27m3/ORN149_ornament_J_A27m3.png`, gerada como cópia da A27m2 (cbe8a72b…) com os 5 px
  alterados. Não houve regeneração, reamostragem, requantização nem filtro. O PNG é RGBA sem paleta embutida, então só os 5 px mudam.
- **Derivados:** `../podre_derivados_A27m3_04dez/`, com o mesmo pipeline. Pequeno e cut-in A são idênticos byte a byte às simulações da
  rodada A27m3.

**Reprodutibilidade.**
- Um ensaio da A27m3 em pasta temporária deu os mesmos bytes (`cmp` na matriz, nas simulações, no mapa e no `medidas.json`).
- O derivado sai igual à simulação, pelo próprio script.

A matriz aprovada artisticamente (A27m2) e os derivados dela estão em `referencias/A27m2_aprovada_artisticamente/`, para comparação.

## 2. Auditoria técnica (`conferencia_tecnica.json`; script `scripts/conferir_ORN149_definitivos_A27m3_04dez.py`)

Somente leitura. **As mesmas 20 verificações da auditoria da A27m2: 20/20 ok.**

| ponto | resultado |
|---|---|
| Arquivos | 128×128 / 64×48 / 128×128; 255 / 238 / 256 cores; 1 cor transparente por arquivo, a canônica do formato (a do arquivo J); alfa 0–255; ciclo GIM formato 5 idêntico nos 4 arquivos |
| Matriz | sha256 e md5 completos conferidos; bytes idênticos à origem |
| 4 px do último retoque do Mike (A27m2) | presentes com os valores registrados; nenhum deles coincide com os 5 px |
| Cadeia | A27m3 × A27_peP só nas áreas de correção da A27m, nos 4 px e nos 5 px (0 fora) |
| 19 px do Mike (haste e topo do P) | idênticos; haste x 54 contínua, clara e opaca |
| Pé do P | o da A27_peP, 0 px diferentes no pé branco |
| O | o da A27r, mais os 3 px da base; dos 5 px, os que caem na zona do O são de canal |
| Caveira e personagem | caveira = J transladada (1, −1); personagem = J, exceto os 3 px (30–32, 51) da A27m |
| Junção P–cabeça e borda vermelha | 0 px escuros encostando no P; borda contínua em 15 linhas (ícone e cut-in A) |
| Fundo acima do P | 0 px de alfa 0; emenda 192 ≤ p99 do vórtice (194,3) |
| Espaçamento | P–O 1,86/4,56 · O–D 1,95/3,32 · D–R 1,67/3,57 · R–E 1,46/3,89 = A27m2 |
| **Canais vermelhos** | **0 descontinuidade, 0 furo, 0 quantização** (A27m2: 4 + 1). Restam boca do canal 36, fio largo 20 e transição de contorno 4, que são as ocorrências naturais |
| Transparências e defeitos | 2906 transparentes, 6085 parciais, 7393 opacos (A27m2: 2906 / 6087 / 7391; os 2 px que ficaram opacos são (32,84) e (37,98)); 0 brancos soltos, 0 buracos de 1 px, 0 picos; 16 alfa-parciais cercados, todos brancos α ≥ 242 |
| Pequeno | colunas 48–63 transparentes; alfa e paleta dentro dos do EN; 1 componente; 0 px soltos |
| Legibilidade do pequeno | brancura nos vãos P–O 133,8 · O–D 101,1 · D–R 136,6 · R–E 139,8 (A27m2: 132,3 / 101,1 / 134,4 / 139,8); miolo 184–208; pior vão 139,8 |
| Derivados = simulações | pequeno e cut-in A idênticos byte a byte às simulações da A27m3 |
| Cut-in A e B | "Pegou!" opaco = cut aprovado; 0 vermelho do fundo antigo; camada limpa com 1 componente, 0 soltos, 0 rosados; erro × composição exata médio 0,71, máx. 18,2 |
| 6 px A × B | B difere de A só nesses px. Soma \|Δα\|: ao cut aprovado A 21 × B 79; à mediana A 26,5 × B 65,5; à camada A 27,4 × B 83,6 — iguais aos da A27m2, da K3.2 e da J. A mais fiel |

**Verificações da correção: 9/9 ok.**
- A27m3 × A27m2 = exatamente os 5 px autorizados, com os valores registrados. 0 alterações fora deles.
- Retoques do Mike íntegros: os 19 px da A27m e os 4 px da A27m2.
- Canais contínuos: 0 descontinuidade, furo ou quantização.
- As 60 ocorrências naturais de canal (fios do vórtice: boca 36, fio largo 20, transição 4) estão byte a byte iguais à A27m2.
- Nenhum defeito novo e nenhuma cor nova (255 cores, as da A27m2).
- Cut-in A e B × A27m2 só nos 5 px.
- Pequeno × A27m2: 9 px, todos a ≤ 4,53 px (do ícone) de um px corrigido. A redução 128 → 48 junta cerca de 2,7 px do ícone em cada px do
  pequeno.
- 6 px A × B iguais aos da A27m2.

### 2.1 Os 5 px: origem, valores e critério individual

**Critério.** É o da K3.2, com o código `canais_podre_03dez.corrige` sem alteração.
- **Régua do ROTTEN original:** em canal com menos de 3 px de largura, alfa ≥ 191; de 3 a 4 px, alfa ≥ 104.
- **Novo valor:** média ponderada por alfa dos vizinhos 8-conexos que são **contorno vermelho puro** (R ≥ 200, G e B ≤ 16, α ≥ 128), fora das
  letras e fora dos outros 4 px defeituosos.
- **Cor final:** a cor **já existente** na imagem mais próxima; erro ≤ 3 níveis.
- **Sem regra global.** A lista de entrada são exatamente os 5 px classificados como defeito, e o script recusa qualquer diferença fora
  deles.

| px | canal (largura) | classe | mín. ROTTEN | origem | α J transl. | A27m2 (RGBA) | média dos vizinhos | A27m3 (RGBA) | vizinhos usados |
|---|---|---|---|---|---|---|---|---|---|
| (38, 98) | D–R (3,03 px) | furo | 104 | render da A27 | 190 | 239,0,0,11 | 242,1 / 2,0 / 2,0 / 250,8 | **242,4,5,252** | (37,99) (38,97) (38,99) (39,97) |
| (37, 98) | D–R (2,66 px) | descontinuidade | 191 | render da A27 | 202 | 239,0,0,111 | 243,0 / 2,0 / 2,0 / 255 | **244,0,1,255** | (36,98) (37,99) (38,97) (38,99) |
| (25, 72) | P–O (2,13 px) | descontinuidade | 191 | render da A27 | 202 | 242,0,0,109 | 240,3 / 0 / 0 / 227,5 | **239,0,0,228** | (24,72) (24,73) (25,73) (26,71) |
| (28, 69) | P–O (2,36 px) | descontinuidade | 191 | render da A27 | 193 | 239,0,0,111 | 241,5 / 2,5 / 2,5 / 244,4 | **239,1,0,243** | (27,70) (28,68) (28,70) (29,68) (29,69) |
| (32, 84) | O–D (2,53 px) | descontinuidade | 191 | herdado da J | 149 | 241,1,1,162 | 242,3 / 4,7 / 4,7 / 255 | **243,4,4,255** | (31,85) (33,83) (33,84) |

**Origem.**
- Os quatro primeiros surgiram no render do reposicionamento (A27, anexo 27), que recalculou o contorno com as letras 3 px abaixo e 1 px à
  direita. Ficaram iguais até a A27m2.
- O (32,84) já vinha da J.

**Leitura individual.**
- **(38,98) e (37,98):** eram o risco escuro de 3 px no meio do canal D–R. O canal fica vermelho contínuo, como na J (190/202) e no
  ROTTEN.
- **(25,72) e (28,69):** eram pontos semitransparentes no canal P–O, entre a perna do P e o O. Ficam no alfa dos vizinhos de contorno
  (228 e 243).
- **(32,84):** completa o contorno opaco entre o O e o D. Os 3 px de cima, (29–31, 84), são a **boca do canal**, aberta para fora (α 8/8/26).
  Eles são uma transparência natural e ficam como estão.

**Observação apresentada ao Mike, não alterada.**
- O (39,98), α 112, logo abaixo do furo, é "transição de contorno" pela régua (canal de 3,13 px, mínimo 104) e não é defeito.
- Na A27m2 ele era a ponta de baixo do risco 111/11/112. Com os dois px de cima fechados, ele passa a ser o único px de α < 200 cercado de
  α ≥ 200 naquela região.
- Na J transladada ele era 228. Está fora dos 5 px autorizados e por isso não foi tocado. Na folha `m3_5`, a 24× sobre preto, aparece como
  vermelho um pouco mais escuro.
- Os outros dois isolados, (52,108) α 187 e (59,105) α 139, já existiam na A27m2 e vêm da J (196 e 162).

**Pré-validação para o `VALIDACAO_TECNICA.tsv`** (`preparacao_formalizacao/prevalidacao_tecnica.json`, só leitura):

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico | GIM sha256 (bruto) |
|---|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 255 | 5 | 0 | 10159 | 2 | 0 | OK | f486bc73… |
| pequeno | sim | 0–255 | 238 | 5 | 0 | 3020 | 0 | 0 | OK | 8167c888… |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15111 | 3 | 0 | OK | 11afcfff… |

Os isolados são os mesmos da A27m2: ruído de paleta invisível dentro do branco das letras, (15,60) e (28,89), e a sombra (37,17) no
cut-in.

## 3. Medidas da matriz (A27m3 = A27m2 nestes pontos)

**Posição** (anexo 27, referência pintada pelo Mike):
- lettering = o da J transladado **3 px para baixo e 1 px para a direita**;
- caveira = a da J transladada **1 px para baixo e 1 px para a esquerda**.

**Letras** (caixas na grade 8×):

| | topo | base | esq. | dir. |
|---|---|---|---|---|
| P | 10,25 | 43,00 | 53,75 | 72,75 |
| O | 23,88 | 44,50 | 68,50 | 83,50 |
| D | 16,62 | 44,62 | 81,25 | 101,25 |
| R | 35,25 | 57,00 | 94,62 | 110,25 |
| E | 41,12 | 67,62 | 104,88 | 123,50 |

- Margem direita do E: 4,5 px. Folga E–"Pegou!" no cut-in: 11,38 px.

**Folgas e retoques.**
- P à cabeça 0,80 px. Borda vermelha contínua, com o piso de contorno da A27m.
- O–caveira 2,12 px.
- Retoques do Mike: 19 px na A27m (haste e topo do P) e 4 px na A27m2 (topo do D e base do O).

**Paleta.** 255 cores, nenhuma cor nova em relação à cadeia A27 → A27m2 → A27m3.

## 4. Pequeno 64×48 (candidato)

Método aprovado (`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §2): base e paleta dos Records (enquadramento EN) e refino em luz linear só no
miolo (cobertura ≥ 0,65).

| | A27m3 | A27m2 |
|---|---|---|
| px do miolo / trocados pelo refino | 139 / 105 | 139 / 103 |
| cores | 238 | 239 |
| transparentes | 1096 | 1096 |
| px ≠ pequeno J | 507 | 507 |
| brancura P–O / O–D / D–R / R–E | 133,8 / 101,1 / 136,6 / 139,8 | 132,3 / 101,1 / 134,4 / 139,8 |

- Em relação ao pequeno da A27m2, mudam 9 px, todos na região dos 5 px corrigidos.
- Os canais P–O e D–R ficam um pouco mais vermelhos, porque o vermelho do contorno passa a ser contínuo. O vão continua bem abaixo do miolo.

## 5. Cut-in 128×128 (A candidata principal; B experimental)

- **A:** camada limpa do "Pegou!" (3ea7cb81…) sem alteração, recomposta sobre a A27m3. Difere do cut-in A da A27m2 só nos 5 px.
- **B:** A com os 6 px de sombra no alfa experimental. Também difere da B da A27m2 só nos 5 px.
- A comparação dos 6 px está no §2; nenhum ajuste novo.

## 6. Pontos analisados nesta etapa

- A A27m3 é uma correção técnica pontual. A auditoria repete as 20 verificações da A27m2, sem afrouxar critério, e acrescenta as da
  correção.
- A classificação dos canais usa o alfa da própria imagem (classe "quantização" não se aplica). As ocorrências naturais são comparadas byte
  a byte com a A27m2.

## 7. Folhas (`folhas/`; cópias em `IF/folhas/`; PNGs nativos em `folhas/nativos/`)

| folha | conteúdo |
|---|---|
| `m3_1` | JP × EN × J × A27m2 × A27m3, os 3 formatos a 1× (4 fundos) e 3× (cada fundo) |
| `m3_2` / `m3_3` | ícone / cut-in a 6× nos quatro fundos |
| `m3_4` | **os 5 px antes e depois, individualmente, a 24×**, em preto, xadrez, branco e cinza (alfa escrito no px) |
| `m3_5` | canais: A27m2 × A27m3 × ROTTEN original (lettering 12×), mais a observação (39,98) |
| `m3_6` | mapa exato dos 5 px alterados |
| `m3_7` | A27m2 × A27m3 lado a lado (ícone 3× e lettering 12×, 4 fundos) |
| `m3_8` | derivados da A27m2 × derivados da A27m3 (pequeno, cut-in A e B), com mapas |
| `m3_9` | os 6 px de sombra a 24× |
| `m3_10` | tabela completa da auditoria técnica |

## 8. Evolução J → A27m3 (cópia do relatório da A27m2, §8, com a etapa 8.11 acrescentada)

### 8.1 Rodada K e K3.2 (03/12, noite)

Detalhe completo: `../ORN149_definitivos_K3.2_03dez/RELATORIO_TECNICO.md` §8, também em `historico/`.

- A partir da J, a rodada K (K1, K2, K3) refez a composição do miolo (`layout_miolo`), mudando o D (menor e reposicionado) e ajustando
  O, R e E pela família das letras.
- A K3.1 corrigiu o (23,70).
- A auditoria dos canais criou a régua do ROTTEN e a classificação de canais (`canais_podre_03dez.py`). Cinco px de canal foram
  corrigidos (descontinuidade/furo).
- A K3.2 refinou o D. Foi aprovada pelo Mike em 03/12 e consolidada em `../ORN149_definitivos_K3.2_03dez/`.
- A troca das 3 linhas no manifesto foi preparada, mas não executada.

### 8.2 Volta à composição tipográfica da J (04/12)

O Mike decidiu manter o desenho tipográfico da J e trabalhar só a posição: o PODRE e a caveira deviam ocupar melhor o centro. Por isso
todas as rodadas de 04/12 partem da J, não da K3.2.

### 8.3 Descida vertical (`../podre_lettering_J_desce_04dez/`)

- J_d2, J_d3 e J_d4: descidas de 2, 3 e 4 px. Controle com dy = 0 reproduz a J byte a byte.
- Problema: o contorno da cabeça desce na diagonal. Com 4 px na vertical, o P encostava na cópia EN da cabeça (folga 0,00 px; 1,78 px²
  recortados) e a caveira entrava na zona da cópia EN perto da mão.

### 8.4 Refino de posição R1/R2/R3 (`../podre_lettering_J_refino_04dez/`)

- Lettering transladado na diagonal (4 px abaixo e 2 px à direita na R1 e R2; 3 e 1 na R3), acompanhando cabeça e ombro.
- Caveira movida **dentro da cena do compositor** (fundo e máscara), não colada depois.
- R2 recomendada: folga do P 1,19 px, sem mordida.
- Errata registrada: na métrica do pequeno, maior brancura = vão mais **fechado**.

### 8.5 Reposicionamento pelo anexo 27 (`../podre_lettering_J_anexo27_04dez/`)

- O Mike pintou a posição desejada no Paint (anexo 27). A captura foi registrada a 3× e alinhada pela personagem.
- A medida sub-pixel deu lettering 2,90 px abaixo e 0,94 px à direita, e caveira 0,97 px abaixo e 1,4 px à esquerda.
- Posições inteiras adotadas: **(3, 1)** e **(1, −1)**.
- A27 = essa posição; A27b = caveira 2 px à esquerda.
- Única intervenção de acabamento: a ponta do O junto à caveira recebeu os valores da J transladada.
- **Descoberta da consolidação A27m2:** o render da A27 introduziu 4 dos 5 px de canal corrigidos na A27m3.

### 8.6 Pé do P (`../podre_lettering_J_A27_peP_04dez/`)

- O pé do P terminava em cunha, herança do retoque do anexo 21.
- Foi refeito abaixo da cintura a partir do pé do R do ROTTEN (EN), medido na máscara 8× e transferido com a razão das cinturas (×1,43 na
  horizontal, 1:1 na vertical).
- Resultado: fundo em "U", sem canto vivo. Só o pé mudou: 26 px, 0 fora da zona.
- Folga do P à cabeça: 0,80 px.

### 8.7 A27r (`../podre_lettering_J_A27r_04dez/`)

**O mais limpo.** Contornos aproximados da elipse ajustada ao próprio O, mantendo área, centro, eixos e ângulo. Folga O–caveira 1,62 →
2,12 px.

**Pé alternativo.** Alargamento menor, em cosseno.

**Faixa acima do P.** Recebeu a J transladada.

**Render aceito só na área local.** Sem essa restrição, a paleta mexia em 65 px distantes.

**Tentativa descartada.** Uma "touca" de vermelho uniforme acima do P virava mancha.

O Mike preferiu manter o pé da A27_peP e aproveitar só o O.

### 8.8 A27m (`../podre_lettering_J_A27m_04dez/`), sobre a A27_peP

**Referência.** Captura pintada pelo Mike (`ORN149_ref_A27peP_branco_P_04dez.png`), registrada a 6× exatos com origem (−22, −8). Cada
px do ícone é a média do miolo 4×4 do bloco 6×6. Exatamente 19 px diferem.

**Intervenções.**
- O da A27r: 412 px na área, 118 mudaram.
- Fumaça do anexo 22, que desceu com as letras e ficou desencontrada do vórtice: recomposta sobre o **fundo limpo** (vórtice sem letras).
  119 px na área, 81 mudaram.
- Os 19 px do Mike, literais, na cor mais próxima da paleta (erro ≤ 3):
  - haste x 54, linhas 29–41, em branco-claro: é o acabamento lateral de luz branca do P;
  - (10, 60–61) escurecidos;
  - (11, 63–67) preenchidos.
- Piso de vermelho por distância ao P (240/226/178/136 a 0,5/1/2/3 px) entre a cabeça e o P: 21 px.
- 3 px da borda da cabeça (30–32, 51) com o brilho do EN.

### 8.9 A27m2 (`../podre_lettering_J_A27m2_04dez/`) — a matriz final

**Referência.** Captura pintada pelo Mike (`ORN149_ref_A27m_D_topo_O_base_04dez.png`), registrada a 6× exatos com o canto em (66, 13).
Exatamente 4 px diferem.

| px | onde | antes (A27m) | depois (A27m2) |
|---|---|---|---|
| (16, 93) | topo do D | 243,0,0,192 | 239,0,0,255 (o furo de alfa no contorno vira vermelho cheio) |
| (43, 72) | base do O | 251,173,173 | 252,189,189 |
| (43, 73) | base do O | 254,243,243 | 252,201,201 |
| (43, 76) | base do O | 242,14,14 | 248,107,107 |

Resultado: a ponta de baixo do O fica mais plana e acompanha o contorno.

### 8.10 Por que a A27m2 é a final (escolha do Mike, 04/12)

- Mantém o desenho tipográfico da J, que o Mike preferiu ao da família K.
- Ocupa melhor o centro, na posição que o próprio Mike desenhou.
- Tem o pé do P arredondado como o R do ROTTEN, o P com acabamento de luz branca junto da cabeça e a borda vermelha contínua.
- Tem o fundo acima do P limpo e o O mais limpo, com mais respiro da caveira.
- Incorpora todos os retoques pintados pelo Mike.

### 8.11 Consolidação A27m2 → auditoria → A27m3 (04/12)

- A auditoria da consolidação A27m2 passou em 19 de 20 verificações. A que falhou foi a dos canais vermelhos: 5 px abaixo da régua do
  ROTTEN. A matriz não foi alterada e o defeito foi apresentado ao Mike.
- O Mike autorizou a **opção B**: corrigir exclusivamente esses 5 px, pelo critério da K3.2, sem nenhuma alteração artística.
- **A27m3** = cópia da A27m2 com os 5 px corrigidos (`../podre_lettering_J_A27m3_04dez/`). Detalhe px a px no §2.1.

## 9. Limitações e decisões

- **(39,98):** ponto isolado de α 112 depois da correção, não defeito pela régua. Fica para decisão do Mike: aceitar, ou autorizar
  especificamente esse 6º px.
- **Formalização, ISO e PPSSPP:** cada passo com autorização própria (`PREPARACAO_FORMALIZACAO.md`, `PROCEDIMENTO_PPSSPP_ORN149.md`).
