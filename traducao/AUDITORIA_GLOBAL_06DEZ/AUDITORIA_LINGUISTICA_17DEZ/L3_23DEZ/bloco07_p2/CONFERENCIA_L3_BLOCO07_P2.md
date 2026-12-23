# L3, bloco 7, parte 2: rota Manami (`_EMAN_0025A`, `_EMAN_0026B`, `_EMAN_0026E`) — 23/12/2026

**Estado: 39 propostas (L3-537 a L3-575: 19 pares + 1 avulsa) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B7_P2`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). OBJ em memória pendente na etapa local.**

* Lidas: 319 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 322 registros em `COBERTURA_L3_BLOCO07_P2.tsv`. Cenas: 0025A 260, 0026B 13, 0026E 46.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0025A`@N = @N+307 (130 pares), `_EMAN_0026E`@N = @N+83 (23 pares). `_EMAN_0026B` não tem repetição. Aprovar ou recusar os dois IDs do par juntos.
* Reservadas: 0. T-5 excluídas e intocadas (4): `_EMAN_0025A`@66 e @373; `_EMAN_0026E`@62 e @145.
* Avisos de interface fora da cobertura e intocados (2): `_EMAN_0026B`@104 e @106.
* Propostas: 39 (0 graves, 18 médias, 21 leves): 0025A 34, 0026B 1, 0026E 4. `ST: rev1` e pontuação do L5 preservados.
* Separadas para revisão humana: nenhuma.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5581, 5585 e 5589); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 461).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0025A`@29: "Primeiro, é isso" para まずはあれだな é um pouco solto, mas ele fala consigo mesmo e a frase seguinte explica.
* `_EMAN_0025A`@116 a @149 (sonho do Kyousuke) e @259 a @311 (cena íntima; os dois são universitários): fiéis ao JP e sem erro objetivo, fora a @149 (L3-551).
* `_EMAN_0025A`@70, @91, @125, @180, @230, @236, @241 e @276: "o Kyou-chan" em 3ª pessoa carinhosa, sem mistura com "você".
* `_EMAN_0025A`@90: "Não sou habilidoso a ponto de mentir": um pouco formal para o Kyousuke, mas correto.
* `_EMAN_0025A`@213 e @219: a frase continua de uma fala para a outra ("......Sabe" / "o vovô me contou").
* `_EMAN_0025A`@255 e @256: "fantástico" para ファンタスティック, eco do Disco 1 registrado na NT da cena.
* `_EMAN_0026B`@17: "Pronto! Que pena~!" para はい！　残念でしたー！; o tom de provocação se mantém.
* `_EMAN_0026B`@71: "sua amada Lorde Demônio", termo do `GLOSSARIO.md` (provisório).
* `_EMAN_0026E`@36 e @37: "ficou de cama" para 寝込んでた, e a retomada na fala seguinte.
* `_EMAN_0026E`@57: "Falta só uma casa de pontos", coerente com `_EMAN_0021A`@98 (L3-487).

## Propostas

### `_EMAN_0025A`

**L3-537 e L3-538** · LEVE · `_EMAN_0025A`@25 e @332 · 京介
- JP: 思わず先に風呂に入っちまった……
- EN: I entered the bathroom without thinking twice.
- ES: Entré al baño sin pensarlo dos veces.
- Atual: Acabei entrando no banho primeiro, sem querer...
- Proposta: **Acabei entrando no banho primeiro, sem nem pensar...**
- Layout: 1>1 cx; 2 lin; 340 | Acabei entrando no banho primeiro, / sem nem pensar...
- Motivo: 思わず aqui é agir por impulso (EN "without thinking twice", ES "sin pensarlo dos veces"): ele fugiu para o banho. "Entrar no banho sem querer" em PT se lê como entrar por acidente.

**L3-539 e L3-540** · MÉDIA · `_EMAN_0025A`@57 e @364 · 麻奈実
- JP: きょうちゃんがこの旅行でわたしを楽しくさせようと頑張ってくれたから、そのお礼だよ
- EN: You worked hard to make this trip enjoyable for me, so I wanted to thank you.
- Atual: É pra agradecer o Kyou-chan, que se esforçou pra me divertir nesta viagem.
- Proposta: **É pra agradecer ao Kyou-chan, que se esforçou pra me divertir nesta viagem.**
- Layout: 1>1 cx; 2 lin; 435 | É pra agradecer ao Kyou-chan, que se esforçou / pra me divertir nesta viagem.
- Motivo: Erro de regência: agradece-se a alguém ("agradecer ao Kyou-chan"). Só muda a preposição.

**L3-541 e L3-542** · LEVE · `_EMAN_0025A`@68 e @375 · narração (Kyousuke)
- JP: バランスを崩した麻奈実がぶつかるように倒れこんでくる。
- EN: Seems like Manami lost her balance and fell towards me.
- Atual: A Manami perde o equilíbrio e cai, como se trombasse comigo.
- Proposta: **A Manami perde o equilíbrio e cai em cima de mim, num encontrão.**
- Layout: 1>1 cx; 2 lin; 459 | A Manami perde o equilíbrio e cai em cima de mim, / num encontrão.
- Motivo: 倒れこんでくる = cair na direção dele, em cima dele (EN "fell towards me"). "Cai, como se trombasse comigo" não diz onde ela cai e trata como hipótese o choque que acontece.

**L3-543 e L3-544** · MÉDIA · `_EMAN_0025A`@75 e @382 · 麻奈実
- JP: ――きょうちゃんは、変わろうとしてるわたしはいやかな……？
- EN: Kyou-chan... do you hate the fact I'm trying to change myself?
- Atual: —Kyou-chan, você não gosta de mim tentando mudar...?
- Proposta: **—Kyou-chan, te incomoda eu estar tentando mudar...?**
- Layout: 1>1 cx; 2 lin; 328 | —Kyou-chan, te incomoda eu estar / tentando mudar...?
- Motivo: 変わろうとしてるわたしはいやかな = se ele se incomoda com a mudança dela. "Você não gosta de mim tentando mudar" é decalque e, até a metade da frase, se lê como "você não gosta de mim". O travessão e as reticências ficam.

**L3-545 e L3-546** · MÉDIA · `_EMAN_0025A`@82 e @389 · 麻奈実
- JP: 映画村で――言ってたでしょ？　昔のわたしの方がって
- EN: You said it at the Studio Park, right? You talked about the old me...
- Atual: Na Cidade do Cinema — você disse, não disse? Que a de antigamente ficava melhor.
- Proposta: **Na Cidade do Cinema — você disse, não disse? Que eu ficava melhor antigamente.**
- Layout: 1>1 cx; 2 lin; 437 | Na Cidade do Cinema — você disse, não disse? / Que eu ficava melhor antigamente.
- Motivo: 昔のわたしの方が = "que eu, antigamente, ...". "A de antigamente" fica sem substantivo e não diz que é ela mesma. Retoma a fala do Kyousuke em _EMAN_0020A@89, já aplicada como "talvez você ficasse ainda melhor antigamente" (L3-477).

**L3-547 e L3-548** · MÉDIA · `_EMAN_0025A`@88 e @395 · 京介
- JP: 俺は、今の麻奈実も好きだぜ。っていうか、今だろうが昔だろうが、麻奈実のことが一番好きだ
- EN: I... I like you as you are now. I mean, whether it's the old you or the new you, I just like you, Manami.
- Atual: Eu também gosto da Manami de agora. Aliás, agora ou antes, a Manami é quem eu mais amo.
- Proposta: **Eu gosto de você do jeito que é agora também. Aliás, agora ou antes, é você quem eu mais amo, Manami.**
- Layout: 1>1 cx; 3 lin; 443 | Eu gosto de você do jeito que é agora também. / Aliás, agora ou antes, é você quem eu / mais amo, Manami.
- Motivo: Declaração feita à própria Manami (EN "I like you as you are now"); em 3ª pessoa, soa como se falasse dela a outra. Vocativo + "você", como em L3-172, L3-419 e L3-517, aprovadas. O "também" vai para junto de "agora", porque o も recai sobre 今の麻奈実.

**L3-549 e L3-550** · MÉDIA · `_EMAN_0025A`@94 e @401 · 京介
- JP: それじゃあよ、俺は先に上がるから、麻奈実はゆっくり入ってこいよ
- EN: Well, I'm going to get out now. You can just take your time.
- Atual: Então, eu vou sair primeiro; a Manami pode ficar com calma.
- Proposta: **Então, eu vou sair primeiro; você pode ficar com calma, Manami.**
- Layout: 1>1 cx; 2 lin; 404 | Então, eu vou sair primeiro; você pode ficar / com calma, Manami.
- Motivo: Ele fala com a própria Manami, que responde na @95. Mesmo critério de L3-419 e L3-523, aprovadas.

**L3-551 e L3-552** · LEVE · `_EMAN_0025A`@149 e @456 · 麻奈実
- JP: もぉ～、きょうちゃんってば
- EN: Oh you... Kyou-chan.
- ES: Ay tú... Kyou-chan.
- Atual: Poxa~, Kyou-chan, olha só.
- Proposta: **Poxa~, esse Kyou-chan.**
- Layout: 1>1 cx; 1 lin; 228
- Motivo: きょうちゃんってば é uma queixa carinhosa (EN "Oh you... Kyou-chan"). "Kyou-chan, olha só." em PT pede que ele olhe para alguma coisa.

**L3-553 e L3-554** · LEVE · `_EMAN_0025A`@164 e @471 · narração (Kyousuke)
- JP: ……上手く現状を理解できない。＿俺は今、麻奈実と愛を確かめ合ってた気がするんだが。
- EN: ...I'm not exactly sure what's happening. I was under the impression we were just doing this and that.
- Atual: ...... Não consigo entender a situação. Eu tinha a impressão de que estava confirmando o nosso amor com a Manami.
- Proposta: **...... Não consigo entender a situação. Eu tinha a impressão de que eu e a Manami estávamos confirmando o nosso amor.**
- Layout: 1>1 cx; 3 lin; 410 | ...... Não consigo entender a situação. Eu tinha / a impressão de que eu e a Manami estávamos / confirmando o nosso amor.
- Motivo: 確かめ合ってた é recíproco. "Confirmando o nosso amor com a Manami" mistura "nosso" e "com a Manami", como se ela estivesse fora do "nosso". O espaço depois do "......" fica.

**L3-555 e L3-556** · LEVE · `_EMAN_0025A`@168 e @475 · narração (Kyousuke)
- JP: 心配そうな顔をした麻奈実が俺をのぞき込んでいる。
- EN: Manami stares at me with a worried expression.
- ES: Manami me mira con una expresión preocupada.
- Atual: A Manami, com cara de preocupada, olha para mim.
- Proposta: **A Manami, com cara de preocupada, me olha de perto.**
- Layout: 1>1 cx; 2 lin; 325 | A Manami, com cara de preocupada, / me olha de perto.
- Motivo: のぞき込んでいる = inclinar-se para olhar o rosto dele, que está deitado. "Olha para mim" perde a proximidade. "Me olhou de perto" já traduz o mesmo verbo em LAKA_0000@271 (Disco 1).

**L3-557 e L3-558** · LEVE · `_EMAN_0025A`@178 e @485 · narração (Kyousuke)
- JP: ――確かに、途中から急に夢見心地になったような……
- EN: ...Yeah, I guess all of that did feel like it came outta a dream...
- Atual: —É verdade, do meio pra frente ficou tudo meio como num sonho...
- Proposta: **—É verdade, do meio pra frente, de repente, tudo ficou parecendo um sonho...**
- Layout: 1>1 cx; 2 lin; 441 | —É verdade, do meio pra frente, de repente, tudo / ficou parecendo um sonho...
- Motivo: O PT vigente omite 急に ("de repente") e repete "meio" com dois sentidos ("do meio pra frente ficou tudo meio como num sonho"). O travessão e as reticências ficam.

**L3-559 e L3-560** · MÉDIA · `_EMAN_0025A`@184 e @491 · 京介
- JP: ……ダメだな俺、全然格好つかなくて
- EN: ...What the heck am I even doing? So much for acting cool.
- Atual: ......Eu não presto, não consigo fazer nada direito.
- Proposta: **......Sou um fracasso mesmo, não consigo fazer bonito de jeito nenhum.**
- Layout: 1>1 cx; 2 lin; 433 | ......Sou um fracasso mesmo, não consigo fazer / bonito de jeito nenhum.
- Motivo: 格好つかなくて = não conseguir fazer boa figura diante dela (EN "So much for acting cool"). "Eu não presto" em PT é juízo de caráter, e "não consigo fazer nada direito" perde a vergonha de ter feito feio.

**L3-561 e L3-562** · MÉDIA · `_EMAN_0025A`@193 e @500 · 京介
- JP: 俺はただご褒美が欲しくて……ポイントを貰うために、麻奈実を喜ばせてたのかもしれねえ
- EN: I might've just wanted the reward... wanted to get more stamps, so I tried to make you happy.
- Atual: Eu só queria a recompensa... vai ver eu deixava a Manami feliz só pra ganhar ponto.
- Proposta: **Eu só queria a recompensa... vai ver eu te deixava feliz só pra ganhar ponto, Manami.**
- Layout: 1>1 cx; 2 lin; 457 | Eu só queria a recompensa... vai ver eu te deixava / feliz só pra ganhar ponto, Manami.
- Motivo: Confissão feita à própria Manami (EN "I tried to make you happy"). Mesmo critério de L3-419 e L3-523, aprovadas.

**L3-563 e L3-564** · LEVE · `_EMAN_0025A`@194 e @501 · 京介
- JP: 結局、旅行中もずっとそんなことばっかり考えてたんだ。……それで湯あたりしてりゃ、世話無いよな
- EN: In the end, that's all I could think about during our trip. I even ended up fainting in the bath... I'm so hopeless.
- Atual: No fim, a viagem inteira eu só pensei nisso. ......E ainda passei mal no banho; não tem desculpa.
- Proposta: **No fim, a viagem inteira eu só pensei nisso. ......E ainda passei mal no banho por isso; é o cúmulo, né.**
- Layout: 1>1 cx; 3 lin; 405 | No fim, a viagem inteira eu só pensei nisso. / ......E ainda passei mal no banho por isso; é / o cúmulo, né.
- Motivo: それで liga o mal-estar aos pensamentos dele, e o PT vigente perde a causa. 世話無いよな é deboche de si mesmo (EN "I'm so hopeless"); "não tem desculpa" vira pedido de perdão, que só vem na @196.

**L3-565 e L3-566** · MÉDIA · `_EMAN_0025A`@207 e @514 · 京介
- JP: 楽しかった。麻奈実と一緒に色んなとこ行って色んな物見て、色んな話をして、マジ楽しかった
- EN: Yeah... We went around to see the sights, talked about stuff... it was a lot of fun.
- Atual: Me diverti. Fui a um monte de lugares com a Manami, vi um monte de coisas, conversei sobre tudo; me diverti demais.
- Proposta: **Me diverti. Fui a um monte de lugares com você, Manami, vi um monte de coisas, conversei sobre tudo; me diverti demais.**
- Layout: 1>1 cx; 3 lin; 452 | Me diverti. Fui a um monte de lugares com você, / Manami, vi um monte de coisas, conversei / sobre tudo; me diverti demais.
- Motivo: Resposta direta à pergunta da Manami na @206. Mesmo critério de L3-326 e L3-493, aprovadas.

**L3-567 e L3-568** · MÉDIA · `_EMAN_0025A`@243 e @550 · 京介
- JP: 俺も麻奈実のことが好きだ！　……というか、それは俺に先に言わせて欲しかったな
- EN: I love you too, Manami! I mean, I would've preferred to have said that first.
- Atual: Eu também amo a Manami! ......Aliás, isso eu queria ter dito primeiro.
- Proposta: **Eu também te amo, Manami! ......Aliás, isso eu queria ter dito primeiro.**
- Layout: 1>1 cx; 2 lin; 424 | Eu também te amo, Manami! ......Aliás, isso eu / queria ter dito primeiro.
- Motivo: Resposta à declaração dela na @241 (EN "I love you too, Manami!"). "Eu também amo a Manami!" soa como se falasse de outra pessoa. Mesmo critério de L3-335 e L3-517, aprovadas.

**L3-569 e L3-570** · LEVE · `_EMAN_0025A`@254 e @561 · 麻奈実
- JP: きょうちゃんも、わたしのこと好きになってくれてありがとう
- EN: Kyou-chan, thank you for loving me as well...
- ES: Kyou-chan, gracias a ti también por amarme...
- Atual: Obrigada também ao Kyou-chan, por gostar de mim.
- Proposta: **Obrigada a você também, Kyou-chan, por gostar de mim.**
- Layout: 1>1 cx; 2 lin; 453 | Obrigada a você também, Kyou-chan, por gostar / de mim.
- Motivo: "Obrigada também ao Kyou-chan" soa como agradecimento público, e ela responde ao "obrigado" dele na @253. EN e ES usam vocativo e 2ª pessoa.

### `_EMAN_0026B`

**L3-571** · LEVE · `_EMAN_0026B`@77 · きりりん
- JP: 愛しの魔王様てｗｗｗ　どんな魔王よ
- EN: Demon King of Love lolol, what kind of demon king is she?
- Atual: "Amada Lorde Demônio" kkk Que Lorde Demônio é esse?
- Proposta: **"Amada Lorde Demônio" kkk Que Lorde Demônio é essa?**
- Layout: 1>1 cx; 2 lin; 458 | "Amada Lorde Demônio" kkk Que Lorde Demônio / é essa?
- Motivo: Erro de concordância: "amada" (aqui e na @71) está no feminino, porque é a Manami, e "esse" está no masculino. O EN confirma ("what kind of demon king is she?").

### `_EMAN_0026E`

**L3-572 e L3-573** · LEVE · `_EMAN_0026E`@46 e @129 · narração (Kyousuke)
- JP: なんてこった……段取りを立てるどころかそのまま朝になってるなんて！
- EN: What the heck... I was preparing my game plan, and now it's morning already?
- Atual: Que desgraça... em vez de planejar alguma coisa, já amanheceu!
- Proposta: **Que desgraça... nem planejei nada, e já amanheceu!**
- Layout: 1>1 cx; 1 lin; 455
- Motivo: 段取りを立てるどころか = nem chegou a planejar. Em "em vez de planejar alguma coisa, já amanheceu", o infinitivo fica sem sujeito, como se a manhã é que fosse planejar.

**L3-574 e L3-575** · LEVE · `_EMAN_0026E`@68 e @151 · 麻奈実
- JP: きょうちゃん、そろそろちぇっくあうとの時間だよ？
- EN: Kyou-chan, it's almost time for check out.
- ES: Kyou-chan, ya casi es hora de dejar el cuarto.
- Atual: Kyou-chan, já tá na hora do check-out, viu?
- Proposta: **Kyou-chan, já tá quase na hora do check-out, viu?**
- Layout: 1>1 cx; 1 lin; 461
- Motivo: そろそろ = está chegando a hora (EN "almost time", ES "ya casi es hora"). O PT vigente diz que a hora já chegou.
