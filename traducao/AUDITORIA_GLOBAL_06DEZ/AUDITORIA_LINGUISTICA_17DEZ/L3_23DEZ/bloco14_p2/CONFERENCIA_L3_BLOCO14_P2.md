# L3, bloco 14, parte 2: Cenários das irmãs da Kuroneko (`_IYAM_0006A` a `_LTAM_0000A`) — 24/12/2026

**Estado: 19 propostas (L3-1068 a L3-1086) APROVADAS (autonomia editorial; L3-1070, L3-1071, L3-1076 e L3-1077 com ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B14_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** Bloco 14: partes 1 e 2 aplicadas (25 + 19 = 44 unidades); parte 3 a ler.

* Cobertura: 268 falas L3 (MAPA_L3) + 5 títulos + 4 avisos = 277 registros. Cenas: 0006A 61, 0007B 14, 0007E 41, 0008E 87, LTAM_0000A 65. O `COBERTURA_L3_BLOCO14_P2.tsv` tem 297 linhas: os 277 registros e mais 20 excluídas (9 reservadas canônicas + 11 T-5). Bate com o pedido.
* **Alcance real da leitura:** das 268 falas, 47 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 221 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. Das 11 T-5, 2 também estão no `revisao_humana/` e não foram exibidas; as outras 9 apareceram na extração só como contexto, sem reavaliação.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 9, mas os arquivos `traducao/disco2/revisao_humana/` destas cenas listam 59 unidades (1 + 4 + 22 + 24 + 8): as 9 canônicas, 1 título (`_IYAM_0007E`@1), 2 T-5 (`_IYAM_0007E`@41, `_IYAM_0008E`@104) e 47 falas L3. Nenhuma recebeu proposta.
* Reservadas canônicas, intocadas (9): `_IYAM_0006A` @70; `_IYAM_0007B` @47; `_LTAM_0000A` @121, @122, @123, @138, @139, @163, @164. O mapa só traz a contagem; os índices vêm de `FASE13_REVISAO_EDITORIAL_AUTONOMA/PENDENCIAS_NAO_VERIFICADAS.tsv`, que dá a mesma contagem por cena.
* T-5, intocadas (11): `_IYAM_0006A` @46, @47, @59, @60, @61, @75, @97; `_IYAM_0007E` @41; `_IYAM_0008E` @87, @104; `_LTAM_0000A` @116.
* Separadas por critério desta leitura, sem proposta (10), falas vizinhas do `revisao_humana/` ou do mesmo trecho pessoal: `_IYAM_0007E` @34, @35, @44, @110; `_LTAM_0000A` @68, @74, @75, @124, @128, @129.
* Propostas: 19 (0 graves, 10 médias, 9 leves): 0006A 5, 0007B 0, 0007E 2, 0008E 9, LTAM_0000A 3. `ST: rev1` preservado.
* Pontuação: reticências, travessões e sinal final comparados por script; nenhuma proposta muda a pontuação do L5.
* Títulos: os 5 são iguais no `envpsp.tsv` (`_IYAM_0006A` 6081; `_IYAM_0007B` 6085; `_IYAM_0007E` 6089; `_IYAM_0008E` 6093; `_LTAM_0000A` 6097). O de `_IYAM_0007E` está no `revisao_humana/` e foi só comparado por script.
* Avisos: os 4 (`_IYAM_0007B`@116 e @118; `_IYAM_0008E`@160 e @162) citam os nomes de opção iguais aos do `envpsp.tsv` (tokens 4474 e 4478). Sem erro objetivo, intocados.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente; até 3 linhas; até 480 u; maior: 480). O medidor reproduziu 25 dos 25 valores registrados na parte 1 do bloco 14.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

Nenhum item novo.

## Pontos decididos na aprovação

* **L3-1068, L3-1069, L3-1072 a L3-1075 e L3-1078 a L3-1086:** as 15 aprovadas como propostas.
* **L3-1070 e L3-1071 (やばい):** aprovadas juntas, com ajuste: o sentido está certo, mas "caso grave" soa artificial na fala. Os textos aplicados estão nas próprias propostas, abaixo.
* **L3-1076 e L3-1077 ("eu" de outra vida):** aprovadas juntas, com ajuste: "o meu eu de..." mantém a voz do "eu" de outra vida e evita "a eu". Na L3-1076 as aspas passam de "eu" para "duas gerações atrás", como no JP. Os textos aplicados estão nas próprias propostas, abaixo.
* **L3-1084 e L3-1085 (`_LTAM_0000A`):** repetem o texto da abertura do Disco 2 (`_AKYO_0000A`@908 e @911); aprovadas juntas.
* **L3-1078 e L3-1079:** ficam ao lado de uma linha do `revisao_humana/` (`_IYAM_0008E`@38), que não foi lida. As correções são só de pessoa verbal e de frase truncada; aprovadas.
* **Separadas para revisão humana (10) e as 59 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B14`.

## Lidos e mantidos de propósito

* `_IYAM_0006A`@81: "expansiva" para 豪快, como em `_DSAO_0017A`@80 e `_DSAO_0029A`@33.
* `_IYAM_0006A`@142, `_IYAM_0008E`@16 e @82: "Hmph" para フッ / っふ, forma usual da Kuroneko no projeto; não é a risada ふふ.
* `_IYAM_0006A`@155 e `_IYAM_0007E`@89: "venço até um deus" é a mesma frase, citada na segunda cena.
* `_IYAM_0007B`@31: "escolha errada do destino", como em `_BKIR_0040B`@27.
* `_IYAM_0007B`@37 e @94: "Aliás" para てか e "Se esforça aí" para がんばれよ, formas usadas pela Kiririn nos outros teatros.
* `_IYAM_0008E`@20, @28 e @82: "geração anterior" e "duas gerações atrás" para 先代 e 先々代, coerentes entre si.
* `_IYAM_0008E`@53: "balzaquianas" para 年増, conforme a `NT:` da cena.
* `_IYAM_0008E`@125: `o anjo da vingança, "Yamineko"` é aposto, sem artigo antes do nome.
* `_LTAM_0000A`@167: "Então é isso." para そう来たか, como em `EMAN_0043A`@20.

## Propostas

### `_IYAM_0006A`

**L3-1068** · LEVE · `_IYAM_0006A`@21 · narração (Kyousuke)

- JP: どんな決闘の挑み方をしたんだ、黒猫のやつ。
- EN: How in the world did Kuroneko issue her challenge?
- Atual: Que jeito de desafiar foi esse, Kuroneko?
- Proposta: **Que jeito de desafiar foi esse da Kuroneko?**
- Layout: 1>1 cx; 1 lin; 385
- Motivo: É narração, e o JP fala da Kuroneko em 3ª pessoa (黒猫のやつ; EN "How in the world did Kuroneko..."). Com vírgula antes do nome, o PT vigente se dirige a ela, que ainda não chegou. Mesmo critério de L3-211, aprovada.

**L3-1069** · LEVE · `_IYAM_0006A`@64 · オタク１

- JP: 日本人だったのか！
- EN: Otaku 1「So she was Japanese!」
- ES: 「Así que era japonesa!」
- Atual: Ela é japonesa!
- Proposta: **Então ela é japonesa!**
- Layout: 1>1 cx; 1 lin; 205
- Motivo: 日本人だったのか é descoberta: ele supunha outra coisa pelo nome "fairy" (EN "So she was Japanese!"). O PT vigente só afirma e perde a surpresa.

**L3-1070** · MÉDIA · `_IYAM_0006A`@150 · オタク１

- JP: おいあれ……やばくね？
- EN: Otaku 1「Hey, that girl... Isn't that bad?」
- ES: 「Oye, esa chica... Acaso no está mal?」
- Atual: Ei, aquilo... não é perigoso?
- Proposta: **Ei, aquilo... não é caso grave?**
- **Aplicado com ajuste (decisão editorial de 24/12): "Ei, aquilo... é grave, não é?"** Layout: 1 cx; 1 lin; 254. Motivo do ajuste: "caso grave" soa artificial na fala. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 1 lin; 279
- Motivo: やばくね？ é o espanto com o estado da Kuroneko fantasiada (EN "Isn't that bad?"). "Perigoso" é o sentido literal e sugere risco para a plateia. "Grave" já traduz やばい em `_IYAM_0000A`@121. Par com L3-1071.

**L3-1071** · MÉDIA · `_IYAM_0006A`@151 · オタク２

- JP: やばいって
- EN: Otaku 2「Really bad.」
- ES: 「Realmente mal.」
- Atual: É perigoso, sim.
- Proposta: **É caso grave, sim.**
- **Aplicado com ajuste (decisão editorial de 24/12): "É grave, sim."** Layout: 1 cx; 1 lin; 130. Motivo do ajuste: retoma a palavra da L3-1070. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 1 lin; 176
- Motivo: Réplica à @150: retoma a mesma palavra. Par com L3-1070.

**L3-1072** · MÉDIA · `_IYAM_0006A`@154 · narração (Kyousuke)

- JP: 全力でドン引き中のギャラリーたちだったが……空気を読まず、聖天使様はおっしゃった。
- EN: Facing the audience full of people trying to making sense of the situation... ignoring their confusion, the Holy Angel spoke.
- Atual: A plateia recuava com todas as forças... mas, sem ler o clima, o anjo sagrado disse:
- Proposta: **A plateia estava em choque total... mas, sem se tocar, o anjo sagrado disse:**
- Layout: 1>1 cx; 2 lin; 476 | A plateia estava em choque total... mas, sem se tocar, / o anjo sagrado disse:
- Motivo: Dois decalques. ドン引き é ficar chocado, não recuar; o projeto usa "chocado" e "horrorizada" (`BKIR_0033T`@144, `GIFG_0016A`@142). 空気を読まず é não se tocar do clima; "Se toca" já traduz 空気読めよ em `_BKIR_0010A`@221.

### `_IYAM_0007B`

0 novas propostas.

### `_IYAM_0007E`

**L3-1073** · LEVE · `_IYAM_0007E`@13 · narração (Kyousuke)

- JP: 黒猫は、着替えて来ると言って、一旦家に帰った。
- EN: Kuroneko said she wanted to change her clothes, so she headed home for now.
- Atual: A Kuroneko disse que ia trocar de roupa e voltou pra casa por um tempo.
- Proposta: **A Kuroneko disse que ia trocar de roupa e deu um pulo em casa.**
- Layout: 1>1 cx; 2 lin; 414 | A Kuroneko disse que ia trocar de roupa e deu / um pulo em casa.
- Motivo: 一旦 indica ida rápida, com volta: os dois se encontram logo depois (@14). "Voltou pra casa por um tempo" sugere ausência longa.

**L3-1074** · MÉDIA · `_IYAM_0007E`@84 · fairy

- JP: 成程。いい覚悟だ。ふふ、どんな願掛けをしたのか知らないが――頑張り給え
- EN: Fairy「Indeed. A firm resolution. Heh, I don't know what kind of wish you have in mind but... do your best.」
- Atual: Entendo. Boa determinação. Hehe, não sei que promessa você fez, mas — esforce-se.
- Proposta: **Entendo. Boa determinação. Fufu, não sei que promessa você fez, mas — esforce-se.**
- Layout: 1>1 cx; 2 lin; 393 | Entendo. Boa determinação. Fufu, não sei / que promessa você fez, mas — esforce-se.
- Motivo: ふふ = "Fufu", conforme o JP (`GLOSSARIO.md` §1b), como em L3-1053 e L3-1061, aprovadas. O travessão fica.

### `_IYAM_0008E`

**L3-1075** · MÉDIA · `_IYAM_0008E`@22 · 珠希

- JP: わたし、もう、そういうのは……
- EN: Tamaki「I am already over that...」
- ES: 「Ya superé eso...」
- Atual: Eu já não... com essas coisas...
- Proposta: **Eu já... parei com essas coisas...**
- Layout: 1>1 cx; 1 lin; 297
- Motivo: "Eu já não... com essas coisas..." não forma frase: falta o verbo. O JP omite o predicado, mas o sentido é que ela já deixou disso (EN "I am already over that"). As duas pausas ficam.

**L3-1076** · LEVE · `_IYAM_0008E`@32 · 黒猫

- JP: よろしい。書いていたわけではないわ。――“先々代”の私が書いたものを、読み返していたのよ
- EN: Kuroneko「Very well. I am not writing, but reading what my original self has written.」
- Atual: Muito bem. Não estava escrevendo. —Estava relendo o que a "eu" de duas gerações atrás escreveu.
- Proposta: **Muito bem. Não estava escrevendo. —Estava relendo o que eu escrevi "duas gerações atrás".**
- **Aplicado com ajuste (decisão editorial de 24/12): `Muito bem. Não estava escrevendo. —Estava relendo o que o meu eu de "duas gerações atrás" escreveu.`** Layout: 1 cx; 3 lin; 337. Motivo do ajuste: "o meu eu de..." mantém a voz do "eu" de outra vida e evita "a eu". O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 2 lin; 436 | Muito bem. Não estava escrevendo. —Estava / relendo o que eu escrevi "duas gerações atrás".
- Motivo: "A 'eu' de duas gerações atrás" põe artigo em "eu", o mesmo problema de L3-71 e L3-157, aprovadas. No JP, as aspas estão em “先々代”, não em 私. A ideia de que é ela mesma em outra vida fica. Par com L3-1077.

**L3-1077** · MÉDIA · `_IYAM_0008E`@37 · narração (Rino)

- JP: かつての私が来世に向けて記した、運命の書。
- EN: The book of destiny my former self has written for the coming world.
- Atual: O livro do destino que a eu de antigamente escreveu para a vida seguinte.
- Proposta: **O livro do destino que eu escrevi, antigamente, para a vida seguinte.**
- **Aplicado com ajuste (decisão editorial de 24/12): "O livro do destino que o meu eu de outrora escreveu para a vida seguinte."** Layout: 1 cx; 2 lin; 472. Motivo do ajuste: o mesmo da L3-1076. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 2 lin; 420 | O livro do destino que eu escrevi, antigamente, / para a vida seguinte.
- Motivo: "A eu de antigamente" não é português (critério de L3-71, L3-157 e L3-477, aprovadas). "Antigamente" já traduz かつての em `FAYA_0120E`@84 e `_DSAO_0021A`@42. Par com L3-1076.

**L3-1078** · MÉDIA · `_IYAM_0008E`@39 · 黒猫

- JP: 叔母様は、この運命に従わなかった
- EN: Kuroneko「You did not follow this fate, my Aunt.」
- ES: 「No seguiste este destino, mi tía.」
- Atual: A titia não seguiu este destino.
- Proposta: **Você não seguiu este destino, titia.**
- Layout: 1>1 cx; 1 lin; 328
- Motivo: A Rino fala com a própria Tamaki, que responde na @40 (EN "You did not follow this fate, my Aunt"). Em 3ª pessoa, parece falar dela a outra pessoa. "Você" + "titia" já é a forma da @19.

**L3-1079** · LEVE · `_IYAM_0008E`@40 · 珠希

- JP: ……それは、まぁ。それを書いた人の望みは、すでに叶っていましたし
- EN: Tamaki「...Well, um... The wish of the person who wrote that has already been fulfilled.」
- Atual: ......Bom, isso. O desejo de quem escreveu já tinha se realizado.
- Proposta: **......Bom, pois é. O desejo de quem escreveu já tinha se realizado.**
- Layout: 1>1 cx; 2 lin; 410 | ......Bom, pois é. O desejo de quem escreveu / já tinha se realizado.
- Motivo: それは、まぁ é a concordância sem graça de quem não tem como negar. "Bom, isso." fica truncado e sem sentido. O resto e o "......" ficam.

**L3-1080** · LEVE · `_IYAM_0008E`@47 · 日向

- JP: い、言ったな！　言ってはならないことを！
- EN: Hinata「Y-You said it! The words that should not be uttered!」
- ES: 「T-Tú lo dijiste! Las palabras que no deben ser pronunciadas!」
- Atual: Ah, falou! Falou o que não se fala!
- Proposta: **F-falou! Falou o que não se fala!**
- Layout: 1>1 cx; 1 lin; 302
- Motivo: O JP gagueja (い、言ったな), e EN e ES mantêm ("Y-You", "T-Tú"). O PT vigente perdeu a hesitação. Mesmo critério de L3-212 e L3-243, aprovadas.

**L3-1081** · MÉDIA · `_IYAM_0008E`@49 · 日向

- JP: そういうレベルじゃないんだって！　見てよこの絶望的なキツさ！　脚の長さも足りないし！
- EN: Hinata「I'm not at that level yet! Look at this despair-inducing tightness! The leg part is also too short!」
- Atual: Não é questão de nível! Olha esse aperto desesperador! E as pernas não são compridas o bastante!
- Proposta: **Não é coisa que dieta resolva! Olha esse aperto desesperador! E as minhas pernas nem são compridas o bastante!**
- Layout: 1>1 cx; 3 lin; 440 | Não é coisa que dieta resolva! Olha esse aperto / desesperador! E as minhas pernas nem são / compridas o bastante!
- Motivo: Responde a "é só fazer dieta" (@48): そういうレベルじゃない diz que o caso não se resolve assim. "Não é questão de nível!" é decalque e não responde. "As pernas" também pode ser lido como as da calça; são as dela.

**L3-1082** · LEVE · `_IYAM_0008E`@89 · narração (Rino)

- JP: 痛みには弱い肉体なのだ。
- EN: This body is weak to pain.
- ES: Este cuerpo es débil al dolor.
- Atual: É um corpo fraco para a dor.
- Proposta: **É um corpo sensível à dor.**
- Layout: 1>1 cx; 1 lin; 235
- Motivo: 痛みには弱い = que aguenta mal a dor. "Fraco para a dor" é decalque, com regência que o PT não usa.

**L3-1083** · MÉDIA · `_IYAM_0008E`@108 · 黒猫

- JP: ……ク、ククク……クククク
- EN: Kuroneko「...Ku, kukuku...kukuku...」
- ES: 「...Ku, kukuku...kukuku...」
- Atual: ......He, hehehe... hehehehe.
- Proposta: **......Ku, kukuku... kukukuku.**
- Layout: 1>1 cx; 1 lin; 255
- Motivo: ククク é a risada teatral de "Kuroneko", herdada pela Rino: "Kukuku", como em L3-1044 e L3-1067, aprovadas (EN e ES "kukuku"). A pontuação fica.

### `_LTAM_0000A`

**L3-1084** · LEVE · `_LTAM_0000A`@20 · narração (Kyousuke)

- JP: 俺の名前は高坂京介。ごく平凡な学生である。
- EN: My name is Kousaka Kyousuke. I'm a very ordinary student...
- Atual: Meu nome é Kousaka Kyousuke. Um estudante comum.
- Proposta: **Meu nome é Kousaka Kyousuke. Um estudante comum e corriqueiro.**
- Layout: 1>1 cx; 2 lin; 417 | Meu nome é Kousaka Kyousuke. Um estudante / comum e corriqueiro.
- Motivo: O JP repete, sem mudança, a apresentação de `_AKYO_0000A`@908, já traduzida assim, e a @21 brinca com a repetição. O PT vigente perde o ごく e o eco. Par com L3-1085.

**L3-1085** · MÉDIA · `_LTAM_0000A`@23 · narração (Kyousuke)

- JP: 今日も俺は、いつもどーりの夏休みを満喫していた。
- EN: Today, I will be fully enjoying my summer vacation, like usual.
- Atual: Hoje, como sempre, eu aproveitava as férias de verão do jeito de sempre.
- Proposta: **Hoje, como sempre, eu aproveitava as férias de verão.**
- Layout: 1>1 cx; 1 lin; 480
- Motivo: "Como sempre" e "do jeito de sempre" repetem a mesma ideia na frase. O JP é idêntico ao de `_AKYO_0000A`@911, já traduzido assim. Par com L3-1084.

**L3-1086** · LEVE · `_LTAM_0000A`@177 · 桐乃

- JP: お願いします！　どーしても会いたいんです！
- EN: Kirino「I beg you! I want to see them, no matter what!」
- ES: 「Te lo ruego! Quiero verlas, cueste lo que cueste!」
- Atual: Por favor! Eu quero muito conhecer as duas!
- Proposta: **Eu lhe peço, por favor! Quero muito conhecer as duas!**
- Layout: 1>1 cx; 2 lin; 294 | Eu lhe peço, por favor! / Quero muito conhecer as duas!
- Motivo: A Kirino passa para a fala polida (お願いします, 会いたいんです), e é disso que o Kyousuke reclama na @179 ("Esse jeito de falar dá nojo"). No PT vigente a fala é normal, e a reclamação fica sem motivo.
