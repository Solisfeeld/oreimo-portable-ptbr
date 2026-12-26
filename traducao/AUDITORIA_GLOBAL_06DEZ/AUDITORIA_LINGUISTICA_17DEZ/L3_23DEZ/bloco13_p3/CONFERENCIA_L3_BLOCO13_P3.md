# L3, bloco 13, parte 3: rota Kanako (`_KIFK_0033T` a `_KIFK_0039E`) — 24/12/2026

**Estado: 33 unidades (L3-1010 a L3-1042) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (item `L3_B13_P3`, `--sem-obj`; 0 recusadas): as 27 propostas da leitura, sem ajuste, e 6 acréscimos de consistência. OBJ em memória pendente na etapa local.** **BLOCO 13 ENCERRADO NO FONTE** (19 + 22 + 33 = 74 unidades); rota Kanako concluída no L3 (bloco 12: 56 + bloco 13: 74 = 130 unidades).

* Cobertura: 335 falas L3 (MAPA_L3) + 8 títulos + 5 avisos = 348 registros. Cenas: 0033T 68, 0034A 50, 0035A 23, 0036A 26, 0037A 29, 0038B 19, 0038E 44, 0039E 76. O `COBERTURA_L3_BLOCO13_P3.tsv` tem 355 linhas: os 348 registros e mais 7 T-5 excluídas. Bate com o pedido.
* **Alcance real da leitura:** das 335 falas, 69 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 266 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das T-5 também não foi exibido.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 0, mas os arquivos `traducao/disco2/revisao_humana/` destas cenas listam 71 unidades (20 + 13 + 8 + 0 + 0 + 1 + 15 + 14): 1 título (`_KIFK_0035A`@1), 1 T-5 (`_KIFK_0035A`@60) e 69 falas L3. Nenhuma recebeu proposta.
* T-5, intocadas (7): `_KIFK_0033T` @58, @67; `_KIFK_0034A` @22, @28, @49; `_KIFK_0035A` @50, @60.
* Separadas por critério desta leitura, sem proposta (13), falas curtas de reação vizinhas do `revisao_humana/`: `_KIFK_0033T` @84, @134; `_KIFK_0034A` @104, @116; `_KIFK_0035A` @53, @56, @69, @78; `_KIFK_0038E` @15, @24, @27, @34, @52.
* Propostas da leitura: 27 (0 graves, 15 médias, 12 leves): 0033T 5, 0034A 6, 0035A 1, 0036A 2, 0037A 4, 0038B 0, 0038E 3, 0039E 6. `ST: rev1` preservado.
* Pontuação: reticências, travessões, aspas e sinal final comparados por script; nenhuma proposta muda a pontuação.
* Títulos: os 8 são iguais no `envpsp.tsv` (`_KIFK_0033T` 5905; `_KIFK_0034A` 5909; `_KIFK_0035A` 5913; `_KIFK_0036A` 5917; `_KIFK_0037A` 5921; `_KIFK_0038B` 5925, pela sequência (o mesmo título aparece em outros 12 tokens); `_KIFK_0038E` 5929; `_KIFK_0039E` 5933). O de `_KIFK_0035A` está no `revisao_humana/` e foi só comparado por script. O de `_KIFK_0037A` tem erro de português (ver a fila humana).
* Avisos de interface (5): `_KIFK_0038B` @117, @119; `_KIFK_0039E` @159, @161, @165. Os nomes citados entre aspas batem com o `envpsp.tsv` (tokens 4474, 4478 e 6191). Sem erro objetivo; intocados.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 475). O medidor reproduziu 22 dos 22 valores registrados na parte 2.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

* **Título de `_KIFK_0037A`@1, token 5921 do `envpsp.tsv`:** "Até o dia em que nos vermos de novo" tem erro de conjugação. Depois de "em que", o verbo "ver" pede o futuro do subjuntivo: "nos **virmos**" (como em `CKUR_0105T`@214, "Se nos virmos"). Se for corrigido, mudar a cena e o token juntos. Nada foi alterado.

## Pontos decididos na aprovação

* **L3-1010 a L3-1036:** as 27 aprovadas integralmente, como propostas.
* **L3-1021 + L3-1026 ("Aniki"):** aprovadas (`GLOSSARIO.md` §1b; "mano" é do Rock). A `NT:` antiga das duas fica como histórico, e a marca nova registra a decisão. `_KIFK_0029A`@239, o mesmo caso, entrou como L3-1039.
* **L3-1024 + L3-1025:** a mesma construção, dita por um e devolvida pelo outro; aprovadas juntas.
* **L3-1029:** aprovada, com わたしの lido como inversão. **L3-1030:** aprovada; cita a L3-1002, já aplicada.
* **L3-1036:** aprovada, com o sujeito oculto, como no JP.
* **L3-1017:** aprovada, com a justificativa corrigida: a fala não tem ES; só o EN mantém a gagueira.
* **闇天使:** vale o termo do `GLOSSARIO.md`, "anjo das trevas", já usado em `_FAYA_0020B`@29 e `_KIFK_0038B`@43. As 5 falas com "anjo sombrio" entraram como L3-1037, L3-1038 e L3-1040 a L3-1042. O apelido 殺戮の闇天使 segue `_FAYA_0020B`@29 ("... da Matança"). O `GLOSSARIO.md` não mudou.
* **Título de `_KIFK_0037A`@1 (token 5921):** registrado na Issue #2; cena e `envpsp.tsv` intocados.
* **Separadas para revisão humana (13) e as 71 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B13`.

## Lidos e mantidos de propósito

* `_KIFK_0033T`@35: "maluca doida" para イカレ電波, conforme a `NT:`; o JP também junta dois termos.
* `_KIFK_0034A`@145: "Os derrotados" é máxima genérica; o ES usa o feminino.
* `_KIFK_0036A`@65: "Aquilo eu já nem ligo mais" é regência coloquial, no registro da Kanako.
* `_KIFK_0037A`@27: "Por isso que siscon é assim", mesma solução de `BKIR_0031A`@70 para これだから.
* `_KIFK_0038B`@37: "acho?" para かな？, como em `_EMAN_0018T`@116.
* `_KIFK_0038E`@55 e @61: batem com `_KIFK_0032A`@115 e @117, que citam.
* `_KIFK_0039E`@46: "Bem-vinda!" para おかえり, forma do projeto.

## Propostas

### `_KIFK_0033T`

**L3-1010** · LEVE · `_KIFK_0033T`@37 · 黒猫

- JP: ……な、なんですって？
- EN: Kuroneko「...W-What did you say?」
- ES: 「...Q-Qué dijiste?」
- Atual: ......O que você disse?
- Proposta: **......O q-quê?**
- Layout: 1>1 cx; 1 lin; 131
- Motivo: O JP gagueja (な、なんですって), e EN e ES mantêm ("W-What", "Q-Qué"). O PT vigente perdeu a hesitação. A mesma fala já é "......O q-quê?" em `_BKIR_0032A`@231.

**L3-1011** · LEVE · `_KIFK_0033T`@90 · 加奈子

- JP: そんなこったろーと思った。何度も騙されてたまっかよ
- EN: Kanako「Thought so. After being deceived so many times, I've expected this.」
- Atual: Eu já imaginava. Não vou cair tantas vezes.
- Proposta: **Eu já imaginava. Não vou ficar caindo nessa toda vez.**
- Layout: 1>1 cx; 2 lin; 406 | Eu já imaginava. Não vou ficar caindo nessa / toda vez.
- Motivo: "Não vou cair tantas vezes" é decalque de 何度も e não diz em que ela cairia. O sentido é que ela não se deixa enganar de novo e de novo.

**L3-1012** · MÉDIA · `_KIFK_0033T`@106 · narração (Kanako)

- JP: やってやる！
- EN: Let's roll!
- ES: Vamos allá!
- Atual: Vou nessa!
- Proposta: **Vou com tudo!**
- Layout: 1>1 cx; 1 lin; 132
- Motivo: やってやる é a decisão de encarar a briga (EN "Let's roll!"). "Vou nessa!" em PT-BR se lê primeiro como despedida ("estou indo embora"), o contrário da cena. "Vou com tudo" já traduz やってやるぜ em `FAYA_0042A`@210.

**L3-1013** · LEVE · `_KIFK_0033T`@123 · 黒猫

- JP: そんなことを？　あの女が？
- EN: Kuroneko「She said that? That girl?」
- ES: 「Ella dijo eso? Esa chica?」
- Atual: Isso? Aquela mulher?
- Proposta: **Ela disse isso? Aquela mulher?**
- Layout: 1>1 cx; 1 lin; 287
- Motivo: "Isso? Aquela mulher?" fica sem verbo, e não se entende que a dúvida é sobre a Kirino ter dito aquilo (EN "She said that?", ES "Ella dijo eso?").

**L3-1014** · MÉDIA · `_KIFK_0033T`@159 · 加奈子

- JP: おう、最高のダチだと思ってんよ
- EN: Kanako「Yeah, I think I'm her best pal.」
- ES: 「Sí, creo que soy su mejor amiga.」
- Atual: Sou. A melhor amiga, eu acho.
- Proposta: **Sou. Pra mim, ela é a melhor amiga que existe.**
- Layout: 1>1 cx; 1 lin; 432
- Motivo: と思ってんよ afirma o que a Kanako sente. "A melhor amiga, eu acho" vira dúvida e ainda deixa incerto quem é a melhor amiga de quem.

### `_KIFK_0034A`

**L3-1015** · LEVE · `_KIFK_0034A`@35 · 黒猫

- JP: 自分さえよければ、それでいいと？
- EN: Kuroneko「As long as you get what you want, then everything else doesn't matter?」
- Atual: Então, desde que esteja bom pra você, tanto faz?
- Proposta: **Então, desde que esteja bom para você, tanto faz?**
- Layout: 1>1 cx; 1 lin; 465
- Motivo: Kuroneko fala em registro formal: "para" em vez de "pra" (nas falas dela fora do `revisao_humana/`, 126 usam "para" e 22 usam "pra").

**L3-1016** · MÉDIA · `_KIFK_0034A`@50 · 加奈子

- JP: ウソ吐きどもが何言ったって、説得力なんかねーんだよ！！
- EN: Kanako「No matter what you people say, liars' words holds no weight at all!」
- Atual: Mentirosas falando, não convence ninguém!!
- Proposta: **Vindo de mentirosas, nada do que vocês falam convence!!**
- Layout: 1>1 cx; 2 lin; 380 | Vindo de mentirosas, nada do que vocês / falam convence!!
- Motivo: Concordância: "Mentirosas falando, não convence". Também se perdeu o 何言ったって ("não importa o que digam").

**L3-1017** · LEVE · `_KIFK_0034A`@86 · あやせ

- JP: ……ふ、ふん。何のことです？　分かりませんね
- EN: Ayase「...H-Hmph. What are you talking about? I don't understand you at all.」
- Atual: ......Hmph. Do que está falando? Não sei.
- Proposta: **......H-hmph. Do que está falando? Não faço ideia.**
- Layout: 1>1 cx; 1 lin; 459
- Motivo: O JP gagueja (ふ、ふん), e o EN mantém; a fala não tem ES. É sinal de que a Ayase foi atingida; "H-hmph" já é dela em `FAYA_0000A`@98. "Não sei", depois de "Do que está falando?", não responde a nada; 分かりませんね é fingir que não entende.

**L3-1018** · LEVE · `_KIFK_0034A`@159 · あやせ

- JP: またまた。少しは分かってきたんですよ、あなたのこと
- EN: Ayase「Don't be like that. I'm slowly starting to understand all about you.」
- Atual: Ora, ora. Eu já entendo um pouquinho você.
- Proposta: **Ora, ora. Já comecei a entender você um pouquinho.**
- Layout: 1>1 cx; 2 lin; 343 | Ora, ora. Já comecei a entender você / um pouquinho.
- Motivo: 分かってきた marca processo (EN "I'm slowly starting to understand"). "Eu já entendo um pouquinho você" perde isso e tem a ordem travada.

**L3-1019** · LEVE · `_KIFK_0034A`@161 · 黒猫

- JP: ふん、馴れ馴れしくしないで頂戴
- EN: Kuroneko「Hmph, please don't get too overly familiar with me.」
- ES: 「Hmph, por favor no te tomes demasiadas confianzas conmigo.」
- Atual: Hmph, não seja tão íntima.
- Proposta: **Hmph, não me venha com intimidades.**
- Layout: 1>1 cx; 1 lin; 365
- Motivo: 馴れ馴れしくする = tomar liberdades (ES "no te tomes demasiadas confianzas"). "Não seja tão íntima" é decalque.

**L3-1020** · LEVE · `_KIFK_0034A`@163 · narração (Kanako)

- JP: 黒い女は、赤い瞳であたしを真っ直ぐに見据えた。
- EN: The black girl's red-eyed gaze pierced directly into me.
- Atual: A mulher de preto me olhou bem nos olhos com os seus olhos vermelhos.
- Proposta: **A mulher de preto me encarou de frente com os seus olhos vermelhos.**
- Layout: 1>1 cx; 2 lin; 356 | A mulher de preto me encarou de frente / com os seus olhos vermelhos.
- Motivo: O PT vigente repete "olhou... olhos... olhos". 真っ直ぐに見据えた = encarar de frente.

### `_KIFK_0035A`

**L3-1021** · MÉDIA · `_KIFK_0035A`@87 · 桐乃

- JP: がんばって、兄貴
- EN: Kirino「Good luck, Aniki.」
- ES: 「Buena suerte, Aniki.」
- Atual: Força, mano.
- Proposta: **Força, Aniki.**
- Layout: 1>1 cx; 1 lin; 126
- Motivo: Kirino chamando o irmão. O `GLOSSARIO.md` (§1b) fixa "Aniki" para 兄貴 como tratamento dela, e "mano" é do Rock; EN e ES também usam "Aniki". Mesmo critério do grupo da Sena (L3-885 a L3-892, aprovadas). Só muda o vocativo. Par com `_KIFK_0037A`@70.

### `_KIFK_0036A`

**L3-1022** · MÉDIA · `_KIFK_0036A`@30 · 加奈子

- JP: いや～、師匠のおかげっすよ～、うへへへ
- EN: Kanako「Nah~, it's all thanks to you, Master~ hehehe.」
- ES: 「Nah~, todo gracias a ti, Maestra~ jejeje.」
- Atual: Que nada~, é graças à mestra~, uhehehe.
- Proposta: **Que nada~, é graças a você, mestra~, uhehehe.**
- Layout: 1>1 cx; 1 lin; 439
- Motivo: A Kanako responde à própria Manami (EN "thanks to you, Master", ES "gracias a ti, Maestra"). Vocativo e 2ª pessoa, como em L3-1001, aprovada.

**L3-1023** · MÉDIA · `_KIFK_0036A`@63 · 京介

- JP: おう、マジマジ。おまえに、初めて会ったときのことを謝るってさ
- EN: Kyousuke「Yeah, really. He'll apologize for what happened when you first met him.」
- Atual: Sério, sério. Ele disse que vai te pedir desculpas pelo primeiro encontro.
- Proposta: **Sério, sério. Ele disse que vai te pedir desculpas por aquilo de quando te conheceu.**
- Layout: 1>1 cx; 2 lin; 442 | Sério, sério. Ele disse que vai te pedir desculpas / por aquilo de quando te conheceu.
- Motivo: "Pelo primeiro encontro" se lê em PT como encontro amoroso. 初めて会ったとき é a vez em que o pai conheceu a Kanako; o projeto usa "quando a gente se conheceu" (`KIFK_0003E`@384).

### `_KIFK_0037A`

**L3-1024** · MÉDIA · `_KIFK_0037A`@40 · 桐乃

- JP: あんたの妹で、よかった
- EN: Kirino「I'm glad to be your younger sister.」
- ES: 「Me alegra ser tu hermana menor.」
- Atual: foi bom ser a sua irmã.
- Proposta: **fico feliz de ser a sua irmã.**
- Layout: 1>1 cx; 1 lin; 253
- Motivo: よかった é o que ela sente agora (EN "I'm glad to be"). Na despedida, "foi bom ser a sua irmã" soa como se o laço tivesse acabado. Continua o "Sabe," da `@38`.

**L3-1025** · MÉDIA · `_KIFK_0037A`@57 · 京介

- JP: おまえの兄貴でよかった
- EN: Kyousuke「I'm glad I'm your older brother.」
- ES: 「Me alegra ser tu hermano mayor.」
- Atual: Foi bom ser o seu irmão.
- Proposta: **Fico feliz de ser o seu irmão.**
- Layout: 1>1 cx; 1 lin; 271
- Motivo: Resposta à `@40`, com a mesma construção em JP: os dois textos têm de casar.

**L3-1026** · MÉDIA · `_KIFK_0037A`@70 · 桐乃

- JP: 行ってくるね。兄貴
- EN: Kirino「I'll be heading off now, Aniki.」
- ES: 「Ya me voy, Aniki.」
- Atual: Tô indo. Mano.
- Proposta: **Tô indo. Aniki.**
- Layout: 1>1 cx; 1 lin; 147
- Motivo: Mesmo caso da `_KIFK_0035A`@87. "Aniki" já é a forma dela em `_AKYO_0000A`@295 ("Valeu, Aniki."). A pontuação fica.

**L3-1027** · LEVE · `_KIFK_0037A`@71 · 京介

- JP: おう、行って来い！
- EN: Kyousuke「Yeah, bon voyage!」
- ES: 「Sí, buen viaje!」
- Atual: Vai, vai!
- Proposta: **Isso, vai lá!**
- Layout: 1>1 cx; 1 lin; 116
- Motivo: 行って来い é o incentivo de quem fica (EN "bon voyage", ES "buen viaje"). "Vai, vai!" soa como enxotar. "Isso. Vai lá" já traduz おう…行ってこい em `DSAO_0058T`@282.

### `_KIFK_0038E`

**L3-1028** · MÉDIA · `_KIFK_0038E`@18 · 加奈子

- JP: 麻奈実さんのおかげです。ぜんぶ、ぜんぶ
- EN: Kanako「It's all thanks to you, Manami-san. Everything, everything...」
- Atual: É graças à Manami-san. Tudo, tudo.
- Proposta: **É graças a você, Manami-san. Tudo, tudo.**
- Layout: 1>1 cx; 1 lin; 389
- Motivo: A Kanako fala com a própria Manami, que responde na `@19`; a 3ª pessoa soa como se falasse dela a outra pessoa. Mesmo critério de L3-1001, aprovada.

**L3-1029** · MÉDIA · `_KIFK_0038E`@22 · 麻奈実

- JP: 一生の自慢……わたしの
- EN: Manami「You are my... life's worth of pride.」
- ES: 「Eres... el orgullo de toda mi vida.」
- Atual: O orgulho da minha vida... a minha
- Proposta: **Um orgulho pra vida toda... o meu**
- Layout: 1>1 cx; 1 lin; 327
- Motivo: Concordância: "o orgulho... a minha". わたしの retoma o orgulho, em ordem invertida, e não anuncia outro substantivo. A fala segue sem ponto final, como no JP.

**L3-1030** · MÉDIA · `_KIFK_0038E`@54 · 加奈子

- JP: お人好しじゃないって言ったじゃないか！　わたしにだって企んでることあるって……
- EN: Kanako「You said you weren't a softhearted person! You said you were plotting against me...」
- Atual: Você disse que não era boazinha! Que também tinha as suas tramas...
- Proposta: **Você disse que não era boazinha! Que até você andava tramando as suas coisas...**
- Layout: 1>1 cx; 2 lin; 436 | Você disse que não era boazinha! Que até você / andava tramando as suas coisas...
- Motivo: Cita `_KIFK_0032A`@106, já aplicada como "Até eu ando tramando as minhas coisas" (L3-1002). Com "tramas" a citação não é reconhecida, e "tramas" em PT são enredos ou tecidos.

### `_KIFK_0039E`

**L3-1031** · LEVE · `_KIFK_0039E`@16 · narração (Kanako)

- JP: 結婚式に、京介と姉さんの説得で、ずっと仲の悪かった両親が来てくれたこと。
- EN: Due to Kyousuke's and Nee-san's persuasions, my parents attended our wedding despite us being on bad terms.
- Atual: Que, graças ao Kyousuke e à minha irmã terem convencido os dois, os meus pais, com quem eu sempre me dei mal, vieram ao casamento.
- Proposta: **Que os meus pais, com quem eu sempre me dei mal, vieram ao casamento, convencidos pelo Kyousuke e pela minha irmã.**
- Layout: 1>1 cx; 3 lin; 470 | Que os meus pais, com quem eu sempre me dei mal, / vieram ao casamento, convencidos pelo Kyousuke / e pela minha irmã.
- Motivo: "Graças ao Kyousuke e à minha irmã terem convencido os dois, os meus pais" é sintaxe quebrada e só revela no fim quem são "os dois". A proposta traz os mesmos dados em ordem direta.

**L3-1032** · MÉDIA · `_KIFK_0039E`@20 · narração (Kanako)

- JP: 結婚してからも相変わらず料理が下手で、いまもたびたび麻奈実さんの手を煩わせていること。
- EN: Since we've gotten married, I've been bad at cooking like always. Even now I trouble Manami-san about it.
- Atual: Que, mesmo depois de casar, continuo ruim de cozinha e ainda dou trabalho à Manami-san de vez em quando.
- Proposta: **Que, mesmo depois de casar, continuo ruim de cozinha e até hoje vivo dando trabalho à Manami-san.**
- Layout: 1>1 cx; 3 lin; 392 | Que, mesmo depois de casar, continuo ruim / de cozinha e até hoje vivo dando trabalho / à Manami-san.
- Motivo: たびたび = com frequência; "de vez em quando" diz o contrário. "Até hoje" traz o いまも.

**L3-1033** · MÉDIA · `_KIFK_0039E`@39 · narração (Kanako)

- JP: 人気アイドルとして日本で活躍していたブリジットは、いまアイドルを卒業し、女優に転身。
- EN: The popular idol Bridget, who was very active in Japan, graduated from being an idol and is now an actress.
- Atual: Depois de fazer sucesso como idol popular no Japão, a Bridget se formou como idol e virou atriz.
- Proposta: **Depois de fazer sucesso como idol popular no Japão, a Bridget deixou de ser idol e virou atriz.**
- Layout: 1>1 cx; 2 lin; 475 | Depois de fazer sucesso como idol popular no Japão, / a Bridget deixou de ser idol e virou atriz.
- Motivo: アイドルを卒業 = encerrar a carreira de idol. "Se formou como idol" em PT quer dizer que ela concluiu a formação e virou idol.

**L3-1034** · LEVE · `_KIFK_0039E`@50 · 桐乃

- JP: おばちゃんって言わないでよ～。あたしまだ二十代なのに～
- EN: Kirino「Don't call me "Auntie"~. I'm still only in my 20s~」
- ES: 「No me llames 'Tía'~. Todavía tengo solo veintitantos~」
- Atual: Não me chama de titia~. Eu ainda tô nos vinte~.
- Proposta: **Não me chama de titia~. Eu ainda tô na casa dos vinte~.**
- Layout: 1>1 cx; 2 lin; 415 | Não me chama de titia~. Eu ainda tô na casa / dos vinte~.
- Motivo: 二十代 = a casa dos vinte. "Tô nos vinte" fica truncado e se lê como ter exatamente vinte anos.

**L3-1035** · LEVE · `_KIFK_0039E`@60 · ブリジット

- JP: うん
- EN: Bridget「Mhm.」
- ES: 「Mhm.」
- Atual: Hm.
- Proposta: **Uhum.**
- Layout: 1>1 cx; 1 lin; 76
- Motivo: うん aceita com simpatia as boas-vindas da `@59`. "Hm." em PT é dúvida ou desinteresse. "Uhum." é a forma mais usada no projeto para うん isolado.

**L3-1036** · MÉDIA · `_KIFK_0039E`@62 · 加奈子

- JP: この前来たばっかりじゃなかった？
- EN: Kanako「Didn't she come by just recently?」
- ES: 「No vino hace poco?」
- Atual: Você não veio aqui agora há pouco?
- Proposta: **Não veio aqui outro dia mesmo?**
- Layout: 1>1 cx; 1 lin; 310
- Motivo: この前 = há poucos dias, e a Kirino responde "Faz três dias" (`@63`). "Agora há pouco" são minutos. O sujeito fica oculto, como no JP: EN e ES usam "ela" e quem responde é a Kirino, então o "Você" vigente não tem base.

## Acréscimos de consistência (aprovados e aplicados junto)

Falas de cenas do L3 já lidas, fora das T-5, das reservadas e do `revisao_humana/`. O `COBERTURA_L3_BLOCO13_P3.tsv` registra a leitura e não mudou.

**L3-1037** · LEVE · `_KIFK_0014A`@68 · 黒猫

- JP: ……殺戮の《闇天使：ダークエンジェル》『タナトス』と呼んであげて頂戴
- EN: Kuroneko「...She's now known as the Dark Angel of Massacre, "Thanatos".」
- Atual: ......Chame-a de "Thanatos", o anjo sombrio da carnificina.
- Proposta: **......Chame-a de "Thanatos", o anjo das trevas da matança.**
- Layout: 1>1 cx; 2 lin; 418 | ......Chame-a de "Thanatos", o anjo das trevas / da matança.
- Motivo: Consistência de 闇天使: o `GLOSSARIO.md` traz "anjo das trevas", já usado em `_FAYA_0020B`@29 e `_KIFK_0038B`@43. O apelido 殺戮の闇天使 fica igual ao de `_FAYA_0020B`@29 ("da Matança").

**L3-1038** · LEVE · `_KIFK_0014A`@96 · 黒猫

- JP: さぁ、《闇天使：ダークエンジェル》……私が許可するわ。リア充どもを八つ裂きにしてしまいなさい
- EN: Kuroneko「Well then, "Dark Angel..." I grant you permission. Tear the normals apart completely, limb from limb.」
- Atual: Vamos, anjo sombrio... eu permito. Despedace todos esses de vida resolvida.
- Proposta: **Vamos, anjo das trevas... eu permito. Despedace todos esses de vida resolvida.**
- Layout: 1>1 cx; 2 lin; 387 | Vamos, anjo das trevas... eu permito. / Despedace todos esses de vida resolvida.
- Motivo: Consistência de 闇天使: o `GLOSSARIO.md` traz "anjo das trevas", já usado em `_FAYA_0020B`@29 e `_KIFK_0038B`@43. Só muda o termo; o resto é o texto da L3-961, já aplicada.

**L3-1039** · MÉDIA · `_KIFK_0029A`@239 · 桐乃

- JP: ――兄貴、また明日
- EN: Kirino「...See you tomorrow, Aniki.」
- ES: 「...Nos vemos mañana, Aniki.」
- Atual: —Até amanhã, mano.
- Proposta: **—Até amanhã, Aniki.**
- Layout: 1>1 cx; 1 lin; 201
- Motivo: Kirino chamando o irmão: "Aniki" pelo `GLOSSARIO.md` (§1b); "mano" é do Rock. Mesmo caso de L3-1021 e L3-1026.

**L3-1040** · LEVE · `_KIFK_0033T`@49 · 黒猫

- JP: ……いいわ。“《闇天使：ダークエンジェル》”……先鋒はあなたに譲りましょう
- EN: Kuroneko「...Very well. "Dark Angel"... I'll entrust you with the vanguard.」
- Atual: ......Muito bem. "Anjo sombrio"... deixo a vanguarda com você.
- Proposta: **......Muito bem. "Anjo das trevas"... deixo a vanguarda com você.**
- Layout: 1>1 cx; 2 lin; 323 | ......Muito bem. "Anjo das trevas"... / deixo a vanguarda com você.
- Motivo: Consistência de 闇天使: o `GLOSSARIO.md` traz "anjo das trevas", já usado em `_FAYA_0020B`@29 e `_KIFK_0038B`@43. Só muda o termo.

**L3-1041** · LEVE · `_KIFK_0033T`@52 · 加奈子

- JP: これから学校でも“《闇天使：ダークエンジェル》”って呼ぶかんな
- EN: Kanako「I'm calling you "Dark Angel" at school from now on.」
- ES: 「Te voy a llamar 'Ángel Oscuro' en la escuela de ahora en adelante.」
- Atual: A partir de agora, na escola, eu vou te chamar de "anjo sombrio".
- Proposta: **A partir de agora, na escola, eu vou te chamar de "anjo das trevas".**
- Layout: 1>1 cx; 2 lin; 427 | A partir de agora, na escola, eu vou te chamar / de "anjo das trevas".
- Motivo: Consistência de 闇天使: o `GLOSSARIO.md` traz "anjo das trevas", já usado em `_FAYA_0020B`@29 e `_KIFK_0038B`@43. Só muda o termo.

**L3-1042** · LEVE · `_KIFK_0034A`@80 · 黒猫

- JP: 痛いところを衝かれてしまったわね、“《闇天使：ダークエンジェル》”
- EN: Kuroneko「It seems we've been hit in a painful spot, "Dark Angel".」
- Atual: Ela tocou num ponto fraco, "anjo sombrio".
- Proposta: **Ela tocou num ponto fraco, "anjo das trevas".**
- Layout: 1>1 cx; 1 lin; 419
- Motivo: Consistência de 闇天使: o `GLOSSARIO.md` traz "anjo das trevas", já usado em `_FAYA_0020B`@29 e `_KIFK_0038B`@43. Só muda o termo.
