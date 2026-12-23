# L3, bloco 7, parte 1: rota Manami (`_EMAN_0022A`, `_EMAN_0023T`, `_EMAN_0024A`) — 23/12/2026

**Estado: 48 propostas (L3-489 a L3-536: 21 pares + 6 avulsas) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B7_P1`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). OBJ em memória pendente na etapa local.**

* Lidas: 301 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 304 registros em `COBERTURA_L3_BLOCO07_P1.tsv`. Cenas: 0022A 94, 0023T 158, 0024A 49.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0022A`@N = @N+150 (47 pares), `_EMAN_0023T`@N = @N+206 (79 pares). `_EMAN_0024A` não tem repetição. Aprovar ou recusar os dois IDs do par juntos.
* Reservadas: 0. T-5: 0.
* Propostas: 48 (0 graves, 25 médias, 23 leves): 0022A 16, 0023T 26, 0024A 6. `ST: rev1` e pontuação do L5 preservados.
* Separadas para revisão humana: nenhuma.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5569, 5573 e 5577); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 478).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0022A`@65: "Eu também fiquei feliz de tirar foto": o も recai sobre a foto, mas a fala segue bem a do Kyousuke.
* `_EMAN_0023T`@29: "Mesmo você perguntando...", forma usada no projeto para 聞かれても.
* `_EMAN_0023T`@53: "Fufufu" da Manami, como em `EMAN_0009A`@201 (Disco 1).
* `_EMAN_0023T`@168 e @195: "me olha de baixo para cima" para 上目遣い, como em `_DSAO_0003T`@67 e `_FAYA_0010A`@55.
* `_EMAN_0023T`@173 e @199: "Por enquanto" para とりあえず, que aqui é mesmo "por ora".
* `_EMAN_0024A`@24: o やっぱり não aparece no PT, mas o sentido não muda.
* `_EMAN_0024A`@36 e @66: "o Kyou-chan" em 3ª pessoa carinhosa na declaração, sem mistura com "você".
* `_EMAN_0024A`@40: ふつつかものですが, com a solução registrada na NT da cena.
* `_EMAN_0024A`@47: "eu e o Kyou-chan..." mantém a frase incompleta do JP.

## Propostas

### `_EMAN_0022A`

**L3-489 e L3-490** · LEVE · `_EMAN_0022A`@17 e @167 · narração (Kyousuke)
- JP: 旅館に帰り付いた俺たちは、部屋でのんびりと疲れた体を休ませていた。
- EN: We lazed around our room the moment we got back to the inn, resting our tired bodies.
- Atual: De volta à pousada, a gente descansava com calma no quarto o corpo cansado.
- Proposta: **De volta à pousada, a gente descansava o corpo cansado no quarto, com calma.**
- Layout: 1>1 cx; 2 lin; 431 | De volta à pousada, a gente descansava o corpo / cansado no quarto, com calma.
- Motivo: 疲れた体を休ませていた = descansar o corpo. No PT vigente o objeto fica no fim, longe do verbo ("descansava com calma no quarto o corpo cansado"), e a frase trava. Só muda a ordem.

**L3-491 e L3-492** · LEVE · `_EMAN_0022A`@30 e @180 · narração (Kyousuke)
- JP: 麻奈実はお茶をすすりながら、この二日間を思い出してるようだ。＿その姿が、妙にサマになっていた。
- EN: As she sips on her tea, Manami seems to be recalling the events of these last 2 days. It's certainly giving off a mature vibe.
- Atual: A Manami, tomando chá, parece relembrar esses dois dias. A cena ficou estranhamente natural nela.
- Proposta: **A Manami, tomando chá, parece relembrar esses dois dias. E, curiosamente, a pose combina com ela.**
- Layout: 1>1 cx; 2 lin; 475 | A Manami, tomando chá, parece relembrar esses dois / dias. E, curiosamente, a pose combina com ela.
- Motivo: その姿が、妙にサマになっていた = a figura dela tomando chá combina com ela. "A cena ficou estranhamente natural nela" não forma sentido em PT (cena não fica natural em alguém) e troca o tempo verbal no meio da narração.

**L3-493 e L3-494** · MÉDIA · `_EMAN_0022A`@42 e @192 · 京介
- JP: あぁ、麻奈実とこんなに二人っきりでいる時間なんて無かったからな。最初はどうなるかと思ったけど、めちゃくちゃ楽しかったぜ
- EN: Yeah, I mean, we've never had this kind of time just to ourselves before. I was a little worried about how it would go, but... man, it was fun.
- Atual: Fiquei. Eu nunca tinha passado tanto tempo assim só com a Manami. No começo, não sabia como ia ser, mas foi divertido demais.
- Proposta: **Fiquei. Eu nunca tinha passado tanto tempo assim só com você, Manami. No começo, não sabia como ia ser, mas foi divertido demais.**
- Layout: 1>1 cx; 3 lin; 477 | Fiquei. Eu nunca tinha passado tanto tempo assim / só com você, Manami. No começo, não sabia como / ia ser, mas foi divertido demais.
- Motivo: Ele responde à própria Manami (@41); "só com a Manami" soa como se falasse dela a outra pessoa. Vocativo + "você", como em L3-172, L3-334 e L3-419, aprovadas.

**L3-495 e L3-496** · MÉDIA · `_EMAN_0022A`@44 e @194 · narração (Kyousuke)
- JP: とはいえ、麻奈実と一緒にいられてつくづく、俺は麻奈実が好きなんだと感じたよ。
- EN: Even so, just being with Manami... I realize how deeply I love her.
- Atual: Mesmo assim, ficando com a Manami, senti de verdade o quanto eu gosto dela.
- Proposta: **Mesmo assim, estando com a Manami, senti de verdade o quanto eu gosto dela.**
- Layout: 1>1 cx; 2 lin; 394 | Mesmo assim, estando com a Manami, senti / de verdade o quanto eu gosto dela.
- Motivo: 麻奈実と一緒にいられて = por estar junto dela. "Ficando com a Manami" em PT-BR se lê como "ficar com alguém" (beijar, ter um caso), sentido que o JP não tem.

**L3-497 e L3-498** · LEVE · `_EMAN_0022A`@76 e @226 · narração (Kyousuke)
- JP: 今の俺たち、まるで長年連れ添った夫婦みたいだよな。
- EN: I wonder if the two of us resemble some old married couple right now.
- Atual: A gente agora parece um casal casado há muitos anos.
- Proposta: **Agora a gente parece até marido e mulher de longa data.**
- Layout: 1>1 cx; 2 lin; 375 | Agora a gente parece até marido e mulher / de longa data.
- Motivo: 長年連れ添った夫婦 = marido e mulher de muitos anos. "Casal casado" repete a mesma raiz. "Marido e mulher" já é a forma da rota (_EMAN_0011A@170 e @189), e o "até" traz o まるで.

**L3-499 e L3-500** · MÉDIA · `_EMAN_0022A`@78 e @228 · narração (Kyousuke)
- JP: 旅館の部屋で二人っきりってこの状況は、やっぱり慣れない。
- EN: The two of us alone in this room... I guess I'm just not accustomed to it.
- Atual: E ficar a sós num quarto de pousada, isso eu ainda não me acostumei.
- Proposta: **E ainda não me acostumei a ficar a sós com ela num quarto de pousada.**
- Layout: 1>1 cx; 2 lin; 418 | E ainda não me acostumei a ficar a sós com ela / num quarto de pousada.
- Motivo: Erro de regência: "isso eu ainda não me acostumei" (acostumar-se a/com). 二人っきり é com a Manami, que o PT vigente não menciona.

**L3-501 e L3-502** · LEVE · `_EMAN_0022A`@79 e @229 · narração (Kyousuke)
- JP: 逸る気持ちを抑えるために、とりあえずお茶をぐいっと飲み干してみる。
- EN: I try to calm myself down by drinking a cup of tea.
- ES: Intento calmarme tomando una taza de té.
- Atual: Pra segurar a ansiedade, tomo o chá de um gole só.
- Proposta: **Pra segurar a empolgação, tomo o chá num gole só.**
- Layout: 1>1 cx; 1 lin; 466
- Motivo: 逸る気持ちを抑える: mesma expressão de _EMAN_0006A@322, já aplicada como "segurar a empolgação" (L3-208). "Ansiedade" em PT tende a nervosismo.

**L3-503 e L3-504** · LEVE · `_EMAN_0022A`@90 e @240 · narração (Kyousuke)
- JP: 麻奈実の顔が少し曇った……気がした。
- EN: From her expression, Manami looked somewhat... disappointed.
- Atual: O rosto da Manami pareceu nublar um pouco... foi a impressão que tive.
- Proposta: **O rosto da Manami se anuviou um pouco... foi a impressão que eu tive.**
- Layout: 1>1 cx; 2 lin; 385 | O rosto da Manami se anuviou um pouco... / foi a impressão que eu tive.
- Motivo: 顔が曇った = o rosto se anuviou. "Nublar" se diz do céu, e "pareceu... foi a impressão que tive" marca duas vezes o 気がした. As reticências ficam.

### `_EMAN_0023T`

**L3-505 e L3-506** · MÉDIA · `_EMAN_0023T`@35 e @241 · 京介
- JP: 写真、爺ちゃんにも見せてやろうな。きっと可愛いって言うはずだぜ
- EN: Let's show the photo to Gramps. I'm sure he'll say that you look really cute.
- Atual: Vamos mostrar a foto pro vovô também. Com certeza ele vai dizer que ficou fofa.
- Proposta: **Vamos mostrar a foto pro vovô também. Com certeza ele vai dizer que você ficou fofa.**
- Layout: 1>1 cx; 2 lin; 418 | Vamos mostrar a foto pro vovô também. / Com certeza ele vai dizer que você ficou fofa.
- Motivo: 可愛い fala da Manami (EN "you look really cute"). Sem sujeito, "que ficou fofa" se liga à foto, único feminino da frase anterior.

**L3-507 e L3-508** · LEVE · `_EMAN_0023T`@41 e @247 · 麻奈実
- JP: きょうちゃんも、何か衣装を借りたら良かったね
- EN: You should have tried on some of the costumes too.
- ES: Deberías haberte probado algunos de los otros disfraces también.
- Atual: Era bom o Kyou-chan também ter alugado alguma fantasia, né.
- Proposta: **O Kyou-chan também podia ter alugado alguma fantasia, né.**
- Layout: 1>1 cx; 2 lin; 448 | O Kyou-chan também podia ter alugado alguma / fantasia, né.
- Motivo: 借りたら良かったね = lamento por algo que não foi feito (EN "You should have tried"). "Era bom o Kyou-chan também ter alugado" é decalque de 〜たら良かった e não deixa claro que ele não alugou.

**L3-509 e L3-510** · LEVE · `_EMAN_0023T`@61 e @267 · 京介
- JP: 渋いところを突いてくるな
- EN: You sure like some old-people stuff.
- ES: Sí que te gustan las cosas de gente mayor.
- Atual: Escolheu bem tradicional, hein.
- Proposta: **Que escolha mais tradicional, hein.**
- Layout: 1>1 cx; 1 lin; 325
- Motivo: 渋いところを突いてくる = ela escolheu algo de gosto antigo. Em "Escolheu bem tradicional" o adjetivo fica sem substantivo. A rota já usa "uma escolha bem tradicional" para 渋いチョイス (_EMAN_0009A@124 e @275).

**L3-511 e L3-512** · MÉDIA · `_EMAN_0023T`@65 e @271 · 京介
- JP: お前は絶対会話の途中で年齢を聞かれるよな
- EN: You know, I bet people ask for your age all the time when you talk to them.
- Atual: Com certeza, no meio de uma conversa, alguém vai perguntar a sua idade.
- Proposta: **Aposto que sempre te perguntam a idade no meio da conversa.**
- Layout: 1>1 cx; 2 lin; 469 | Aposto que sempre te perguntam a idade no meio / da conversa.
- Motivo: 絶対…聞かれるよな = hábito que ele supõe (EN "I bet people ask for your age all the time"). O PT vigente vira previsão de um fato único ("alguém vai perguntar") e perde a piada.

**L3-513 e L3-514** · LEVE · `_EMAN_0023T`@94 e @300 · 京介
- JP: ことわざにする必要ねえだろ。そのまんまだぜ？
- EN: You don't need to make it an idiom. It's obviously dangerous, isn't it?
- Atual: Não precisa virar ditado. É exatamente isso, né?
- Proposta: **Não precisa virar ditado. Isso é só o óbvio, né?**
- Layout: 1>1 cx; 1 lin; 438
- Motivo: そのまんまだぜ = a frase só diz o que já é evidente (EN "It's obviously dangerous"). "É exatamente isso, né?" se lê como concordância com ela, o contrário da réplica.

**L3-515 e L3-516** · MÉDIA · `_EMAN_0023T`@117 e @323 · 麻奈実
- JP: そうだね。もっと色々なところに一緒に行きたいな
- EN: Yeah. I want to go to lots of places with you.
- ES: Sí. Quiero ir a muchos lugares contigo.
- Atual: É mesmo. Quero ir junto a muitos outros lugares.
- Proposta: **É mesmo. Quero ir a muitos outros lugares com você.**
- Layout: 1>1 cx; 2 lin; 400 | É mesmo. Quero ir a muitos outros lugares / com você.
- Motivo: 一緒に = junto com ele (ES "contigo"). "Ir junto a" em PT é "ir para perto de"; mesmo caso de L3-165, aprovada.

**L3-517 e L3-518** · MÉDIA · `_EMAN_0023T`@129 e @335 · 京介
- JP: そんなの聞くまでもないだろ？　俺の気持ちは麻奈実と一緒だ
- EN: Do you even need to ask? I feel the same as you.
- ES: Ni siquiera hace falta preguntar? Siento lo mismo que tú.
- Atual: Isso nem precisa perguntar, né? Eu sinto o mesmo que a Manami.
- Proposta: **Isso nem precisa perguntar, né? Eu sinto o mesmo que você, Manami.**
- Layout: 1>1 cx; 2 lin; 377 | Isso nem precisa perguntar, né? Eu sinto / o mesmo que você, Manami.
- Motivo: Declaração feita à própria Manami, que responde na @132 (EN e ES na 2ª pessoa). Vocativo + "você", como em L3-419 e L3-425, aprovadas.

**L3-519 e L3-520** · LEVE · `_EMAN_0023T`@132 e @338 · 麻奈実
- JP: うん、きっとわたしと同じ気持ちだって思ってた
- EN: Yeah, I thought you had similar feelings too.
- ES: Sí, pensé que sentías algo parecido también.
- Atual: Tá, eu tinha certeza que você sentia o mesmo que eu.
- Proposta: **Uhum, eu tinha certeza que você sentia o mesmo que eu.**
- Layout: 1>1 cx; 2 lin; 365 | Uhum, eu tinha certeza que você sentia / o mesmo que eu.
- Motivo: うん confirma o que ele disse. "Tá," em PT aceita um pedido. "Uhum" já é da Manami; mesmo critério de L3-439, aprovada.

**L3-521 e L3-522** · LEVE · `_EMAN_0023T`@142 e @348 · 麻奈実
- JP: わたしのために頑張ってくれてるって、すごく伝わったから……
- EN: I know you tried really hard to make it entertaining for my sake...
- Atual: Deu pra sentir muito que você tava se esforçando por mim...
- Proposta: **Deu pra sentir direitinho que você tava se esforçando por mim...**
- Layout: 1>1 cx; 2 lin; 363 | Deu pra sentir direitinho que você tava / se esforçando por mim...
- Motivo: すごく伝わった = ficou muito claro para ela. "Sentir muito que" em PT é lamentar, e a frase agradece. As reticências ficam.

**L3-523 e L3-524** · MÉDIA · `_EMAN_0023T`@143 e @349 · 京介
- JP: 麻奈実にはいつも世話になってるし、こういうときくらいはな
- EN: You've done so much for me over the years, so I figured it was the least I could do.
- Atual: A Manami sempre cuida de mim; pelo menos numa hora dessas, né.
- Proposta: **Você sempre cuida de mim, Manami; pelo menos numa hora dessas, né.**
- Layout: 1>1 cx; 2 lin; 345 | Você sempre cuida de mim, Manami; / pelo menos numa hora dessas, né.
- Motivo: Ele fala com a própria Manami (EN "You've done so much for me"). Vocativo + "você", como em L3-419, aprovada. A segunda parte, elíptica no JP, fica.

**L3-525 e L3-526** · MÉDIA · `_EMAN_0023T`@163 e @369 · 麻奈実
- JP: おじーちゃん達には内緒……だからね
- EN: Keep this a secret from Grandpa... okay?
- ES: Mantén esto en secreto del abuelo... de acuerdo?
- Atual: É segredo... pro vovô e todo mundo, tá?
- Proposta: **É segredo... não conta pro vovô nem pro pessoal de casa, tá?**
- Layout: 1>1 cx; 2 lin; 456 | É segredo... não conta pro vovô nem pro pessoal / de casa, tá?
- Motivo: おじーちゃん達には内緒 = esconder do vovô e da família. "Segredo pro vovô" se lê como segredo a contar para ele, e "todo mundo" exagera o 達. "Não conta pro" já traduz 内緒 em _GSEN_0020T@141.

**L3-527 e L3-528** · MÉDIA · `_EMAN_0023T`@164 e @370 · narração (Kyousuke)
- JP: 潤んだ瞳で俺の手を取り、ギュッと握り抱きしめた。
- EN: With glistening eyes, she squeezes my hand.
- ES: Con los ojos brillantes, me aprieta la mano.
- Atual: Com os olhos marejados, ela pega a minha mão, aperta e me abraça.
- Proposta: **Com os olhos marejados, ela pega a minha mão e a abraça, apertando com força.**
- Layout: 1>1 cx; 2 lin; 428 | Com os olhos marejados, ela pega a minha mão / e a abraça, apertando com força.
- Motivo: O objeto de 握り抱きしめた é a mão (俺の手を; EN e ES só citam a mão). O PT vigente diz que ela abraça o Kyousuke, o que o JP não diz.

**L3-529 e L3-530** · MÉDIA · `_EMAN_0023T`@187 e @393 · 京介
- JP: 俺は大丈夫だけど、麻奈実の方が疲れてるんじゃないか？
- EN: I'm fine, but what about you, Manami?
- ES: Estoy bien, pero y tú, Manami?
- Atual: Eu tô bem, mas não é a Manami que tá mais cansada?
- Proposta: **Eu tô bem, mas não é você que tá mais cansada, Manami?**
- Layout: 1>1 cx; 2 lin; 320 | Eu tô bem, mas não é você que tá / mais cansada, Manami?
- Motivo: Pergunta feita à própria Manami, que responde na @189. Vocativo + "você", como em L3-427, aprovada.

### `_EMAN_0024A`

**L3-531** · LEVE · `_EMAN_0024A`@32 · narração (Manami)
- JP: でもでも……ああ、もう。こんなに意識しちゃう日が来るなんて……
- EN: But... Ah. Geez, to think a day like this would finally come...
- Atual: Mas, mas... ai, poxa. Nunca imaginei que fosse chegar um dia em que eu ficaria tão consciente disso...
- Proposta: **Mas, mas... ai, poxa. Nunca imaginei que fosse chegar um dia em que isso ia mexer tanto comigo...**
- Layout: 1>1 cx; 2 lin; 478 | Mas, mas... ai, poxa. Nunca imaginei que fosse chegar / um dia em que isso ia mexer tanto comigo...
- Motivo: こんなに意識しちゃう = ficar mexida, pensando nele desse jeito. "Tão consciente disso" é decalque de 意識する e se lê como estar bem informada. As reticências ficam.

**L3-532** · MÉDIA · `_EMAN_0024A`@35 · narração (Manami)
- JP: 最後のはんこを押したときに心は決まってるけど、言葉にして言えばもっと伝わるよね？
- EN: My heart was ready with that final stamp, but I need to put it into words as well.
- Atual: Quando eu dei o último carimbo, já tava decidida, mas, dizendo com palavras, ele vai entender melhor, né?
- Proposta: **Quando eu dei o último carimbo, já tava decidida, mas, se eu disser com palavras, ele vai entender melhor, né?**
- Layout: 1>1 cx; 3 lin; 445 | Quando eu dei o último carimbo, já tava decidida, / mas, se eu disser com palavras, ele vai entender / melhor, né?
- Motivo: 言葉にして言えば é condição, e quem diz é a Manami. Em "dizendo com palavras, ele vai entender", o gerúndio se liga a "ele".

**L3-533** · LEVE · `_EMAN_0024A`@39 · narração (Manami)
- JP: 考えが上手くまとまらない。どうすれば伝わるのか。伝わってどうしたいのか……
- EN: I can't get my thoughts straight. How should I tell him... and what happens after that?
- Atual: Não consigo organizar os pensamentos. Como fazer ele entender. E, entendendo, o que eu quero...
- Proposta: **Não consigo organizar os pensamentos. Como fazer ele entender. E, depois que ele entender, o que eu quero...**
- Layout: 1>1 cx; 3 lin; 465 | Não consigo organizar os pensamentos. Como fazer / ele entender. E, depois que ele entender, / o que eu quero...
- Motivo: 伝わってどうしたいのか = o que ela quer depois que ele souber. "E, entendendo, o que eu quero" deixa o gerúndio solto, como se quem entendesse fosse ela. As reticências ficam.

**L3-534** · MÉDIA · `_EMAN_0024A`@52 · narração (Manami)
- JP: 好きな人により添って、そしてお互いの肌が触れ合って、気持ちが通じ合えばきっと――
- EN: Being with someone I love, our skin touching... if we can understand how each other feels, then maybe...
- Atual: Ficar bem pertinho de quem eu amo, a pele de um tocar a do outro, os sentimentos se entenderem, e com certeza—
- Proposta: **Se eu ficar bem pertinho de quem eu amo, se a pele de um tocar a do outro e os sentimentos se entenderem, com certeza—**
- Layout: 1>1 cx; 3 lin; 462 | Se eu ficar bem pertinho de quem eu amo, se a pele / de um tocar a do outro e os sentimentos / se entenderem, com certeza—
- Motivo: 通じ合えばきっと: tudo o que vem antes é condição do きっと (EN "if we can understand..."). O PT vigente enumera infinitivos e perde o "se", e o "com certeza" fica sem ligação. O corte final fica.

**L3-535** · MÉDIA · `_EMAN_0024A`@54 · narração (Manami)
- JP: 小さいころから、ずっと一緒だったきょうちゃん。
- EN: Kyou-chan's been together with me since we were kids.
- Atual: O Kyou-chan, que sempre esteve comigo desde pequena.
- Proposta: **O Kyou-chan, que sempre esteve comigo, desde que a gente era pequeno.**
- Layout: 1>1 cx; 2 lin; 370 | O Kyou-chan, que sempre esteve comigo, / desde que a gente era pequeno.
- Motivo: Erro de concordância e referente: "O Kyou-chan... desde pequena" liga o feminino a ele. "Desde que a gente era pequeno" já é da Manami em _EMAN_0006A@202 (L3-202, aprovada).

**L3-536** · LEVE · `_EMAN_0024A`@58 · narração (Manami)
- JP: それだけでも十分に、幸せな時間だった。
- EN: Just that itself was enough to make me happy.
- ES: Eso solo ya era suficiente para hacerme feliz.
- Atual: Só isso já era um tempo feliz o bastante.
- Proposta: **Só isso já bastava pra eu ser feliz.**
- Layout: 1>1 cx; 1 lin; 299
- Motivo: それだけでも十分に、幸せな時間だった = só isso já a fazia feliz (EN "enough to make me happy"). "Um tempo feliz o bastante" é decalque.
