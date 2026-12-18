# G-5 — indicadores de modo (`image_main/sg_auto_skip.gim`, 128×56): candidata com o lettering no tamanho do original (15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_G5_NOVA_CANDIDATA_FONTE_MENOR.md` (com o complemento "pular & auto").
**Estado: ✅ APROVADO e ENCERRADO pelo Mike em 15/12, 20h06** (`AG/PROMPT_MIKE_15DEZ_G5_APROVACAO_INDICADORES.md`), nas versões finais
D1 md5 85c1567bda70860ff6ee7d5a937f6f38 / sha256 40fddb84acbf5121759c28d985d004ee9befb84623bcba1345fb150a89c8b83b e
D2 md5 8f6d2e6b03fc915846c6199aa1bed773 / sha256 231ac163bc786822dc1cc51e24e6fd209e97601d5f5762b33a9e61de81efbc8f.
Texturas protegidas (somente leitura) e reservadas para o 22NOV_aq (`AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`). Ainda não estão
no manifesto nem em ISO; as versões vigentes não foram alteradas. **Não regenerar** (o `g5_pacote_15dez.py` grava nesta pasta).

## O que estava errado
A fonte PT da vigente e da candidata anterior era maior que a do original:
* altura-x de 7 linhas (6–12 / 24–32 / 42–48), contra 6 no JP/EN (8–13 / 26–31 / 44–49);
* letras mais largas e mais pesadas: massa de tinta por faixa ≈ 237, contra 167–187 no JP/EN.

O texto ocupava a faixa até 2 linhas acima do topo do ■ (o "aperto no topo"). Mover 1 px, como na candidata anterior, não resolvia isso.

## Método (sem fonte nova, sem reamostragem, sem desfoque)
O texto do original já é em inglês. A candidata monta o PT com os **próprios glifos do EN de cada disco**, copiando os pixels RGBA crus da
textura original. O degradê da faixa é idêntico linha a linha nas 3 faixas (o script verifica), então uma letra copiada de outra faixa,
na mesma linha relativa, mantém exatamente os pixels do original: tamanho, peso, espessura, antisserrilhado, cores, alfa e degradê.
* **m, o, d, p, u, a** = glifos do EN ("skip mode" / "auto mode" / "skip & auto"). O "mod" é o da faixa 0, mais nítido, nas duas
  faixas. "auto" e "& auto" são os blocos originais inteiros.
* **Letras que o EN não tem:**
  - **l** = haste do "k" (linhas 4–7) + haste do "i" (linhas 8–13), mesma fase de sub-pixel;
  - **r** = haste e ombro do "m".
* **"pular & auto"** (complemento do Mike): o trecho "& auto" é o bloco original do "skip & auto" de cada disco, com o & próprio do
  disco (no D2, o & pequeno do original; no D1, o & mais largo do original) e o espaçamento &–auto intacto. "pular" → "&" usa a mesma
  distância que "skip" → "&" tem no EN do disco (D2 4, D1 3).
* **Espaçamento, a regra medida no EN:**
  - entre letras: 2 colunas entre as partes fortes (cobertura ≥ 0,4);
  - entre palavras: 5 (o EN usa 5 e 6);
  - a 1ª coluna sólida fica em x 39, com o antisserrilhado em x 38, como no EN.
* **Base:** a textura JP do disco.
  - D2: como a v1 aprovada (recomposta sobre o JP).
  - D1: como a candidata recomposta. O degradê contínuo do JP fica preservado; a entrega tem 2 degraus.
* **O que fica idêntico ao JP:** o ■ amarelo, a borda diagonal, a linha clara do topo, os transparentes e tudo em x < 38 e x > 104.

## Resultado (medido; `METRICAS_G5.tsv`)
| | topo da altura-x (faixas 0/1/2) | base | massa | fim da tinta (x) |
|---|---|---|---|---|
| JP/EN D2 | 8 / 26 / 44 | 13 / 31 / 49 | 167–171 | 93 / 96 / 95 |
| PT vigente D2 | 6 / 26* / 42 | 12 / 32 / 48 | 236–239 | 101 / 103 / 103 |
| candidata anterior D2 | 7 / 25 / 43 | 13 / 31 / 49 | 237–239 | 101 / 103 / 103 |
| **nova D2** | **8 / 26 / 44** | **13 / 31 / 49** | 167–184 | 101 / 95 / 104 |
| JP/EN D1 | 8 / 26 / 44 | 13 / 31 / 49 | 179–187 | 92 / 95 / 95 |
| **nova D1** | **8 / 26 / 44** | **13 / 31 / 49** | 177–203 | 101 / 95 / 104 |

(*) na faixa 1 da vigente, a moda do topo cai em 26, mas a tinta começa na linha 24.

* **Ascendentes e descendentes:** topo das ascendentes nas linhas 4 / 22 / 40 e descendente do "p" até 16 / 52, iguais ao EN.
* **Massa:** a massa maior que a do EN nas faixas 0 e 2 vem só do número de letras ("modo pular" tem 10, "skip mode" 8); o peso por
  letra é o do original.
* **Margem direita:** "pular & auto" termina em x 104, e a faixa vai até x 107 (a vigente termina em x 103).
* **Conferências:**
  - cores: D2 84 e D1 84, todas já existentes na textura JP do disco (0 cor nova);
  - antisserrilhado: 0 sobreposição entre letras;
  - A3: PNG → `encode_to_gim` P8 → decodificado = idêntico nos dois discos.

## "&" idêntico ao original (pedido de 15/12, `AG/PROMPT_MIKE_15DEZ_G5_AMPERSAND_ORIGINAL.md`)
Conferência pixel a pixel (RGBA, faixa 2 inteira, linhas 37–55):
* o & do original (x 61–68) está na candidata em x 70–77, deslocado só na horizontal (+9) e sem deslocamento vertical, nos dois discos;
* o bloco "& auto" inteiro (x 61–95 → x 70–104) também é idêntico: mesmo tamanho, desenho, espessura, antisserrilhado, alinhamento e
  espaçamento &–auto.

**D1:** já era idêntico na versão anterior, e o md5 não mudou (85c1567b).

**D2:** a versão anterior (md5 b8cfcae0) diferia do original em 4 pixels de tom residual, com cobertura de 1,3–2,6 % e até 2 níveis
por canal. O compositor, com o limiar de ruído de 5 %, tinha trocado esses pixels pela cor pura da faixa: 2 no & (x 76/77), 1 entre o &
e o "a", 1 acima do "auto". O bloco "& auto" agora é copiado cru (`CRU` no compositor), e só esses 4 pixels mudaram (md5 8f6d2e6b).
O resto da candidata está byte a byte igual.

## Arquivos
| arquivo | md5 | sha256 |
|---|---|---|
| `candidatas/d2_sg_auto_skip_G5_CAND_glifos_EN_originais.png` | 8f6d2e6b03fc915846c6199aa1bed773 | 231ac163bc786822dc1cc51e24e6fd209e97601d5f5762b33a9e61de81efbc8f |
| `candidatas/d1_sg_auto_skip_G5_CAND_glifos_EN_originais.png` | 85c1567bda70860ff6ee7d5a937f6f38 | 40fddb84acbf5121759c28d985d004ee9befb84623bcba1345fb150a89c8b83b |

`folhas/D{1,2}_G5_JP_vigente_anterior_nova.png` mostram 4 colunas: JP/EN, PT vigente, candidata anterior e nova. Cada folha traz:
* 1x nativa sobre o azul da HUD, branco, preto, cinza e transparente;
* ×8 sem suavização, com guias: ciano = base, magenta = topo da altura-x do EN / do ■;
* simulação 2× bilinear com alfa direto (OpenGL 2×), mostrada ×2.

**Vigentes usadas na comparação:**
* D2: `RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png` (22NOV_ap linha 344);
* D1: a textura da entrega 1ea0b2ba, extraída e comparada em 15/12 (idêntica à extraída da entrega anterior em 06/12).

**Scripts:**
* `AG/scripts/g5_sg_auto_skip_glifos_en_15dez.py` (compositor);
* `AG/scripts/g5_pacote_15dez.py` (candidatas + A3 + métricas + folhas; `build/venv/bin/python … SAIDA`), determinístico.
Log: `geracao.log`.

## Pendente (depois da aprovação)
* D2: troca na linha 344 ao gerar o 22NOV_aq.
* D1: o recurso não está no manifesto; entra só num novo build do D1, com autorização.
* PPSSPP na ISO de teste consolidada (SELECT = modo pular, modo auto e os dois juntos).
