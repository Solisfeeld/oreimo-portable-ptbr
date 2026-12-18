# ORN149 PODRE — refino de posição da J (04/12, 2ª rodada) — EXPERIMENTAL, NADA FORMALIZADO

**Pedido do Mike (04/12, 2ª rodada).**
- Partir da J e preservar desenho, ângulo, tamanho, peso, espaçamento e posição relativa das letras.
- Descer o PODRE e a caveira para preencher o centro: perto de 4 px, ou menos se isso judiar do P.
- Junção do P com a cabeça e o cabelo limpa, como no EN.
- Caveira menos encostada.

**Estado.**
- Três candidatas: **R1**, **R2** e **R3**, sem aprovação registrada.
- **Nada formalizado:** o manifesto vigente continua o 22NOV_ao com a J; A3, ISOs e builds intocados.
- Pastas anteriores intocadas: J, K3.2 e `../podre_lettering_J_desce_04dez/` (1ª rodada).
- **Pequeno e cut-in:** são SIMULAÇÕES, não derivados.
- **PPSSPP:** não testado.

| Variante | Lettering | Caveira | ícone sha256 | md5 |
|---|---|---|---|---|
| **R2 (recomendada)** | 4 px abaixo, 2 px à direita | 4 px abaixo, 2 px à esquerda | f91d5453e761c43075f4db8687cd14b30959e82f67144a5efd6c454102113c6c | ff2e72b078e7e90955c39f201cfaa3b3 |
| R1 | 4 px abaixo, 2 px à direita | 4 px abaixo, 1 px à esquerda | 97069de57fae9b187d2df23c924643b97b61a7b19be6c2e867887f521f5ae71c | 28a182bbbed4a6e75dcf8cdaee7125a1 |
| R3 | 3 px abaixo, 1 px à direita | 3 px abaixo, 1 px à esquerda | 5ebe070047e0c40390b9a709573678eb50f03dcd4feafe7515cae0d24b5bea81 | d9f99ce25d6f2f27cc2db96aa81ff55b |

## Por que não descer 4 px só na vertical (J_d4 da 1ª rodada)

- O contorno da cabeça e a linha do ombro descem na diagonal para a direita.
- Descendo 4 px na vertical, o pé do P caía sobre 1,78 px² da cópia EN do contorno. Essa área é protegida no render, então o P era
  recortado ("mordido").
- A folga do P à cabeça caía de 0,88 px para 0,12 px.
- A caveira chegava a 0 px da cópia EN perto da mão.

## Solução

Só a posição do conjunto muda. Não há redesenho.

1. **Lettering.** Translação rígida da J em px inteiros: forma, antisserrilhado, ângulo, vãos e ritmo ficam idênticos.
   - Os 2 px para a direita acompanham a diagonal da cabeça e do ombro. Assim o P desce 4 px sem tocar no contorno: a folga à cabeça
     passa a 1,19 px (era 0,88 na J) e nada do P é recortado.
   - A margem direita do E fica em 3,5 px, o mínimo do projeto (`MARGEM`); a do EN é de cerca de 1,4 px.
   - Pé do P e fumaça acima do P vão junto com o P.
2. **Caveira.** É movida **dentro da cena do compositor** (fundo e máscara), e não colada depois.
   - O compositor passa a protegê-la na posição nova, sem desbastar as letras perto da posição antiga.
   - O fundo em volta dela é vermelho uniforme (239,0,0), conferido; o lugar liberado recebe esse vermelho.
   - Os px da caveira são os da J transladados, conferido px por px.
   - Na R2 a caveira desce os mesmos 4 px e vai 2 px para a esquerda. A distância à mão volta à da J (personagem 3,61 px; cópia EN 2,0,
     contra 2,24 na J). A distância ao O é a mesma da J (3,6 px).
3. **Render, paleta e tapa-furos:** os mesmos da J. Controle: com deslocamento nulo, o script reproduz a J byte a byte.

## Medidas (`medidas.json`; folha `Jrefino_7`)

| | J | J_d4 | R1 | **R2** | R3 |
|---|---|---|---|---|---|
| P: folga à cabeça (px) | 0,88 | 0,12 | 1,19 | **1,19** | 1,19 |
| P: área recortada pela cópia EN (px²) | 0 | 1,78 | 0 | **0** | 0 |
| caveira: distância personagem / cópia EN | 3,61 / 2,24 | 2,00 / 0,00 | 2,83 / 1,00 | **3,61 / 2,00** | 3,16 / 1,41 |
| caveira: distância ao O / D | 3,62 / 6,82 | — | 3,62 / 8,57 | **3,68 / 9,28** | 3,62 / 7,91 |
| margem direita do E (px) | 5,5 | 5,6 | 3,5 | **3,5** | 4,5 |
| miolo: massa de letra (px²) | 196,7 | 268,3 | 233,2 | **233,2** | 229,8 |
| folga E–"Pegou!" no cut-in (px) | 14,4 | 10,4 | 10,4 | **10,4** | 11,4 |
| pequeno: brancura nos vãos P–O, O–D, D–R, R–E (maior = mais fechado) | 95, 131, 122, 108 | 98, 128, 112, 144 | 109, 89, 79, 101 | **109, 89, 79, 101** | 141, 156, 134, 140 |

**Em R1, R2 e R3:**
- personagem, cópia EN e junção protegida idênticas à J;
- 0 brancos soltos e 0 furos de 1 px;
- 256 cores, transparente (255,255,255,0);
- ciclo GIM idêntico no ícone, no pequeno e no cut-in.

## Recomendação: R2

- Desce os 4 px pedidos.
- O P fica mais folgado que na J em relação à cabeça, com borda vermelha contínua como no EN, e sem mordida.
- A caveira desce junto, mas com o mesmo respiro da J em relação à mão.
- No pequeno, os vãos O–D e D–R ficam mais abertos que na J.

**Alternativas:**
- **R1:** a caveira fica 1 px mais perto da mão.
- **R3:** descida menor (3 px), margem do E maior, mas fecha um pouco o O–D no pequeno.

## Errata da 1ª rodada

A nota da folha `../podre_lettering_J_desce_04dez/folhas/Jdesce_6_tabela.png` diz "brancura do pequeno: maior = mais aberto". O correto
é **maior = vão mais fechado** (`vale_entre`: brancura no ponto médio do vão).
- A folha gravada não foi alterada; o texto já está corrigido no script.
- A recomendação da 1ª rodada não dependia dessa leitura.

## Folhas (`folhas/`)

| Folha | Conteúdo |
|---|---|
| `Jrefino_1` | JP × EN × J × J_d4 × R1 × R2 × R3, ícone 1× (4 fundos) e 3× |
| `Jrefino_2` | ícone 6× |
| `Jrefino_3` | junção P × cabeça 12×, com o EN como referência |
| `Jrefino_4` | caveira 10× |
| `Jrefino_5` | simulações do pequeno e do cut-in |
| `Jrefino_6` | mapas de diferença × J |
| `Jrefino_7` | tabela |

## Reprodução

Com `build/venv/bin/python`, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_lettering_J_refino_04dez.py` (exige esta pasta ausente);
2. `folha_podre_J_refino_04dez.py`.

O resultado é reproduzível: um ensaio em pasta temporária deu os mesmos bytes. Cópias dos scripts em `scripts/`.

## Se o Mike escolher uma variante

Só com autorização:
1. consolidar a variante;
2. gerar os derivados (pequeno e cut-in) pelos métodos aprovados;
3. preparar a troca das 3 linhas do ORN149 no manifesto, no padrão de `../ORN149_definitivos_K3.2_03dez/PREPARACAO_FORMALIZACAO.md`.
