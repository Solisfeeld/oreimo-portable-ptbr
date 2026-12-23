# L3, bloco 6, parte 1: rota Manami (`_EMAN_0010A`, `_EMAN_0011A`, `_EMAN_0012A`) — 23/12/2026

**Estado: 34 propostas (L3-371 a L3-404, 17 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B6_P1`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). `_EMAN_0012A` sem alteração. OBJ em memória pendente na etapa local.**

* Lidas: 298 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 301 registros em `COBERTURA_L3_BLOCO06_P1.tsv`. Cenas: 0010A 138, 0011A 148, 0012A 12.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0010A`@N = @N+190 (69 pares), `_EMAN_0011A`@N = @N+202 (74 pares). Aprovar ou recusar os dois IDs do par juntos. `_EMAN_0012A` não tem repetição e não teve proposta.
* A @92 e a @106 de `_EMAN_0011A` são a mesma narração em dois ramos (com e sem a recompensa): decidir as duas juntas.
* Reservadas: 0. T-5: 0.
* Propostas: 34 (0 graves, 18 médias, 16 leves). `ST: rev1`, decisão T-5 e pontuação do L5 preservados.
* Separadas para revisão humana: nenhuma.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5521, 5525 e 5529); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 478).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0010A`@46: "influência da Manami" em 3ª pessoa; o Kyousuke murmura para si, e ela pergunta "Falou alguma coisa?".
* `_EMAN_0010A`@65 e @179: "o Kyou-chan" em 3ª pessoa, jeito carinhoso da Manami, sem mistura com "você".
* `_EMAN_0011A`@84: "ponto de recompensa" para ご褒美ポイント, termo também usado em `_EMAN_0016A`@118.
* `_EMAN_0011A`@98: "sorriso sem graça", como em `_EMAN_0003A`@128.
* `_EMAN_0011A`@121 e @168: "Estão viajando como marido e mulher?" é literal, mas claro, e a @170 e a @189 retomam "marido e mulher".
* `_EMAN_0012A`@23: "Mesmo assim" para それにしても abrindo assunto, padrão do projeto (ver a repescagem do bloco 4, recorte 1).
* Espaço depois do `......` inicial (`_EMAN_0010A`@101; `_EMAN_0011A`@92 e @106; `_EMAN_0012A`@26 e @27): pontuação do L5, mantido.

## Propostas

**L3-371 e L3-372** · LEVE · `_EMAN_0010A`@17 e @207 · narração (Kyousuke)
- JP: 途中で麻奈実が作ってきた弁当を食べ、さらに散策を続ける。
- EN: On the way, we ate the lunch that Manami made and then continued our walk.
- Atual: No caminho, comemos o lanche que a Manami preparou e continuamos o passeio.
- Proposta: **No caminho, comemos a marmita que a Manami preparou e continuamos o passeio.**
- Layout: 1>1 cx; 2 lin; 432 | No caminho, comemos a marmita que a Manami / preparou e continuamos o passeio.
- Motivo: 「弁当」 é a refeição que ela trouxe pronta (EN "the lunch"). "Lanche" em PT-BR é refeição leve entre as principais. O projeto já usa "marmita" para a 弁当 da própria Manami (`EMAN_0030A`@46, Disco 1).

**L3-373 e L3-374** · LEVE · `_EMAN_0010A`@18 e @208 · narração (Kyousuke)
- JP: 祇王寺から天龍寺までを順番に見て回り、＿目的地である渡月橋へ到着したころには、日差しが少し傾いていた。
- EN: We toured from Gio-ji Temple to Tenryu-ji Temple, by the time we finally arrived at Togetsu-kyo Bridge, the sun had already started its descent.
- Atual: Visitamos em ordem do Giou-ji ao Tenryu-ji e, quando chegamos ao destino, a Togetsukyo, o sol já tinha baixado um pouco.
- Proposta: **Visitamos, um por um, os templos do Giou-ji ao Tenryu-ji e, quando chegamos ao destino, a Togetsukyo, o sol já tinha baixado um pouco.**
- Layout: 1>1 cx; 3 lin; 423 | Visitamos, um por um, os templos do Giou-ji / ao Tenryu-ji e, quando chegamos ao destino, / a Togetsukyo, o sol já tinha baixado um pouco.
- Motivo: 「順番に見て回り」 = visitar um depois do outro. "Visitamos em ordem do Giou-ji ao Tenryu-ji" é decalque, e "visitamos" fica sem objeto: não diz o que foi visitado (EN "We toured from Gio-ji Temple to Tenryu-ji Temple").

**L3-375 e L3-376** · MÉDIA · `_EMAN_0010A`@109 e @299 · 麻奈実
- JP: 大学の友達とかはみんな、これ持ってるんだって
- EN: Manami「All my classmates have these.」
- ES: 「Todos mis compañeros de clase tienen estos.」
- Atual: Diz que todo mundo da faculdade tem um desse.
- Proposta: **Diz que todos os meus amigos da faculdade têm um desses.**
- Layout: 1>1 cx; 2 lin; 453 | Diz que todos os meus amigos da faculdade têm / um desses.
- Motivo: O PT vigente omite 「友達」: quem tem o aparelho são os amigos dela, não "todo mundo da faculdade". Também corrige "um desse" para "um desses". O "diz que" (んだって) fica. "Amigos" é o plural genérico: o JP não informa gênero.

**L3-377 e L3-378** · LEVE · `_EMAN_0010A`@118 e @308 · narração (Kyousuke)
- JP: このぎこちない感じが笑えてくる。＿その様子だけ見ると、機械に弱いおばあさんみてえだな。
- EN: I can't help but chuckle. She's just like a granny struggling with electronics.
- Atual: Esse jeito desajeitado me dá vontade de rir. Só de olhar, parece uma senhorinha que não se dá com aparelhos.
- Proposta: **Esse jeito desajeitado me dá vontade de rir. Só de olhar, parece uma senhorinha que não se dá bem com aparelhos.**
- Layout: 1>1 cx; 3 lin; 449 | Esse jeito desajeitado me dá vontade de rir. / Só de olhar, parece uma senhorinha que não se dá / bem com aparelhos.
- Motivo: 「機械に弱い」 = ter dificuldade com aparelhos. "Não se dá com" em PT é não falar com alguém, estar brigado; falta o "bem".

**L3-379 e L3-380** · MÉDIA · `_EMAN_0010A`@128 e @318 · narração (Kyousuke)
- JP: 横からのぞき込んでみると、あれこれ画面をタッチしているが目的の地図アプリにまでは到達できないでいるみたいだ。
- EN: Peeking over from the side, she's been tapping all over the screen, but it doesn't look like she found the app yet.
- Atual: Espiando de lado, ela toca a tela de um lado pro outro, mas não consegue chegar no aplicativo de mapa.
- Proposta: **Quando espio de lado, ela tá tocando aqui e ali na tela, mas parece que não consegue chegar no aplicativo de mapa.**
- Layout: 1>1 cx; 3 lin; 422 | Quando espio de lado, ela tá tocando aqui e ali / na tela, mas parece que não consegue chegar / no aplicativo de mapa.
- Motivo: Erro de referente: em "Espiando de lado, ela toca a tela", quem espia é a Manami. No JP (のぞき込んでみると), quem espia é o Kyousuke. Também recupera o 「みたいだ」 ("parece que") e desfaz a repetição "de lado... de um lado".

**L3-381 e L3-382** · LEVE · `_EMAN_0010A`@138 e @328 · 麻奈実
- JP: だ……大丈夫だよ？　めーるだってちゃんと打てるんだから……
- EN: Manami「N... No problem! I even know how to send my own emails...」
- Atual: S-sei, sim? Eu até consigo digitar e-mail...
- Proposta: **S-sei, sim, viu? Eu até consigo digitar e-mail...**
- Layout: 1>1 cx; 1 lin; 425
- Motivo: 「大丈夫だよ？」 é afirmação insegura, não pergunta. "S-sei, sim?" vira pergunta de verdade, como se ela não soubesse a resposta. Mesmo critério de L3-273 e L3-320, aprovadas.

**L3-383 e L3-384** · MÉDIA · `_EMAN_0010A`@146 e @336 · 京介
- JP: あー、落ち着け麻奈実。そんなこと聞いても呆れられるだけだぞ
- EN: Kyousuke「Aah, calm down, Manami. If you ask her trivial things like this, she'll just get annoyed.」
- Atual: Ah, calma, Manami. Se perguntar isso, ela só vai ficar de queixo caído.
- Proposta: **Ah, calma, Manami. Se você perguntar isso, ela só vai te achar um caso perdido.**
- Layout: 1>1 cx; 2 lin; 462 | Ah, calma, Manami. Se você perguntar isso, ela só / vai te achar um caso perdido.
- Motivo: 「呆れられる」 = a Kirino vai perder a paciência com ela, achar que não tem jeito (EN "she'll just get annoyed"). "De queixo caído" em PT é ficar maravilhado ou espantado, outro sentido.

**L3-385 e L3-386** · MÉDIA · `_EMAN_0011A`@34 e @236 · narração (Kyousuke)
- JP: まあ、そういうとこも可愛いんだけどさ。その分、俺がしっかりすればいいわけだしな。
- EN: Well, that's another side of her that's cute. I guess I need to get my act together to make up for her goofiness.
- Atual: Bom, esse jeito também é fofo. É só eu ser responsável por ela.
- Proposta: **Bom, esse jeito também é fofo. É só eu ter juízo por nós dois.**
- Layout: 1>1 cx; 2 lin; 425 | Bom, esse jeito também é fofo. É só eu ter juízo / por nós dois.
- Motivo: 「その分、俺がしっかりすればいい」 = compensar o jeito avoado dela sendo ele o ajuizado (EN "to make up for her goofiness"). "Ser responsável por ela" em PT é ser o tutor dela, e o その分 se perde.

**L3-387 e L3-388** · LEVE · `_EMAN_0011A`@62 e @264 · 麻奈実
- JP: うん、旅館に着いたのはきょうちゃんのお陰だから。＿すっごく助かったんだよ？
- EN: Manami「Yeah. It's thanks to you that we actually made it to the inn. You helped a lot.」
- Atual: Pode, a gente chegou na pousada graças ao Kyou-chan. Você me ajudou muito, sabia?
- Proposta: **Pode, foi graças a você que a gente chegou na pousada, Kyou-chan. Me ajudou muito, sabia?**
- Layout: 1>1 cx; 2 lin; 456 | Pode, foi graças a você que a gente chegou / na pousada, Kyou-chan. Me ajudou muito, sabia?
- Motivo: O PT vigente começa em 3ª pessoa ("graças ao Kyou-chan") e passa a "Você me ajudou". Vocativo e 2ª pessoa até o fim, como em L3-158 e L3-168, aprovadas.

**L3-389 e L3-390** · MÉDIA · `_EMAN_0011A`@63 e @265 · 京介
- JP: 半分以上は麻奈実のスマートフォンのお陰なんだけどな
- EN: Kyousuke「Although most of the work was done by your smartphone...」
- Atual: Mais da metade foi graças ao smartphone da Manami.
- Proposta: **Mais da metade foi graças ao seu smartphone, Manami.**
- Layout: 1>1 cx; 2 lin; 275 | Mais da metade foi graças / ao seu smartphone, Manami.
- Motivo: O Kyousuke responde à própria Manami (EN "your smartphone"); "o smartphone da Manami" soa como se falasse dela a outra pessoa. Mesmo critério de L3-172 e L3-334, aprovadas.

**L3-391 e L3-392** · LEVE · `_EMAN_0011A`@65 e @267 · 麻奈実
- JP: 地図あぷりの使い方も教えてもらったし、今度はわたしが道案内できるように頑張るね！
- EN: Manami「You taught me how to use the map. I'll try my best to guide you next time.」
- Atual: Você também me ensinou a usar o aplicativo de mapa; da próxima vez, eu vou me esforçar pra guiar o caminho!
- Proposta: **Você também me ensinou a usar o aplicativo de mapa; da próxima vez, eu vou me esforçar pra mostrar o caminho!**
- Layout: 1>1 cx; 3 lin; 421 | Você também me ensinou a usar o aplicativo / de mapa; da próxima vez, eu vou me esforçar / pra mostrar o caminho!
- Motivo: 「道案内」 = mostrar o caminho. "Guiar o caminho" é combinação errada em PT: guia-se a pessoa, não o caminho. O projeto já usa "mostrar o caminho" (`_JDAI_0002A`@69).

**L3-393 e L3-394** · MÉDIA · `_EMAN_0011A`@92 e @294 · narração (Kyousuke)
- JP: ……っと、いけね。今はご褒美よりも、麻奈実を休ませることが先決だ。こんなところでぶっ倒れられたら、後悔どころの騒ぎじゃないしな。
- EN: Better not get ahead of myself. Letting her get some rest is more important than any reward. If something bad happens, I'll live to regret it.
- Atual: ...... Opa, não. Agora, mais que a recompensa, o primeiro é deixar a Manami descansar. Se ela desabar aqui, não vai ser só arrependimento.
- Proposta: **...... Opa, não. Agora, mais importante que a recompensa é deixar a Manami descansar. Se ela desabar aqui, arrependimento vai ser pouco.**
- Layout: 1>1 cx; 3 lin; 454 | ...... Opa, não. Agora, mais importante / que a recompensa é deixar a Manami descansar. / Se ela desabar aqui, arrependimento vai ser pouco.
- Motivo: 「先決」 = o que vem antes de tudo; "o primeiro é deixar" não é construção do PT. 「後悔どころの騒ぎじゃない」 = seria muito pior que se arrepender; "não vai ser só arrependimento" é decalque. Aprovar junto com a fala do outro ramo da escolha (@106 e @308).

**L3-395 e L3-396** · LEVE · `_EMAN_0011A`@96 e @298 · narração (Kyousuke)
- JP: でも、麻奈実がハンコ押したんだから、ポイント達成には気づいてるはずだよな？
- EN: Then again, Manami's the one who stamped the point card, so she must have noticed this reward milestone.
- Atual: Mas foi a Manami que carimbou, então ela deve ter percebido que chegou no ponto, né?
- Proposta: **Mas foi a Manami que carimbou, então ela deve ter percebido que o cartão chegou no ponto de recompensa, né?**
- Layout: 1>1 cx; 3 lin; 457 | Mas foi a Manami que carimbou, então ela deve ter / percebido que o cartão chegou no ponto / de recompensa, né?
- Motivo: Sem complemento e sem sujeito, "chegou no ponto" se lê como "ficou no ponto" ou como chegar a um lugar. Retoma o termo da @84 ("ponto de recompensa"), também usado em `_EMAN_0016A`@118.

**L3-397 e L3-398** · MÉDIA · `_EMAN_0011A`@106 e @308 · narração (Kyousuke)
- JP: ……っと、いけね。今は、麻奈実を休ませることが先決だ。こんなところでぶっ倒れられたら、後悔どころの騒ぎじゃないしな。
- EN: Better not get ahead of myself. Letting Manami get some rest is more important. If something were to happen... I'll live to regret it.
- Atual: ...... Opa, não. Agora, o primeiro é deixar a Manami descansar. Se ela desabar aqui, não vai ser só arrependimento.
- Proposta: **...... Opa, não. Agora, a prioridade é deixar a Manami descansar. Se ela desabar aqui, arrependimento vai ser pouco.**
- Layout: 1>1 cx; 3 lin; 469 | ...... Opa, não. Agora, a prioridade é deixar a Manami / descansar. Se ela desabar aqui, arrependimento vai / ser pouco.
- Motivo: Mesmo caso da @92, no ramo sem a recompensa.

**L3-399 e L3-400** · MÉDIA · `_EMAN_0011A`@165 e @367 · narração (Kyousuke)
- JP: 感心している俺達の前に、着物姿の女性が現れた。これが女将か。
- EN: A woman in a kimono appears before us as we admire the room. The landlady, I presume.
- Atual: Enquanto a gente se admirava, apareceu uma mulher de quimono. Então essa é a dona da pousada.
- Proposta: **Enquanto a gente admirava o quarto, apareceu uma mulher de quimono. Então essa é a dona da pousada.**
- Layout: 1>1 cx; 2 lin; 478 | Enquanto a gente admirava o quarto, apareceu uma / mulher de quimono. Então essa é a dona da pousada.
- Motivo: 「感心している」 = admirados com o quarto, elogiado na @161 (EN "as we admire the room"). "A gente se admirava" se lê como um admirando o outro.

**L3-401 e L3-402** · MÉDIA · `_EMAN_0011A`@170 e @372 · narração (Kyousuke)
- JP: またか。どんだけ夫婦に見えるんだ俺達は！？
- EN: Not again. Just how much do we look like a married couple?
- Atual: De novo. O quanto a gente parece marido e mulher!?
- Proposta: **De novo. A gente parece tanto assim marido e mulher!?**
- Layout: 1>1 cx; 2 lin; 397 | De novo. A gente parece tanto assim marido / e mulher!?
- Motivo: 「どんだけ夫婦に見えるんだ」 é pergunta indignada. "O quanto a gente parece marido e mulher!?" é oração subordinada solta, não pergunta, em PT. A pontuação fica.

**L3-403 e L3-404** · LEVE · `_EMAN_0011A`@182 e @384 · 女将
- JP: 失礼いたしました。……それでは、簡単に施設のご説明をさせていただきますね
- EN: Landlady「My apologies. Now then, please let me briefly explain to you the facilities we have here.」
- Atual: Me desculpem. ......Então, vou explicar rapidinho as instalações.
- Proposta: **Me desculpem. ......Então, vou explicar brevemente as instalações.**
- Layout: 1>1 cx; 2 lin; 465 | Me desculpem. ......Então, vou explicar brevemente / as instalações.
- Motivo: A dona da pousada fala em registro muito polido (ご説明をさせていただきます; "Sejam muito bem-vindos" na @166). "Rapidinho" é coloquial demais para ela; 「簡単に」 = brevemente (EN "briefly").
