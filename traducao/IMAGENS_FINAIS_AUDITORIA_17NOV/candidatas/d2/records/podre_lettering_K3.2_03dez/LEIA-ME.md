# ORN149 "PODRE" — acabamento final: K3.1.1 e K3.2 (EXPERIMENTAL, 03/12/2026)

**Nada formalizado; nenhuma aprovação registrada.** A J (cb832959…, manifesto `22NOV_ao`) continua vigente. Intactos: J e derivados,
K/K1/K2/K3 (`../podre_lettering_K_03dez/`), K3.1 (`../podre_lettering_K3.1_03dez/`), manifesto, A3, ISOs/builds, outros Records, D1.
Personagem, caveira, mão, vórtice, brilho, cor e camada limpa do "Pegou!": byte a byte iguais à J nas duas versões (conferido).
Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados; os mesmos métodos reproduzem byte a byte o main e o CUT aprovados da J.

| versão | o que é | sha256 |
|---|---|---|
| K3.1.1 | K3.1 + correção localizada de 8 px de canal (letras idênticas à K3.1) | 60d389d9850ac5ae11d08bed34b03da867d01d28ee12d2e3da4296c894d2f3a7 |
| K3.2 antes dos canais | D menor (render + tapa_furos), antes da correção dos canais | a81fd849f9c25e6b76d6480f374beab92e3da2d1ee11b02316c6c70012b1d3b4 |
| K3.2 | idem + correção localizada de 5 px de canal | ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855 |

## 1. O D (K3.2)

Mudou só a especificação do D; P e O idênticos; R e E com a mesma especificação, reposicionados pelo mesmo `layout_miolo` (espaçamento).

| | J | K3.1 | K3.2 | ROTTEN |
|---|---|---|---|---|
| altura D (px) / D÷P | 28,0 / 0,85 | 32,1 / 0,98 | **29,75 / 0,91** | 3ª letra ÷ 1ª: 0,77 |
| largura D / larg÷alt | 20,0 / 0,71 | 18,4 / 0,57 | 16,9 / 0,57 | — |
| traço D (P 4,78) | 4,51 | 5,00 (D÷P 1,05) | **4,50 (0,94)** | — |
| inclinação D | 20,6° | 10,3° | 10,3° | — |
| base D | 41,6 | 48,8 | 47,1 | — |
| D–caveira (px) | 6,8 | 1,9 | **3,0** | O 3,97 · R 4,55 |
| R–mão (px) | 8,6 | 3,8 | 2,4 | R 1,88 · E 2,43 |
| miolo (massa de letra px²) | 196,7 | 341,5 | **353,0** | — |
| ângulos no vórtice P O D R E | 94 73 55 32 17 | 94 72 51 23 6 | 94 72 52 24 6 | — |

Escolha: `s 1,10, asp 1,25, th 8, base 47,0, peso 4,6, alvo de menor distância O–D 2,1 px` (K3: s 1,18, base 48,5, peso 5,0, alvo 1,85).
- 12 variantes de tamanho/proporção/ângulo/base e 5 de alvo de espaçamento foram medidas: `medidas.json → busca_D, busca_alvo_O_D`.
- Diminuir o D sem mexer na base manteria o D colado à caveira (1,9–2,0 px). Subir a base para 47,0 dá 2,8 px. O alvo O–D de 2,1 px
  leva a 3,0 px e equilibra os vãos do pequeno; com 1,85 o O–D do pequeno fechava (144,8).
- O P volta a ser a maior e a mais pesada das letras. A ondulação radial fica igual à da K3.1 (passos 22°, 20°, 28°, 18°).

## 2. Canais entre letras

`canais_podre_03dez.py` (a regra completa está no cabeçalho). O render aprovado em 02/12 (`espacos_confinados`) reduz o contorno, dentro
dos vãos, a um filete de ~1 px; o resto do vão mostra os fios do vórtice. **Régua do ROTTEN**, medida na mesma geometria (largura do
canal = distância à letra mais próxima + à segunda): canal < 3 px → alfa mínimo 191; 3–4 px → mínimo 104; ≥ 4 px → fios transparentes
naturais (até 0).

Os **17 pontos** da K3.1, um a um:
- Nenhum é quantização: o alfa final é igual ao calculado pelo render (±4).
- Nenhum é antisserrilhado de letra: a cobertura de letra é 0.

| px | alfa | largura | filete | classe | ação |
|---|---|---|---|---|---|
| (19,73) | 5 | 4,19 | 0 | boca do canal P–O (fio do vórtice entrando pelo alto) | preserva |
| (20,72) | 69 | 3,01 | 0 | boca do canal P–O (mesmo fio) | preserva |
| (26,67) | 8 | 3,40 | 0 | **furo** fechado na base do P–O | corrige → 221 |
| (26,68) | 103 | 2,91 | 0,41 | **descontinuidade** (canal < 3 px) | corrige → 236 |
| (29,84) | 109 | 2,19 | 0,41 | **descontinuidade** O–D | corrige → 251 |
| (30,84) | 109 | 2,40 | 0,41 | **descontinuidade** O–D | corrige → 255 |
| (35,82) | 112 | 3,55 | 0,41 | transição de contorno (na faixa do ROTTEN) | preserva |
| (36,82) | 48 | 3,94 | 0 | **furo** fechado O–D | corrige → 235 |
| (37,99) | 103 | 2,11 | 0,41 | **descontinuidade** D–R | corrige → 252 |
| (40,98) | 111 | 2,87 | 0,41 | **descontinuidade** D–R | corrige → 254 |
| (41,98) | 7 | 3,06 | 0 | **furo** fechado D–R | corrige → 254 |
| (42,98) | 109 | 3,09 | 0,41 | transição de contorno (na faixa) | preserva |
| (45,97) | 115 | 3,37 | 0 | transição (fio parcial, na faixa) | preserva |
| (48,111) | 0 | 3,79 | 0 | boca do canal R–E (ligado ao vazio externo) | preserva |
| (49,111) | 13 | 4,25 | 0 | boca do canal R–E | preserva |
| (57,108) | 26 | 3,88 | 0 | boca do canal R–E | preserva |
| (58,108) | 127 | 3,37 | 0 | boca do canal R–E | preserva |

- Varredura completa (todos os px de canal, não só os 17): K3.1 tem 49 em boca de canal, 16 fios em canal largo, 10 transições e **8 defeitos**.
- Correção: média ponderada dos vizinhos de contorno vermelho puro, levada à cor já existente mais próxima. Depois dela: 0 defeitos.
- **K3.2:** 5 defeitos corrigidos, entre eles o (23,70), que dá exatamente a mesma cor (239,0,0,251) da correção manual da K3.1.
  O fio que entra pela boca do canal R–E, em (63,103)/(63,104), é **preservado**: os fios correm na diagonal, por isso a conectividade é de 8
  vizinhos. Com 4 vizinhos ele seria "corrigido" e deixaria um ponto escuro isolado em (64,103) (versão descartada, ver §6).
- Margem: só é defeito o que fica mais de 24 pontos abaixo do mínimo do ROTTEN (um alfa 190 × mínimo 191 não é "corrigido").
- **J (só registro, não tocada):** pela mesma régua tem 4 descontinuidades: (23,70) 112, (28,83) 112, (29,83) 149, (51,106) 147.

## 3. Espaçamento óptico

| menor / vão médio (px) | P–O | O–D | D–R | R–E | amplitude dos menores |
|---|---|---|---|---|---|
| J | 1,70 / 4,57 | 1,98 / 3,41 | 1,67 / 3,57 | 1,46 / 3,89 | 0,52 |
| K3.1 | 1,86 / 4,48 | 2,14 / 3,55 | 1,90 / 3,39 | 1,67 / 4,05 | 0,47 |
| **K3.2** | 1,86 / 4,48 | 1,98 / 3,38 | 1,90 / 3,35 | 1,67 / 4,05 | **0,31** |
| ROTTEN | R–O 1,96 / 3,44 | O–T 2,02 / 3,50 | T–T 1,90 / 3,73 | T–E 1,59 / 2,36 | (E–N 0,79) |

Na K3.2, os quatro menores ficam dentro da faixa do ROTTEN (1,59–2,02). Na K3.1, o O–D (2,14) passava dela.

**Pequeno 64×48.** Métrica: G·α/255 no meio do vão, de 0 a 255; **maior = mais fechado**. O vão some quando chega perto do miolo das
próprias letras (≈ 185–211).

| | P–O | O–D | D–R | R–E | pior |
|---|---|---|---|---|---|
| J (main aprovado) | 94,6 | 130,5 | 122,3 | 107,6 | 130,5 |
| K3.1 | 105,6 | 136,1 | 128,9 | 111,9 | 136,1 |
| K3.1.1 | 106,5 | 137,3 | 123,4 | 111,9 | 137,3 |
| **K3.2** | 106,5 | 132,8 | **78,1** | 137,7 | 137,7 |
| ROTTEN | 117,3 | 168,5 | 131,8 | 153,6 | 168,5 (E–N 161,5) |

O pior vão da K3.2 é igual ao da K3.1.1 e fica 31 pontos abaixo do pior do ROTTEN. Mas na K3.2 os quatro vãos são **menos uniformes**:
o D–R fica bem mais aberto (78), porque o D mais estreito se afasta do R na grade de 64×48.

## 4. Validação técnica (K3.1.1 e K3.2)

- **Ícone:** 128×128 · 256 cores · transparente (255,255,255,0) · GIM formato 5 idêntico.
- **Pequeno:** 64×48 · 238 cores · (238,0,0,0) · GIM 5 idêntico.
- **Cut-in:** 256 cores · (221,0,0,0) · GIM 5 idêntico · "Pegou!" opaco idêntico ao CUT J.
- 0 brancos soltos, 0 buracos de 1 px, 0 picos de luminância, 0 componentes < 6 px.
- Regiões protegidas e tudo fora das regiões de letra iguais à J; P igual à J.

## 5. Avaliação crítica (minha; a decisão é do Mike)

A **K3.2 é uma melhora efetiva sobre a K3.1** no ícone e na hierarquia, sem perder o centro:
- o P volta a ser a letra principal (D 91 % da altura e 94 % do traço do P);
- a caveira ganha respiro (3,0 px; K3.1 1,9);
- o espaçamento do ícone fica mais regular e todo dentro do padrão do ROTTEN;
- o miolo fica até um pouco mais cheio (353 × 341,5 px²), com R e E mais perto da mão (2,4 px, como o "TEN" do ROTTEN);
- a ondulação radial é a mesma.

Custos:
- No pequeno, a K3.2 tem o mesmo pior vão da K3.1.1 (≈ 137), mas os vãos ficam menos uniformes: o D–R bem aberto. Lê-se "PODRE"
  normalmente (folha 2), mas o ritmo P-O-D | R-E fica um pouco menos contínuo que na K3.1.
- O D maior da K3.1 dava mais impacto no centro. A K3.2 troca esse impacto por hierarquia e respiro.

**Recomendação:** K3.2 (com os canais corrigidos). Se o Mike preferir o impacto do D grande, a alternativa equivalente em acabamento é a
**K3.1.1** (K3.1 + os mesmos critérios de canal), e não a K3.1 sem correção. A J segue vigente até a decisão. Depois dela vêm os
derivados definitivos em pasta nova, um novo manifesto só com autorização e o teste no PPSSPP (não feito).

## 6. Arquivos, folhas e reprodução

- `K3.1.1/` e `K3.2/`: PNG nativo (0444); na K3.2 também o estado antes dos canais. Mais: `letras_8x.npz`, máscaras por letra, região,
  mapas de px alterados (× K3.1, × J, × antes dos canais), simulações do pequeno e do cut-in, `medidas.json` (classificação de todos os
  px de canal e as correções px a px).
- `medidas.json` (raiz): busca do D, busca do alvo O–D, resumo e registro da J pela mesma régua.
- Folhas `ORN149_PODRE_K3.2_*_03dez.png` (cópias em `IF/folhas/`): 1 ícone · 2 pequeno · 3 cut-in · 4 centro · 5 hierarquia P×D ·
  6 espaçamentos 24× · 7 canais classificados · 7b/7c cada px corrigido antes × depois · 8 mapas de diferença · 9 tabela.
- Reprodução (a partir de `IF/scripts`): `podre_lettering_K3_2_03dez.py` (exige a pasta ausente) → `folha_podre_K3_2_03dez.py`.
  Cópias dos scripts em `*.py.txt`.
- Gerações intermediárias desta etapa, descartadas e movidas para o scratchpad da sessão:
  - v0: alvo O–D 1,85, com o O–D do pequeno em 144,8;
  - v1: a verificação final marcava como "quantização" um px que eu mesmo tinha corrigido;
  - v2: conectividade de 4 vizinhos, que cortava o fio do vórtice em (63,103)/(63,104).
