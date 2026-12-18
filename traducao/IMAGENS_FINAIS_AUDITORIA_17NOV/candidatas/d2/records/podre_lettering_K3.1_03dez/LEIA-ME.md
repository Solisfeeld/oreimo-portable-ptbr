# ORN149 "PODRE" — K3.1 (EXPERIMENTAL, 03/12/2026)

**Nada formalizado; nenhuma aprovação registrada.** A J (sha256 cb832959…, manifesto `22NOV_ao`) continua vigente. Intactos: J e derivados,
todas as candidatas K (`../podre_lettering_K_03dez/`), manifesto, A3, ISOs/builds, outros Records, D1. Pequeno e cut-in = SIMULAÇÕES.

K3.1 = K3 + correção de **um único pixel**. Letras (formas, tamanhos, posições, inclinações, pesos, espaçamentos) idênticas às da K3.

## 1. Correção do pixel (y=23, x=70)

- Lugar: canal vermelho de contorno entre o P e o O, que corre em diagonal (21,71) → (22,71) → (23,70) → (24,69) → (25,68).
- J: alfas 246 → 202 → **112** → 246 (transição suave; aprovado). K3: o O ficou um pouco maior, o canal virou 254 → 255 → **112** → 246, e o
  112 passou a ler como um ponto escuro (fundo preto) ou claro (fundo branco/xadrez) no meio do contorno.
- EN: canais vermelhos fechados entre duas letras são opacos (alfa ≥ 242 em todos os 82 px medidos). JP: kanji, sem letra nesse ponto.
- Correção: média ponderada por alfa dos dois vizinhos do próprio canal, (22,71) (243,0,0,255) e (24,69) (239,0,0,246) → alvo
  (241,0,0,250,5) → cor mais próxima **já existente** na paleta: **(239,0,0,251)** (distância 2,1). Antes: (241,0,0,112).
- Nenhuma regra global: o script só toca esse pixel e confere que exatamente 1 px difere da K3. Paleta: 256 cores, 0 novas.
- Efeito nos formatos: pequeno difere da simulação K3 em 2 px; cut-in em 63 px (o cut-in A requantiza a imagem inteira para 256 cores;
  só 1 px com diferença > 8, o próprio (23,70)). Folha 6.

## 2. Validação técnica

| | ícone | pequeno (sim.) | cut-in (sim.) |
|---|---|---|---|
| tamanho | 128×128 | 64×48 | 128×128 |
| cores | 256 | 238 | 256 |
| transparente canônico | (255,255,255,0) | (238,0,0,0) | (221,0,0,0) |
| ciclo GIM formato 5 | idêntico | idêntico | idêntico |

- Personagem, caveira, cópia EN, junção, pé e fumaça do P: byte a byte iguais à J; fora das regiões de letras = J; P = J.
- "Pegou!" opaco do cut-in idêntico ao CUT J aprovado. Os métodos de simulação reproduzem byte a byte o main e o CUT aprovados da J.
- Defeitos (mesmo critério das rodadas anteriores): 0 brancos soltos, 0 buracos de 1 px, **0 picos de luminância** (a K3 tinha 1), 0
  componentes < 6 px.
- sha256 K3.1 `a024256e6bc0b0860a3cf6ea108c824f9eea15006716c7f8b7f25ccda280aa32` · md5 `9250e3584ae9213ba53abe4a5a717aec`.

**Achado da conferência (não corrigido, fora do escopo):** a auditoria estrita dos canais (`auditoria_canais.json`, folha 7) mostra pixels com
alfa < 128 dentro de canais entre letras: J 8 px (4 com α < 32), K3.1 17 px (6 com α < 32), EN 3 px (0). São as faixas transparentes do
vórtice cruzando o contorno; o fenômeno já existe na J aprovada, mas a K3.1 tem mais, porque tem mais trecho de canal estreito. Os mais
fortes: (41,98) α 7 entre D e R; (26,67) α 8 na base do P–O; (49,111) α 13 e (57,108) α 26 entre R e E. A 1× quase não aparecem; a 12×
aparecem como pontinhos escuros (fundo preto) ou claros (branco/xadrez). Se o Mike quiser, tratar em etapa própria, pixel a pixel.

## 3. Métrica de separação no pequeno (esclarecimento e ERRATA)

- **Definição** (a mesma das rodadas anteriores, `podre_derivados_F1_03dez.vale_entre`, usada na conferência final da J): "brancura no
  vão" = G·α/255 do pequeno 64×48, interpolada no ponto médio do menor segmento entre duas letras vizinhas (máscaras 8×). Escala 0–255:
  0 = vão vermelho/escuro/transparente (aberto); 255 = branco pleno. **Maior = mais fechado.** O vão só "some" quando chega perto da
  brancura do miolo das próprias letras (medida: 179–222).
- É a **mesma** métrica "brancura dos vãos" das rodadas F1, I, J; não há outra métrica de "separação".
- **ERRATA:** no relatório da rodada K eu li a escala ao contrário ("maior = mais legível") e disse que a K3 tinha "a melhor separação
  no pequeno". Errado: entre as K, a K3 tem os vãos O–D e D–R **mais fechados**, e todos os seus vãos ficam um pouco mais fechados que os da J.

| vão (brancura; menor = mais aberto) | J (main aprovado) | K3.1 | EN ROTTEN (original do jogo) |
|---|---|---|---|
| P–O / R–O | 94,6 | 105,6 | 117,3 |
| O–D / O–T | 130,5 | 136,1 | 168,5 |
| D–R / T–T | 122,3 | 128,9 | 131,8 |
| R–E / T–E | 107,6 | 111,9 | 153,6 |
| — / E–N | | | 161,5 |
| miolo das letras P O D R E | 212 187 194 179 188 | 211 186 197 193 195 | R 222 · O 190 · T 205/185 · E 186 · N 179 |

Leitura: a K3.1 fecha os vãos 4–11 pontos a mais que a J, mas todos continuam 50–90 pontos abaixo do miolo das letras e abaixo do pior
vão do ROTTEN no jogo original (O–T 168,5, só 21 abaixo do miolo). Em troca, R e E ficam mais brancos/legíveis (193/195 × 179/188).

## 4. Conferência artística (minha leitura; a decisão é do Mike)

Medidas completas em `medidas.json` e na folha 9.

- **P × D:** D com 32,1 px de altura × P 32,8 (J: 28,0); D condensado (larg/alt 0,57, igual ao P) e o traço mais pesado (5,00 × 4,78).
  O P continua a âncora (mais alto, mais largo, integrado à cabeça), mas a hierarquia ficou mais plana: no ROTTEN a 3ª letra (T, 26,6)
  tem 77 % da 1ª; na K3.1 o D tem 98 %. **Principal ponto de atenção artístico.**
- **O:** 21,8 × 15,8 (J 20,6 × 15,0; EN 19,1 × 14,1), contraforma 57,4 px² (J 51,8). Mesma base da J; um pouco mais presente sem competir.
- **D–R–E:** cascata descendente (bases 48,8 → 62,5 → 75,8; J 41,6 → 54,0 → 64,6). Ângulos no vórtice 93,6° / 71,6° / 50,9° / 23,1° / 5,5°
  (passos 22, 21, 28, 18°; J 21, 18, 23, 15°): a onda radial é contínua. O E (28,2 px) fica maior que o R (25,0), o que fecha a palavra
  com peso, em vez de deixá-la sumir.
- **Espaçamento:** menor distância P–O 1,86 · O–D 2,14 · D–R 1,90 · R–E 1,67 (amplitude 0,47; J 1,70/1,98/1,67/1,46, amplitude 0,52). Os
  quatro estão dentro da faixa do ROTTEN (1,59–2,02, sem o E–N 0,79), com exceção do O–D, levemente acima (2,14). Os vãos médios P–O 4,48 e
  R–E 4,05 passam do ROTTEN (≤ 3,74) por causa das diagonais do P e do E; na J já era assim (4,57 / 3,89). A olho (folha 5), os quatro pares
  parecem mais regulares que na J.
- **Centro:** massa de letra no miolo 341,5 × 196,7 px² (+74 %); px brancos no miolo 298 × 172 (EN 151).
- **Mão e caveira:** R a 3,8 px da mão (J 8,6); D a **1,9 px da caveira** (J 6,8). O anel vermelho entre o D e a caveira se mantém,
  mas é o espaço negativo mais justo da composição. Segundo ponto de atenção.
- **Vórtice e contorno:** a palavra acompanha o giro do vórtice como o ROTTEN; anel vermelho em volta das letras 48,5 % opaco (J 46,2 %).
  Os cabinhos de fumaça saem do mesmo render da J; P e fumaça do P idênticos. Ver o achado dos canais no item 2.
- **Legibilidade nativa:** PODRE se lê bem a 1× nos quatro fundos (folha 1); no branco e no xadrez o vórtice claro deixa o RE menos
  destacado, igual na J.
- **Cut-in:** o E termina acima do "Pegou!" (base 75,8; Pegou a partir de ~78) sem tocar; a composição fica mais cheia entre o lettering e
  o Pegou. A folga E–Pegou é menor que na J.
- **Ilustração:** integralmente preservada (item 2).

**Supera a J nos três formatos?**
- **Ícone:** sim, para o objetivo pedido (centro, diálogo com a mão e a caveira, cascata análoga ao "TEN" do ROTTEN, espaçamento mais
  regular). Ressalvas: hierarquia P/D mais plana e D muito perto da caveira.
- **Pequeno:** equivalente, não superior. Letras maiores e R/E mais brancos, mas os vãos ficam 4–11 pontos mais fechados; continuam bem
  mais abertos que os do ROTTEN original.
- **Cut-in:** sim na composição (centro mais cheio, palavra mais presente), com folga E–Pegou menor.

Na minha leitura, a K3.1 é uma substituta legítima da J. Antes de qualquer formalização: decisão do Mike sobre a hierarquia P/D, a folga
D–caveira e os canais; depois, derivados definitivos em pasta nova, novo manifesto só com autorização e teste no PPSSPP (não feito).

## 5. Folhas (`ORN149_PODRE_K3.1_*_03dez.png`; cópias em `IF/folhas/`)

1 ícone (JP × EN × J × K3.1; 1× e 3× nos quatro fundos; 6×) · 2 pequeno · 3 cut-in · 4 ocupação do centro · 5 espaçamentos 24× + menores
segmentos · 6 pixel (23,70) antes × depois (J, K3, K3.1; quatro fundos) · 7 canais com alfa < 128 · 8 mapas de diferença (K3.1 × K3 e × J;
ícone, pequeno, cut-in) · 9 tabela.

## 6. Arquivos e reprodução

- `ORN149_ornament_K3.1.png` (nativo, 0444), `SIMULACAO_pequeno_64x48_K3.1_nao_e_derivado.png`, `SIMULACAO_cutin_pegou_limpo_K3.1_nao_e_derivado.png`,
  `px_alterados_vs_K3.png`, `px_alterados_vs_J.png`, `letras_8x.npz` e máscaras (cópias da K3), `medidas.json`, `auditoria_canais.json`, `SHA256SUMS`,
  cópia do script (`podre_lettering_K3_1_03dez.py.txt`).
- A partir de `IF/scripts`: `podre_lettering_K3_1_03dez.py` (exige a pasta ausente) → `auditoria_canais_K3_1_03dez.py` → `folha_podre_K3_1_03dez.py`.
- Duas gerações intermediárias desta etapa foram descartadas e movidas para o scratchpad da sessão. A 1ª calculava errado o "miolo das
  letras" (estouro de uint8; saía 0). A 2ª citava "~230–250" para o miolo, valor que não corresponde ao medido. O PNG da K3.1 é o mesmo
  nas três (sha256 a024256e…).
