# L3, repescagem Opus 5.6, bloco 5, parte 1: rota Manami (`_EMAN_0001A`, `_EMAN_0002T`, `_EMAN_0003A`, `_EMAN_0004A`) — 23/12/2026

**Estado: LIDA (2ª passada); 18 propostas (L3-319 a L3-336) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B5_P1_OPUS`, `--sem-obj`; 0 recusadas; em 1 cx: L3-322 3 linhas, larg. 479; L3-331 2 linhas, larg. 479; L3-326 2 linhas, larg. 466; L3-323 2 linhas, larg. 465; L3-330 1 linha, larg. 465). Repescagem Opus 5.6 ENCERRADA NO FONTE (bloco 3: 49 + bloco 4: 60 + bloco 5 parte 1: 18 = 127 unidades). OBJ em memória pendente na etapa local.**

* Relidas: 383 falas L3 (EN em todas; ES onde o arquivo tem) + 4 títulos = 387 registros em `COBERTURA_L3_REPESCAGEM_BLOCO05_P1.tsv`, o mesmo conjunto da 1ª passada. Cenas: 0001A 70, 0002T 75, 0003A 115, 0004A 123.
* Reservadas: 0. T-5 excluídas e intocadas (8): `_EMAN_0001A`@82; `_EMAN_0003A`@63, @132, @141, @157, @202; `_EMAN_0004A`@86, @162.
* Propostas: 18 (0 graves, 8 médias, 10 leves). `ST: rev1`, decisão T-5 e pontuação do L5 preservados; nenhuma proposta muda reticências, travessão ou pontuação final.
* Cinco delas (L3-321, L3-326, L3-327, L3-334 e L3-335) são o mesmo caso: o Kyousuke fala com a própria Manami, e o PT está na 3ª pessoa.
* As 11 unidades de `L3_B5_P1` foram relidas: nenhuma tem erro objetivo inequívoco e nenhuma recebeu proposta (ver `_EMAN_0002T`@86 abaixo).
* Separadas para revisão humana: nenhuma, nem na 1ª passada nem nesta.
* Títulos: os 4 são iguais no `envpsp.tsv` (tokens 5485, 5489, 5493, 5497); nenhuma proposta.
* `GLOSSARIO.md` §4: nenhuma fala destas cenas usa "mana".
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 479).
* `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados na leitura, conforme o pedido; ficaram para a rodada de aplicação.
* L3-336 aplicada: a NT de `_EMAN_0004A`@251 mantém o texto anterior ("→ 'hora de pagar o pato'"), por decisão expressa; a marca da aprovação entra depois dele e vale o PT novo.

Lidos e mantidos de propósito:

* `_EMAN_0002T`@86 (L3-159, já aplicada): "Seria a Manami." O ES tem 2ª pessoa e o critério da L3-172 levaria a "Seria você, Manami."; a @89 esclarece, então não é erro inequívoco.
* `_EMAN_0001A`@232 e @238: "Hã, não pode?" / "Pode, sim." para ダメ？ / ううん. EN e ES leem "não quer?", mas o par vigente é literal e coerente.
* `_EMAN_0002T`@44: "mostrar que sou namorado" para 彼氏らしいところ見せねえと. "Agir como namorado" seria outra opção, só de estilo.
* `_EMAN_0002T`@119: a piada 老後/電気 se perde em parte; recriá-la não é correção objetiva.
* `_EMAN_0002T`@152: "Mesmo você falando isso..." é a forma do projeto para 言われても (`_EMAN_0023T`@29, GIFG_0033T@68).
* `_EMAN_0003A`@36 e `_EMAN_0004A`@93: já mantidas na 1ª passada.
* `_EMAN_0004A`@103 e @142: o vovô cita os dois pelo nome, na 3ª pessoa, do começo ao fim.
* `_EMAN_0004A`@170: "um monte de lembrancinha", singular coloquial corrente no projeto.
* `_EMAN_0004A`@187: comentário em voz alta, não dirigido a ela.
* `_EMAN_0004A`@190: "o meu coração não para de disparar" para ドキドキが止まらない.

Fora do escopo, só registrado:

* `_CKUR_0003A`@221 também usa "Por enquanto, vamos..." para とりあえず em convite (mesmo caso da L3-319).
* Espaço depois do `......` inicial: `_EMAN_0003A`@23 e @220, `_EMAN_0004A` (@113) e outras falas do Disco 2 têm "...... X"; a forma dominante é "......X" (31 contra 1.563 linhas do Disco 2, nas começadas por maiúscula). É pontuação do L5, sem proposta aqui.

**L3-319** · LEVE · `_EMAN_0001A`@35 · 京介

- JP: とりあえず、外出ようぜ
- EN: Kyousuke「For starters, let’s go out!」
- ES: 「Para empezar, salgamos!」
- Atual: Por enquanto, vamos sair.
- Proposta: **Pra começar, vamos sair.**
- Layout: 1>1 cx; 1 lin; 237 | Pra começar, vamos sair.
- Motivo: とりあえず abre a lista do que fazer (EN "For starters", ES "Para empezar"). "Por enquanto" quer dizer "por ora, até segunda ordem", e o convite soa provisório.

**L3-320** · LEVE · `_EMAN_0001A`@63 · 麻奈実

- JP: もう、後で困るのはきょうちゃんなんだよ～？　ぷんぷん
- EN: Manami「Geez, you're the one who's going to be bothered＿later though~? Punpun~」
- Atual: Poxa, depois quem vai se dar mal é o Kyou-chan~? Hunf, hunf.
- Proposta: **Poxa, depois quem vai se dar mal é o Kyou-chan, viu~? Hunf, hunf.**
- Layout: 1>1 cx; 2 lin; 455 | Poxa, depois quem vai se dar mal é o Kyou-chan, / viu~? Hunf, hunf.
- Motivo: なんだよ～？ é aviso, não pergunta. Sem a partícula, o "~?" vira dúvida de verdade sobre quem vai se dar mal. Mesmo critério da L3-273; "viu?" já é a forma da Manami em @173.

**L3-321** · MÉDIA · `_EMAN_0001A`@174 · 京介

- JP: へいへい。しかし、大学来てから、麻奈実はだいぶ変わったよな。……雰囲気は変わんねーのに、なんかこう――
- EN: Kyousuke「Yeah, yeah. But still, after attending university, you＿have changed so much... Even though the mood＿remained the same, somehow...」
- Atual: Tá, tá. Mas, desde que veio pra faculdade, a Manami mudou bastante, né. ......O jeito é o mesmo, mas, sei lá—
- Proposta: **Tá, tá. Mas, desde que veio pra faculdade, você mudou bastante, né, Manami. ......O jeito é o mesmo, mas, sei lá—**
- Layout: 1>1 cx; 3 lin; 439 | Tá, tá. Mas, desde que veio pra faculdade, você / mudou bastante, né, Manami. ......O jeito é / o mesmo, mas, sei lá—
- Motivo: O Kyousuke fala com a própria Manami (EN "you have changed"); em PT, "a Manami mudou" soa como se falasse dela a outra pessoa. Vocativo + "você", como na L3-172 e na L3-265.

**L3-322** · LEVE · `_EMAN_0001A`@199 · 麻奈実

- JP: 二人ともダサいって最悪だし、あのバカはファッションについては絶望的だから、せめてあんたが頑張んないと、って言ってたよ～
- EN: Manami「Also, “You two are so dull and old-fashioned, that＿idiot doesn't even know what trendy means! You＿should work on that, at least.”」
- Atual: Ela disse que os dois serem bregas é o pior, que aquele idiota não tem jeito nenhum com moda, então pelo menos eu tenho que caprichar~
- Proposta: **Ela disse que é péssimo nós dois sermos bregas, que aquele idiota não tem jeito nenhum com moda, então pelo menos eu tenho que caprichar~**
- Layout: 1>1 cx; 3 lin; 479 | Ela disse que é péssimo nós dois sermos bregas, / que aquele idiota não tem jeito nenhum com moda, / então pelo menos eu tenho que caprichar~
- Motivo: "Os dois serem bregas é o pior" é decalque de 二人ともダサいって最悪だし: 最悪 aqui é "péssimo", sem comparação. "Os dois" também fica sem referente; é a Manami e o Kyousuke (EN "You two").

**L3-323** · MÉDIA · `_EMAN_0001A`@210 · 京介

- JP: バイトもないから、ぶっちゃけ暇だ。どっか寄ってくか？
- EN: Kyousuke「There's no part-time work so I have nothing on.＿Wanna go somewhere together?」
- Atual: Também não tenho trabalho, então, pra ser sincero, tô à toa. Quer passar em algum lugar?
- Proposta: **Também não trabalho hoje, então, pra ser sincero, tô à toa. Quer passar em algum lugar?**
- Layout: 1>1 cx; 2 lin; 465 | Também não trabalho hoje, então, pra ser sincero, / tô à toa. Quer passar em algum lugar?
- Motivo: バイトもない = hoje não há turno no trabalho de meio período. "Também não tenho trabalho" se lê como "estou desempregado" e contradiz `_EMAN_0002T`@27, em que ele trabalha.

**L3-324** · LEVE · `_EMAN_0002T`@40 · 京介

- JP: まかせとけ！　お前が好きな物をおごってやる！
- EN: Kyousuke「Leave it to me! Just ask and ye shall receive!」
- ES: 「Déjamelo a mí! Solo pide y recibirás!」
- Atual: Deixa comigo! Eu pago o que você gostar!
- Proposta: **Deixa comigo! Eu pago o que você quiser!**
- Layout: 1>1 cx; 1 lin; 392 | Deixa comigo! Eu pago o que você quiser!
- Motivo: "O que você gostar" tem erro de regência (gostar de), e o sentido é "o que você escolher". Mesmo critério da L3-227.

**L3-325** · LEVE · `_EMAN_0002T`@95 · 麻奈実

- JP: わたしは――お金なんてもらわなくてもきょうちゃんと一緒にいるよ？
- EN: Manami「I would stay with you even if you didn't give me＿any money, you know?」
- Atual: Eu — fico com o Kyou-chan mesmo sem ganhar dinheiro nenhum, sabia?
- Proposta: **Eu — fico com o Kyou-chan mesmo sem receber dinheiro nenhum, sabia?**
- Layout: 1>1 cx; 2 lin; 447 | Eu — fico com o Kyou-chan mesmo sem receber / dinheiro nenhum, sabia?
- Motivo: お金なんてもらわなくても = sem que ele me pague (EN "even if you didn't give me any money"). "Ganhar dinheiro" se lê como lucrar ou trabalhar e apaga o mal-entendido que o Kyousuke desfaz em @96.

**L3-326** · MÉDIA · `_EMAN_0002T`@107 · 京介

- JP: 特に理由はねえけど、強いて言えば麻奈実と遊ぶためだろうな
- EN: Kyousuke「I don't have any special reason, but if anything I'd＿say it's more to enjoy our time together.」
- Atual: Não tem um motivo especial, mas, se for pra dizer um, acho que é pra sair com a Manami.
- Proposta: **Não tem um motivo especial, mas, se for pra dizer um, acho que é pra sair com você, Manami.**
- Layout: 1>1 cx; 2 lin; 466 | Não tem um motivo especial, mas, se for pra dizer / um, acho que é pra sair com você, Manami.
- Motivo: Resposta direta à pergunta da Manami em @106; a 3ª pessoa ("sair com a Manami") soa como se ela não estivesse ali. Vocativo + "você", como na L3-172 e na L3-265.

**L3-327** · MÉDIA · `_EMAN_0003A`@32 · 京介

- JP: ……それで麻奈実が満足なら、まぁいいけどよ
- EN: Kyousuke「...If you're happy, then I'm fine with it.」
- ES: 「...Si tú eres feliz, entonces estoy bien con ello.」
- Atual: ......Se a Manami ficou satisfeita, tudo bem.
- Proposta: **......Se você ficou satisfeita, Manami, tudo bem.**
- Layout: 1>1 cx; 1 lin; 434 | ......Se você ficou satisfeita, Manami, tudo bem.
- Motivo: Fala dirigida a ela (EN "If you're happy", ES "Si tú eres feliz"), que responde em @34. Vocativo + "você", como na L3-172 e na L3-265.

**L3-328** · LEVE · `_EMAN_0003A`@42 · narração (Kyousuke)

- JP: 大学生になって、こいつはそれなりにオシャレになったと思う。最近じゃ、着てる服にもかなり気を使ってる＿みたいだしな。
- EN: Since we became university students, she's been＿more fashionable. She seems to be conscious of her＿outfits these days.
- Atual: Desde que entrou na faculdade, acho que ela ficou bem mais estilosa. Ultimamente parece que ela cuida bastante das roupas que usa.
- Proposta: **Desde que entrou na faculdade, acho que ela ficou bem mais estilosa. Ultimamente parece que ela capricha bastante nas roupas que usa.**
- Layout: 1>1 cx; 3 lin; 448 | Desde que entrou na faculdade, acho que ela ficou / bem mais estilosa. Ultimamente parece que ela / capricha bastante nas roupas que usa.
- Motivo: 服に気を使ってる = dar atenção ao que veste (EN "conscious of her outfits"). "Cuida das roupas" se lê como conservar, lavar e guardar.

**L3-329** · LEVE · `_EMAN_0003A`@96 · narração (Kyousuke)

- JP: だが、このまま幼馴染の延長線が続いたら、いつまでも本当の意味での『恋人』にはなれないんじゃないか？
- EN: I mean, if we're stuck in our old ways of acting like＿childhood friends, we'll never really become＿“lovers” in the full sense of the word, would we?
- Atual: Só que, se continuar assim, como extensão de amigos de infância, será que a gente nunca vai virar "namorados" de verdade?
- Proposta: **Só que, se continuar assim, como extensão da amizade de infância, será que a gente nunca vai virar "namorados" de verdade?**
- Layout: 1>1 cx; 3 lin; 449 | Só que, se continuar assim, como extensão / da amizade de infância, será que a gente nunca vai / virar "namorados" de verdade?
- Motivo: 幼馴染の延長線 = o namoro como prolongamento da relação de infância. "Extensão de amigos de infância" não fecha em PT: o que se estende é a amizade, não os amigos.

**L3-330** · LEVE · `_EMAN_0003A`@147 · 麻奈実

- JP: あ、ううん。……ええっと、きょうちゃんは、どうですか？
- EN: Manami「Ah, no need... Um, how does it feel, Kyou-chan?」
- ES: 「Ah, no hace falta... Este, cómo se siente, Kyou-chan?」
- Atual: Ah, não. ......Hã, e o Kyou-chan, como tá?
- Proposta: **Ah, não. ......Hã, e o Kyou-chan, o que tá achando?**
- Layout: 1>1 cx; 1 lin; 465 | Ah, não. ......Hã, e o Kyou-chan, o que tá achando?
- Motivo: どうですか pergunta o que ele está sentindo no toque (EN "how does it feel"), e @148 responde "Que macio...". "Como tá?" se lê como "como vai?".

**L3-331** · MÉDIA · `_EMAN_0003A`@226 · 麻奈実

- JP: でも、日が暮れて寒くなりそうだったから。……風邪引いちゃったら大変だし
- EN: Manami「But, it'll get cold after the sunset. It'd be terrible if＿we caught a cold.」
- Atual: Mas é que tá escurecendo e parece que vai esfriar. ......Se você pegar um resfriado, vai ser ruim.
- Proposta: **Mas é que tava escurecendo e parecia que ia esfriar. ......Se você pegar um resfriado, vai ser ruim.**
- Layout: 1>1 cx; 2 lin; 479 | Mas é que tava escurecendo e parecia que ia esfriar. / ......Se você pegar um resfriado, vai ser ruim.
- Motivo: なりそうだったから está no passado: ela explica por que o acordou. No presente, "tá escurecendo" contradiz a @211 ("já anoiteceu"). A segunda frase fica como está, porque @227 responde a ela.

**L3-332** · LEVE · `_EMAN_0004A`@53 · narração (Kyousuke)

- JP: 湯気で曇ったのか、メガネを外してレンズを拭きながら答える。
- EN: The steam probably fogged up her glasses, since＿she took them off to wipe while she replied.
- Atual: Talvez embaçados pelo vapor, ela tira os óculos e limpa as lentes enquanto responde.
- Proposta: **Ela tira os óculos, talvez embaçados pelo vapor, e limpa as lentes enquanto responde.**
- Layout: 1>1 cx; 2 lin; 427 | Ela tira os óculos, talvez embaçados pelo vapor, / e limpa as lentes enquanto responde.
- Motivo: Referente solto: aberta por "Talvez embaçados pelo vapor", a frase prende o particípio masculino plural a "ela". Só muda a ordem; o sentido fica.

**L3-333** · LEVE · `_EMAN_0004A`@206 · 京介

- JP: コンタクトレンズって装着するんだぞ？　出先で、慣れてない付け外しをするのか？
- EN: Kyousuke「You gotta put them directly onto your eyes, you＿know? You're not used to it, yet you're gonna wear＿them on vacation?」
- Atual: Lente de contato tem que colocar, né? Vai tirar e colocar fora de casa, sem prática?
- Proposta: **Lente de contato tem que colocar no olho, sabia? Vai tirar e colocar fora de casa, sem prática?**
- Layout: 1>1 cx; 2 lin; 457 | Lente de contato tem que colocar no olho, sabia? / Vai tirar e colocar fora de casa, sem prática?
- Motivo: 装着するんだぞ？ alerta para o incômodo de pôr a lente (EN "directly onto your eyes, you know?"). "Tem que colocar, né?" fica incompleto e não explica a objeção.

**L3-334** · MÉDIA · `_EMAN_0004A`@225 · 京介

- JP: いいんじゃないか？　俺もメガネを外した麻奈実を見てみたいぜ
- EN: Kyousuke「That doesn't sound bad. I wanna see you without＿glasses too.」
- Atual: Pode ser, não? Eu também queria ver a Manami sem óculos.
- Proposta: **Pode ser, não? Eu também queria ver você sem óculos, Manami.**
- Layout: 1>1 cx; 2 lin; 395 | Pode ser, não? Eu também queria ver você / sem óculos, Manami.
- Motivo: Resposta direta a ela (EN "I wanna see you without glasses too"); a 3ª pessoa soa como se falasse de outra. Vocativo + "você", como na L3-172 e na L3-265.

**L3-335** · MÉDIA · `_EMAN_0004A`@240 · 京介

- JP: そ、それは……どっちが好きかと言われてもなあ＿まあ、俺はどっちの麻奈実も好きだ
- EN: Kyousuke「Umm, well... if I must answer... I guess I like them＿both.」
- Atual: B-bom... mesmo você perguntando de qual eu gosto mais... bom, eu gosto da Manami dos dois jeitos.
- Proposta: **B-bom... mesmo você perguntando de qual eu gosto mais... bom, eu gosto de você dos dois jeitos.**
- Layout: 1>1 cx; 3 lin; 432 | B-bom... mesmo você perguntando de qual eu / gosto mais... bom, eu gosto de você / dos dois jeitos.
- Motivo: Declaração feita à própria Manami, que se envergonha em @242 por ouvi-la "com todas as letras". "Eu gosto da Manami" depois de "você perguntando" troca de pessoa no meio da fala.

**L3-336** · MÉDIA · `_EMAN_0004A`@251 · 爺ちゃん

- JP: 年貢の納め時じゃな、きょうちゃん――
- EN: Grandpa「It's time to pay the piper, Kyou-chan――」
- ES: 「Es hora de pagar las consecuencias, Kyou-chan――」
- Atual: Chegou a hora de pagar o pato, Kyou-chan—
- Proposta: **Chegou a hora de se render, Kyou-chan—**
- Layout: 1>1 cx; 1 lin; 387 | Chegou a hora de se render, Kyou-chan—
- Motivo: 年貢の納め時 = hora de se render, de sossegar e assumir o compromisso (sentido que a própria NT registra). "Pagar o pato" é levar a culpa pelos outros, outro sentido.
