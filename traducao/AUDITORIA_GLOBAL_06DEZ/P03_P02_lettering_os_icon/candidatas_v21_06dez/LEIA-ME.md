# os_icon — lettering ESCOLHER / USAR?: 2ª e 3ª rodadas de CANDIDATAS (06/12/2026)

**Estado:** CANDIDATAS, aguardando conferência do Mike. Nada vigente foi alterado. O v6 (`d{1,2}_os_icon_v6.png`), o manifesto
22NOV_ap, a A3 e as ISOs continuam intocados. Nada foi integrado nem testado no jogo: todas as imagens em escala real das folhas
são **simulações** (2× bilinear), não capturas.

Pedido: complemento do Mike de 06/12, itens 1 a 5 e 8 (ESCOLHER + USAR?; peso mais leve e natural sem perder a altura; o
"embaçado" do original; vazados e borda de 1 px também no USAR?; família única; liberdade para abandonar a geometria binária do v6).

## 1. O que o original faz (medido no SELECT / SET? do JP; EN idêntico)

| camada | construção medida | consequência visual |
|---|---|---|
| tinta branca | texto antisserrilhado, traço ≈1,0–1,3 px com posição sub-pixel (hastes 70/38, 94/7, 89/26 em 0–100) | meios-tons nas bordas das letras |
| placa colorida | alfa = função monótona do **máximo da tinta na vizinhança 3×3** (dilatação em tons de cinza). D2: viz. 0,3–0,5 → alfa 0,35; 0,5–0,7 → 0,56; ≥0,7 → opaca. D1 mais macia | borda de 1 px em torno de cada letra; transição de transparência suave |
| vazados | aparecem sozinhos onde não há tinta a ≤1 px (ex.: abertura do C do SELECT; espaço entre T e ? do SET?) | vazados só onde a anatomia tem espaço ≥3 px |
| cor | branco·c + placa·(1−c); sem halo claro fora da placa | |
| sombra | alfa da placa deslocado (+1,+1) × alfa da sombra. D2: cinza (195,195,195,60) / (191,191,191,64); D1: preto alfa 16 (SELECT) / 57 (SET?) | |

**Onde está o "embaçado":** na própria **textura** (tinta antisserrilhada + placa de alfa macio). O PPSSPP só acrescenta a filtragem
bilinear quando a renderização é maior que 1× (OpenGL 2×). No software 1× aparece só o que está na textura. Por isso a solução é
**construir** a textura como o original, sem aplicar desfoque gaussiano. O v6 é binário (0 meios-tons) e por isso parece mais duro.

## 2. Motor (`AUDITORIA_GLOBAL_06DEZ/scripts/lettering_os_icon_v2.py`)

- Glifos desenhados como **traços vetoriais** (linhas centrais), rasterizados por distância a 16× e reduzidos por média
  (antisserrilhado real). A espessura `t` controla o peso sem mudar altura nem largura. Os glifos foram desenhados à mão por letra.
- A placa, os vazados e a sombra seguem a regra medida acima, com a curva de cada disco.
- Calibração: o mesmo motor redesenha "SELECT" e "SET?". Com t = 1,0 reproduz o peso do JP (massa 64,5 × 62,9 do JP).
- Tinta e alfa quantizados em 12 níveis: a textura inteira cabe em P8 (D1: 236–240 cores; D2: 221–228).
- Altura tipográfica preservada: 6 linhas nas células 0/1 (ESCOLHER), 7 nas células 2/3 (USAR?), como o SELECT/SET?.
- Fora das faixas dos rótulos, o resultado é idêntico ao v6 (verificado pixel a pixel). No D2 há uma exceção, a opção `--circulo-jp`:
  ela substitui os círculos das células 0–3 pelos do JP, pixel a pixel. Isso corrige a quantização do v6, que deixa rosado o
  miolo do □ no D2 (item 4 do complemento). No D1 não é necessária, porque o círculo do v6 está próximo do JP; com os círculos do JP
  o D1 também passaria de 256 cores (287).
- As células 4/5 (USOU!!, edição do Mike) não são tocadas. Esse rótulo é de outra classe de tamanho (≈8 linhas, numa explosão
  animada, também no JP). A coerência de família com ele está na cor e no acabamento, não na altura.

## 3. Rodadas

### CAND2 (`../candidatas_v2_06dez/`, glifos 2.0): N1 t1.00, N2 leve t0.85, N3 suave t0.95 δ0.15 e o controle ESCOLHA N1
Mantidas como controle. A revisão letra a letra encontrou:
- **S de ESCOLHER (3 px × 6 linhas):** a espinha diagonal caía entre pixels (`66.` / `.66`), e o S parecia um "$". Em tamanho real,
  ESCOLHER parecia "ESGOLHER".
- **C:** o braço inferior terminava com um gancho que reforçava a leitura como G.
- **Perna do R** (USAR?) entre colunas: borrada.
- **Haste do "?"** entre colunas (1,7): borrada.

### CAND3 (esta pasta, glifos 2.1, opção `--glifos 2.1`)
- S redesenhado com barras e espinha sobre o centro dos pixels; o bojo inferior é maior (barra do meio na linha 2 em 6 linhas e na
  linha 3 em 7 linhas). Mapa de tinta do S de USAR?: `5997/90.2/90../5995/..09/2.09/7995`.
- C com braços terminando na horizontal (sem gancho).
- R: bojo nas linhas 0–3; a perna desce em degrau (coluna b−1 na linha 4, coluna b nas linhas 5–6).
- "?": forma clássica de fonte de pixel, com gancho, lateral direita, diagonal de 45° para a esquerda, haste e ponto na coluna 1
  e linha 5 livre. Duas tentativas intermediárias, que não foram guardadas, liam como "7" em tamanho real: uma com o gancho curto,
  outra com a haste na coluna 2. O script só registra a versão final do 2.1.
- O script sem `--glifos` continua reproduzindo as CAND2 bit a bit (verificado).

| arquivo | o que é | diferença real |
|---|---|---|
| `d{1,2}_os_icon_CAND3_N1_g21_t1.00_ESCOLHER_USAR[_circuloJP].png` | peso calibrado no JP | mais branco cheio, letra firme |
| `d{1,2}_os_icon_CAND3_N2_g21_leve_t0.85_ESCOLHER_USAR[_circuloJP].png` | traço mais fino (0,85 px) | menos branco cheio, mais meios-tons: mais leve e mais "embaçado" |
| `d{1,2}_os_icon_CAND3_N4_g21_aberta_t1.00_ESCOLHER_USAR[_circuloJP].png` | U, A e R com 5 px no USAR? (ESCOLHER = N1) | contraformas de 3 px → **vazados naturais** no U e no A pela regra do JP |

sha256 (16 primeiros): D1 N1 6940bc41…, N2 d1d41dba…, N4 734f8265…; D2 N1 7482102b…, N2 78655457…, N4 5a98964a….

## 4. Vazados e borda de 1 px no USAR? (item 3), letra por letra

- **U (4 px):** a contraforma tem 2 px. Cada coluna interna fica a ≤1 px de uma haste, então pela regra do original a placa fica
  opaca e **não há vazado**. Abrir um furo ali seria artificial. Com 5 px (N4), a coluna central fica a 2 px das hastes e o vazado
  aparece sozinho, como no C do SELECT.
- **S:** espaços negativos de 1 linha; a placa fica opaca (igual ao S do SET? no JP).
- **A:** contraforma superior de 2 × 1 px em 4 px. Em 5 px (N4) aparece 1 ponto vazado.
- **R:** bojo de 2 × 2 px; sem vazado em 4 px; em 5 px fica quase vazado (alfa ≈0,35).
- **"?":** o espaço entre a haste e o ponto (linha 5) e o lado esquerdo abaixo do gancho ficam em transição suave, como no ? do JP.
- **Borda de 1 px:** em todas as CAND3 a placa contorna cada letra por 1 px, com degrau de alfa (0,35/0,56) onde a tinta é fraca.
  Não é mais o retângulo cheio do v6: o mapa de alfa acompanha o contorno das letras, sobretudo no fim do "?" e na base.

## 5. ESCOLHER: o que a anatomia permite
Com 8 letras em 6 linhas (37–38 px de tinta, contra 27 do SELECT), as letras têm 3–4 px. A única abertura com espaço para vazado é
a do C, que aparece (alfa 0,35), como no C do SELECT do JP. **Atenção, no fundo branco:** essa abertura deixa passar o branco e o C lê
como G ("ESGOLHER"). **O JP faz o mesmo** ("SELEGT" no fundo branco) e o v6 também. Isso é consequência do vazado e só é visível em
fundo branco puro. Fechar a abertura contrariaria o pedido de contraformas abertas. Fica para decisão do Mike (D-L1 abaixo).

## 6. Métricas

> **Correção (15/12/2026, G-3):** as linhas da célula 2 (USAR?) das tabelas abaixo NÃO correspondem aos arquivos finais. Elas vieram
> de uma geração anterior à versão final do "?". Valem os TSV (`FOLHA_D{1,2}_cel{0,2}_metricas.tsv`), reconferidos em 15/12. Por
> exemplo, a N2 do D2 tem 24 / 63,9 / 29 / 76 / 134 / 53 e **0 vazados** (não 4). Detalhes: `AG/G3_LETTERING_CAND4_15DEZ/LEIA-ME.md` §1. (`../folhas_v21_06dez/FOLHA_D{1,2}_cel{0,2}_metricas.tsv`)

D2, célula 0 (SELECT / ESCOLHER):

| versão | largura | massa | branco cheio | meios-tons | placa opaca | borda semitransp. | vazados |
|---|---|---|---|---|---|---|---|
| JP | 27 | 64,8 | 47 | 48 | 134 | 65 | 6 |
| v6 vigente (ESCOLHA) | 32 | 81,1 | 80 | 4 | 200 | 64 | 10 |
| CAND3 N1 | 38 | 100,3 | 90 | 38 | 198 | 68 | 8 |
| CAND3 N2 leve | 37 | 86,0 | 27 | 98 | 200 | 68 | 8 |

D2, célula 2 (SET? / USAR?):

| versão | largura | massa | branco cheio | meios-tons | placa opaca | borda semitransp. | vazados |
|---|---|---|---|---|---|---|---|
| JP | 21 | 56,7 | 34 | 64 | 90 | 59 | 5 |
| v6 vigente | 24 | 66,8 | 66 | 2 | 170 | 37 | 1 |
| CAND3 N1 | 24 | 73,2 | 63 | 36 | 138 | 46 | 4 |
| CAND3 N2 leve | 25 | 63,5 | 30 | 68 | 137 | 53 | 4 |
| CAND3 N4 aberta | 27 | 78,2 | 68 | 36 | 150 | 57 | 11 |

A massa maior do ESCOLHER vem de ter mais letras, não de letras mais grossas: a espessura das hastes é 1,0 px no N1, como no JP. Os
números orientam, mas a escolha deve ser visual (pedido do Mike).

## 7. Folhas (`../folhas_v21_06dez/`)
- `FOLHA_D{1,2}_cel{0,2}.png`: colunas JP (EN igual) × v6 vigente × CAND2 N1 × CAND3 N1 × N2 × N4. Linhas:
  - xadrez, branco, preto e cinza, a 10× com grade e guias (magenta = topo das maiúsculas, ciano = base);
  - mapa de alfa;
  - mapa de tinta;
  - diferença em relação ao v6;
  - 1:1 e simulação 2× bilinear nos 4 fundos.
- `TAMANHO_REAL_ESCOLHER_D2_D1_sim2x.png` e `TAMANHO_REAL_USAR_D2_D1_sim2x.png`: só as simulações em tamanho real, as 6 versões lado
  a lado (D2 em cima, D1 embaixo). São **simulações**.
- Folhas da CAND2: `../folhas_v2_06dez/` (inclui a N3).

## 8. Leitura visual (simulação, sujeita à conferência do Mike)
- **N1 (2.1):** ESCOLHER e USAR? limpos no xadrez, no preto e no cinza; peso visual próximo ao do SET?/SELECT; mais macio que o v6.
- **N2 (2.1):** a mais leve e a mais parecida com o "embaçado" do JP; no branco, a tinta fina perde um pouco de contraste.
- **N4:** USAR? mais largo e aberto, com vazados reais no U e no A; no preto os vazados aparecem como contraformas escuras, o que lembra o
  contorno do original. Fica menos homogêneo com o ESCOLHER, que tem letras de 3–4 px.
- Nenhuma volta às letras pequenas do v5.

## 9. Decisões do Mike (nada foi aplicado)
- **D-L1:** escolher entre N1, N2 e N4 (ou pedir ajustes). Os glifos 2.0 (CAND2) e o v6 ficam como controle.
- **D-L2:** confirmar ESCOLHER (preferência registrada) em vez de ESCOLHA. O controle ESCOLHA N1 2.0 está em `../candidatas_v2_06dez/`.
- **D-L3:** D2 com os círculos do JP (`_circuloJP`), corrigindo o □ rosado do v6.
- **D-L4:** abertura do C no fundo branco (comportamento do JP): manter.
- Depois da escolha: integrar só com autorização específica (manifesto/A3/ISO de teste) e validar no PPSSPP em sw1× e OpenGL 2×.

## Reprodução
```
PY=build/venv/bin/python; S=traducao/AUDITORIA_GLOBAL_06DEZ/scripts
$PY $S/lettering_os_icon_v2.py 2 ESCOLHER USAR? 1.00 0 <saida>.png --circulo-jp --glifos 2.1            # N1 D2
$PY $S/lettering_os_icon_v2.py 2 ESCOLHER USAR? 0.85 0 <saida>.png --circulo-jp --glifos 2.1            # N2 D2
$PY $S/lettering_os_icon_v2.py 2 ESCOLHER USAR? 1.00 0 <saida>.png --circulo-jp --glifos 2.1 --aberta   # N4 D2
(D1: disco 1 e sem --circulo-jp)
$PY $S/folha_lettering_v2.py <prefixo> <célula> 10 "rótulo=arquivo.png" ...
```
