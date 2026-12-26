# L3, bloco 13, parte 1: rota Kanako (`_KIFK_0017A` a `_KIFK_0024A`) — 24/12/2026

**Estado: 19 propostas (L3-969 a L3-987) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B13_P1`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** Partes seguintes do bloco 13 (`_KIFK_0025A` a `_KIFK_0039E`) a ler.

* Cobertura: 376 falas L3 (MAPA_L3) + 8 títulos = 384 registros. Cenas: 0017A 106, 0018A 26, 0019T 82, 0020A 9, 0021A 6, 0022A 46, 0023A 46, 0024A 55. O `COBERTURA_L3_BLOCO13_P1.tsv` tem 438 linhas: os 384 registros e mais 54 "EXCLUÍDA" (45 reservadas e 11 T-5, com 2 sobreposições em `_KIFK_0022A`). Não há avisos de interface. Bate com o pedido.
* **Alcance real da leitura:** das 376 falas, 86 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 290 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das reservadas e das T-5 também não foi exibido. Em `_KIFK_0021A` só 5 falas eram elegíveis e em `_KIFK_0023A` só 3, todas de reticências.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 45, mas os arquivos `traducao/disco2/revisao_humana/` destas cenas listam 137 unidades (29 + 0 + 7 + 0 + 23 + 26 + 52 + 0): as 45 reservadas, 2 títulos (`_KIFK_0021A`@1 e `_KIFK_0023A`@1), 4 T-5 não reservadas (`_KIFK_0017A`@154 e @282, `_KIFK_0023A`@27 e @55) e 86 falas L3. Nenhuma recebeu proposta.
* Reservadas (MAPA_L3; lista G2/G3 do T-11), intocadas (45): `_KIFK_0021A` @23, @24, @25, @26, @27, @28, @47, @48, @49, @50, @51, @56, @57, @58, @59, @63, @64, @65, @66, @67, @69; `_KIFK_0022A` @38, @39, @42, @48, @49, @51, @52, @54, @55, @56, @57, @58, @60, @61, @63, @64, @149, @150; `_KIFK_0023A` @60, @61, @70, @71, @72, @83.
* T-5, intocadas (11): `_KIFK_0017A` @82, @154, @233, @240, @256, @282; `_KIFK_0022A` @42, @55, @101; `_KIFK_0023A` @27, @55.
* Separadas por critério desta leitura, sem proposta (33):
  * falas curtas de reação, vizinhas do `revisao_humana/`: `_KIFK_0017A` @268; `_KIFK_0021A` @38, @68; `_KIFK_0022A` @106, @108, @109, @125, @126, @143, @144, @147, @151; `_KIFK_0023A` @26, @36, @49;
  * contexto de namoro com personagem menor de idade, ou fala vizinha: `_KIFK_0017A` @78, @79, @80, @83, @84; `_KIFK_0018A` @22, @23, @24, @25, @26, @27, @28, @47; `_KIFK_0021A` @21; `_KIFK_0024A` @91, @92, @94, @95.
* Propostas: 19 (0 graves, 8 médias, 11 leves): 0017A 6, 0018A 0, 0019T 6, 0020A 1, 0021A 1, 0022A 0, 0023A 0, 0024A 5. `ST: rev1` preservado.
* Pontuação: reticências, travessões, aspas e sinal final iguais aos vigentes em todas (conferido por script).
* Títulos: os 8 são iguais no `envpsp.tsv` (`_KIFK_0017A` 5841; `_KIFK_0018A` 5845; `_KIFK_0019T` 5849; `_KIFK_0020A` 5853; `_KIFK_0021A` 5857; `_KIFK_0022A` 5861; `_KIFK_0023A` 5865; `_KIFK_0024A` 5869); nenhuma proposta. Os de `_KIFK_0021A` e `_KIFK_0023A` estão no `revisao_humana/` e foram só comparados por script.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 466). O medidor reproduziu 17 dos 17 valores registrados na parte 3 do bloco 12.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **L3-979 + L3-980:** a segunda retoma "cara" da primeira; aprovadas juntas.
* **L3-982 (`_KIFK_0021A`@22):** cena quase toda reservada, mas a fala só trata de estudo e não está no `revisao_humana/`. Aprovada.
* **L3-985 e L3-987:** trocam a resposta por outra; conferidas contra a fala anterior e a seguinte. Aprovadas.
* **Separadas para revisão humana (33) e as 137 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B13`, no encerramento do bloco 13.

## Separada com possível correção (decisão humana)

* `_KIFK_0017A`@84: "Isso não tem nada a ver comigo" para ガラじゃねぇ se lê como "não me diz respeito"; o sentido é "não combina comigo". Ficou separada por ser vizinha do `revisao_humana/` e da T-5 @82.

## Lidos e mantidos de propósito

* `_KIFK_0017A`@26: "Bem-vindaaa" para おかえりー, igual a `_KIFK_0005A`@69.
* `_KIFK_0017A`@100: "Fica olhando!!" para 見とけよ é discutível, mas a fala é igual em `_KIFK_0015A`@115 e `_KIFK_0027A`@178; mudar só esta quebraria a repetição.
* `_KIFK_0017A`@139: "o bolo da Kana-chan" em 3ª pessoa carinhosa, sem mistura com "você".
* `_KIFK_0017A`@164 e `_KIFK_0022A`@68: "cortada(s)" para ツッコミ, padrão do projeto.
* `_KIFK_0017A`@262: "feira de Halloween" para ハロウィンフェア.
* `_KIFK_0018A`@53 e @57: "a minha irmã" para 姉貴 em 3ª pessoa, conforme o `GLOSSARIO.md`.
* `_KIFK_0019T`@66 e `_KIFK_0024A`@110: "Pensando bem" para そういや／そういえば, padrão do projeto.
* `_KIFK_0019T`@107, @126 e @156: "É..." para あの……, hesitação.
* `_KIFK_0022A`@66 e @81: "homem de princípios" para 硬派, com a réplica "Princípios, nada."
* `_KIFK_0022A`@83: "Onde?" para どこがだ, como em `_DSAO_0020A`@164.
* `_KIFK_0024A`@227 e @232: "comer agradecendo", literal e retomado na @250.

## Propostas

### `_KIFK_0017A`

**L3-969** · MÉDIA · `_KIFK_0017A`@145 · narração (Kanako)

- JP: まぁ、あやせと桐乃がダメとなると。
- EN: Well, asking Ayase or Kirino is no go.
- ES: Bueno, preguntarle a Ayase o Kirino es que no.
- Atual: Bom, se a Ayase e a Kirino não dão.
- Proposta: **Bom, já que não dá pra contar com a Ayase nem com a Kirino.**
- Layout: 1>1 cx; 2 lin; 388 | Bom, já que não dá pra contar com a Ayase / nem com a Kirino.
- Motivo: ダメとなると = se não dá para recorrer às duas (EN "is no go"). "Se a Ayase e a Kirino não dão" não tem complemento e, em PT-BR, abre uma leitura vulgar que o JP não tem. Continua na `@146`.

**L3-970** · MÉDIA · `_KIFK_0017A`@166 · 加奈子

- JP: どーすりゃいいと思う？
- EN: Kanako「What do you think I should do?」
- ES: 「Qué crees que debería hacer?」
- Atual: O que você acha que eu faço?
- Proposta: **O que você acha que eu devo fazer?**
- Layout: 1>1 cx; 1 lin; 338
- Motivo: どーすりゃいい = o que devo fazer (EN "What do you think I should do?"). "O que você acha que eu faço?" se lê como pergunta sobre o que ela costuma fazer.

**L3-971** · LEVE · `_KIFK_0017A`@185 · 加奈子

- JP: そうしねーと、なんか、ダメな気がすんだよ
- EN: Kanako「And if I can't achieve that, it feels like things won't work out.」
- Atual: Se eu não fizer isso, sei lá, sinto que não presta.
- Proposta: **Se eu não fizer isso, sei lá, sinto que não vai dar certo.**
- Layout: 1>1 cx; 2 lin; 262 | Se eu não fizer isso, sei lá, / sinto que não vai dar certo.
- Motivo: ダメな気がする = ter a sensação de que não vai funcionar (EN "it feels like things won't work out"). "Sinto que não presta" fica sem sujeito e "prestar" é juízo de valor.

**L3-972** · MÉDIA · `_KIFK_0017A`@250 · 加奈子

- JP: 姉貴に相談したのがバカだった
- EN: Kanako「It was stupid of me to try to get advice from you.」
- ES: 「Fue estúpido de mi parte intentar recibir consejos de ti.」
- Atual: Fui uma besta de pedir conselho pra minha irmã.
- Proposta: **Fui uma besta de pedir conselho pra você, Aneki.**
- Layout: 1>1 cx; 1 lin; 454
- Motivo: A Kanako fala com a própria Kanata, que responde na `@251` (EN "from you", ES "de ti"). "Pra minha irmã" soa como se falasse dela a outra pessoa. O `GLOSSARIO.md` (§4) fixa "Aneki" como tratamento, já usado na `@120`.

**L3-973** · LEVE · `_KIFK_0017A`@251 · 彼方

- JP: まぁまぁ。ほら、とりあえずケーキでも食べようよ。そしたらいい考えが浮かぶかも
- EN: Kanata「Now, now. Come on, let's have some of that cake! You might think of something good afterwards.」
- Atual: Calma, calma. Olha, por enquanto, come um bolo. Aí pode ser que venha uma boa ideia.
- Proposta: **Calma, calma. Olha, primeiro vamos comer um pouco de bolo. Aí pode ser que venha uma boa ideia.**
- Layout: 1>1 cx; 3 lin; 397 | Calma, calma. Olha, primeiro vamos comer / um pouco de bolo. Aí pode ser que venha / uma boa ideia.
- Motivo: 食べようよ é convite às três (EN "let's have some of that cake"). "Come um bolo" se lê como comer um bolo inteiro, e "por enquanto" soa provisório (critério de L3-319, aprovada).

**L3-974** · LEVE · `_KIFK_0017A`@310 · きらら

- JP: あらら、わたしも料理できませんよ～？
- EN: Kirara「Oh dear, but I can't cook, either~」
- ES: 「Oh querido, pero yo tampoco sé cocinar~」
- Atual: Ixi, eu também não sei cozinhar~?
- Proposta: **Ixi, eu também não sei cozinhar, viu~?**
- Layout: 1>1 cx; 1 lin; 358
- Motivo: É aviso, não pergunta. Sem a partícula, a Kirara parece perguntar se ela mesma sabe cozinhar. Mesmo critério de L3-273 e L3-320, aprovadas; a Kanata já diz "viu?" na `@307`.

### `_KIFK_0018A`

0 propostas.

### `_KIFK_0019T`

**L3-975** · LEVE · `_KIFK_0019T`@79 · narração (Kanako)

- JP: ……なんか苦手だ、こいつ。
- EN: ...Feels tough, dealing with this person.
- ES: ...Se siente difícil lidiar con esta persona.
- Atual: ......Sei lá, não me dou com essa aí.
- Proposta: **......Sei lá, não me dou bem com essa aí.**
- Layout: 1>1 cx; 1 lin; 354
- Motivo: 苦手 = ter dificuldade com alguém. "Não se dar com" é estar de relações cortadas; falta o "bem". Mesmo caso de L3-377, aprovada; `_CKUR_0024E`@48 já traduz 苦手 por "não me dou muito bem com ela".

**L3-976** · LEVE · `_KIFK_0019T`@82 · 麻奈実

- JP: 今日は夕ご飯のお買い物？
- EN: Manami「Buying ingredients for dinner?」
- ES: 「Comprando ingredientes para la cena?」
- Atual: Hoje é compra pro jantar?
- Proposta: **Hoje veio fazer compras pro jantar?**
- Layout: 1>1 cx; 1 lin; 334
- Motivo: "Hoje é compra pro jantar?" é decalque de 今日は夕ご飯のお買い物？ e fica sem sujeito. A Manami pergunta o que ela veio fazer.

**L3-977** · LEVE · `_KIFK_0019T`@103 · 麻奈実

- JP: ウチはね～、今晩いわしの照り焼きと、ごぼうを甘辛く煮たのがいいかなって
- EN: Manami「My family's having marinated pilchard and bittersweet boiled burdock tonight.」
- Atual: Lá em casa, hoje à noite, acho que vai ser sardinha teriyaki e bardana cozida no agridoce.
- Proposta: **Lá em casa, hoje à noite, acho que vai ser sardinha teriyaki e bardana cozida num molho doce e salgado.**
- Layout: 1>1 cx; 3 lin; 466 | Lá em casa, hoje à noite, acho que vai ser sardinha / teriyaki e bardana cozida num molho doce / e salgado.
- Motivo: 甘辛く煮た = cozido em molho doce e salgado (açúcar e shoyu). "Agridoce" em PT é doce e azedo, outro sabor. Não achei outra ocorrência de 甘辛 nas falas consultadas dos dois discos.

**L3-978** · LEVE · `_KIFK_0019T`@139 · 加奈子

- JP: あたしら、昨日会ったばっかなのに
- EN: Kanako「We only just met yesterday.」
- ES: 「Solo nos conocimos ayer.」
- Atual: A gente se conheceu ontem.
- Proposta: **A gente só se conheceu ontem.**
- Layout: 1>1 cx; 1 lin; 296
- Motivo: O PT vigente omite o ばっかなのに (EN "only just met yesterday"), que é o motivo do estranhamento da `@138`.

**L3-979** · LEVE · `_KIFK_0019T`@153 · 麻奈実

- JP: きょうちゃんのことを抜きにしても、おせっかいをしてあげたくなっちゃう顔をしてるもん。いまの加奈子ちゃん
- EN: Manami「Putting Kyou-chan aside, your current expression really makes people feel like meddling in your affairs, Kanako-chan.」
- Atual: Mesmo deixando o Kyou-chan de lado, você tá com cara de quem me dá vontade de ajudar, Kanako-chan.
- Proposta: **Mesmo deixando o Kyou-chan de lado, você tá com uma cara que me dá vontade de ajudar, Kanako-chan.**
- Layout: 1>1 cx; 3 lin; 437 | Mesmo deixando o Kyou-chan de lado, você tá / com uma cara que me dá vontade / de ajudar, Kanako-chan.
- Motivo: "Com cara de quem me dá vontade de ajudar" mistura duas construções e não fecha. É a cara dela que desperta a vontade de ajudar.

**L3-980** · LEVE · `_KIFK_0019T`@154 · 加奈子

- JP: そんな顔……
- EN: Kanako「That expression...」
- ES: 「Esa expresión...」
- Atual: Que cara...
- Proposta: **Com essa cara...**
- Layout: 1>1 cx; 1 lin; 160
- Motivo: A frase continua na `@155` ("Talvez eu esteja."), como no JP (そんな顔……／してるかも). "Que cara..." se lê como exclamação e não se liga à continuação. Forma par com a L3-979.

### `_KIFK_0020A`

**L3-981** · LEVE · `_KIFK_0020A`@21 · narração (Kanako)

- JP: まさか、こんなにあっさりＯＫするなんて。
- EN: I didn't expect she would give an OK so easily.
- ES: No esperaba que aceptara tan fácilmente.
- Atual: quem diria que ela fosse aceitar tão fácil.
- Proposta: **quem diria que ela ia aceitar tão fácil.**
- Layout: 1>1 cx; 1 lin; 331
- Motivo: "Quem diria que ela fosse" usa subjuntivo onde o PT pede indicativo. Mesmo critério de L3-132 e L3-215, aprovadas. Continua a `@20`.

### `_KIFK_0021A`

**L3-982** · MÉDIA · `_KIFK_0021A`@22 · narração (Kyousuke)

- JP: 仕方ないので、俺は受験勉強に励んでいた。
- EN: Can't do anything about that, so I've been studying vigorously for the upcoming examinations.
- Atual: Sem jeito, mergulhei nos estudos pro vestibular.
- Proposta: **Como não tinha jeito, mergulhei nos estudos pro vestibular.**
- Layout: 1>1 cx; 2 lin; 400 | Como não tinha jeito, mergulhei nos estudos / pro vestibular.
- Motivo: 仕方ないので = como não havia o que fazer. "Sem jeito" se lê como envergonhado. Mesmo caso de L3-309, aprovada, que já registrou esta fala.

### `_KIFK_0022A`

0 propostas.

### `_KIFK_0023A`

0 propostas.

### `_KIFK_0024A`

**L3-983** · LEVE · `_KIFK_0024A`@108 · 佳乃

- JP: 京介、どう？　今日のおかず
- EN: Yoshino「How does the food taste today, Kyousuke?」
- ES: 「Cómo sabe la comida hoy, Kyousuke?」
- Atual: Kyousuke, e aí? Os pratos de hoje?
- Proposta: **Kyousuke, e aí? Gostou dos pratos de hoje?**
- Layout: 1>1 cx; 1 lin; 408
- Motivo: "Os pratos de hoje?" fica como pergunta sem verbo; a Yoshino quer saber o que ele achou da comida (EN "How does the food taste today").

**L3-984** · MÉDIA · `_KIFK_0024A`@113 · 京介

- JP: 美味しいってほどでもないかな。普通だ
- EN: Kyousuke「I wouldn't go as far as to say it's delicious. It's average.」
- Atual: Gostoso, não sei. Normal.
- Proposta: **Não chega a ser gostoso. Normal.**
- Layout: 1>1 cx; 1 lin; 322
- Motivo: 美味しいってほどでもない = não chega a tanto (EN "I wouldn't go as far as to say it's delicious"). "Gostoso, não sei" troca a avaliação por dúvida e enfraquece a reação da Yoshino na `@124`.

**L3-985** · MÉDIA · `_KIFK_0024A`@160 · 佳乃

- JP: 桐乃は？
- EN: Yoshino「Kirino?」
- ES: 「Kirino?」
- Atual: E a Kirino?
- Proposta: **E você, Kirino?**
- Layout: 1>1 cx; 1 lin; 147
- Motivo: A Yoshino pergunta à própria Kirino, que responde na `@171`. "E a Kirino?" soa como se perguntasse dela a outra pessoa. Mesma forma da `@142` ("E você, querido?").

**L3-986** · MÉDIA · `_KIFK_0024A`@181 · narração (Kyousuke)

- JP: ……お袋のヤツ、なに必死になってんだ？
- EN: ...Geez Mom, why are you so desperate for a compliment?
- Atual: ......O que a minha mãe tá tão aflita?
- Proposta: **......Por que a minha mãe tá tão aflita?**
- Layout: 1>1 cx; 1 lin; 334
- Motivo: Erro de sintaxe: "O que a minha mãe tá tão aflita?" não forma pergunta em PT. なに必死になってんだ pergunta o motivo, como em `EMAN_0044T`@116 ("por que eu tô tão desesperado?").

**L3-987** · MÉDIA · `_KIFK_0024A`@228 · 大介

- JP: ああ
- EN: Daisuke「Yeah.」
- ES: 「Sí.」
- Atual: Pode.
- Proposta: **Sim.**
- Layout: 1>1 cx; 1 lin; 56
- Motivo: O Daisuke confirma a `@227` ("Então tenho que comer agradecendo."; EN "Yeah"). "Pode." é a resposta da `@57`, em que a Yoshino pede permissão, e aqui não responde a nada. Ele já usa "Sim" na `@208`.
