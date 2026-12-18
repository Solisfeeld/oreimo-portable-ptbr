# G-3: ajuste fino da CAND4 — "?" do USAR? 1 px à esquerda (CAND4b, 15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_G3_AJUSTE_FINO_CAND4.md`.

**Estado: CANDIDATA; o G-3 continua pendente até a conferência final do Mike.**
- As versões vigentes não foram alteradas.
- Nada entrou no manifesto e nenhuma ISO foi gerada.
- A candidata não foi vista no jogo; as imagens 2× são **simulações**.
- A CAND4 (`../G3_LETTERING_CAND4_15DEZ/`) fica intacta como referência.

## 1. O que mudou

- **Deslocamento do "?":** a posição passou de 21,0 para 20,0 px, exatamente 1 px inteiro. O "?" tem a mesma rasterização, com a
  mesma fase sub-pixel, os mesmos meios-tons, o mesmo antialiasing e a mesma espessura; só começa uma coluna antes.
- **U-S-A-R parados:** a caixa da palavra mantém a largura de 26 px da CAND4. Sem isso, a centragem automática moveria a palavra
  inteira 1 px para a direita.
- **Composição sobre a CAND4, byte a byte:** só são recompostos os pixels do USAR? cujo conteúdo muda e o 1 px em volta deles, que
  são os transparentes cujo sangramento E5 B depende desses pixels. Placa, sombra e sangramento seguem a mesma regra e a mesma
  fórmula.

## 2. Verificações (medidas; `geracao.log`)

| | D1 | D2 |
|---|---|---|
| Pixels diferentes da CAND4 | 134: 104 visíveis/alfa + 30 só no RGB dos transparentes | 120: 100 + 20 |
| Onde | x 26–34, linhas 108–159: só entre o R e o fim do "?", nas células 2–3 | x 26–33, mesmas linhas |
| ESCOLHER, círculos, USOU!! e o resto | **idênticos à CAND4, byte a byte** | idem |
| Cores; codificador da A3 (P8) | 255; decodifica idêntico | 254; idêntico |
| md5 | bded9d86c773fc3a343649c75d3fe36f | 52022a81ed64954db64822c2484f1bc2 |

Os sha256 estão no `geracao.log`.

- **Coluna x = 26:** é a borda direita do R.
  - Não muda nada na tinta do R.
  - A placa e o sangramento dessa coluna mudam porque o "?" ficou mais perto.
  - No D2, a massa do USAR? cai de 67,3 para 67,0 e os meios-tons de 117 para 114. Num pixel o antialiasing do R e o do gancho do "?"
    se sobrepõem, e a tinta é a união dos traços, não a soma.
- **Largura da tinta do USAR?:** 26 → 25 px nos dois discos. Altura, traço, espessura, cores e ESCOLHER não mudam.

## 3. Consequência inevitável: o vazado entre R e ? diminui

O pedido manda preservar os vazados, mas com o "?" 1 px mais perto isso não é possível sem mudar o desenho.

**Por quê:** pela regra da placa (a mesma do JP), um vazado exige 3 colunas sem tinta entre o R e o "?". Com o deslocamento sobram 2,
e a placa fica parcialmente opaca nessa coluna.

| USAR? | CAND4 | CAND4b |
|---|---|---|
| D2: colunas entre R e ? (alfa) | 0,4 e **0** (vazado) | uma coluna com ≈ 0,3–0,4 (entalhe semitransparente) |
| D1 | ≈ 0,6 e ≈ 0,1 | uma coluna com ≈ 0,6 |
| Vazados (métrica das folhas, alfa < 0,3) | 5 | **0** |

**Na prática:** o entalhe continua visível como uma marca mais escura no fundo preto e mais clara no fundo branco, e o "?" fica
encostado ao USAR, como pedido. O vazado transparente, como o do T? do JP, deixa de existir.

**Para ter as duas coisas:** só alterando o próprio "?" (por exemplo, a haste mais à direita dentro da caixa) ou o R. Isso reabriria o
desenho, então não foi feito.

## 4. Arquivos

- `candidatas/`: as texturas 64×240 nativas.
- `folhas/D{1,2}_CAND4_x_CAND4b_*`: CAND4 atual × CAND4b.
- `folhas/D{1,2}_JP_EN_v6_CAND4b_*`: JP × EN × v6 vigente × CAND4b.
- Cada folha vem em três formatos: `1x_nativa`; `x10_sem_suavizacao` (vizinho mais próximo, com grade); `sim2x_bilinear` (alfa não
  pré-multiplicado, como o PPSSPP). Todas nos fundos branco, preto, cinza e transparente.
- `isolados/`: a CAND4b com alfa, 1× e ×10.
- `METRICAS_CAND4b.tsv`: métricas da CAND4 e da CAND4b.

## Reprodução

```
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/g3_cand4_ajuste_15dez.py traducao/AUDITORIA_GLOBAL_06DEZ/G3_LETTERING_CAND4b_15DEZ
```
