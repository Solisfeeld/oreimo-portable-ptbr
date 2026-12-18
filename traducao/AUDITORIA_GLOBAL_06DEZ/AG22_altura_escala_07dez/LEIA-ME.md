# AG22 — texto ampliado ｛N：…｝ que passa do pé da caixa (D2; achado no jogo em 07/12/2026, noite 3)

## 1. O que foi visto
- **`_GSEN_0025A` @20 (Akagi), na ISO EXP do D2 (s66, `testes/visuais/etapaE_07dez/`).** A cena foi alcançada em jogo contínuo a
  partir da inspeção do `_GSEN_0024A`.
  - PT: "Pra ninguém...... ｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝".
  - O construtor quebra a fala em **3 linhas, todas a 150 %** (a 1ª mistura texto normal e ampliado). **A 3ª linha sai cortada pelo
    pé da tela** ("pra alguéééém!!" pela metade): `AG22_GSEN0025A_bloco20_cortada_EXP_sw1x.png`.
  - JP: 「誰にも……＿｛150：瀬菜ちゃんをやれるわけがあるかあああ！！｝」, em 2 linhas (normal + 150 %), que cabem.
- **`_GSEN_0027E` @80 (fim da rota, s65):** "｛110："Não tem como eu entrar＿na Bandai Namco Games"｝＿｛135：FIM!!｝" fica em 3 linhas
  (110 + 110 + 135). O "FIM!!" termina **rente ao pé da tela** (y≈270): legível, mas sem margem (`AG22_GSEN0027E_FIM_rente_EXP_sw1x.png`).
  O JP tem 2 linhas (110 + 135).

## 2. Causa
O construtor já conta a escala na **largura** (`construir.width`), mas a quebra e a divisão em caixas usam 3 linhas por caixa sem
considerar a **altura** das linhas ampliadas. O EBOOT e o mecanismo de quebra não foram alterados (regra do pedido).

## 3. Varredura (só leitura): `AG/scripts/ag22_altura_escala_07dez.py`
A conta, feita nas caixas finais do OBJ da ISO: altura da caixa = soma, por linha, da maior escala daquela linha. O texto fora de
comando conta 100. A calibração usa o JP do mesmo disco.
- **D2, JP:** 368 caixas com escala. As de 3 linhas chegam no máximo a **330**. O máximo geral é 400 ("９９９" a 300 % em 2 linhas).
- **D2, PT (EXP):** 368 caixas com escala; 16 delas com 3 linhas. **Acima de 330 (o máximo do JP para 3 linhas):**

| cena | bloco PT | altura | linhas | situação |
|---|---|---|---|---|
| `_GSEN_0025A` | 20 | 450 | 150+150+150 | **cortada no jogo** |
| `_JDAI_0003A` | 254 e 528 | 405 | 135+135+135 | só por medida (Cenários extras, bloqueados no jogo); provável corte |
| `_CKUR_0017B` | 84 | 400 | 200+100+100 | só por medida |
| `_GSEN_0027E` | 81 (@80) | 355 | 110+110+135 | **visto no jogo: rente ao pé, legível** |
| `_GSEN_0016A` | 58 | 350 | 150+100+100 | só por medida |
| `_FAYA_0030A` | 130 | 340 | 100+120+120 | só por medida |

- **D1:** só 1 caixa com escala, igual ao JP (200). Não há caso no D1.
- Lista: `AG22_D2_EXP.tsv` (acima do máximo geral do JP, 400) e a tabela acima (acima de 330).

## 4. Estado e decisão
- **ABERTO. Nada foi alterado.** As falas, a quebra e o EBOOT estão intactos.
- A correção pede uma decisão de texto e de formato, que é sua. Opções a preparar, se você quiser:
  1. quebra manual (＿/¶) que leve parte da fala para uma 2ª caixa, como o construtor já faz com as caixas de continuação, sem cortar
     conteúdo;
  2. ampliar só o trecho que o JP amplia, deixando o resto em 100 %;
  3. escala PT um pouco menor, se a fala tiver de ficar numa caixa só.
- A conferência no jogo dos 5 casos "só por medida" precisa de inspeção ou de jogo até as falas. O `_JDAI` depende de save.

## 5. Resumo para decisão (08/12/2026, item 5 do pedido de 08/12) — nada aplicado
**Problema.** Falas com texto ampliado ｛N：…｝ que, em PT, ocupam 3 linhas ampliadas. A caixa comporta 3 linhas de 100 %. O construtor não
soma a altura das linhas ampliadas e põe tudo numa caixa só.
**Discos e recursos.** Só o D2, e só caixas de diálogo (nenhuma imagem). O D1 não tem caso (1 caixa com escala, igual ao JP).

| caso | JP (linhas / altura) | EN da tradução inglesa* | PT atual (EXP) | no PPSSPP |
|---|---|---|---|---|
| `_GSEN_0025A`@20 (Akagi, "…pra alguéééém!!") | 100+150 = 250 | 2 linhas 150+150 = 300 | 150+150+150 = 450 | **cortada** (s66) |
| `_GSEN_0027E`@80 ("…Bandai Namco Games" / FIM!!) | 110+135 = 245 | 110+110+135 = 355 | 110+110+135 = 355 | **rente ao pé, legível** (s65) |
| `_JDAI_0003A` blocos PT 254 e 528 (Daisuke) | 2 linhas | 135+135+135 = 405 | 135+135+135 = 405 | não visto (exige save) |
| `_CKUR_0017B` bloco PT 84 (Hinata) | 2 linhas | 100+180+100 = 380 | 200+100+100 = 400 | não visto |
| `_GSEN_0016A` bloco PT 58 (presidente do clube) | 2 linhas | 150+100+100 = 350 | 150+100+100 = 350 | não visto |
| `_FAYA_0030A` bloco PT 130 (Kyousuke) | 2 linhas | 100+120+120 = 340 | 100+120+120 = 340 | não visto |
| `_GSEN_0025A`@172 ("９９９" de dano) | 100+300 = 400 | 100+100+300 = 500 | 100+300 = 400 (igual ao JP) | sem problema no PT |

\* Medido no OBJ EN extraído (`build/extraido/disco2_en`), com o ＿ explícito do EN; o EN mantém a escala aberta através do ＿, então a
altura foi recontada à mão. O EN não foi conferido no PPSSPP.

**Leitura.** No JP, nenhuma caixa com 3 linhas passa de 330. O EN tem os mesmos casos de risco (exceto o `_GSEN_0025A`@20); ou seja,
herda-se do EN o padrão "3 linhas ampliadas", e o PT só piora no `_GSEN_0025A`@20, que é o único **cortado** visto no jogo.
**Soluções possíveis** (todas sem cortar conteúdo; qualquer uma exige nova ISO de teste e conferência no jogo):
1. **quebra manual em 2 caixas** (¶) nas falas cortadas: o JP já usa caixas separadas em falas longas; mantém a escala do JP;
2. **ampliar só o trecho que o JP amplia**: no `_GSEN_0025A`@20 o JP amplia só 「瀬菜ちゃんをやれるわけがあるかあああ！！」, e a 1ª
   linha ("Pra ninguém......") volta a 100 %; cabe em 100+150+150 = 400 se o trecho ampliado couber em 2 linhas;
3. **escala menor no PT** (ex. 150 → 130) quando a fala tiver de ficar numa caixa só.
**O que o Mike decide.** (a) Se corrige só o caso cortado (`_GSEN_0025A`@20) ou também os rentes/medidos (355–405). (b) Qual das 3
formas usar (pode ser uma por caso). (c) Se aceita o `_GSEN_0027E`@80 como está (legível, igual ao EN). Recomendação técnica, sem
aplicar: opção 2 no `_GSEN_0025A`@20 (fiel ao que o JP amplia); o resto só depois de ver no jogo.

## 6. Conferência em jogo normal (13/12/2026) — nada aplicado
Os 5 casos que estavam "só por medida" foram vistos em **jogo normal** na ISO EXP do D2 (md5 0f8c3adc…), com o PPSSPP isolado em
software 1×. Os três do jogo vieram das capturas-alvo (`shot_blocos`) das partidas de cobertura s120; os do `_JDAI` vieram das passagens
pelos Cenários extras, abertos em jogo normal desde 11/12.

| caso | altura | no PPSSPP (jogo normal) | captura |
|---|---|---|---|
| `_JDAI_0003A`@254 (variante 1) | 405 | **cortada**: a 3ª linha "com palavras!」" perde a parte de baixo das letras | `testes/visuais/etapaE_09dez/s102_d2_jdair1/capturas/f__JDAI_0003A_0254_a.png` |
| `_JDAI_0003A`@528 (variante 2) | 405 | **cortada** (igual à @254) | `testes/visuais/etapaE_09dez/s113_jdai_falasr1/capturas/f__JDAI_0003A_0528_a.png` |
| `_CKUR_0017B`@84 | 400 | rente ao pé da tela e **legível**: a 3ª linha não tem descendente | `testes/visuais/etapaE_08dez/s120_d2cobr10/capturas/alvo__CKUR_0017B_0084_a.png` |
| `_GSEN_0016A`@58 | 350 | **descendentes cortadas** (p, q, g de "ponto", "que", "longe") | `testes/visuais/etapaE_08dez/s120_d2cobr11/capturas/alvo__GSEN_0016A_0058_a.png` |
| `_FAYA_0030A`@130 | 340 | **descendentes cortadas** (j, p de "veja", "roupa") | `testes/visuais/etapaE_08dez/s120_d2cobr8/capturas/alvo__FAYA_0030A_0130_a.png` |

Folhas sem perdas, com a tela 2× e a faixa inferior 4×:
- `AG22_jogo_normal_s120_13dez.png` (sha256 8d51e3c6…): CKUR, GSEN, FAYA;
- `AG22_jogo_normal_JDAI_13dez.png` (sha256 f052a6d1…): `_JDAI` 254 e 528.

**Leitura.** Em todas as caixas de 3 linhas acima de 330 (o máximo do JP), a 3ª linha fica no pé da tela. O corte aparece sempre que essa
linha tem descendente (de 340 para cima) e chega às letras inteiras em 405 e 450. Só ficam legíveis as linhas sem descendente:
`_CKUR_0017B`@84 e `_GSEN_0027E`@80. Hoje, portanto: **5 caixas cortadas** (`_GSEN_0025A`@20 e os dois `_JDAI_0003A` com letras cortadas;
`_GSEN_0016A`@58 e `_FAYA_0030A`@130 com descendentes cortadas) e **2 rentes e legíveis**. Com isso, as 7 caixas acima de 330 estão
vistas no jogo. A decisão (a)–(c) do §5 continua com o Mike. Nada foi alterado.

## 7. Variantes de formato calculadas (13/12/2026, noite) — nada aplicado
Mudam só o formato: ¶, ＿ ou escala. O texto PT não muda. Cálculo feito com o `construir.layout` vigente, a mesma quebra do build,
e as alturas pela regra do §2. Script e saída completa em `variantes_13dez/`: `ag22_variantes_13dez.py` e `RESULTADO.txt`.
- **Limite seguro: ≤ 330 por caixa.** É o máximo do JP em 3 linhas, e o §6 mostra corte a partir de 340.
- ✔ = cabe; ✘ = continua cortando.

| caso (JP) | variante | caixas → altura | |
|---|---|---|---|
| `_GSEN_0025A`@20 (JP 誰にも……＿｛150：…｝ = 100+150) | atual | 1 → 150+150+150 = 450 | ✘ |
| | ＿ depois de "Pra ninguém......", como no JP | 1 → 100+150+150 = 400 | ✘ |
| | ¶ antes do trecho ampliado (escala 150 mantida) | 2 → 100 \| 150+150 = 300 | ✔ |
| | escala 110 no trecho ampliado | 1 → 110+110 = 220 | ✔ (perde ênfase) |
| `_JDAI_0003A`@254/@528 (JP 135+135, 2 linhas) | atual | 1 → 135×3 = 405 | ✘ |
| | ¶ na quebra do JP (escala 135 mantida) | 2 → 135 \| 135+135 = 270 | ✔ |
| | escala 110 | 1 → 110+110 = 220 | ✔ (perde ênfase) |
| `_GSEN_0016A`@57/PT 58 (JP ｛150：なんだって！？｝ … ＿なにが…) | atual | 1 → 150+100+100 = 350 | ✘ |
| | ¶ na quebra do JP | 2 → 150+100+100 = 350 \| 100 | ✘ (a 1ª caixa continua 350) |
| | ¶ depois de "Como é!?" (150 mantida) | 2 → 150 \| 100+100+100 = 300 | ✔ |
| | "Como é!?" a 130 | 1 → 130+100+100 = 330 | ✔ (no limite) |
| | ¶ na quebra do JP + "Como é!?" a 130 | 2 → 330 \| 100 | ✔ (no limite) |
| `_FAYA_0030A`@130 (JP 100＿｛120：…｝, 2 linhas) | atual | 1 → 100+120+120 = 340 | ✘ |
| | ¶ na quebra do JP (120 mantida) | 2 → 100+100 = 200 \| 120+120 = 240 | ✔ |
| | escala 110 no trecho ampliado | 1 → 100+110+110 = 320 | ✔ (ênfase menor) |

**Correção da recomendação anterior.** A forma 2 do §5 seria ampliar só o trecho que o JP amplia. O PT já faz isso nos 5 casos.
No `_GSEN_0025A`@20, pôr o ＿ como no JP ainda dá 400 e continua cortando, então a forma 2 não resolve nenhum deles.

**Recomendação técnica.** A decisão é do Mike.
- **Forma 1 (¶), com a escala do JP mantida:** a única que conserva a ênfase do original nos 5 casos.
  - `_GSEN_0025A`@20: ¶ antes do ampliado.
  - `_JDAI_0003A` (as duas unidades): ¶ na quebra do JP.
  - `_GSEN_0016A`: ¶ depois de "Como é!?".
  - `_FAYA_0030A`: ¶ na quebra do JP.
  - Custo: uma caixa a mais em cada fala, ou seja, um toque a mais.
- **Escala menor:** mantém uma caixa só, mas reduz a ênfase.
  - No `_GSEN_0016A` a 130, a caixa fica exatamente no limite de 330.
- Os 2 casos rentes e legíveis (`_CKUR_0017B`@84 e `_GSEN_0027E`@80) só mudam se o Mike escolher tratar todas as caixas acima de 330
  (pergunta (a) do §5).
- Depois de aplicado: gerar a ISO de teste do D2 e conferir as 5 caixas no jogo.
  - O ¶ dentro de um trecho ｛N：｝ (`_JDAI`) reabre a escala na 2ª caixa no `layout`, mas ainda não foi visto no jogo.

## 8. Reapresentação como T-5 (17/12/2026) — nada aplicado
Ver `AG/T5_AG22_CAIXAS_ALTURA_17DEZ/LEIA-ME.md`: simulação calibrada contra as capturas reais.
- Posições fixas das linhas (base 225/246/267): o trecho ampliado desce 13 × (N/100 − 1) px.
- **Correção deste documento:** o `_GSEN_0016A`@57 (§6) não transborda. A 3ª linha dele está a 100 % e é igual à de uma caixa normal
  (comparação no jogo).
- O limite "≤ 330" do §7 não decide nada; o que decide é a escala da 3ª linha.
- Casos reais: 4 caixas. A recomendação está no §6 do T-5.
