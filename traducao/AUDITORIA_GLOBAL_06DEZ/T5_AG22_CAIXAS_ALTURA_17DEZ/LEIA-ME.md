# T-5 / AG22 — caixas de diálogo com texto ampliado ｛N：｝ que passam do pé da tela (D2) — apresentação (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_T4_APROVACAO_B_T5.md`. **Nada foi alterado** (falas, construtor, EBOOT) e nenhuma ISO foi construída.
Histórico: `AG/AG22_altura_escala_07dez/LEIA-ME.md` (§1–§7). Aguarda a decisão do Mike.

## 1. Material visual (nesta pasta)

- `folhas/T5_<caso>_2x.png`: uma folha por caso. Cada faixa mostra a parte de baixo da tela (y 168–272), ampliada 2× sem interpolação.
  1. **NO JOGO**: captura real do estado atual (ISO EXP do D2, PPSSPP sw 1×, jogo normal).
  2. **SIMULAÇÃO do atual**: o mesmo texto refeito pelo simulador. Valida o método: a simulação reproduz o corte visto no jogo.
  3. Uma faixa por caixa de cada alternativa (A, B…), com o pé da tinta e o veredito.
- `simulacao/*.png`: as telas simuladas inteiras (480×272, PNG sem perdas).
- `folhas/T5_REFERENCIA_caixa_normal_x_GSEN0016A_3a_linha.png`: comparação no jogo (capturas reais) explicada no §3.
- **As simulações não são capturas.** O método e os limites estão no §5.

## 2. Por que corta (medido nas capturas)

- A caixa tem 3 linhas em posições fixas: linhas de base em y 225, 246 e 267 (preenchimento; a sombra fica 1 px abaixo).
- **O jogo não aumenta a entrelinha quando o texto é ampliado.** O trecho ｛N：｝ cresce para baixo: desce 13 × (N/100 − 1) px.
- Na 3ª linha, isso empurra as letras para além da última linha da tela (271).
- Numa caixa normal de 3 linhas, a 100 %, os descendentes da 3ª linha (p, q, g, j) já chegam ao pé da tela. É o limite do jogo
  inteiro.

## 3. Correção do diagnóstico de 13/12 (o `_GSEN_0016A`@57 não transborda)

- Em 13/12 o `_GSEN_0016A`@57 foi contado entre as 5 caixas "cortadas" (descendentes de "ponto", "que", "longe").
- A sua 3ª linha está **a 100 %**, na mesma posição de qualquer caixa normal de 3 linhas. A comparação no jogo (folha de referência,
  capturas reais) mostra a 3ª linha de uma caixa normal ("Então, até a próxima noite de luar") e a do `_GSEN_0016A`: **o aspecto é
  idêntico**.
- Portanto o "corte" do `_GSEN_0016A` é o mesmo de todas as caixas de 3 linhas do jogo, e não um transbordamento do AG22. Pelo
  simulador, o pé da tinta é 272 nos dois casos.
- **O critério de 13/12 ("≤ 330 cabe") também não serve:**
  - O que decide é a escala da 3ª linha, e não a soma das alturas.
  - O `_GSEN_0016A`, com 350, está no padrão.
  - O FAYA B, com 320, passaria do padrão.
- **Casos reais do AG22: 4 caixas:**
  - `_GSEN_0025A`@20;
  - `_JDAI_0003A`@254 e @528 (mesma fala);
  - `_FAYA_0030A`@130.

## 4. Casos e alternativas

O pé da tinta vem da simulação. Uma caixa normal de 3 linhas = 272; folga = caixa de 1–2 linhas, bem acima do pé.

### 4.1 `_GSEN_0025A`@20 (Akagi) — JP 誰にも……＿｛150：瀬菜ちゃんをやれるわけがあるかあああ！！｝ (2 linhas)

| | Caixas | Pé da tinta |
|---|---|---|
| Atual | "「Pra ninguém...... ｛150：como é que eu vou｝ / entregar a Sena-chan / pra alguéééém!!」" | 280: **corta** (visto no jogo) |
| **A (recomendada)** | ¶ antes do ampliado: caixa 1 "「Pra ninguém......」"; caixa 2 "「｛150：como é que eu vou entregar / a Sena-chan pra alguéééém!!｝」" | 230 / 259: folga |
| B | uma caixa, ampliado a 110: "Pra ninguém...... como é que eu vou entregar / a Sena-chan pra alguéééém!!" | 252: folga; ênfase menor que a do JP (150) |
| (não resolve) | ＿ como no JP, uma caixa: 100+150+150 | 280: corta |

### 4.2 `_JDAI_0003A`@254 e @528 (Daisuke, Cenários extras; a mesma fala nas duas variantes) — JP ｛135：嫌なものは嫌だと言え。＿大事なことは、必ず言葉で伝えるのだ！｝

| | Caixas | Pé da tinta |
|---|---|---|
| Atual | 135 × 3 linhas | 277: **corta** (visto no jogo) |
| **A (recomendada)** | ¶ na quebra do JP: caixa 1 "O que é ruim, diga que é ruim."; caixa 2 "O que é importante, diga sempre / com palavras!" (135 mantido) | 236 / 256: folga |
| B | uma caixa, a 110: "O que é ruim, diga que é ruim. / O que é importante, diga sempre com palavras!" | 252: folga; ênfase menor |

### 4.3 `_FAYA_0030A`@130 (Kyousuke) — JP 俺はあやせが好きだ！　あやせのことはなんでも知りたい！＿｛120：でもって、他のやつには水着姿も見られたくねえ！｝

| | Caixas | Pé da tinta |
|---|---|---|
| Atual | 100 + 120 + 120 | 275: **corta** (visto no jogo) |
| **A (recomendada)** | ¶ na quebra do JP: caixa 1 "Eu gosto da Ayase! / Quero saber tudo sobre a Ayase!"; caixa 2 "｛120：E não quero que nenhum outro cara te veja / de roupa de banho!｝" | 251 / 254: folga |
| B | uma caixa, ampliado a 110 (100 + 110 + 110) | 273: **continua passando** do padrão (1 px) |

### 4.4 `_GSEN_0016A`@57 (Presidente) — **recomendação: não alterar** (§3)

- O estado atual (pé 272) é igual ao de uma caixa normal.
- Alternativas simuladas, só para conferência:
  - **A:** ¶ depois de "Como é!?". A caixa 2 tem 3 linhas a 100 % e o mesmo pé 272.
  - **B:** "Como é!?" a 130; pé 272.
  - **C:** ¶ na quebra do JP + 130.
- Nenhuma delas muda o pé da 3ª linha. A e C só acrescentam uma caixa; B só reduz a ênfase.

### 4.5 As 2 caixas "rentes e legíveis" de 13/12 — **recomendação: não alterar**

- **`_CKUR_0017B`@84** (200 + 100 + 100): a 3ª linha está a 100 %, como nas caixas normais. Legível no jogo.
- **`_GSEN_0027E`@80** ("…Bandai Namco Games" / "FIM!!" a 135): a 3ª linha ampliada não tem descendentes. Legível no jogo, mas a
  posição passa do padrão.
- Se o Mike quiser margem também aí, uma variante pode ser preparada.

## 5. Método da simulação e limites (`AG/scripts/t5_simular_caixas_17dez.py`; números em `CALIBRACAO.json`)

- **Fonte:** a FONTE.PGF lida da própria ISO EXP do D2 (a das capturas).
- **Modelo de posição:** medido por correlação de gabarito nas 4 capturas reais e conferido com uma caixa normal de 3 linhas.
  - Glifo a 100 % = 0,78 × o tamanho nativo.
  - Trechos ampliados: ≈ 0,97 × N/100.
  - Linhas de base fixas.
  - x inicial da 1ª linha e das linhas seguintes.
- **Quebra em caixas:** a do construtor vigente (`construir.layout`), com nome e 「」 em cada caixa, como nas caixas de continuação reais.
- **Fundo:** a captura real, com o texto atual removido por inpaint (OpenCV). As manchas claras/borradas onde havia texto são
  efeito disso, não do jogo.
- **Estilo do texto:** preenchimento claro + sombra escura 1 px abaixo e à direita, observado nas capturas ampliadas. É aproximado.
- **Validação:** a simulação do texto atual coincide com a captura em ±3 px no topo, no pé e nas bordas de cada linha. A exceção é a
  borda direita da 1ª linha do `_JDAI`, com 8 px, porque o tamanho do trecho a 135 % tem ±2 % de incerteza. Os 4 cortes vistos no
  jogo são reproduzidos.
- **Incerteza:** ±3 px de posição e ±2 % de tamanho.
  - As alternativas A ficam com 12–41 px de folga, muito acima dessa incerteza.
  - Nos casos "no padrão / passa 1 px", a simulação não substitui o jogo.
- **Conferência no jogo:** o ¶ dentro de um trecho ｛N：｝ (`_JDAI`, A) reabre a escala na 2ª caixa pelo construtor, mas isso ainda
  não foi visto no jogo. Se aprovado, a conferência das caixas no PPSSPP fica para a ISO de teste consolidada do D2, sem ISO própria.

## 6. Decisão do Mike

1. **Alternativa por caso.** Recomendação:
   - A (¶, escala do JP mantida) no `_GSEN_0025A`@20, no `_JDAI_0003A`@254/@528 e no `_FAYA_0030A`@130;
   - sem mudança no `_GSEN_0016A`@57, no `_CKUR_0017B`@84 e no `_GSEN_0027E`@80.
2. **Se aprovado:**
   - ¶ nos arquivos de cena oficiais do D2 (4 unidades), com backup;
   - registro em `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`, elo EDIT do `teste_estado_d2_pos_A6.py`;
   - OBJ validado em memória (vozes, comandos e estrutura preservados; só as caixas de continuação acrescentadas);
   - cópia protegida e reserva do 22NOV_aq.
