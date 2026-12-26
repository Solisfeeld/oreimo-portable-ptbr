# L3, bloco 5, parte 3: rota Manami (`_EMAN_0007A`, `_EMAN_0008T`, `_EMAN_0009A`) — 23/12/2026

**Estado: 34 propostas (L3-337 a L3-370, 17 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B5_P3`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). Bloco 5 ENCERRADO NO FONTE: 11 + 44 + 34 = 89 unidades da leitura normal, mais 18 da repescagem Opus 5.6 na parte 1. OBJ em memória pendente na etapa local.**

* Lidas: 302 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 305 registros em `COBERTURA_L3_BLOCO05_P3.tsv`. Cenas: 0007A 100, 0008T 110, 0009A 92.
* **As três cenas têm trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0007A`@N = @N+137, `_EMAN_0008T`@N = @N+156, `_EMAN_0009A`@N = @N+151. Aprovar ou recusar os dois IDs do par juntos.
* Reservadas: 0. T-5 excluídas e intocadas (4): `_EMAN_0007A`@94 e @231; `_EMAN_0008T`@38 e @194.
* Propostas: 34 (0 graves, 18 médias, 16 leves). `ST: rev1`, decisão T-5 e pontuação do L5 preservados.
* Separadas para revisão humana: nenhuma. O toque acidental (`_EMAN_0007A` e `_EMAN_0008T`) foi lido: nesta rota os dois já são universitários. Nele, as propostas só corrigem pessoa gramatical, repetição, gaguejo, um decalque e a expressão どうかしてた.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5509, 5513 e 5517); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 476).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0007A`@21: "Dia de semana, meio do dia, e gente demais..." sem verbo, natural como resmungo.
* `_EMAN_0007A`@44: "terraço de Kiyomizu", já aprovada (L22h).
* `_EMAN_0007A`@88, `_EMAN_0008T`@28, @37, @75, @93, @115 e @133, `_EMAN_0009A`@136: "o Kyou-chan" em 3ª pessoa, jeito carinhoso da Manami, sem mistura com "você" (critério da parte 2).
* `_EMAN_0007A`@117: "Toque acidental" para ラッキースケベ, solução registrada na NT.
* `_EMAN_0009A`@86: "Isso não precisa ficar perguntando, né?", tópico coloquial.

## Propostas

**L3-337 e L3-338** · MÉDIA · `_EMAN_0007A`@28 e @165 · narração (Kyousuke)
- JP: いや、お前も若い人なんだけどな、年齢的には。
- EN: Erm, you're part of that group too, age-wise at least.
- Atual: Não, você também é gente jovem, pela idade.
- Proposta: **Bom, você também é gente jovem, pelo menos na idade.**
- Layout: 1>1 cx; 2 lin; 309 | Bom, você também é gente jovem, / pelo menos na idade.
- Motivo: 「いや」 aqui só amortece o comentário (EN "Erm"); "Não, você também é gente jovem" se lê como negação (mesmo critério de L3-124, aprovada). 「年齢的には」 = "ao menos na idade" (EN "age-wise at least"); "pela idade" se lê como causa e perde a ressalva, que é a piada.

**L3-339 e L3-340** · LEVE · `_EMAN_0007A`@29 e @166 · 京介
- JP: 夏休みだってのに、他に行くところはなかったのかねえ
- EN: Kyousuke「If that's the case, they should be spending their vacation somewhere else.」
- Atual: Férias de verão, e não tinha outro lugar pra ir, não?
- Proposta: **Férias de verão, e esse pessoal não tinha outro lugar pra ir, não?**
- Layout: 1>1 cx; 2 lin; 379 | Férias de verão, e esse pessoal não tinha / outro lugar pra ir, não?
- Motivo: O Kyousuke reclama dos outros turistas (EN "they"). Sem sujeito, o PT vigente parece falar dele e da Manami, e a resposta dela na fala seguinte ("a gente também") perde o contraste.

**L3-341 e L3-342** · MÉDIA · `_EMAN_0007A`@31 e @168 · 麻奈実
- JP: それを言ったらわたし達もそうなんじゃないかな？
- EN: Manami「The same applies to us, doesn't it?」
- ES: 「Lo mismo aplica para nosotros, no?」
- Atual: Falando assim, a gente também não seria?
- Proposta: **Se for assim, com a gente não é a mesma coisa?**
- Layout: 1>1 cx; 1 lin; 447
- Motivo: 「わたし達もそうなんじゃないかな」 = "o mesmo não vale para nós?" (EN "The same applies to us"). "A gente também não seria?" fica sem predicado: não diz seria o quê.

**L3-343 e L3-344** · LEVE · `_EMAN_0007A`@43 e @180 · narração (Kyousuke)
- JP: むしろ俺より精神年齢若いんじゃねーか、あの爺さん……。
- EN: In fact, I think he might be younger than me in spirit...
- Atual: Pelo contrário, a idade mental daquele velho deve ser mais nova que a minha...
- Proposta: **Pelo contrário, a idade mental daquele velho deve ser menor que a minha...**
- Layout: 1>1 cx; 2 lin; 476 | Pelo contrário, a idade mental daquele velho deve ser / menor que a minha...
- Motivo: Combinação errada em PT: idade é "menor", não "mais nova". O sentido fica.

**L3-345 e L3-346** · LEVE · `_EMAN_0007A`@65 e @202 · 麻奈実
- JP: こう見ると結構高いんだね～。落ちたらやっぱり大変なことになっちゃうのかな？
- EN: Manami「We're so high up... It'll be dreadful if someone fell down from here, don't you think?」
- Atual: Vendo daqui, é bem alto, né~. Se cair, será que fica bem feio?
- Proposta: **Vendo daqui, é bem alto, né~. Se cair, será que a coisa fica bem feia?**
- Layout: 1>1 cx; 2 lin; 399 | Vendo daqui, é bem alto, né~. Se cair, será / que a coisa fica bem feia?
- Motivo: 「大変なことになっちゃう」 = acontecer algo grave. "Se cair, será que fica bem feio?" não tem sujeito e se lê como a pessoa ficar feia.

**L3-347 e L3-348** · MÉDIA · `_EMAN_0007A`@79 e @216 · narração (Kyousuke)
- JP: バランスを崩して落ちそうになる麻奈実をギュッと抱きしめて体を支える。
- EN: I wrapped my arms around Manami tightly just when it seemed like she was falling over.
- Atual: Abraço a Manami com força, que perdeu o equilíbrio e quase caiu, e seguro o corpo dela.
- Proposta: **Abraço com força a Manami, que perdeu o equilíbrio e quase caiu, e seguro o corpo dela.**
- Layout: 1>1 cx; 2 lin; 470 | Abraço com força a Manami, que perdeu o equilíbrio / e quase caiu, e seguro o corpo dela.
- Motivo: Erro de referente: em "com força, que perdeu o equilíbrio", a oração relativa fica presa a "força". Só muda a ordem.

**L3-349 e L3-350** · MÉDIA · `_EMAN_0008T`@43 e @199 · 京介
- JP: 麻奈実の――胸のことです
- EN: Kyousuke「That's... describing your boobs.」
- ES: 「Eso es... describiendo tus pechos.」
- Atual: Do... peito da Manami.
- Proposta: **Do seu... peito, Manami.**
- Layout: 1>1 cx; 1 lin; 234
- Motivo: O Kyousuke responde à própria Manami (EN "your boobs"); "da Manami" soa como se falasse de outra pessoa. Vocativo e 2ª pessoa, como em L3-172 e L3-334, aprovadas. A pausa continua antes da palavra, como no JP.

**L3-351 e L3-352** · LEVE · `_EMAN_0008T`@52 e @208 · 京介
- JP: わりぃ、悪気はなかったんだけどよ。慌てて麻奈実を抱きしめてたら、つい――
- EN: Kyousuke「Sorry, I didn't mean anything bad by it. I panicked and tried to grab you, then...」
- Atual: Foi mal, não foi por mal. Eu te abracei na pressa e, sem querer—
- Proposta: **Desculpa, não foi por mal. Eu te abracei na pressa e, sem querer—**
- Layout: 1>1 cx; 2 lin; 460 | Desculpa, não foi por mal. Eu te abracei na pressa / e, sem querer—
- Motivo: "Foi mal, não foi por mal" repete "mal" com dois sentidos e quase se contradiz. O projeto já usa "não é por mal" para 悪気はない (`_BKIR_0031A`@59); só o pedido de desculpa muda.

**L3-353 e L3-354** · LEVE · `_EMAN_0008T`@56 e @212 · 京介
- JP: あ、ああ、悪い……
- EN: Kyousuke「Yeah... sorry.」
- ES: 「Sí... perdón.」
- Atual: É, é, foi mal...
- Proposta: **A-ah, foi mal...**
- Layout: 1>1 cx; 1 lin; 147
- Motivo: 「あ、ああ」 é gaguejo de embaraço. "É, é" em PT soa como concordância impaciente. O projeto usa "A-ah, desculpa" para a mesma abertura em `EMAN_0041A`@108.

**L3-355 e L3-356** · MÉDIA · `_EMAN_0008T`@81 e @237 · 京介
- JP: 麻奈実を助けなきゃならねえのに、どうかしてたよな、俺――
- EN: Kyousuke「I mean, I was supposed to save you, but it ended up like that...」
- Atual: Eu tinha que te salvar, e fiquei daquele jeito, né—
- Proposta: **Eu tinha que te salvar, e não tava com a cabeça no lugar, né—**
- Layout: 1>1 cx; 2 lin; 437 | Eu tinha que te salvar, e não tava com a cabeça / no lugar, né—
- Motivo: 「どうかしてたよな、俺」 = "eu não estava no meu juízo", autocrítica do Kyousuke. "Fiquei daquele jeito" não diz isso e abre uma leitura física que o JP não tem.

**L3-357 e L3-358** · MÉDIA · `_EMAN_0008T`@97 e @253 · 麻奈実
- JP: でも、きょうちゃんはそう思わなかったんだね。 ……ちょっと残念かも
- EN: Manami「But, I guess you didn't feel the same. That's too bad...」
- Atual: Mas o Kyou-chan não sentiu isso, né. ......Que pena, um pouco.
- Proposta: **Mas o Kyou-chan não sentiu isso, né. ......Acho que fiquei um pouco decepcionada.**
- Layout: 1>1 cx; 2 lin; 416 | Mas o Kyou-chan não sentiu isso, né. / ......Acho que fiquei um pouco decepcionada.
- Motivo: 「ちょっと残念かも」 = ela mesma ficou um pouco decepcionada, com o かも ("acho que"). "Que pena, um pouco." é decalque da ordem do JP e não forma frase em PT.

**L3-359 e L3-360** · MÉDIA · `_EMAN_0008T`@130 e @286 · 京介
- JP: 俺のことは気にすんな。麻奈実が楽しめているならよかったよ
- EN: Kyousuke「Don't worry about me. As long as you had a good time, that's all I care about.」
- Atual: Não se preocupa comigo. Se a Manami tá curtindo, tá ótimo.
- Proposta: **Não se preocupa comigo. Se você tá curtindo, Manami, tá ótimo.**
- Layout: 1>1 cx; 2 lin; 429 | Não se preocupa comigo. Se você tá curtindo, / Manami, tá ótimo.
- Motivo: Fala dirigida à própria Manami (EN "As long as you had a good time"). Vocativo e 2ª pessoa, como em L3-327 e L3-334, aprovadas.

**L3-361 e L3-362** · LEVE · `_EMAN_0009A`@57 e @208 · 麻奈実
- JP: うん。だから、きょうちゃんも気になるところがあったら言ってね？
- EN: Manami「Yup. So, Kyou-chan, just let me know if there are any places you want to check out.」
- Atual: É. Por isso, se tiver algum lugar que te interessa, fala, tá, Kyou-chan?
- Proposta: **É. Por isso, se tiver algum lugar que te interesse, fala também, tá, Kyou-chan?**
- Layout: 1>1 cx; 2 lin; 448 | É. Por isso, se tiver algum lugar que te interesse, / fala também, tá, Kyou-chan?
- Motivo: Modo verbal: depois de "se tiver algum lugar que" o PT pede subjuntivo ("interesse"). O PT vigente também omite o も de 「きょうちゃんも」 ("você também").

**L3-363 e L3-364** · MÉDIA · `_EMAN_0009A`@73 e @224 · 京介
- JP: 俺がってより……お前はたしか縁結びの滝とか、見たかったんじゃなかったっけ？
- EN: Kyousuke「Don't worry about me, but didn't you say you'd like to visit the waterfall famed for marriages?」
- Atual: Não sou eu... você não queria ver a tal cachoeira casamenteira?
- Proposta: **Não é bem por mim... você não queria ver a tal cachoeira casamenteira?**
- Layout: 1>1 cx; 2 lin; 437 | Não é bem por mim... você não queria ver a tal / cachoeira casamenteira?
- Motivo: 「俺がってより」 = "não é tanto por mim". "Não sou eu..." não responde a "Você quer ir, Kyou-chan?" (fala anterior).

**L3-365 e L3-366** · LEVE · `_EMAN_0009A`@81 e @232 · 麻奈実
- JP: ……だってもう、叶っちゃったから
- EN: Manami「Well, my wish has come true.」
- ES: 「Bueno, mi deseo se hizo realidad.」
- Atual: ......Porque já se realizou.
- Proposta: **......Porque o meu desejo já se realizou.**
- Layout: 1>1 cx; 1 lin; 363
- Motivo: 叶う se diz de desejo (EN "my wish has come true", ES "mi deseo"). Sem sujeito, "já se realizou" fica sem dizer o que se realizou.

**L3-367 e L3-368** · LEVE · `_EMAN_0009A`@85 e @236 · 麻奈実
- JP: わたしは、きょうちゃんでよかったけど……きょうちゃんは、わたしでよかった？
- EN: Manami「I'm happy to be with you, Kyou-chan. But... I wonder if you feel the same?」
- Atual: Eu fiquei feliz que foi o Kyou-chan... e o Kyou-chan, ficou feliz que fui eu?
- Proposta: **Eu fico feliz que seja o Kyou-chan... e o Kyou-chan, fica feliz que seja eu?**
- Layout: 1>1 cx; 2 lin; 469 | Eu fico feliz que seja o Kyou-chan... e o Kyou-chan, / fica feliz que seja eu?
- Motivo: "Feliz que" pede subjuntivo ("que seja"), e "foi/fui" põe no passado um namoro que continua (EN "I'm happy to be with you"). A 3ª pessoa carinhosa da Manami fica.

**L3-369 e L3-370** · MÉDIA · `_EMAN_0009A`@137 e @288 · 京介
- JP: いや、ありがたいけどさ……
- EN: Kyousuke「Well, I definitely appreciate that, but...」
- ES: 「Bueno, ciertamente lo agradezco, pero...」
- Atual: Não, eu agradeço, mas...
- Proposta: **Bom, eu agradeço, mas...**
- Layout: 1>1 cx; 1 lin; 241
- Motivo: 「いや」 só amortece (EN e ES "Well" / "Bueno"). "Não, eu agradeço, mas..." em PT é recusar a oferta, e ele não recusa. Mesmo critério de L3-124, aprovada.
