# L3, bloco 10, parte 3: rota Sena (`_GSEN_0013T` a `_GSEN_0016A`) — 23/12/2026

**Estado: 28 propostas (L3-821 a L3-848) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B10_P3`, `--sem-obj`; 0 recusadas). BLOCO 10 ENCERRADO NO FONTE (25 + 28 + 28 = 81 unidades). OBJ em memória pendente na etapa local.**

* Cobertura: 240 falas L3 + 4 títulos = 244 registros. Cenas: 0013T 63, 0014G 15, 0015A 55, 0016A 107. O `COBERTURA_L3_BLOCO10_P3.tsv` tem 277 linhas: os 244 registros e mais 33 linhas "EXCLUÍDA" (18 reservadas do MAPA_L3 e 18 T-5, com 3 nas duas listas).
* **Alcance real da leitura:** as 240 falas foram lidas contra JP, EN e ES (onde há). As 18 reservadas apareceram na extração das cenas, mas o texto delas não foi avaliado.
* Reservadas (MAPA_L3), intocadas (18): `_GSEN_0013T` @102, @124, @126, @127, @129; `_GSEN_0015A` @11; `_GSEN_0016A` @106, @108, @109, @110, @111, @112, @113, @114, @115, @118, @122, @123. São as mesmas 18 falas do `revisao_humana/`.
* T-5 (18), intocadas: `_GSEN_0015A` @45, @49, @60, @103, @169; `_GSEN_0016A` @17, @20, @37, @38, @55, @56, @57, @65, @68, @91, @112, @115, @123. Também reservadas: `_GSEN_0016A` @112, @115, @123.
* Separadas por critério desta leitura, sem proposta (26): `_GSEN_0013T` @28, @34, @73, @82, @84, @88, @91, @93, @95, @101, @105, @107; `_GSEN_0014G` @36, @38, @39, @40, @54, @67; `_GSEN_0015A` @84, @102; `_GSEN_0016A` @46, @73, @107, @116, @117, @132.
* Propostas: 28 (0 graves, 14 médias, 14 leves): 0013T 8, 0014G 0, 0015A 4, 0016A 16. `ST: rev1` preservado.
* Pontuação: só a L3-842 muda o sinal final (entra o ponto que faltava; sai o ", mas"). Reticências iniciais e travessões iguais aos vigentes em todas.
* Títulos: os 4 são iguais no `envpsp.tsv` (tokens 5989, 5993, 5997, 6001); nenhuma proposta. O `_GSEN_0014G`@1 está no `revisao_humana/`: só foi comparado, sem avaliação do texto.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Não há avisos de interface nestas cenas.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 480). O medidor reproduziu 28 dos 28 valores registrados na parte 2 do bloco 10.
* Na rodada de leitura, simulação em cópia temporária, fora do repositório: o aplicador oficial (`--sem-obj`) aceitou as 28, com 0 recusadas; com elas aplicadas, `teste_pontuacao_travessao_reticencias.py`, `teste_area_segura_caixas.py`, `teste_quebra.py` e `verificar.py --disco 2` passaram. Os 6 testes da nuvem foram rodados na aplicação, antes do commit.

## Decididas em conjunto e aprovadas

* **"Mano" → "Onii-chan": L3-833, L3-834, L3-835, L3-840, L3-843 e L3-845.** São as 6 falas de `_GSEN_0016A` em que a Sena chama o irmão de "mano". O texto atual não é descuido: a `NT:` delas registra uma alteração editorial da importação A6 ("F13 M2, troca condicionada"). A troca aprovada segue o `GLOSSARIO.md` (§4) e a norma da parte 1, posterior.
* Com a aplicação, a Sena ainda diz "mano" em `_GSEN_0012A`@114 (T-5), `_GSEN_0017T`@17 e `_GSEN_0025A`@211, @214, @221, @222, @224, @238, @260 e @282, fora deste recorte.
* O Akagi chama a si mesmo de "maninho" em `_GSEN_0016A`@46 e @118 (separada e reservada), `_GSEN_0024A`@201 e `_GSEN_0025A`@192. Só registrado.

## Separadas com possível correção (decisão humana)

Intocadas nesta aplicação; ficam para a auditoria do `revisao_humana/` do bloco 10 (`RH_B10`).

* `_GSEN_0013T`@84: "uma garota da minha idade" é decalque de 年頃の女の子.
* `_GSEN_0014G`@39: "Se for comigo, tô dentro... de novo." não corresponde a 俺で良ければ、また……な.
* `_GSEN_0016A`@116: リアル志向 é gosto por realismo; "é realista" se lê como pessoa prática.

## Lidos e mantidos de propósito

* `_GSEN_0013T`@58: mistura "o senpai" e "você", mas o texto é o da L21i, aprovada em 22/12.
* `_GSEN_0013T`@141: "a preocupação do Akagi deve diminuir" não traz o ひとつ ("uma a menos"), mas o sentido não muda.
* `_GSEN_0014G`@54: começa em minúscula porque continua a narração da @52.
* `_GSEN_0015A`@111: "E daí?" para それで？; aqui a frieza cabe (o título da cena é "Kyousuke indiferente"), ao contrário da L3-188.
* `_GSEN_0016A`@70: "devem formar uma boa dupla" para かもしれん, um pouco mais firme que o JP.
* `_GSEN_0016A`@129: "a imaginação aumentou" para 妄想が増している, claro pelo contexto.
* `_GSEN_0016A`@130: "O meu irmão" em 3ª pessoa, dito à Kuroneko, como na norma.

## Propostas

### `_GSEN_0013T`

**L3-821** · LEVE · `_GSEN_0013T`@30 · 瀬菜

- JP: それに比べて先輩は、お姉さん方に囲まれてたのにぐったりしてますね？
- EN: Sena「And besides, compared to me, you seem pretty exhausted from being surrounded by those older girls.」
- Atual: Já o senpai, cercado das moças, tá todo acabado, hein?
- Proposta: **Já o senpai, mesmo cercado de moças, tá todo acabado, hein?**
- Layout: 1>1 cx; 2 lin; 386 | Já o senpai, mesmo cercado de moças, tá / todo acabado, hein?
- Motivo: 囲まれてたのに = "mesmo tendo ficado cercado". Sem o "mesmo", a fala dá as moças como causa do cansaço, e a réplica dele na @31 ("É basicamente por isso que eu tô acabado...") perde a graça.

**L3-822** · LEVE · `_GSEN_0013T`@63 · 京介

- JP: ……それも腐女子が発覚するまでの、短い期間のキャラだったな……
- EN: Kyousuke「...That was before you awakened as a fujoshi, what a short-lived character that was...」
- Atual: ......Esse personagem também durou pouco, até descobrirem que você é fujoshi...
- Proposta: **......E mesmo esse personagem durou pouco, até descobrirem que você é fujoshi...**
- Layout: 1>1 cx; 2 lin; 415 | ......E mesmo esse personagem durou pouco, / até descobrirem que você é fujoshi...
- Motivo: それも = "mesmo esse". "Também durou pouco" dá a entender que houve outro personagem de vida curta.

**L3-823** · LEVE · `_GSEN_0013T`@66 · 京介

- JP: まあしかし……今日はおまえが世の男達をどういう目で見ているのか、身を持って理解したぜ……
- EN: Kyousuke「But you know, I've thoroughly experienced and understood the perspective of how you view guys today.」
- Atual: Bom, mas... hoje eu entendi na pele como você vê os homens do mundo...
- Proposta: **Bom, mas... hoje eu senti na pele como você vê os homens do mundo...**
- Layout: 1>1 cx; 2 lin; 439 | Bom, mas... hoje eu senti na pele como você vê / os homens do mundo...
- Motivo: A expressão em PT é "sentir na pele", já usada para 身をもって em `CKUR_0180A`@15 (Disco 1) e para ideia próxima em `_GSEN_0028A`@80. "Entendi na pele" mistura as duas construções.

**L3-824** · LEVE · `_GSEN_0013T`@86 · narração (Kyousuke)

- JP: よしこの際だ、赤城が気にしてたことも聞いておくか？
- EN: Okay, here's a good chance, maybe I should ask her about what's bothering Akagi?
- Atual: Bom, já que é assim, vou perguntar o que o Akagi queria saber?
- Proposta: **Bom, já que é assim, será que eu pergunto também o que o Akagi queria saber?**
- Layout: 1>1 cx; 2 lin; 458 | Bom, já que é assim, será que eu pergunto também / o que o Akagi queria saber?
- Motivo: O Kyousuke pensa alto (聞いておくか？). "Vou perguntar...?" junta afirmação e interrogação (mesmo caso de L3-204, aprovada). O "também" traz o も, que se perdeu.

**L3-825** · LEVE · `_GSEN_0013T`@110 · 瀬菜

- JP: ええ？　どうしてそんな！
- EN: Sena「Ehh? Why would you think that!?」
- ES: 「Ehh? Por qué pensarías eso!?」
- Atual: Hã? Por que isso!
- Proposta: **Hã? De onde você tirou isso!**
- Layout: 1>1 cx; 1 lin; 273
- Motivo: どうしてそんな！ reage ao que ele supôs na @107 (EN "Why would you think that!?"). "Por que isso!" fica truncado. Mesma solução de `_CKUR_0004A`@89; caso próximo de L3-137, aprovada. O "!" fica.

**L3-826** · MÉDIA · `_GSEN_0013T`@139 · narração (Kyousuke)

- JP: 女にちやほやされてうらやましい環境かと思ったけど、そもそも執事なんてお嬢さまの言いなりだもんな。
- EN: At first I was jealous of the thought of being ogled at by women, but these butlers have to do whatever they say.
- Atual: Achei que era um ambiente invejável, mimado por mulheres, mas, pensando bem, mordomo obedece à senhorita.
- Proposta: **Achei que era de dar inveja viver paparicado por mulheres, mas, pensando bem, mordomo faz tudo o que a senhorita manda.**
- Layout: 1>1 cx; 3 lin; 438 | Achei que era de dar inveja viver paparicado / por mulheres, mas, pensando bem, mordomo faz / tudo o que a senhorita manda.
- Motivo: Erro de referente: no PT vigente, quem é "mimado por mulheres" é o ambiente. E 言いなり = fazer tudo o que mandam (EN "do whatever they say"); "obedece à senhorita" enfraquece o contraste.

**L3-827** · MÉDIA · `_GSEN_0013T`@154 · 京介

- JP: じゃあ、また部室でな。あんまり暗くなんねーうちに帰れよ
- EN: Kyousuke「Well then, see you at the club room. Be sure to get home before dark.」
- Atual: Então, até a sala do clube. Volta pra casa antes de escurecer, tá?
- Proposta: **Então, a gente se vê na sala do clube. Volta pra casa antes de escurecer, tá?**
- Layout: 1>1 cx; 2 lin; 351 | Então, a gente se vê na sala do clube. / Volta pra casa antes de escurecer, tá?
- Motivo: また部室でな = "a gente se vê na sala do clube" (EN "see you at the club room"). "Até a sala do clube" se lê como percurso: ir até lá.

**L3-828** · MÉDIA · `_GSEN_0013T`@159 · 瀬菜

- JP: ああ、お兄ちゃんの心配ですね？　もー、今日もなにかって言うとお兄ちゃんの話ばかりでしたもんねー先輩ったら
- EN: Sena「Ah, worrying about Onii-chan huh? Geez Senpai, whenever we talked about something it kept going back to the topic of Onii-chan.」
- Atual: Ah, a preocupação do meu irmão, né? Poxa, hoje toda hora o senpai só falava do meu irmão.
- Proposta: **Ah, você tá preocupado com o meu irmão, né? Poxa, senpai, hoje toda hora você só falava dele.**
- Layout: 1>1 cx; 2 lin; 449 | Ah, você tá preocupado com o meu irmão, né? / Poxa, senpai, hoje toda hora você só falava dele.
- Motivo: お兄ちゃんの心配 aqui é a preocupação do Kyousuke com o Akagi (EN "worrying about Onii-chan"), e a Sena brinca com isso na frase seguinte. "A preocupação do meu irmão" diz que quem se preocupa é o irmão. Vocativo e 2ª pessoa até o fim, critério de L3-818, aprovada.

### `_GSEN_0015A`

**L3-829** · LEVE · `_GSEN_0015A`@12 · narração (Kyousuke)

- JP: 俺のまわりで、すべての物事がうまく回り出した──かに見えた。
- EN: It appeared that everything around me is going smoothly.
- Atual: Tudo ao meu redor parecia ter começado a dar certo — ou assim parecia.
- Proposta: **Tudo ao meu redor tinha começado a dar certo — ou assim parecia.**
- Layout: 1>1 cx; 2 lin; 445 | Tudo ao meu redor tinha começado a dar certo — / ou assim parecia.
- Motivo: O PT vigente diz "parecia" duas vezes e entrega a virada antes da hora: no JP, a dúvida só vem depois do travessão (──かに見えた). O travessão fica.

**L3-830** · MÉDIA · `_GSEN_0015A`@18 · 真壁

- JP: 内容の面白さは赤城さんにお任せするしかないですけど、こういったサポートなら僕にも出来ますしね
- EN: Makabe「While it's up to you to make the contents interesting, I'll do all the back-end support I can.」
- Atual: A graça do conteúdo só a Akagi-san pode resolver, mas esse tipo de apoio eu também consigo dar.
- Proposta: **A graça do conteúdo eu só posso deixar com você, Akagi-san, mas esse tipo de apoio eu também consigo dar.**
- Layout: 1>1 cx; 3 lin; 474 | A graça do conteúdo eu só posso deixar com você, / Akagi-san, mas esse tipo de apoio eu também / consigo dar.
- Motivo: O Makabe fala com a própria Sena, que responde na @19 (EN "it's up to you"). Vocativo + 2ª pessoa, critério de L3-776 e L3-798, aprovadas. E お任せする = deixar com ela; "a graça só ela pode resolver" não é combinação do PT.

**L3-831** · LEVE · `_GSEN_0015A`@88 · 京介

- JP: 抱きあってねーって。俺が一方的に掴みかかられてるんだって
- EN: Kyousuke「That's no embrace! I was being grabbed by him.」
- ES: 「Ese no es un abrazo! Él me estaba agarrando.」
- Atual: A gente não tá se abraçando. Ele é que tá me agarrando sozinho.
- Proposta: **A gente não tá se abraçando. É só ele que tá me agarrando.**
- Layout: 1>1 cx; 2 lin; 414 | A gente não tá se abraçando. É só ele que tá / me agarrando.
- Motivo: 一方的に = só de um lado. "Me agarrando sozinho" se lê como agarrar sem ajuda de ninguém.

**L3-832** · LEVE · `_GSEN_0015A`@165 · narração (Kyousuke)

- JP: 真壁くんが指で示す先を目で追うと、そこにいたのは……。
- EN: I followed my gaze towards where Makabe pointed, it was...
- Atual: Seguindo com os olhos para onde o Makabe-kun apontava, quem estava lá era...
- Proposta: **Segui com os olhos para onde o Makabe-kun apontava, e quem estava lá era...**
- Layout: 1>1 cx; 2 lin; 405 | Segui com os olhos para onde o Makabe-kun / apontava, e quem estava lá era...
- Motivo: Gerúndio solto: "Seguindo com os olhos..., quem estava lá era..." liga a ação a quem estava lá, e quem segue é o Kyousuke (EN "I followed"). Mesmo caso de L3-292 e L3-487, aprovadas. As reticências ficam.

### `_GSEN_0016A`

**L3-833** · MÉDIA · `_GSEN_0016A`@15 · 瀬菜

- JP: お……お兄ちゃん？　どうしてここに？
- EN: Sena「O-Onii-chan? Why are you here?」
- ES: 「O-Onii-chan? Por qué estás aquí?」
- Atual: M... mano? O que você tá fazendo aqui?
- Proposta: **O... Onii-chan? O que você tá fazendo aqui?**
- Layout: 1>1 cx; 1 lin; 407
- Motivo: O `GLOSSARIO.md` (§4) e a norma da parte 1 dizem que a Sena chama o irmão de "Onii-chan" quando fala com ele. Mesma forma, com o gaguejo, de `_GSEN_0007A`@48 (L3-785, aprovada). Grupo do "mano".

**L3-834** · MÉDIA · `_GSEN_0016A`@29 · 瀬菜

- JP: もう、お兄ちゃんなにしに来たの？　部活動の邪魔しに来たなら帰ってよ！
- EN: Sena「Geez, why did you come here, Onii-chan? If you came to interfere with club activities, then go home!」
- Atual: Poxa, mano, o que você veio fazer? Se veio atrapalhar o clube, vai embora!
- Proposta: **Poxa, Onii-chan, o que você veio fazer? Se veio atrapalhar o clube, vai embora!**
- Layout: 1>1 cx; 2 lin; 435 | Poxa, Onii-chan, o que você veio fazer? Se veio / atrapalhar o clube, vai embora!
- Motivo: O `GLOSSARIO.md` (§4) e a norma da parte 1 dizem que a Sena chama o irmão de "Onii-chan" quando fala com ele. Só muda o vocativo. Grupo do "mano".

**L3-835** · MÉDIA · `_GSEN_0016A`@47 · 瀬菜

- JP: 喜ばせようと思って言ってるんじゃないもん！　お兄ちゃん気持ち悪い！
- EN: Sena「I didn't say it to please you! You're too creepy!」
- ES: 「No lo dije para complacerte! Eres demasiado espeluznante!」
- Atual: Eu não tô falando isso pra te deixar feliz! Mano, que nojo!
- Proposta: **Eu não tô falando isso pra te deixar feliz! Onii-chan, que nojo!**
- Layout: 1>1 cx; 2 lin; 379 | Eu não tô falando isso pra te deixar feliz! / Onii-chan, que nojo!
- Motivo: O `GLOSSARIO.md` (§4) e a norma da parte 1 dizem que a Sena chama o irmão de "Onii-chan" quando fala com ele. Só muda o vocativo. Grupo do "mano".

**L3-836** · MÉDIA · `_GSEN_0016A`@63 · 部長

- JP: よければウチのゲーム制作を手伝わないか？
- EN: President「If it's alright with you, can you lend your talents to our game development team?」
- Atual: Se quiser, não ajuda na criação do nosso jogo?
- Proposta: **Se quiser, que tal ajudar na criação do nosso jogo?**
- Layout: 1>1 cx; 1 lin; 472
- Motivo: 手伝わないか？ é convite. "Se quiser, não ajuda...?" é decalque da negativa do JP e, em PT, chega a dizer o contrário: que ele não ajude.

**L3-837** · LEVE · `_GSEN_0016A`@66 · 部長

- JP: だって彼、見たところゲームのセンスもありそうだし。ゲー研に興味があるなら、ただここで作業を眺めるだけなのはもったいないだろ
- EN: President「But don't you see? He has good taste in games. If he's interested in game creation, it would be a waste for him just to look.」
- Atual: Ué, pelo que vi, ele parece ter senso pra games. Se se interessa pelo clube, é um desperdício só ficar olhando.
- Proposta: **Ué, pelo que vi, ele parece ter senso pra games. Se ele se interessa pelo clube, é um desperdício só ficar olhando.**
- Layout: 1>1 cx; 3 lin; 468 | Ué, pelo que vi, ele parece ter senso pra games. / Se ele se interessa pelo clube, é um desperdício só / ficar olhando.
- Motivo: "Se se interessa" trava a leitura. Só entra o sujeito, que é o Akagi (EN "If he's interested").

**L3-838** · MÉDIA · `_GSEN_0016A`@67 · 真壁

- JP: 部長のクソゲーセンスの琴線に触れちゃったんですね……
- EN: Makabe「He struck a nerve with your preference for shitty games, didn't he...」
- Atual: Ele tocou no fundo do senso do presidente pra jogos ruins...
- Proposta: **Ele mexeu com o fraco do presidente por jogos ruins...**
- Layout: 1>1 cx; 2 lin; 347 | Ele mexeu com o fraco do presidente / por jogos ruins...
- Motivo: 琴線に触れる = tocar num ponto sensível, aqui o gosto do presidente por jogos ruins. "Tocou no fundo do senso do presidente pra jogos ruins" é decalque e não forma sentido. As reticências ficam.

**L3-839** · LEVE · `_GSEN_0016A`@71 · 部長

- JP: 改めて相談だ。君、いまウチで作ってるゲームの制作を手伝ってくれ
- EN: President「Let's get back to the topic at hand. Will you assist us in the production of our game?」
- Atual: De novo a proposta. Rapaz, ajude a fazer o jogo que estamos criando.
- Proposta: **Voltando à proposta. Rapaz, ajude a fazer o jogo que estamos criando.**
- Layout: 1>1 cx; 2 lin; 454 | Voltando à proposta. Rapaz, ajude a fazer o jogo / que estamos criando.
- Motivo: 改めて = retomar, depois da interrupção, o convite da @63 (EN "back to the topic at hand"). "De novo a proposta." soa como queixa de quem já a ouviu.

**L3-840** · MÉDIA · `_GSEN_0016A`@74 · 瀬菜

- JP: あーもーお兄ちゃんったら……最悪……！
- EN: Sena「Ah geez, Onii-chan... you're the absolute worst...!」
- ES: 「Ah caramba, Onii-chan... eres el peor en absoluto...!」
- Atual: Aaah, poxa, mano... que horror...!
- Proposta: **Aaah, poxa, Onii-chan... que horror...!**
- Layout: 1>1 cx; 1 lin; 348
- Motivo: O `GLOSSARIO.md` (§4) e a norma da parte 1 dizem que a Sena chama o irmão de "Onii-chan" quando fala com ele. Só muda o vocativo. Grupo do "mano".

**L3-841** · LEVE · `_GSEN_0016A`@75 · 部長

- JP: まあまあ。そうもめるな二人共。お互い主張したいことは多々あるだろうが、まずは直前にある問題にも目を向けにゃいかん
- EN: President「Calm down. Don't argue, you two. You both have your reasons, but let's look at the problem at hand here.」
- Atual: Calma, calma. Não briguem, vocês dois. Cada um deve ter muito o que defender, mas primeiro tem que olhar pro problema que está na frente.
- Proposta: **Calma, calma. Não briguem, vocês dois. Cada um deve ter muito a dizer, mas primeiro a gente tem que olhar pro problema que está na nossa frente.**
- Layout: 1>1 cx; 3 lin; 457 | Calma, calma. Não briguem, vocês dois. Cada um / deve ter muito a dizer, mas primeiro a gente tem / que olhar pro problema que está na nossa frente.
- Motivo: 主張したいこと = o que cada um quer dizer; "ter muito o que defender" não corresponde. "Tem que olhar" e "na frente" ficam sem sujeito e sem referente (EN "let's look at the problem").

**L3-842** · MÉDIA · `_GSEN_0016A`@77 · 京介

- JP: あ、はい……確かにそれはそうすけど
- EN: Kyousuke「Ah, yeah... That's for certain.」
- ES: 「Ah, sí... Eso es seguro.」
- Atual: Ah, sim... isso é verdade, mas
- Proposta: **Ah, sim... isso é verdade.**
- Layout: 1>1 cx; 1 lin; 238
- Motivo: A fala termina em ", mas" solto e sem ponto, e quem fala a seguir é o presidente. O けど final só amortece. Mesmo critério de L3-795, aprovada. Muda o sinal final: entra o ponto que faltava.

**L3-843** · MÉDIA · `_GSEN_0016A`@119 · 瀬菜

- JP: お兄ちゃんは黙ってて
- EN: Sena「Shut up, Onii-chan.」
- ES: 「Cállate, Onii-chan.」
- Atual: Mano, fica quieto.
- Proposta: **Onii-chan, fica quieto.**
- Layout: 1>1 cx; 1 lin; 212
- Motivo: O `GLOSSARIO.md` (§4) e a norma da parte 1 dizem que a Sena chama o irmão de "Onii-chan" quando fala com ele. Só muda o vocativo. Grupo do "mano".

**L3-844** · LEVE · `_GSEN_0016A`@125 · narração (Kyousuke)

- JP: そんな俺達のやり取りを見て、ため息混じりに黒猫が口を挟んでくる。
- EN: Watching us arguing back and forth, Kuroneko sighed and interjected.
- Atual: Vendo a nossa troca, a Kuroneko se mete, suspirando.
- Proposta: **Vendo a nossa conversa, a Kuroneko se mete, suspirando.**
- Layout: 1>1 cx; 2 lin; 326 | Vendo a nossa conversa, a Kuroneko / se mete, suspirando.
- Motivo: "A nossa troca", sem complemento, se lê em PT como permuta. Mesmo caso de L3-272, aprovada.

**L3-845** · MÉDIA · `_GSEN_0016A`@136 · 瀬菜

- JP: いい加減にしてよお兄ちゃん！　制作手伝うとか言って結局何もしてないし！　邪魔ばっかりじゃない！
- EN: Sena「That's enough, Onii-chan! You said you would help, but you aren't even doing anything! You're just in the way!」
- Atual: Chega, mano! Disse que ia ajudar na criação e, no fim, não fez nada! Só atrapalha!
- Proposta: **Chega, Onii-chan! Disse que ia ajudar na criação e, no fim, não fez nada! Só atrapalha!**
- Layout: 1>1 cx; 2 lin; 464 | Chega, Onii-chan! Disse que ia ajudar na criação e, / no fim, não fez nada! Só atrapalha!
- Motivo: O `GLOSSARIO.md` (§4) e a norma da parte 1 dizem que a Sena chama o irmão de "Onii-chan" quando fala com ele. Só muda o vocativo. Grupo do "mano".

**L3-846** · LEVE · `_GSEN_0016A`@147 · 京介

- JP: とりあえず部長、ゲームやめてください。赤城も誘うとか、なんなんすか
- EN: Kyousuke「For the time being, stop playing at once, President. What are you even planning, inviting Akagi along with this charade?」
- Atual: Por enquanto, presidente, para com o jogo. E chamar o Akagi também, que é isso?
- Proposta: **Pra começar, presidente, para com o jogo. E chamar o Akagi também, que é isso?**
- Layout: 1>1 cx; 2 lin; 480 | Pra começar, presidente, para com o jogo. E chamar / o Akagi também, que é isso?
- Motivo: とりあえず abre a lista de broncas, e a segunda vem logo depois. "Por enquanto, para com o jogo" se lê como pausa provisória. Mesmo critério de L3-319, aprovada, e mesma forma de `_LTAM_0001A`@88.

**L3-847** · MÉDIA · `_GSEN_0016A`@153 · 瀬菜

- JP: はあ……良かった
- EN: Sena「*sigh* ...Thank goodness.」
- ES: 「*suspiro* ...Menos mal.」
- Atual: Aff... que bom.
- Proposta: **Ufa... que bom.**
- Layout: 1>1 cx; 1 lin; 154
- Motivo: はあ……良かった é alívio (EN "Thank goodness", ES "Menos mal"). "Aff" em PT é irritação e contradiz o "que bom". O projeto usa "Ufa... que bom" em `EMAN_0013T`@169 e `EMAN_0033T`@246 (Disco 1).

**L3-848** · LEVE · `_GSEN_0016A`@157 · narração (Kyousuke)

- JP: とうとう瀬菜が怒りだしてしまった。
- EN: The usually calm Sena finally lost her temper.
- ES: La usualmente tranquila Sena finalmente perdió la paciencia.
- Atual: Finalmente a Sena ficou brava.
- Proposta: **A Sena acabou perdendo a paciência.**
- Layout: 1>1 cx; 1 lin; 331
- Motivo: とうとう〜てしまった = acabou acontecendo, e é ruim (ES "perdió la paciencia"). "Finalmente a Sena ficou brava" se lê como algo que ele esperava com gosto.
