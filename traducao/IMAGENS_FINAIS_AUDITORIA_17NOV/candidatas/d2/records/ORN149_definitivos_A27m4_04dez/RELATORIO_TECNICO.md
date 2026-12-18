# ORN149 PODRE — relatório técnico da consolidação da matriz A27m4 (04/12)

> **Atualização 04/12:** a A27m4 (ícone, pequeno e cut-in A) foi **APROVADA DEFINITIVAMENTE** pelo Mike e **formalizada no manifesto
> 22NOV_ap** (`APROVACAO_DEFINITIVA_04DEZ.md`, `FORMALIZACAO_22NOV_ap.md`). PPSSPP não realizado. O "Estado" abaixo descreve a consolidação,
> antes da aprovação.


**Estado.**
- **A27m4** = a A27m3 com **exatamente 1 px** corrigido: o (39,98), no canal vermelho entre o D e o R. A correção foi autorizada pelo Mike.
  A A27m3 é a A27m2 (aprovada artisticamente pelo Mike em 04/12) com 5 px de canal corrigidos. Em relação à A27m2, a A27m4 difere em
  exatamente 6 px. Não houve nenhuma alteração artística.
- **A27m4, pequeno e cut-in:** CANDIDATOS. Aguardam a aprovação final do Mike; nenhuma aprovação está registrada.
- **A27m3** (`../ORN149_definitivos_A27m3_04dez/`), **A27m2**, **K3.2** e **J:** preservadas e intocadas. A K3.2 não entra no manifesto.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com a J. A A3 não foi alterada.
- **PPSSPP não testado.**
- **Auditoria:** as mesmas **20 verificações** da A27m2/A27m3, todas ok (**20/20**), mais as **9 verificações da correção**, adaptadas à
  A27m4, todas ok (**9/9**). Nenhum defeito concreto.

Documentos: métodos em `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` (§6.12 novo); plano da formalização em `PREPARACAO_FORMALIZACAO.md`; teste no
jogo em `PROCEDIMENTO_PPSSPP_ORN149.md`. Relatórios e auditorias anteriores: `parametros/A27m3cons/` (inclui `A27m2cons/`) e `historico/`.

## 1. Arquivos (0444)

| arquivo | estado | dim. | cores | transp. | cor transparente | bytes | sha256 | md5 |
|---|---|---|---|---|---|---|---|---|
| `ORN149_ornament.png` | **matriz A27m4 CANDIDATA** (cópia byte a byte) | 128×128 | 255 | 2906 | (255,255,255,0) | 23217 | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 |
| `ORN149_main.png` | derivado CANDIDATO | 64×48 | 238 | 1096 | (238,0,0,0) | 5499 | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 | eaed456c47452b35974f5909804d2f78 |
| `CUT_ORN149.png` (A) | derivado CANDIDATO, candidata principal | 128×128 | 256 | 2233 | (221,0,0,0) | 22674 | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d | 6673d48b1ed5edb743ca553751499d0f |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental documentada | 128×128 | 256 | 2233 | (221,0,0,0) | 22674 | 1e4f1582c187a04d1377693621f290d8a4755680a7fad738c5b5fa8e913b4d94 | 9e59e6dc7cd3eb6009ca4e94def73685 |

**Origens.**
- **Matriz:** `../podre_lettering_J_A27m4_04dez/A27m4/ORN149_ornament_J_A27m4.png`, gerada como cópia da A27m3 (84d36b9c…) com o px
  (39,98) alterado. Não houve regeneração, reamostragem, requantização nem filtro. O PNG é RGBA sem paleta embutida, então só esse px muda.
- **Derivados:** `../podre_derivados_A27m4_04dez/`, com o mesmo pipeline (`podre_derivados_F1_03dez.py`). Pequeno e cut-in A são idênticos
  byte a byte às simulações da rodada A27m4.

**Reprodutibilidade.**
- Um ensaio da A27m4 em pasta temporária deu os mesmos bytes (`cmp` nos 7 arquivos: matriz, 2 simulações, 2 mapas e 2 `medidas.json`).
- O derivado sai igual à simulação, conferido pelo próprio script.

Referências para comparação: `referencias/A27m3_base/` (matriz e derivados da A27m3) e `referencias/A27m2_aprovada_artisticamente/`.

## 2. Auditoria técnica (`conferencia_tecnica.json`; script `scripts/conferir_ORN149_definitivos_A27m4_04dez.py`)

Somente leitura. **As mesmas 20 verificações da auditoria da A27m2/A27m3: 20/20 ok.**

| ponto | resultado |
|---|---|
| Arquivos | 128×128 / 64×48 / 128×128; 255 / 238 / 256 cores; 1 cor transparente por arquivo, a canônica do formato (a do arquivo J); alfa 0–255; ciclo GIM formato 5 idêntico nos 4 arquivos |
| Matriz | sha256 e md5 completos conferidos; bytes idênticos à origem |
| 4 px do último retoque do Mike (A27m2) | presentes com os valores registrados |
| Cadeia | A27m4 × A27_peP só nas áreas de correção da A27m, nos 4 px e nos 6 px de canal (0 fora) |
| 19 px do Mike (haste e topo do P) | idênticos; haste x 54 contínua, clara e opaca |
| Pé do P | o da A27_peP, 0 px diferentes no pé branco |
| O | o da A27r, mais os 3 px da base e px de canal |
| Caveira e personagem | caveira = J transladada (1, −1); personagem = J, exceto os 3 px (30–32, 51) da A27m |
| Junção P–cabeça e borda vermelha | 0 px escuros encostando no P; borda contínua em 15 linhas (ícone e cut-in A) |
| Fundo acima do P | 0 px de alfa 0; emenda 192 ≤ p99 do vórtice (194,3) |
| Espaçamento | P–O 1,86/4,56 · O–D 1,95/3,32 · D–R 1,67/3,57 · R–E 1,46/3,89 = A27m2 = A27m3 |
| **Canais vermelhos** | **0 descontinuidade, 0 furo, 0 quantização.** Restam boca do canal 36, fio largo 20 e transição de contorno 3 (o (39,98) saiu da lista: α 246, acima do limiar) |
| Transparências e defeitos | 2906 transparentes, 6085 parciais, 7393 opacos (iguais à A27m3: o (39,98) continua parcial); 0 brancos soltos, 0 buracos de 1 px, 0 picos; 16 alfa-parciais cercados, todos brancos α ≥ 242 |
| Pequeno | colunas 48–63 transparentes; alfa e paleta dentro dos do EN; 1 componente; 0 px soltos |
| Legibilidade do pequeno | brancura nos vãos P–O 133,8 · O–D 101,1 · D–R 135,8 · R–E 139,8 (A27m3: 133,8 / 101,1 / 136,6 / 139,8); miolo 184–208; pior vão 139,8 |
| Derivados = simulações | pequeno e cut-in A idênticos byte a byte às simulações da A27m4 |
| Cut-in A e B | "Pegou!" opaco = cut aprovado; 0 vermelho do fundo antigo; camada limpa com 1 componente, 0 soltos, 0 rosados; erro × composição exata médio 0,70, máx. 18,2 |
| 6 px A × B | B difere de A só nesses px. Soma \|Δα\|: ao cut aprovado A 21 × B 79; à mediana A 26,5 × B 65,5; à camada A 27,4 × B 83,6 — iguais aos da A27m3, da A27m2, da K3.2 e da J. A mais fiel |

**As 9 verificações da correção, adaptadas à A27m4: 9/9 ok.**
1. A27m4 × A27m3 = exatamente 1 px, o (39,98), com o valor registrado.
2. A27m4 × A27m2 = exatamente os 6 px autorizados (os 5 da A27m3 e o (39,98)), com os valores registrados. 0 alterações fora deles.
3. Retoques do Mike íntegros (19 px da A27m e 4 px da A27m2); os 5 px da A27m3 iguais.
4. Canais contínuos: 0 descontinuidade, furo ou quantização. Px isolados (α < 200 cercado de α ≥ 200): só (52,108) α 187 e (59,105) α 139,
   que vêm da J (196 e 162) e já existiam na A27m2 e na A27m3.
5. As 59 ocorrências naturais de canal da A27m3 (fios do vórtice: boca 36, fio largo 20, transição 3), fora o próprio (39,98), estão byte
   a byte iguais. As ocorrências naturais da A27m2 também.
6. Nenhum defeito novo (canais, brancos soltos, furos, picos).
7. Nenhuma cor nova: as 255 cores são as da A27m3.
8. Cut-in A e B × A27m3 só no (39,98). Pequeno × A27m3: 4 px, (13,36), (14,36), (14,37) e (15,36), todos a ≤ 3,69 px (do ícone) do (39,98).
   A redução 128 → 48 junta cerca de 2,7 px do ícone em cada px do pequeno.
9. 6 px A × B iguais aos da A27m3 e da A27m2.

### 2.1 O px (39,98): origem, alternativas e critério

**Origem.** Na A27m2, a coluna x 98 do canal D–R tinha o risco 111/11/112 nas linhas 37–39, vindo do render da A27. A A27m3 fechou os
dois px de cima (defeitos pela régua). O (39,98), α 112, ficou como único px de α < 200 cercado de α ≥ 200 naquela região. Pela régua ele é
transição de contorno: canal de 3,13 px, mínimo do ROTTEN 104.

**Vizinhança na A27m3** (alfa):

| | x 97 | x 98 | x 99 |
|---|---|---|---|
| y 38 | 255 | 252 | 255 |
| y 39 | 238 | **112** | 255 (rosado, borda do R) |
| y 40 | 216 | 255 | 255 (rosado) |

A coluna x 97 (238, 216, 202, 216 nas linhas 39–42) é a gradação natural do canal e não foi tocada.

**Critério.** O mesmo dos 5 px da A27m3, com o código `canais_podre_03dez.corrige` sem alteração. O px entra na lista explícita por
autorização do Mike, não pela classe.
- Média ponderada por alfa dos vizinhos 8-conexos de contorno vermelho puro (R ≥ 200, G e B ≤ 16, α ≥ 128), fora das letras.
  6 vizinhos: (38,97), (38,98), (38,99), (39,97), (40,97) e (40,98). Média = 241,6 / 1,4 / 1,5 / **α 245,2**.
- Cor final: a cor já existente mais próxima, **(239,0,0,246)**; erro de paleta 2,6. Nenhuma cor nova.

**Alternativas avaliadas** (folha `m4_4`; não gravadas):

| valor | leitura |
|---|---|
| α 228 (J transladada) | fica abaixo do vizinho da esquerda (238): um leve afundamento no meio do canal |
| α 255 | núcleo duro, sem a gradação que os vizinhos e o ROTTEN mostram |
| **α 246 (escolhido)** | entre o 238 da esquerda e o 252/255 da coluna; continua o contorno sem degrau |

**ROTTEN original** (EN, mesma geometria da régua): nos canais de 3 a 3,5 px, 47 px, mediana α 247, quartil inferior 226, 75º percentil
254. O 246 fica na mediana do acabamento do ROTTEN.

| px | canal (largura) | classe pela régua | mín. ROTTEN | α J transl. | A27m2 | A27m3 (RGBA) | média dos vizinhos | A27m4 (RGBA) |
|---|---|---|---|---|---|---|---|---|
| (39, 98) | D–R (3,13 px) | transição de contorno | 104 | 228 | 241,0,0,112 | 241,0,0,112 | 241,6 / 1,4 / 1,5 / 245,2 | **239,0,0,246** |

### 2.2 Os 6 px em relação à A27m2

| px | canal | A27m2 (RGBA) | A27m3 (RGBA) | A27m4 (RGBA) |
|---|---|---|---|---|
| (38, 98) | D–R, furo | 239,0,0,11 | 242,4,5,252 | 242,4,5,252 |
| (37, 98) | D–R | 239,0,0,111 | 244,0,1,255 | 244,0,1,255 |
| (25, 72) | P–O | 242,0,0,109 | 239,0,0,228 | 239,0,0,228 |
| (28, 69) | P–O | 239,0,0,111 | 239,1,0,243 | 239,1,0,243 |
| (32, 84) | O–D | 241,1,1,162 | 243,4,4,255 | 243,4,4,255 |
| (39, 98) | D–R | 241,0,0,112 | 241,0,0,112 | **239,0,0,246** |

**Pré-validação para o `VALIDACAO_TECNICA.tsv`** (`preparacao_formalizacao/prevalidacao_tecnica.json`, só leitura):

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico | GIM sha256 (bruto) |
|---|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 255 | 5 | 0 | 10159 | 2 | 0 | OK | 20e6f2d0270f546b045071fdcafd3a0858ba8b3107927f4ccbfd907445b4528b |
| pequeno | sim | 0–255 | 238 | 5 | 0 | 3020 | 0 | 0 | OK | dbc16ed185f9aa95a784fe33fe0028d11397518858b935a4172afc3ce81be8c7 |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15111 | 3 | 0 | OK | 22dc94145816437d3e83e3a8403c91503d567c6dc7be50fdd324090d2e9c5955 |
| cut-in B | sim | 0–255 | 256 | 5 | 0 | — | — | — | OK | 26fa7061474dade4276d140c3e14602d81d29277053c7e040b6b74b454a5265a |

Os isolados dessa métrica (px alterado em relação ao JP sem vizinho alterado) são os mesmos da A27m3 e da A27m2: ruído de paleta invisível
dentro do branco das letras, (15,60) e (28,89), e a sombra (37,17) no cut-in.

## 3. Medidas da matriz (A27m4 = A27m3 = A27m2 nestes pontos)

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
- P à cabeça 0,80 px; O–caveira 2,12 px.
- Retoques do Mike: 19 px na A27m (haste e topo do P) e 4 px na A27m2 (topo do D e base do O).
- Paleta: 255 cores, nenhuma cor nova em relação à cadeia A27 → A27m4.

## 4. Pequeno 64×48 (candidato)

Método aprovado (`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §2): base e paleta dos Records (enquadramento EN) e refino em luz linear só no
miolo (cobertura ≥ 0,65).

| | A27m4 | A27m3 |
|---|---|---|
| px do miolo / trocados pelo refino | 139 / 105 | 139 / 105 |
| cores | 238 | 238 |
| transparentes | 1096 | 1096 |
| px ≠ pequeno J | 507 | 507 |
| brancura P–O / O–D / D–R / R–E | 133,8 / 101,1 / 135,8 / 139,8 | 133,8 / 101,1 / 136,6 / 139,8 |

Em relação ao pequeno da A27m3, mudam 4 px, todos junto do (39,98), no canal D–R. Em relação ao da A27m2, mudam 8 px.

## 5. Cut-in 128×128 (A candidata principal; B experimental)

- **A:** camada limpa do "Pegou!" (3ea7cb81…) sem alteração, recomposta sobre a A27m4. Difere do cut-in A da A27m3 só no (39,98).
- **B:** A com os 6 px de sombra no alfa experimental. Também difere da B da A27m3 só no (39,98).
- Os 6 px de sombra estão no §2; nenhum ajuste novo.

## 6. Pontos analisados nesta etapa

- A A27m4 é uma correção técnica de 1 px. A auditoria repete as 20 verificações sem afrouxar critério e adapta as 9 da correção.
- Nenhum problema técnico novo foi encontrado. Nenhum outro px foi alterado.

## 7. Folhas (`folhas/`; cópias em `IF/folhas/`; PNGs nativos em `folhas/nativos/`)

| folha | conteúdo |
|---|---|
| `m4_1` | JP × EN × J × A27m4, os 3 formatos a 1× (4 fundos) e 3× (cada fundo) |
| `m4_2` / `m4_3` | ícone / cut-in a 6× nos quatro fundos |
| `m4_4` | **o (39,98) antes e depois a 24×**, em xadrez, preto, branco e cinza (alfa escrito no px), com as alternativas α 228 e α 255 |
| `m4_5` | canais: A27m2 × A27m3 × A27m4 × ROTTEN original (lettering 12×) e o canal D–R a 24× |
| `m4_6` | A27m2 × A27m3 × A27m4 lado a lado (ícone 3× e lettering 12×, 4 fundos) |
| `m4_7` | mapa de diferenças: A27m4 × A27m3 (1 px) e A27m4 × A27m2 (6 px) |
| `m4_8` | derivados da A27m3 × derivados da A27m4 (pequeno, cut-in A e B), com mapas |
| `m4_9` | os 6 px de sombra a 24× |
| `m4_10` | tabela completa da auditoria técnica, com os hashes |

## 8. Evolução J → A27m4 (cópia do relatório da A27m3, §8, com a etapa 8.12 acrescentada)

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

### 8.9 A27m2 (`../podre_lettering_J_A27m2_04dez/`) — a composição artística final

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
- **A27m3** = cópia da A27m2 com os 5 px corrigidos (`../podre_lettering_J_A27m3_04dez/`). Detalhe px a px em `../ORN149_definitivos_A27m3_04dez/RELATORIO_TECNICO.md` §2.1 (tabela também no §2.2 abaixo).

### 8.12 A27m3 → A27m4 (04/12)

- Na A27m3, o (39,98), α 112, ficou isolado logo abaixo do furo fechado. Pela régua ele é transição de contorno (não defeito), por isso não
  foi tocado e foi apresentado ao Mike.
- O Mike autorizou a correção exclusiva desse px, para dar continuidade ao contorno vermelho do canal D–R, sem impor 255.
- **A27m4** = cópia da A27m3 com esse px corrigido (`../podre_lettering_J_A27m4_04dez/`). Detalhe no §2.1.

## 9. Limitações e decisões

- Nenhum ponto técnico pendente na matriz. Os dois px isolados que restam, (52,108) e (59,105), vêm da J e são transição de contorno pela
  régua; não foram alterados.
- **Aprovação final, formalização, ISO e PPSSPP:** cada passo com autorização própria do Mike (`PREPARACAO_FORMALIZACAO.md`,
  `PROCEDIMENTO_PPSSPP_ORN149.md`).
