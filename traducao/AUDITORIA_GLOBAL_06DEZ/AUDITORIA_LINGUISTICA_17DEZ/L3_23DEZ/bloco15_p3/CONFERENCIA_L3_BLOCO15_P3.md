# L3, bloco 15, parte 3: Cenários extras (`_JDAI_0006A` e `_JDAI_0007A`) — 24/12/2026

**Estado: 14 propostas (L3-1145 a L3-1158) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B15_P3`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** BLOCO 15 ENCERRADO NO FONTE (16 + 20 + 14 = 50 unidades). É o último bloco do `MAPA_L3.tsv`.

* Cobertura: 257 falas L3 (116 + 141) + 2 títulos = 259 registros. O `COBERTURA_L3_BLOCO15_P3.tsv` tem 271 linhas: os 259 registros, a reservada e as 11 T-5. Bate com o pedido.
* **Alcance real da leitura:** as 257 falas foram lidas contra JP, EN e ES (onde há). O script de extração não mascarou as linhas excluídas: o texto da reservada `_JDAI_0006A`@106 e o das 11 T-5 apareceu na saída como contexto. Nenhuma delas foi avaliada nem recebeu proposta.
* **Reservadas:** sem divergência. O `MAPA_L3.tsv` conta 1 e o `revisao_humana/_JDAI_0006A.tsv` lista 1 unidade (@106). A `_JDAI_0007A` não tem arquivo em `revisao_humana/`.
* T-5, intocadas (11): `_JDAI_0006A` @64, @98, @107, @165, @194 e @278; `_JDAI_0007A` @122, @190, @231, @235 e @302.
* Separadas por critério desta leitura, sem proposta (19): `_JDAI_0006A` @72, @97, @103, @109, @116, @119, @129, @135, @149, @153, @155, @158, @161, @163, @168, @170, @171, @249, @251. Na `_JDAI_0007A`, nenhuma.
* Propostas: 14 (0 graves, 6 médias, 8 leves): 0006A 3, 0007A 11. Todas em fala `ST: rev1`, fora das exceções do L5.
* Pontuação: `violacoes()` sem ocorrência nos 14 textos. Número de reticências e de travessões e sinal final iguais aos vigentes.
* Layout: medido com `construir.layout`; todas em 1 caixa, como o PT vigente, até 3 linhas e no máximo 450 u (L3-1156). O medidor reproduziu 20 dos 20 valores registrados na parte 2.
* Títulos `@1` ("Sena", "Kanako"): sem erro objetivo. O `envpsp.tsv` não tem token com 瀬菜編 ou 加奈子編; os tokens 6190 e 6189 só trazem o nome do arquivo da cena. Não há texto a comparar.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

Nenhum item novo.

## Pontos decididos na aprovação

* **L3-1145 a L3-1158:** as 14 aprovadas como propostas.
* **L3-1155 e L3-1156:** aprovadas juntas.
* **L3-1146, L3-1157 e L3-1158:** ふふふ/ふふ = "Fufufu"/"Fufu" (`GLOSSARIO.md` §1b).
* **`_JDAI_0006A`@292 (ウフフ):** sem mudança; o §1b não fixa essa risada.
* **Separadas para revisão humana (19, inclusive @72 e @149) e a linha do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B15`.

Observações da leitura:

* **L3-1147 ("Que moça mais absurda"):** とんでもない não tem outra ocorrência parecida no projeto; a escolha da palavra é a mais discutível do lote.
* **L3-1153 ("ganhar a vida fazendo o que a gente ama"):** 好きなこと é "o que gosta"; "ama" entra para evitar a regência de "gostar de".
* **Separadas com problema de texto, sem proposta:** `_JDAI_0006A`@72 mistura "o senhor" e "te" na mesma frase; `_JDAI_0006A`@149 usa "hihihi" para ふふふ, contra a regra das risadas. Ficam para a revisão humana.

## オジサマ na `_JDAI_0006A`

Conferidas em conjunto, sem erro objetivo e sem proposta de troca:

* "coroa": @64 (T-5), @67, @124 e @126.
* "senhor coroa": @97, @116, @129, @137 e @170.
* "o senhor": @119.
* A @106 (reservada) não foi avaliada.

A forma curta serve ao apelido citado ou recusado, e "senhor coroa" ao chamado e à menção com admiração. "Titio", na `_JDAI_0002A` (@74 e @75), é da Saori.

## Papel da Yoshino (佳乃)

O mesmo das partes 1 e 2: mulher do Daisuke e apresentadora do quadro, em tom polido.

## Lidos e mantidos de propósito

* `_JDAI_0006A`@293 e `_JDAI_0007A`@314: "Mãe" para 母さん entre o casal, como nas partes 1 e 2 e em `_BKIR_0025A`@201 e `_KIFK_0009A`@94.
* `_JDAI_0006A`@292: "hihihi" para ウフフ. O projeto usa "Hihi", "hihihi" e "Ufufu" para essa risada; o §1b não a fixa.
* `_JDAI_0006A`@216: "fora do normal" para 世間とズレている.
* `_JDAI_0006A`@231: gerúndio "escondendo isso"; o sujeito é o mesmo da oração principal.
* `_JDAI_0007A`@73: "Sei lá" para 別にー, resposta de pouco caso no registro da Kanako.
* `_JDAI_0007A`@85: "cerveja" para お酒 é mais específico que o JP, mas serve à comparação.
* `_JDAI_0007A`@115, @117 e @127: "tirar de boba" para バカにする, coloquial e igual nas três.
* `_JDAI_0007A`@213: "terceiro ano do fundamental" para 中三; a norma dos níveis escolares não é desta parte.
* `_JDAI_0007A`@256: "acreditou nisso" retoma "as circunstâncias ou os outros"; vago, mas compreensível.
* `_JDAI_0007A`@96 e @318: "Hum" para むぅ; a divergência já está listada na parte 1.
* Aberturas e encerramentos da Yoshino: mesmo texto das partes 1 e 2.

## Propostas

### `_JDAI_0006A`

**L3-1145** · LEVE · `_JDAI_0006A`@124 · 大介

- JP: ふむ……悪くない着眼点だ。だがオジサマはやめなさい
- EN: Daisuke「Hmm... Not a bad viewpoint. But stop it with the Uncle.」
- Atual: Hum... não é um mau ponto de vista. Mas pare com esse "coroa".
- Proposta: **Hum... o seu olhar não é nada mau. Mas pare com esse "coroa".**
- Layout: 1>1 cx; 2 lin; 421 | Hum... o seu olhar não é nada mau. Mas pare / com esse "coroa".
- Motivo: 着眼点 é aquilo em que a pessoa repara. "Ponto de vista" em PT é opinião, e a Sena não deu nenhuma: ela falou do "olho" dela (@123). O Disco 1 já traduz o termo por "olhar" (`GIFG_0030A`@90, "Que olhar perspicaz.").

**L3-1146** · MÉDIA · `_JDAI_0006A`@141 · 瀬菜

- JP: ふふふ、私の目はごまかせませんよ……
- EN: Sena「Fufufu, you can't fool my eyes...」
- ES: 「Fufufu, no puedes engañar a mis ojos...」
- Atual: Hihihi, o meu olho não se engana...
- Proposta: **Fufufu, os meus olhos o senhor não engana...**
- Layout: 1>1 cx; 1 lin; 421
- Motivo: 私の目はごまかせませんよ = "você não consegue me enganar" (EN "you can't fool my eyes"). "O meu olho não se engana" diz outra coisa: que ela nunca erra. ふふふ é "Fufufu" pela regra das risadas (§1b), forma já usada pela Sena em `_GSEN_0012A`@31; "Hihihi" é a de ひひひ.

**L3-1147** · MÉDIA · `_JDAI_0006A`@275 · narração (Daisuke)

- JP: ……とんでもない娘だったな
- EN: ...What an outrageous girl.
- ES: ...Qué chica tan escandalosa.
- Atual: ......Que moça incrível.
- Proposta: **......Que moça mais absurda.**
- Layout: 1>1 cx; 1 lin; 249
- Motivo: とんでもない aqui é o espanto de quem acabou de aturar o surto dela (EN "outrageous"). "Que moça incrível" em PT é elogio.

### `_JDAI_0007A`

**L3-1148** · LEVE · `_JDAI_0007A`@130 · 加奈子

- JP: や。加奈子バカだけどバカじゃねーから
- EN: Kanako「Nope. I'm an idiot but I'm not stupid, either.」
- ES: 「Nop. Soy una idiota pero tampoco soy estúpida.」
- Atual: Pera. A Kanako é boba, mas não é boba, tá?
- Proposta: **Não. A Kanako é boba, mas não é boba, tá?**
- Layout: 1>1 cx; 1 lin; 409
- Motivo: や。 é a forma curta de いや: ela discorda do Daisuke (EN "Nope"). "Pera" pede que ele espere, sentido que o JP não tem. O jogo com a palavra repetida fica.

**L3-1149** · MÉDIA · `_JDAI_0007A`@163 · 大介

- JP: それこそおまえが考えることであろう
- EN: Daisuke「That is something you have to think about for yourself.」
- Atual: Isso é justamente você quem tem que pensar.
- Proposta: **É justamente você quem tem de pensar nisso.**
- Layout: 1>1 cx; 1 lin; 424
- Motivo: Construção truncada e erro de regência: "isso é você quem tem que pensar" deixa "isso" solto, e o verbo pede "em". Mesmo caso de L3-145, aprovada.

**L3-1150** · LEVE · `_JDAI_0007A`@165 · 加奈子

- JP: んー、そうなんだけどさ。 でもよくわかんないんだから仕方ねーべ？
- EN: Kanako「Hmm, well yeah, but... I don't really know, so what other choice do I have?」
- Atual: Hmm, é verdade, mas... eu não entendo direito, então não tem jeito, ué?
- Proposta: **Hmm, é verdade, mas... eu não entendo direito, então não tem jeito, né?**
- Layout: 1>1 cx; 2 lin; 440 | Hmm, é verdade, mas... eu não entendo direito, / então não tem jeito, né?
- Motivo: べ？ pede a concordância dele. "Ué?" marca estranheza e não encaixa no fim da frase. A Kanako já usa "né?" para べ？ na @198 e para だべ？ na @208.

**L3-1151** · LEVE · `_JDAI_0007A`@198 · 加奈子

- JP: まぁ、必要最低限あればいいんだ。 けど、あるに越したことはねーべ？
- EN: Kanako「Well, it's enough to have just the bare minimum, but it's hard to earn more, right?」
- Atual: Bom, se tiver o mínimo necessário, tá bom. Mas, ter mais, melhor ainda, né?
- Proposta: **Bom, se tiver o mínimo necessário, tá bom. Mas, quanto mais, melhor, né?**
- Layout: 1>1 cx; 2 lin; 403 | Bom, se tiver o mínimo necessário, tá bom. / Mas, quanto mais, melhor, né?
- Motivo: "Mas, ter mais, melhor ainda" fica sem ligação entre as partes. あるに越したことはない = quanto mais houver, melhor.

**L3-1152** · LEVE · `_JDAI_0007A`@216 · 加奈子

- JP: 寝ないで頑張ってる姉キの背中見りゃ、嫌でもわかっちゃうって
- EN: Kanako「Watching my sister trying her best without even sleeping, I understand it even if I don't want to.」
- Atual: Vendo a minha irmã se matando sem dormir, a gente entende, querendo ou não.
- Proposta: **Vendo a minha irmã se matar de trabalhar, sem dormir, a gente entende, querendo ou não.**
- Layout: 1>1 cx; 2 lin; 443 | Vendo a minha irmã se matar de trabalhar, / sem dormir, a gente entende, querendo ou não.
- Motivo: 寝ないで頑張ってる = esforçar-se sem dormir. "Se matando", sem complemento, admite a leitura literal; "se matar de trabalhar" fecha a expressão.

**L3-1153** · MÉDIA · `_JDAI_0007A`@218 · 加奈子

- JP: 自分の好きなことで食ってくのがどんだけ壮絶なもんかって
- EN: Kanako「To earn a living doing what you like is such a magnificent thing.」
- Atual: O quanto é brutal viver fazendo o que se gosta.
- Proposta: **O quanto é brutal ganhar a vida fazendo o que a gente ama.**
- Layout: 1>1 cx; 2 lin; 378 | O quanto é brutal ganhar a vida fazendo / o que a gente ama.
- Motivo: 食ってく = sustentar-se (EN "earn a living"), e o PT vigente só diz "viver". Também há erro de regência: "fazendo o que se gosta" (gostar de). "A gente" já é o sujeito da @216, que esta fala completa.

**L3-1154** · MÉDIA · `_JDAI_0007A`@220 · 加奈子

- JP: でも超楽しそうだからスゲーと思うよ……ちょっと気持ちわりーけど
- EN: Kanako「But, she looks so happy, I think she's amazing too... It's a bit sickening, though...」
- Atual: Mas ela parece se divertir pra caramba, então eu acho demais... meio esquisito, mas.
- Proposta: **Mas ela parece se divertir pra caramba, então eu acho demais... mesmo sendo meio esquisito.**
- Layout: 1>1 cx; 2 lin; 448 | Mas ela parece se divertir pra caramba, então eu / acho demais... mesmo sendo meio esquisito.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento (mesmo achado de L3-102, L3-133 e L3-1125, aprovadas). A ressalva do けど passa para "mesmo sendo".

**L3-1155** · MÉDIA · `_JDAI_0007A`@247 · 大介

- JP: おまえの悩みは、時が来れば必ず選ばねばならんものだ
- EN: Daisuke「In your case, you will have to decide right then and there, without time to worry about it.」
- Atual: A sua aflição é algo que, quando chegar a hora, você vai ter de escolher sem falta.
- Proposta: **O que aflige você é uma escolha que, quando chegar a hora, terá de ser feita sem falta.**
- Layout: 1>1 cx; 2 lin; 423 | O que aflige você é uma escolha que, quando / chegar a hora, terá de ser feita sem falta.
- Motivo: No PT vigente ela teria de "escolher a aflição". O JP fala da decisão que causa a dúvida, a de seguir ou não os estudos (EN "you will have to decide"). "Aflige" mantém a ligação com a @243 e a @244.

**L3-1156** · LEVE · `_JDAI_0007A`@248 · 大介

- JP: それまでにやっておくべきことは少なからずあるはず
- EN: Daisuke「There should be many things you can do before that happens.」
- Atual: Até lá, deve haver não poucas coisas que você precisa fazer.
- Proposta: **Até lá, não devem ser poucas as coisas que você precisa fazer.**
- Layout: 1>1 cx; 2 lin; 450 | Até lá, não devem ser poucas as coisas que você / precisa fazer.
- Motivo: "Deve haver não poucas coisas" é decalque de 少なからず e trava a frase. O sentido e o tom formal do Daisuke ficam.

**L3-1157** · LEVE · `_JDAI_0007A`@266 · 加奈子

- JP: ふふ……エヘヘ……
- EN: Kanako「Hehe... Hahaha...」
- ES: 「Jeje... Jajaja...」
- Atual: Hehe... hehehe...
- Proposta: **Fufu... hehehe...**
- Layout: 1>1 cx; 1 lin; 155
- Motivo: ふふ é "Fufu" pela regra das risadas (§1b); "Hehe" iguala as duas risadas, que no JP são diferentes (ふふ × エヘヘ). As reticências ficam.

**L3-1158** · LEVE · `_JDAI_0007A`@317 · 佳乃

- JP: ふふふ。ありがとう。あれ冷凍食品ですけどね
- EN: Yoshino「Hehehe, thanks. That was frozen food, though.」
- ES: 「Jejeje, gracias. Aunque era comida congelada.」
- Atual: Hihihi. Obrigada. Mas era comida congelada.
- Proposta: **Fufufu. Obrigada. Mas era comida congelada.**
- Layout: 1>1 cx; 1 lin; 421
- Motivo: ふふふ é "Fufufu" pela regra das risadas (§1b), como na L3-1144, aprovada, também da Yoshino. "Hihihi" é a forma de ひひひ.
