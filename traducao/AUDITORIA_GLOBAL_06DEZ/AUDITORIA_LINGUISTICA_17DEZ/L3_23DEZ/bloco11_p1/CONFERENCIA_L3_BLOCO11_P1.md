# L3, bloco 11, parte 1: rota Sena (`_GSEN_0017T` a `_GSEN_0022A`) — 23/12/2026

**Estado: 19 propostas (L3-849 a L3-867) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B11_P1`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local. Partes 2 e 3 do bloco 11 a ler.**

* Cobertura: 338 falas L3 + 6 títulos = 344 registros. Cenas: 0017T 54, 0018A 106, 0019A 70, 0020T 54, 0021G 25, 0022A 29. O `COBERTURA_L3_BLOCO11_P1.tsv` tem 362 linhas: os 344 registros e mais 18 linhas "EXCLUÍDA" (14 reservadas do MAPA_L3 e 6 T-5, com 2 nas duas listas). Bate com o pedido, sem divergência.
* **Alcance real da leitura:** as 338 falas foram lidas contra JP, EN e ES (onde há). O texto das 14 reservadas e das 6 T-5 ficou fora da extração; uma delas (`_GSEN_0018A`@17) apareceu numa busca de termos e não foi avaliada.
* Reservadas (MAPA_L3), intocadas (14): `_GSEN_0018A` @16, @17, @18, @29, @330; `_GSEN_0019A` @110, @119; `_GSEN_0020T` @71, @72, @74, @75; `_GSEN_0021G` @40, @41; `_GSEN_0022A` @28. São as mesmas 14 falas do `revisao_humana/`.
* T-5 (6), intocadas: `_GSEN_0018A` @16, @18; `_GSEN_0019A` @117, @120; `_GSEN_0020T` @84; `_GSEN_0021G` @106. Também reservadas: `_GSEN_0018A` @16, @18.
* Separadas por critério desta leitura, sem proposta (79): `_GSEN_0017T` @59, @66, @85, @86, @87; `_GSEN_0018A` @20, @27, @104, @110, @150, @153, @154, @168, @201, @203, @204, @223, @265, @291, @305, @306, @307; `_GSEN_0019A` @67, @80, @82, @83, @116, @121, @215, @216; `_GSEN_0020T` @47, @49, @52, @55, @56, @59, @64, @87, @89, @106, @109, @110, @128, @130, @132, @134, @135; `_GSEN_0021G` @17, @29, @35, @37, @39, @51, @52, @70, @71, @73, @91, @93, @94, @100, @101, @103, @105; `_GSEN_0022A` @24, @25, @26, @27, @31, @50, @52, @54, @55, @56, @57, @59, @60, @61, @62.
* Propostas: 19 (0 graves, 10 médias, 9 leves): 0017T 6, 0018A 6, 0019A 1, 0020T 2, 0021G 3, 0022A 1. `ST: rev1` preservado.
* Pontuação: sinal final, reticências e travessões iguais aos vigentes em todas. Em L3-861 e L3-862 sai o ", mas" solto, e o ponto final fica.
* Títulos: os 6 são iguais no `envpsp.tsv` (tokens 6005, 6009, 6013, 6017, 6021, 6025); nenhuma proposta. O `_GSEN_0021G`@1 está no `revisao_humana/`: só foi comparado, sem avaliação do texto.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Não há avisos de interface nestas cenas.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 480). O medidor reproduziu 28 dos False valores registrados na parte 3 do bloco 10.
* Na rodada de leitura, simulação em cópia temporária, fora do repositório: o aplicador oficial (`--sem-obj`) aceitou as 19, com 0 recusadas; com elas aplicadas, `teste_pontuacao_travessao_reticencias.py`, `teste_area_segura_caixas.py`, `teste_quebra.py` e `verificar.py --disco 2` passaram. Os 6 testes da nuvem foram rodados na aplicação, antes do commit.

## Decididas em conjunto e aprovadas

* **L3-850 + L3-851** (a quem a Kuroneko se refere) e **L3-855 + L3-856** (mesma fala, relembrada depois).
* **"Mano" → "Onii-chan" (L3-849):** a `NT:` da fala registra a alteração editorial da importação A6 ("F13 M2, troca condicionada"), como no grupo L3-833. Com a aplicação, a Sena ainda diz "mano" em `_GSEN_0012A`@114 (T-5) e em `_GSEN_0024A`@165 (fala dela citada pelo Akagi) e `_GSEN_0025A`@211, @214, @221, @222, @224, @238, @260 e @282, que são da parte 2.

## Separadas com possível correção (decisão humana)

Intocadas nesta aplicação.

* `_GSEN_0017T`@85: erro de concordância: "Levado pela atitude dela, a minha mão acabou dando..." liga o masculino a "a minha mão".
* `_GSEN_0018A`@223: いるっていうんならな é condição possível; "Se a Sena estivesse sempre aqui" se lê como hipótese irreal.
* `_GSEN_0019A`@216: "um certo tipo de decisão" é decalque de ある種の決意 (EN "a sense of determination").
* `_GSEN_0020T`@132: 今度は = da próxima vez (EN "next time"); o PT diz "desta vez".
* `_GSEN_0020T`@134: "É um encontro, de vez." é decalque de すっかりデートじゃん.

## Lidos e mantidos de propósito

* `_GSEN_0018A`@28: "não dá pra ficar encolhido pra sempre" sem sujeito; a frase anterior ("Ele tem um papel importante") resolve.
* `_GSEN_0018A`@126 e `_GSEN_0019A`@206: "não desgosto" para 嫌いじゃない, forma usada em outras 5 falas do projeto.
* `_GSEN_0018A`@161: "carinhoso" para 優しい, como em `_GSEN_0011A`@368; a @168, separada, retoma a palavra.
* `_GSEN_0018A`@222: "afinal" para やっぱり, um pouco literal, mas claro.
* `_GSEN_0019A`@62: mantém "o senpai" em 3ª pessoa, sem mistura com "você".
* `_GSEN_0019A`@65: cita a @126 da `_GSEN_0018A` com as mesmas palavras ("sincera com o seu gosto").
* `_GSEN_0019A`@144: "aquilo tanto fazia" para あれ (o pessoal do futebol), com o desdém do JP.
* `_GSEN_0022A`@42: "A-agora..." para いま; o passado da frase deixa claro que é "agora há pouco".

## Propostas

### `_GSEN_0017T`

**L3-849** · MÉDIA · `_GSEN_0017T`@17 · 瀬菜

- JP: ああもう、お兄ちゃんったら……！
- EN: Sena「Argh, Onii-chan, you...!」
- ES: 「Argh, Onii-chan, tú...!」
- Atual: Aaah, poxa, mano...!
- Proposta: **Aaah, poxa, Onii-chan...!**
- Layout: 1>1 cx; 1 lin; 232
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785 e do grupo L3-833, L3-834, L3-835, L3-840, L3-843 e L3-845, aprovadas. "Mano" é o tratamento do Rock. Só muda o vocativo.

**L3-850** · MÉDIA · `_GSEN_0017T`@25 · 黒猫

- JP: …………止めたら？
- EN: Kuroneko「...Shouldn't you stop them?」
- ES: 「...No deberías detenerlos?」
- Atual: ............Por que não o detém?
- Proposta: **............Por que não a detém?**
- Layout: 1>1 cx; 1 lin; 273
- Motivo: Erro de referente. Quem está descontrolada é a Sena: a @27 retoma a conversa de `_GSEN_0010A`@12 e @15 (瀬菜の暴走), o Kyousuke vai falar com ela na @30, e o EN da @27 diz "stopping her". "O detém" aponta para o Akagi. Par com L3-851.

**L3-851** · MÉDIA · `_GSEN_0017T`@27 · 黒猫

- JP: 止めたら、と言っているのよ。前にも話したでしょう、あの暴走を止めるのも、進行管理の大事な仕事よ
- EN: Kuroneko「I said you should stop them. I told you before, stopping her from going berserk is one of the many responsibilities of a project manager.」
- Atual: Estou dizendo para detê-lo. Já falamos antes: frear o descontrole também é tarefa importante da coordenação.
- Proposta: **Estou dizendo para detê-la. Já falamos antes: frear aquele descontrole também é tarefa importante da coordenação.**
- Layout: 1>1 cx; 3 lin; 464 | Estou dizendo para detê-la. Já falamos antes: frear / aquele descontrole também é tarefa importante / da coordenação.
- Motivo: Mesmo erro de referente da @25 (EN "stopping her from going berserk"). "Aquele descontrole" traz o あの e repete a forma de `_GSEN_0010A`@15, que esta fala cita. Par com L3-850.

**L3-852** · LEVE · `_GSEN_0017T`@36 · 瀬菜

- JP: すみません、サッカーと妹のことしかわからない兄なもので……
- EN: Sena「Sorry, my brother only knows about soccer and me...」
- Atual: Desculpa, é um irmão que só entende de futebol e de irmã...
- Proposta: **Desculpa, o meu irmão só entende de futebol e da irmã...**
- Layout: 1>1 cx; 2 lin; 423 | Desculpa, o meu irmão só entende de futebol / e da irmã...
- Motivo: "É um irmão que só entende de..." é decalque de 兄なもので. A norma da rota é "o meu irmão" em 3ª pessoa; 妹 é a própria Sena (EN "soccer and me"), então "da irmã".

**L3-853** · LEVE · `_GSEN_0017T`@40 · narração (Kyousuke)

- JP: 相変わらず横目で真壁くんを牽制してるのは気になるが……ま、さっきよりはマシになっただろう。
- EN: Although I'm still uneasy how he's still staring daggers at Makabe, well... he's doing better than before.
- Atual: O olho de canto em cima do Makabe-kun continua me preocupando, mas... bom, tá melhor que antes.
- Proposta: **Ele continua vigiando o Makabe-kun de canto de olho, e isso me preocupa, mas... bom, tá melhor que antes.**
- Layout: 1>1 cx; 3 lin; 407 | Ele continua vigiando o Makabe-kun de canto / de olho, e isso me preocupa, mas... / bom, tá melhor que antes.
- Motivo: "O olho de canto em cima do Makabe-kun" não é construção do PT. 横目で牽制してる = vigiar de canto de olho, para intimidar; "de canto de olho" já é usado em `MGIM_0000`@361 (Disco 1).

**L3-854** · LEVE · `_GSEN_0017T`@88 · 赤城

- JP: 瀬菜ちゃんが作ったものは、資料や設定すら可愛いなあ……
- EN: Akagi「All these stuff that Sena-chan made, the materials and settings are super cute...」
- Atual: Até os documentos e as configurações que a Sena-chan faz são fofos...
- Proposta: **Até os documentos e a ambientação que a Sena-chan faz são fofos...**
- Layout: 1>1 cx; 2 lin; 342 | Até os documentos e a ambientação / que a Sena-chan faz são fofos...
- Motivo: 設定 aqui é o material de ambientação do jogo (mundo e personagens). "Configurações" se lê como ajustes de programa.

### `_GSEN_0018A`

**L3-855** · MÉDIA · `_GSEN_0018A`@148 · 瀬菜

- JP: この趣味ごと、あたしのことを見てくれてるっていうか……
- EN: Sena「You're even fine with me carrying on with my interests...」
- Atual: Que você me vê com gosto e tudo, sabe...
- Proposta: **Que você me vê com esse gosto e tudo, sabe...**
- Layout: 1>1 cx; 1 lin; 437
- Motivo: この趣味ごと = com o hobby incluído. "Me vê com gosto" em PT se lê como "me vê com prazer", outro sentido. Par com L3-856.

**L3-856** · MÉDIA · `_GSEN_0018A`@289 · 瀬菜

- JP: この趣味ごと、あたしのことを見てくれてるっていうか……
- EN: Sena「You're even fine with me carrying on with my interests...」
- Atual: Que você me vê com gosto e tudo, sabe...
- Proposta: **Que você me vê com esse gosto e tudo, sabe...**
- Layout: 1>1 cx; 1 lin; 437
- Motivo: É a fala da @148, relembrada pelo Kyousuke; os dois textos têm de ser iguais. Par com L3-855.

**L3-857** · LEVE · `_GSEN_0018A`@199 · narração (Kyousuke)

- JP: ……おいおい。 すっかり妹モードだな。
- EN: ...Hey now, you've completely entered little sister mode.
- Atual: ......Ei, ei. Virou modo irmãzinha de vez.
- Proposta: **......Ei, ei. Entrou de vez no modo irmãzinha.**
- Layout: 1>1 cx; 1 lin; 387
- Motivo: "Virou modo irmãzinha" é truncado em PT. A rota já usa "entrou de vez no modo" em `_GSEN_0003A`@63 (EN "completely entered little sister mode").

**L3-858** · MÉDIA · `_GSEN_0018A`@214 · 京介

- JP: う、うるせえよ！　これ食ったら作業に戻るぞ？
- EN: Kyousuke「S-Shut up! We're getting back to work after this, alright?」
- Atual: C-cala a boca! Depois de comer isso, volta pro trabalho, tá?
- Proposta: **C-cala a boca! Depois de comer isso, a gente volta pro trabalho, tá?**
- Layout: 1>1 cx; 2 lin; 467 | C-cala a boca! Depois de comer isso, a gente volta / pro trabalho, tá?
- Motivo: Erro de sujeito: 戻るぞ inclui o Kyousuke, que ficou para ajudar (@156 a @159; EN "We're getting back to work"). O PT vigente manda só ela voltar.

**L3-859** · MÉDIA · `_GSEN_0018A`@266 · 京介

- JP: ま、それはそれとして、俺にできることもやっとかねーとな
- EN: Kyousuke「Well, putting that aside, I've done all I can.」
- ES: 「Bueno, dejando eso de lado, he hecho todo lo que puedo.」
- Atual: Bom, tanto faz. Tenho que fazer a minha parte também.
- Proposta: **Bom, deixando isso de lado, tenho que fazer a minha parte também.**
- Layout: 1>1 cx; 2 lin; 414 | Bom, deixando isso de lado, tenho que fazer / a minha parte também.
- Motivo: それはそれとして = deixando isso de lado (EN "putting that aside"). "Tanto faz" é indiferença, e ele acabou de admitir que ficou abalado (@265).

**L3-860** · MÉDIA · `_GSEN_0018A`@269 · narração (Kyousuke)

- JP: 俺は自分のできることで、あいつを陰ながらサポートするぜ。
- EN: All I can do now is provide support for what she does.
- Atual: Vou dar apoio a ela por trás, com o que eu puder fazer.
- Proposta: **Vou dar apoio a ela nos bastidores, com o que eu puder fazer.**
- Layout: 1>1 cx; 2 lin; 444 | Vou dar apoio a ela nos bastidores, com o que eu / puder fazer.
- Motivo: 陰ながら = sem aparecer, nos bastidores. "Dar apoio a ela por trás" não diz isso e abre uma leitura física que o JP não tem.

### `_GSEN_0019A`

**L3-861** · MÉDIA · `_GSEN_0019A`@43 · narração (Kyousuke)

- JP: そう、なんとか当日までに完成したのだ！ いやあなんとか間に合うもんだな。 俺らは虫の息だったけど。
- EN: That's right, we finished the day of the cultural festival! Or I should say, we somehow made it in time. Despite being at death's door, though.
- Atual: Isso mesmo: deu um jeito de ficar pronto até o dia! Nossa, no fim deu tempo. Nós estávamos por um fio, mas.
- Proposta: **Isso mesmo: demos um jeito de terminar até o dia! Nossa, no fim deu tempo. Se bem que nós estávamos por um fio.**
- Layout: 1>1 cx; 3 lin; 480 | Isso mesmo: demos um jeito de terminar até o dia! / Nossa, no fim deu tempo. Se bem que nós estávamos / por um fio.
- Motivo: O PT vigente fecha com ", mas." solto (mesmo achado de L3-102, L3-133 e L3-214, aprovadas); "Se bem que" já traduz esse けど final no Disco 1 (`BKIR_0058A`@72). Em "deu um jeito de ficar pronto", quem dá o jeito parece ser o jogo.

### `_GSEN_0020T`

**L3-862** · LEVE · `_GSEN_0020T`@97 · 京介

- JP: ひどい事言うなあ。そうだけど
- EN: Kyousuke「That's pretty rude. You're not wrong though.」
- ES: 「Eso es bastante grosero. Aunque no te equivocas.」
- Atual: Que coisa feia de se dizer. É verdade, mas.
- Proposta: **Que coisa feia de se dizer. Se bem que é verdade.**
- Layout: 1>1 cx; 1 lin; 458
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento. Mesmo critério de L3-861.

**L3-863** · LEVE · `_GSEN_0020T`@145 · narração (Kyousuke)

- JP: 俺がたいした返事もしないうちに、瀬菜は逃げるように部室から去って行った。
- EN: Before I finished replying, Sena ran out of the club room as if trying to escape from something.
- Atual: Antes que eu respondesse qualquer coisa, a Sena saiu da sala do clube quase fugindo.
- Proposta: **Antes que eu conseguisse responder direito, a Sena saiu da sala do clube quase fugindo.**
- Layout: 1>1 cx; 2 lin; 458 | Antes que eu conseguisse responder direito, a Sena / saiu da sala do clube quase fugindo.
- Motivo: たいした返事 = resposta que preste. Ele respondeu na @142 ("C-certo."), e "antes que eu respondesse qualquer coisa" contradiz isso.

### `_GSEN_0021G`

**L3-864** · LEVE · `_GSEN_0021G`@20 · 京介

- JP: お、おう
- EN: Kyousuke「Y-Yeah?」
- ES: 「S-Sí?」
- Atual: C-certo.
- Proposta: **A-ah, oi.**
- Layout: 1>1 cx; 1 lin; 93
- Motivo: Ela só chamou o nome dele (@19). "C-certo." aceita um pedido que não houve. "A-ah, oi." já traduz お、おう como resposta a chamado em `_DSAO_0000A`@59.

**L3-865** · LEVE · `_GSEN_0021G`@26 · 瀬菜

- JP: 一緒にゲーム作るの、すごく楽しかったです。池袋にお勉強に行ったり、居残りしてたら差し入れ持ってきてくれたり……
- EN: Sena「I had a lot of fun making a game together with you. Not only that but visiting Ikebukuro for research, and your snacks when pulling overtime...」
- Atual: Fazer o jogo junto foi muito divertido. Ir estudar em Ikebukuro, você trazer lanche quando eu ficava até tarde...
- Proposta: **Fazer o jogo com você foi muito divertido. Ir estudar em Ikebukuro, você trazer lanche quando eu ficava até tarde...**
- Layout: 1>1 cx; 3 lin; 475 | Fazer o jogo com você foi muito divertido. / Ir estudar em Ikebukuro, você trazer lanche quando / eu ficava até tarde...
- Motivo: "Fazer o jogo junto" não diz com quem (EN "together with you"); a frase seguinte já usa "você". Mesmo caso de L3-515, aprovada.

**L3-866** · LEVE · `_GSEN_0021G`@27 · 京介

- JP: 俺は……たいしたことはしてねーよ。頑張ったのはおまえだろ？
- EN: Kyousuke「I... haven't done anything special. You're the one who really gave it your all.」
- Atual: Eu... não fiz nada demais. Quem se esforçou foi você, né?
- Proposta: **Eu... não fiz nada de mais. Quem se esforçou foi você, né?**
- Layout: 1>1 cx; 2 lin; 443 | Eu... não fiz nada de mais. Quem se esforçou foi / você, né?
- Motivo: Grafia: no sentido de "nada de extraordinário", a forma é "nada de mais". Mesmo critério de L3-453, aprovada.

### `_GSEN_0022A`

**L3-867** · MÉDIA · `_GSEN_0022A`@29 · narração (Sena)

- JP: あーもーすっごい興奮してる。 これはなに？ 今朝ギリギリまで作業しててほとんど寝てないせい？
- EN: Ahh geez, I'm way too excited. What is this? Is it because I was working overtime and didn't get much sleep?
- Atual: Aaah, poxa, eu tô muito agitada. O que é isso? É porque trabalhei até quase de manhã e quase não dormi?
- Proposta: **Aaah, poxa, eu tô muito agitada. O que é isso? É porque trabalhei até a última hora hoje de manhã e quase não dormi?**
- Layout: 1>1 cx; 3 lin; 456 | Aaah, poxa, eu tô muito agitada. O que é isso? / É porque trabalhei até a última hora hoje de manhã / e quase não dormi?
- Motivo: 今朝ギリギリまで = hoje de manhã, até o último momento antes do festival. "Até quase de manhã" diz que ela parou antes de amanhecer.
