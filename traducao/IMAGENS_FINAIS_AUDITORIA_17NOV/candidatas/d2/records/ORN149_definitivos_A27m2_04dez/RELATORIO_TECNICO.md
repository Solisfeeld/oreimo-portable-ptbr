# ORN149 PODRE — relatório técnico da consolidação da matriz A27m2 (04/12)

**Estado.**
- **Matriz A27m2:** aprovada definitivamente pelo Mike em 04/12 como matriz artística final do ORN149, no lugar da J e da K3.2. O
  trabalho artístico do ORN149 está encerrado.
- **Pequeno e cut-in:** derivados da A27m2 pelos métodos aprovados. São CANDIDATOS; nenhuma aprovação deles está registrada.
- **K3.2:** preservada (`../ORN149_definitivos_K3.2_03dez/`) como versão aprovada anteriormente e superada artisticamente. Não entra no
  manifesto.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com os três formatos da J. A A3 não foi alterada.
- **PPSSPP não testado.**
- **Defeito técnico concreto encontrado na auditoria** (§2.1): furo e descontinuidades nos canais vermelhos entre letras. A matriz
  **não foi alterada**; o defeito aguarda decisão do Mike.

Documentos: histórico completo J → A27m2 em §8; métodos para reuso em `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §6; plano da formalização em
`PREPARACAO_FORMALIZACAO.md`; teste no jogo em `PROCEDIMENTO_PPSSPP_ORN149.md`.

## 1. Arquivos (0444)

| arquivo | estado | dim. | cores | transp. | cor transparente | bytes | sha256 | md5 |
|---|---|---|---|---|---|---|---|---|
| `ORN149_ornament.png` | **matriz A27m2 APROVADA** (cópia byte a byte) | 128×128 | 255 | 2906 | (255,255,255,0) | 23214 | cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca | af4c623f9fef0055314d02c35f377d48 |
| `ORN149_main.png` | derivado CANDIDATO | 64×48 | 239 | 1096 | (238,0,0,0) | 5499 | 0a6eb7405e11c754a7f8e13cdbc488e8d9502277c84e87a296987b52a1d06785 | 547aef705a8816974e738659ace3f34f |
| `CUT_ORN149.png` (A) | derivado CANDIDATO, candidata principal | 128×128 | 256 | 2233 | (221,0,0,0) | 22675 | d3702c0beb4c61491338b819c25847182431e3a79c269d55cfa9c7ecc976fd04 | 72e1a97b2b308a6f539980f3c6936b22 |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental documentada | 128×128 | 256 | 2233 | (221,0,0,0) | 22675 | e1a7daaacc111af5b5e066f4d01ba9d78d1bbe35d657ae0a566475d54d0eddf2 | 92c04329f3c23f9f6b2478cb85177268 |

- **Matriz.** Origem: `../podre_lettering_J_A27m2_04dez/A27m2/ORN149_ornament_J_A27m2.png`. Não foi regerada, reamostrada, requantizada
  nem filtrada (`cmp` e hashes completos conferidos).
- **Derivados.** Origem: `../podre_derivados_A27m2_04dez/` (script `podre_derivados_A27m2_04dez.py`, que é o mesmo pipeline da J e da K3.2
  com outras constantes). O pequeno e o cut-in A são **idênticos byte a byte** às simulações apresentadas na rodada A27m2.
- Diferença em px em relação aos derivados K3.2: ícone 2621, pequeno 526, cut-in A 3231, B 3231.

## 2. Auditoria técnica (`conferencia_tecnica.json`; script `scripts/conferir_ORN149_definitivos_A27m2_04dez.py`)

Somente leitura, sem rodada artística. **19 de 20 verificações ok; 1 defeito concreto** (canais vermelhos, §2.1).

| ponto | resultado |
|---|---|
| Identidade da matriz | sha256 e md5 completos conferidos; bytes idênticos à origem |
| Dimensões, paleta, transparência | 128×128 / 64×48 / 128×128; 255 / 239 / 256 cores; 1 cor transparente por arquivo, igual à do arquivo J do mesmo formato (canônica) |
| Alfa | 0–255 nos três; alfa e paleta do pequeno são subconjuntos dos do pequeno EN |
| Ciclo GIM formato 5 (P8) | idêntico nos 4 arquivos (ícone, pequeno, A, B) |
| 4 px do último retoque | A27m2 × A27m = **exatamente** (16,93), (43,72), (43,73), (43,76), cada um com o valor registrado |
| Cadeia de retoques | A27m2 × A27_peP: 244 px, **0 fora** das áreas de correção da A27m e dos 4 px |
| Acabamento branco-claro da haste do P | os 19 px do Mike idênticos aos da A27m; coluna x 54, linhas 29–41, rosa-claro/branco contínuo e opaco |
| Pé do P arredondado | o da A27_peP: 0 px diferentes dentro do pé branco (os únicos px diferentes na zona são os da haste x 54 e 1 px do piso de contorno) |
| O | o da A27r, mais os 3 px da base pintados pelo Mike; nada além disso |
| Junção P–cabeça | 0 px escuros encostando no lado esquerdo do P (ícone e cut-in A); a A27_peP tinha 3 |
| Borda vermelha cabeça–P | 15 linhas conferidas, 0 falhas no ícone e no cut-in A |
| Fundo acima do P | faixa de 3 px acima do topo do P: 0 px com alfa 0, alfa médio 196 (J transladada 182), 9 px < 128 (J 14). Emenda da área refeita: salto máx. 192 ≤ variação natural do vórtice (p99 194,3); o fundo limpo tem 202 no mesmo par |
| Caveira | idêntica à J transladada (1 px abaixo, 1 px à esquerda), incluindo o anel de 1 px; 223 px; topo 46, esquerda 65; distâncias O 2,12 · D 6,45 · R 13,75 · personagem 4,12 · cópia EN 2,24 |
| Personagem | idêntica à J, exceto os 3 px (30–32, 51), a borda da cabeça com o brilho do EN (A27m, item 5) |
| Espaçamento óptico | menor/médio: P–O 1,86/4,56 · O–D 1,95/3,32 · D–R 1,67/3,57 · R–E 1,46/3,89 (= medidas da matriz). D–R e R–E iguais à J; P–O e O–D mudam pelo O da A27r |
| **Canais vermelhos** | **DEFEITO** — ver §2.1 |
| Transparências naturais e defeitos | 2906 transparentes, 6087 parciais, 7391 opacos; 0 brancos soltos, 0 buracos de 1 px, 0 picos de luminância, 0 componentes brancos < 6 px; os 16 alfa-parciais cercados de opacos são todos brancos de α ≥ 242 (antisserrilhado das letras) |
| Pequeno | colunas 48–63 transparentes; 1 componente visível (α > 8), 0 px soltos; os 2 px de α 1 em (6,47) e (8,47) vêm da base EN (iguais no EN e na J) |
| Legibilidade do pequeno | brancura no vão (maior = mais fechado) P–O 132 · O–D 101 · D–R 134 · R–E 140; miolo das letras 184–208; pior vão 140 (J 131, K3.2 138, ROTTEN 169) |
| Cut-in A e B | 0 px de vermelho do fundo antigo; "Pegou!" opaco idêntico ao cut aprovado; camada do Pegou com 1 componente, 0 px soltos, 0 rosados (R−GB máx. 2,42); PNG isolado = camada; erro × composição exata médio 0,70, máx. 18,2 |
| A × B, 6 px de sombra | B difere de A só em 4 dos 6 px. Soma \|Δα\|: ao cut aprovado A 21 × B 79; à mediana dos cut-ins A 26,5 × B 65,5; à camada limpa A 27,4 × B 83,6 — iguais às da J e da K3.2. A mais fiel nas três réguas |
| Derivados = simulações | pequeno e cut-in A idênticos byte a byte às simulações da A27m2 |

Ajuste de critério durante a auditoria (registrado; nenhum PNG mudou):
- A 1ª execução mediu a emenda do fundo acima do P incluindo os pares de px que tocam a borda branca do P. Ali o salto branco × vermelho
  é o contorno da letra, e não emenda, e chegava a 255.
- O critério passou a excluir os pares que tocam letra (máscara dilatada 1 px) e a mostrar o salto do fundo limpo no mesmo par.
- O JSON foi refeito pelo mesmo script.

### 2.1 Defeito concreto: canais vermelhos entre letras (matriz NÃO alterada)

Régua do ROTTEN, a mesma da rodada K (`canais_podre_03dez.py`): em canal com menos de 3 px de largura, alfa ≥ 191; entre 3 e 4 px, alfa
≥ 104; canais de 4 px ou mais são fios naturais. A classificação usa o alfa da própria imagem.

| px (lin., col.) | canal | classe | α J transladada | α A27 | α A27m2 | origem |
|---|---|---|---|---|---|---|
| **(38, 98)** | D–R, 3,03 px | **furo** (mín. 104) | 190 | 11 | **11** | render da A27 |
| (37, 98) | D–R, 2,66 px | descontinuidade (mín. 191) | 202 | 111 | 111 | render da A27 |
| (25, 72) | P–O, 2,13 px | descontinuidade | 202 | 109 | 109 | render da A27 |
| (28, 69) | P–O, 2,36 px | descontinuidade | 193 | 111 | 111 | render da A27 |
| (32, 84) | O–D, 2,53 px | descontinuidade | 149 | 162 | 162 | herdado da J |

**Efeito visual.**
- O pior caso é (38,98): um px quase transparente (α 11) entre (37,98) α 111 e (39,98) α 112.
- Sobre fundo escuro, isso vira um risco escuro de 3 px no meio do canal vermelho entre o D e o R.
- O cut-in A recompõe a matriz, então o defeito aparece também no cut-in.
- No pequeno, a redução 64×48 dilui o defeito.

**Origem.**
- Os quatro primeiros px surgiram no render da A27 (reposicionamento do anexo 27): o compositor recalculou o contorno com as letras 3 px
  abaixo e 1 px à direita.
- Seguiram sem mudança pela A27_peP, A27r, A27m e A27m2. Nenhum retoque das rodadas seguintes passou por esses px.
- O (32,84) já estava na J; a J formalizada tem 4 descontinuidades pela mesma régua.
- A K3.2 tinha 0, porque a rodada K corrigiu os canais.

**O que não foi feito.**
- A pedido do Mike, nenhum defeito encontrado é corrigido sem apresentação prévia.
- A matriz A27m2 está aprovada e não foi alterada; nenhum método foi aplicado retroativamente.

**Opções para a decisão do Mike**, cada uma com autorização própria:
- (a) aceitar como está (a J formalizada já tinha 4 descontinuidades);
- (b) corrigir só esses px, no padrão das 5 correções da K3.2 (alfa elevado ao mínimo do ROTTEN, mesma cor, paleta existente). Isso
  geraria uma matriz nova, com hash novo, e exigiria nova aprovação.

A folha `def_9` mostra cada px a 20× (J transladada × A27 × A27m2) e o lettering marcado a 12×.

**Pré-validação para o `VALIDACAO_TECNICA.tsv`** (`preparacao_formalizacao/prevalidacao_tecnica.json`; script
`prevalidacao_ORN149_A27m2_04dez.py`). Mesmas métricas da formalização, só leitura, nada gravado na tabela.

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico | GIM sha256 (bruto) |
|---|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 255 | 5 | 0 | 10159 | 2 | 0 | OK | 43970d37… |
| pequeno | sim | 0–255 | 239 | 5 | 0 | 3020 | 0 | 0 | OK | f4b8765f… |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15111 | 3 | 0 | OK | c887fff9… |

- Os isolados são ruído de paleta invisível dentro do branco das letras: (15,60) 255,252,252 e (28,89) 255,246,246, com vizinhos 255.
- No cut-in, (37,17) é o mesmo px de sombra 41,26,29 que já está na J e na K3.2.
- Os da J e da K3.2 são da mesma natureza (2 a 4 por arquivo).

## 3. Matriz A27m2: medidas definitivas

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

**Paleta.** 255 cores, nenhuma cor nova em relação à cadeia A27 → A27m2.

## 4. Pequeno 64×48 (candidato)

**Método aprovado** (`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §2):
- base e paleta dos Records (enquadramento EN);
- refino em luz linear só no miolo dos traços (cobertura ≥ 0,65; caixa [0:80, 50:128]);
- espaçamento, contraformas e antisserrilhado preservados.

**Números.**
- 139 px no miolo, dos quais 103 trocam em relação à base.
- 239 cores, todas da paleta do pequeno EN; 1096 transparentes; colunas 48–63 transparentes.
- 507 px diferentes do pequeno J; 526 do pequeno K3.2.
- Idêntico byte a byte à simulação da rodada A27m2.

**Brancura nos vãos** (maior = mais fechado):

| vão | A27m2 | J | K3.2 |
|---|---|---|---|
| P–O | 132 | 95 | 107 |
| O–D | 101 | 131 | 133 |
| D–R | 134 | 122 | 78 |
| R–E | 140 | 108 | 138 |

- Todos ficam abaixo do miolo das letras (184–208) e do pior vão do ROTTEN (169).
- O P–O fica mais fechado que na J porque o O da A27r ficou mais redondo. O O–D fica mais aberto.

## 5. Cut-in 128×128 (A candidata principal; B experimental)

**A: camada limpa do "Pegou!" sem alteração.**
- Camada `podre_pegou_limpo_02dez/camada_pegou.npz`, sha 3ea7cb81…, recomposta sobre a matriz A27m2.
- Os opacos do Pegou são os bytes do cut aprovado.
- Paleta refinada (49 cores fixas dos opacos e 207 vagas), transparente (221,0,0,0).
- Erro × composição exata: médio 0,70, máx. 18,2. Fora da zona do Pegou × matriz: máx. 17,0.
- 0 px de vermelho do fundo antigo.

**B = A com os 6 px de sombra no alfa experimental.**
- Muda 4 px (2 já coincidem); mesma paleta.
- Reconfirmado nesta etapa: A fica mais perto do cut aprovado, da mediana dos cut-ins e da camada limpa (§2). B fica só como alternativa
  experimental documentada.

## 6. Pontos analisados nesta etapa

- **Identidade da cadeia.** A auditoria não compara a A27m2 com o render, porque os retoques à mão tornam isso sem sentido. Ela confere a
  linhagem: A27m2 = A27m + 4 px; A27m = A27_peP + áreas de correção; caveira = J transladada; pé = A27_peP; O = A27r.
- **Proteções da J que não valem mais.** "Lettering igual à J" e "fumaça do anexo 22 igual à J" deixaram de valer, porque as letras foram
  movidas e a fumaça foi refeita sobre o fundo limpo. Foram substituídas pelas verificações de linhagem e pela medida de emenda.
- **Canais.** A rodada K mostrou que o compositor pode gerar px de canal abaixo da régua do ROTTEN. A A27 não passou pela auditoria de
  canais (ela só mediu `auditoria_estrita_canais`, com 3 px < 128). A classificação completa foi feita agora pela primeira vez na cadeia
  A27 → A27m2.

## 7. Folhas (`folhas/`; cópias em `IF/folhas/`)

| folha | conteúdo |
|---|---|
| `def_1` | JP × EN × J × K3.2 × A27m2: ícone, pequeno e cut-in A a 1× (4 fundos) e 3× (cada fundo) |
| `def_2` / `def_3` | ícone / cut-in a 6× nos quatro fundos |
| `def_4` | pequeno: JP × EN × J × K3.2 × base dos Records × A27m2 — 1×, 6×, letras 12×/24×, mapas |
| `def_5` | cut-in: cut aprovado × J × K3.2 × A27m2 A × B — 1×, 3×, 6×, Pegou 12×, mapas |
| `def_6` | os 6 px de sombra a 24× (camada, aprovado, J, A, B) |
| `def_7` | junção P–cabeça, pé do P, O e D, fundo e fumaça acima do P, caveira — J × K3.2 × A27m2 nas mesmas coordenadas |
| `def_8` | sobreposição J × A27m2 (letras e caveira) e espaçamento (pares 24×, menor segmento) |
| `def_9` | **canais vermelhos — o defeito do §2.1** |
| `def_10` | mapas de diferença A27m2 × J, × K3.2, × A27m, × A27_peP |
| `def_11` | tabela de validação técnica |

As folhas de cada rodada de 04/12 estão em `folhas/rodadas_04dez/`.

## 8. Evolução J → A27m2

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
- **Descoberta desta consolidação:** o render da A27 introduziu os 4 px de canal do §2.1.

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

## 9. Limitações e decisões

- **Canais (§2.1):** pendente de decisão do Mike. Sem correção, a matriz entra como está.
- **Isolados da pré-validação:** ruído de paleta invisível, da mesma natureza dos da J.
- **Pequeno:** o P–O fica mais fechado que na J (132 × 95), sem fechar (miolo ≥ 184). Ver na folha `def_4`.
- **Cut-in:** a A é a recomendação; a B fica documentada.
- **Formalização, ISO e PPSSPP:** cada passo com autorização própria (`PREPARACAO_FORMALIZACAO.md`, `PROCEDIMENTO_PPSSPP_ORN149.md`).
