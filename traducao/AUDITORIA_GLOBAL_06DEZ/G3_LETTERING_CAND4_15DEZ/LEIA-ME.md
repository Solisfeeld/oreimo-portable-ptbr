# G-3: lettering ESCOLHER / USAR? do os_icon — CAND4, refinada a partir da N2 (15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_G3_NOVA_REVISAO_LETTERING.md`. O Mike não aprovou nenhuma das candidatas anteriores e pediu uma
candidata refinada a partir da N2.

**Estado: CANDIDATA, aguarda a conferência do Mike. O G-3 continua pendente.**
- As versões vigentes não foram alteradas: D1 entrega = v6 + E5 B; D2 = v6 + E5 B, aprovada no G-1.
- Nada entrou no manifesto e nenhuma ISO foi gerada.
- A candidata não foi vista no jogo: as imagens em escala real são **simulações**.

## 1. Divergência entre o LEIA-ME e os TSV da CAND3 (06/12)

Recalculei as métricas dos arquivos atuais com a mesma função das folhas (`folha_lettering_v2.metricas`).

**Os TSV estão certos. O LEIA-ME da CAND3 está errado nas linhas da célula 2 (USAR?) do D2.**

| D2, célula 2 | largura | massa | branco cheio | meios-tons | placa opaca | borda semitransp. | vazados |
|---|---|---|---|---|---|---|---|
| N2 no LEIA-ME de 06/12 | 25 | 63,5 | 30 | 68 | 137 | 53 | **4** |
| N2 no TSV e no recálculo de hoje | 24 | 63,9 | 29 | 76 | 134 | 53 | **0** |

- O mesmo acontece com a N1 (borda 46 → 41; vazados 4 → 0) e com a N4 (massa 78,2 → 78,6; meios-tons 36 → 38; borda 57 → 52;
  vazados 11 → 7).
- As linhas da célula 0 (ESCOLHER) batem.
- A tabela do LEIA-ME foi preenchida com uma geração anterior à versão final do "?". O próprio LEIA-ME registra duas tentativas
  intermediárias do "?" que não foram guardadas.
- **O USAR? da N2 tem 0 pixel vazado nos dois discos, e não 4.** O SET? do JP tem 5.
- Nota de correção acrescentada ao LEIA-ME da CAND3.

## 2. Por que o USAR? da N2 não tem vazados

A causa é a **geometria das letras e o espaçamento**. A construção da placa não é a causa.

**A regra da placa.** Ela é a mesma do JP, medida em 06/12 e usada sem alteração na N2 e na CAND4:
- a placa some onde não há tinta a ≤ 1 px;
- portanto um vazado exige pelo menos **3 colunas seguidas sem tinta**: a do meio fica a 2 px das duas letras.

**No SET? do JP:**
- o T tem a haste no meio, e sob o braço ficam 2 colunas vazias à direita da haste;
- o ? do JP tem a haste no meio da caixa (x ≈ 1,6) e o lado esquerdo vazio abaixo do gancho;
- com 1 px entre o T e o ?, sobram **4 colunas sem tinta** entre as duas hastes nas linhas 3 a 6;
- resultado: 1 coluna transparente e outra semitransparente. No D2, alfa 0 e 0,4; no D1, ≈ 0,1 e 0,5.
- O braço do T e o gancho do ? cobrem o alto do vão. Por isso o vazado não parece um espaço entre palavras.

**No USAR? da N2 (espaço entre R e ? = 1 px):**
- a perna do R desce até a última coluna da letra, na linha de base;
- o ? da N2 tem a haste na coluna 1 da caixa;
- sobram no máximo 2 colunas sem tinta, e a placa fica opaca.
- O U e o A, com 4 px, também não têm espaço interno (contraformas de 2 px), igual ao S do SET? do JP.

**Prova de que a placa não é a causa:** a CAND4 usa o mesmo código de placa e tem 5 pixels vazados no USAR?, como o JP (§4).

## 3. Por que o USAR? da N2 parece mais pixelado que o SET?

- **N2:** todas as hastes caem no centro de uma coluna, com 0,8 de cobertura e nada nas colunas vizinhas. Cada letra fica um desenho
  de traço de 1 px, duro e uniforme.
- **JP:** cada letra tem a sua **fase sub-pixel**:
  - o S está na grade;
  - a haste do E tem 0,8/0,2 e a do T 0,9/0,4;
  - o ? tem meios-tons na curva e na diagonal.
- Esses meios-tons nas hastes, junto com as barras horizontais cheias sobre a linha de pixel, dão o aspecto macio do original. Não
  há desfoque.

## 4. A CAND4 (`AG/scripts/lettering_os_icon_v3.py` e `g3_cand4_15dez.py`)

Parte da N2: mesmo motor, glifos 2.1, mesma regra de placa e de sombra do JP, círculos do JP no D2, ESCOLHER. Muda só o seguinte.

1. **Fase sub-pixel por letra.**
   - USAR?: U 0,0 · S 5,2 · A 10,2 · R 15,3 · ? 21,0.
   - ESCOLHER: E 0 · S 5,2 · C 9 · O 14,25 · L 19 · H 23,2 · E 28 · R 33,25.
   - Algumas letras ficam na grade e outras deslocadas 0,2–0,3 px, como no JP. Os meios-tons das hastes saem da própria
     rasterização (traço vetorial a 16× reduzido por média). **Sem desfoque gaussiano.**
2. **Pena de 0,90 px na horizontal × 0,85 px na vertical.** Mantém o peso da N2:

   | | massa CAND4 | massa N2 |
   |---|---|---|
   | USAR? D1 | 64,5 | 62,6 |
   | USAR? D2 | 67,3 | 63,9 |
   | ESCOLHER D1 | 85,9 | 85,1 |
   | ESCOLHER D2 | 88,9 | 86,0 |

   - No USAR?, a diferença vem do 1 px a mais de largura.
   - A pena de 1,1 px também foi testada e ficou 19 % mais pesada que a N2; foi descartada.
3. **"?" com a anatomia do ? do JP, numa caixa de 5 px:**
   - gancho com a ponta esquerda só até a linha 1;
   - lado direito nas linhas 1–2;
   - diagonal na linha 3;
   - haste no meio (x ≈ 2,65) na linha 4;
   - linha 5 livre e ponto abaixo da haste.
4. **Espaço entre R e ? de 1,7 px.** Com a haste do ? no meio, sobram 3 colunas sem tinta sob o gancho. O vazado surge sozinho pela
   regra da placa, sem perfuração:
   - D2: colunas com alfa 0,4 e 0, como o T? do JP;
   - D1: colunas com alfa ≈ 0,7 e ≈ 0,1–0,2, como o D1 do JP (0,5 e 0,1);
   - o gancho cobre o alto do vão, como o braço do T no JP.
5. **Largura do USAR?:** 24 → 26 px (+2). A área do rótulo tem 44 px; o ESCOLHER usa 38. O centro foi mantido.
   **Altura:** a mesma (7 linhas no USAR?, 6 no ESCOLHER).
6. **Correção E5 B (sangramento), a vigente do os_icon nos dois discos.** A fórmula é a mesma da etapa E5, aplicada à textura
   inteira, como nas CAND3 corrigidas de 07/12.

### Métricas (`METRICAS_CAND4.tsv`, mesma função das folhas de 06/12)

| | largura | massa | meios-tons | borda semitransp. | vazados |
|---|---|---|---|---|---|
| D2 USAR?: JP / N2 / **CAND4** | 21 / 24 / **26** | 56,7 / 63,9 / **67,3** | 64 / 76 / **117** | 59 / 53 / **74** | 5 / 0 / **5** |
| D1 USAR?: JP / N2 / **CAND4** | 20 / 24 / **26** | 56,5 / 62,6 / **64,5** | 60 / 65 / **97** | 86 / 43 / **55** | 5 / 0 / **5** |
| D2 ESCOLHER: JP / N2 / **CAND4** | 27 / 37 / **38** | 64,8 / 86,0 / **88,9** | 48 / 98 / **143** | 65 / 68 / **88** | 6 / 8 / **8** |
| D1 ESCOLHER: JP / N2 / **CAND4** | 27 / 37 / **38** | 63,4 / 85,1 / **85,9** | 78 / 95 / **126** | 102 / 78 / **78** | 0 / 6 / **6** |

### Verificações (medidas; `geracao.log`)

- **Visíveis e alfa:** idênticos à textura gerada em todos os pixels, inclusive o **USOU!!** (células 4–5), que é igual à vigente.
  Fora das faixas dos rótulos (e, no D2, dos círculos do JP), os visíveis e o alfa também são iguais à vigente.
- **Cores e codificação:** 255 cores (D1) e 254 (D2). O codificador da A3 (P8) decodifica idêntico.
- **Ressalva sobre o USOU!!:**
  - O que mudou foi só o RGB dos texels transparentes, que é o sangramento da E5 B. Esse RGB é invisível em 1× e só entra na
    filtragem 2×.
  - Motivo: a P8 tem 256 cores. Os rótulos com meios-tons ocupam 246–247 cores visíveis, então sobram 7–9 entradas para o
    sangramento da textura inteira. Já a vigente (rótulo binário) tinha 125.
  - Na simulação 2× bilinear do USOU!!, a diferença para a vigente chega a 6/255 no D1 e a 15/255 no D2, só na franja.
  - Manter esses bytes idênticos exigiria mais de 256 cores. Isso vale para qualquer rótulo com meios-tons, inclusive a N2 corrigida
    de 07/12.

## 5. Arquivos

- **`candidatas/`** (texturas 64×240 RGBA nativas):
  - `d1_os_icon_CAND4_N2refinada_ESCOLHER_USAR_E5B.png`: md5 b1e15a2f5e0984b08ea722381303343d;
  - `d2_os_icon_CAND4_N2refinada_ESCOLHER_USAR_circuloJP_E5B.png`: md5 48738cd30bd4570868f043e522825b34.
  - sha256 de cada uma no `geracao.log`.
- **`folhas/D{1,2}_*.png`**: JP × EN × v6 vigente × N2 × CAND4, nos fundos branco, preto, cinza e transparente (xadrez), em três
  formatos:
  - `1x_nativa`: ícones inteiros 1:1;
  - `x10_sem_suavizacao`: faixa do rótulo ×10 pelo vizinho mais próximo, com grade de pixel;
  - `sim2x_bilinear`: ícone inteiro em 2× bilinear com alfa não pré-multiplicado, como a filtragem de textura do PPSSPP, mostrado ×2
    sem suavização. **É simulação, não captura.**
- **`isolados/`**: cada versão isolada, com alfa, em 1× e ×10.
- **Observações:**
  - O EN do os_icon é idêntico ao JP (SELECT / SET?).
  - O v6 vigente diz ESCOLHA nos dois discos.
  - A CAND4 usa ESCOLHER nos dois discos, como a N2 (preferência registrada em 06/12, D-L2).

## 6. Decisões do Mike (nada aplicado)

- **Aparência da CAND4:** aprovar ou pedir ajuste.
- **Pendências herdadas da CAND3:** continuam valendo D-L2 (ESCOLHER), D-L3 (círculos do JP no D2) e D-L4 (abertura do C no fundo
  branco, comportamento do JP).
- **Se aprovada:** entra no 22NOV_aq (linhas 347 do D1 e 350 do D2), com conferência no PPSSPP na ISO de teste consolidada. No D1,
  só em um novo build do D1.

## Reprodução

```
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/g3_cand4_15dez.py traducao/AUDITORIA_GLOBAL_06DEZ/G3_LETTERING_CAND4_15DEZ
```
