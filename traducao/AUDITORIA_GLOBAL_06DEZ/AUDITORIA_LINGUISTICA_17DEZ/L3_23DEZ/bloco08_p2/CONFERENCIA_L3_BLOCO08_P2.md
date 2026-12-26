# L3, bloco 8, parte 2: rota Ayase (`_FAYA_0004B` a `_FAYA_0010A`) — 23/12/2026

**Estado: 17 propostas (L3-679 a L3-695) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B8_P2`, `--sem-obj`; 0 recusadas; o par L3-683/L3-685 aplicado junto). OBJ em memória pendente na etapa local.**

* Cobertura: 271 falas L3 + 9 títulos = 280 registros. Cenas: 0004B 17, 0004E 15, 0005T 47, 0006G 15, 0007A 46, 0008B 15, 0008E 27, 0009T 56, 0010A 33. O `COBERTURA_L3_BLOCO08_P2.tsv` tem 317 linhas: os 280 registros e mais 37 linhas "EXCLUÍDA" (31 reservadas e 7 T-5; a `_FAYA_0006G`@73 é as duas).
* **Alcance real da leitura:** das 271 falas, 68 estão no `revisao_humana/` e foram só identificadas e separadas pelo script, sem avaliação do texto (na cobertura, linhas "SEPARADA"). As outras 203 foram lidas contra JP, EN e ES (onde há).
* Reservadas (31), intocadas: `_FAYA_0005T` @72, @73, @75, @90, @104, @105, @112; `_FAYA_0006G` @19, @26, @27, @29, @36, @37, @40, @51, @52, @62, @63, @64, @65, @67, @73, @74, @75, @80, @81, @82, @84, @85, @87; `_FAYA_0007A` @28.
* T-5 (7), intocadas: `_FAYA_0006G` @73, @88; `_FAYA_0008E` @108, @109; `_FAYA_0009T` @84; `_FAYA_0010A` @65, @79.
* `revisao_humana/` (103 linhas), todas separadas e sem proposta: 31 reservadas (a `_FAYA_0006G`@73 também é T-5), 2 T-5 (`_FAYA_0009T`@84, `_FAYA_0010A`@65), 2 títulos (`_FAYA_0006G`, `_FAYA_0009T`) e 68 falas L3.
* Separadas por critério desta leitura, sem proposta (60): `_FAYA_0004E` @23, @49, @51, @53, @54; `_FAYA_0005T` @47, @50, @51, @87, @101, @109, @115, @122; `_FAYA_0006G` @18, @20, @30, @41, @58, @59, @68, @69, @70, @71, @79, @83, @86, @102; `_FAYA_0007A` @24, @26, @27, @34, @64, @65; `_FAYA_0008E` @105, @106, @110; `_FAYA_0009T` @25, @85, @88, @89, @91, @94, @99, @122, @141, @145; `_FAYA_0010A` @44, @54, @55, @62, @68, @69, @71, @85, @92, @94, @102, @103, @105, @106.
* Duas separadas têm problema só de texto, para a decisão humana: `_FAYA_0004E`@54 ("Por isso, não é traição...": だから aqui é "já disse que", mesmo caso da L3-686) e `_FAYA_0010A`@102 ("o horário e tal eu te aviso depois", coloquial demais para a Ayase).
* Propostas: 17 (0 graves, 8 médias, 9 leves): 0004B 1, 0004E 2, 0005T 4, 0006G 0, 0007A 6, 0008B 2, 0008E 1, 0009T 0, 0010A 1. `ST: rev1` preservado. L3-683 e L3-685 são par: aprovar ou recusar juntas.
* Avisos de interface (`_FAYA_0004B` e `_FAYA_0008B`, @115 e @117): fora da cobertura e intocados.
* Pontuação: reticências, travessões e sinal final iguais aos vigentes em todas.
* Títulos: os 9 são iguais no `envpsp.tsv` (tokens 5629, 5633, 5637, 5641, 5645, 5649, 5653, 5657, 5661); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 475).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.
* Fora do escopo, só registrado: `_BKIR_0040B`@27 tem a mesma frase da L3-692, e `_FAYA_0026B`@25 e `_IYAM_0007B`@31 têm variantes dela. Decisão na aprovação: as três ficam intocadas e serão alinhadas quando essas cenas forem lidas.

Lidos e mantidos de propósito:

* `_FAYA_0004B`@43: "Nessa hora, afirme sem hesitar" para そこは断言なさい, claro no contexto.
* `_FAYA_0004E`@43: "A, Ayase?" reproduz o nome cortado de あ、やせ？.
* `_FAYA_0005T`@26 e `_FAYA_0008E`@66: "Pensando bem" para そう言えば, já usado no projeto.
* `_FAYA_0005T`@97 e `_FAYA_0007A`@126: "É... Onii-san?" para あの、; a pausa deixa clara a hesitação.
* `_FAYA_0008B`@25: paródia de Dragon Quest em maiúsculas, conforme a `NT:` da cena.

## Propostas

### `_FAYA_0004B`

**L3-679** · LEVE · `_FAYA_0004B`@65 · くろにゃん
- JP: ククク……時を記憶し遡る秘術――使うときがきたようね
- EN: Kuronyan「Kukuku... The secret art of reversing the memories of time. The moment to use it has come.」
- Atual: Kukuku... Chegou a hora de usar a arte secreta de memorizar o tempo e voltar nele.
- Proposta: **Kukuku... Chegou a hora de usar a arte secreta de memorizar o tempo e voltar ao passado.**
- Layout: 1>1 cx; 2 lin; 429 | Kukuku... Chegou a hora de usar a arte secreta / de memorizar o tempo e voltar ao passado.
- Motivo: "Voltar nele" não se liga bem a "tempo" em PT. 遡る = voltar ao passado. A piada do salvar e carregar, registrada na NT, fica.

### `_FAYA_0004E`

**L3-680** · LEVE · `_FAYA_0004E`@55 · narração (Kyousuke)
- JP: そんな主張は言葉にならず、 ゆっくりと視界が暗くなっていく……
- EN: Before I could make that point, my vision slowly began to dim...
- Atual: Esse protesto não virou palavra, e a minha visão foi escurecendo devagar...
- Proposta: **Não consegui pôr esse protesto em palavras, e a minha visão foi escurecendo devagar...**
- Layout: 1>1 cx; 2 lin; 402 | Não consegui pôr esse protesto em palavras, / e a minha visão foi escurecendo devagar...
- Motivo: "Esse protesto não virou palavra" é decalque de 言葉にならず.

**L3-681** · MÉDIA · `_FAYA_0004E`@58 · narração (Kyousuke)
- JP: 遠のく意識の中、 俺の視界にはただ笑顔のあやせの姿だけが――
- EN: As my consciousness faded, Ayase's smile was the last thing I saw...
- Atual: Na consciência que se afastava, na minha visão só havia a Ayase sorrindo—
- Proposta: **Enquanto eu perdia a consciência, só conseguia ver a Ayase sorrindo—**
- Layout: 1>1 cx; 2 lin; 455 | Enquanto eu perdia a consciência, só conseguia ver / a Ayase sorrindo—
- Motivo: "Na consciência que se afastava, na minha visão" é decalque de 遠のく意識の中 / 俺の視界には, com dois "na" seguidos (EN "As my consciousness faded"). O corte final fica.

### `_FAYA_0005T`

**L3-682** · LEVE · `_FAYA_0005T`@31 · あやせ
- JP: お兄さんはどうしてそんなに不真面目なんですか？　私は真面目に桐乃の趣味を……
- EN: Ayase「Onii-san, why can't you just be honest? I just want to understand Kirino's hobbies...」
- Atual: Por que você é tão pouco sério, Onii-san? Eu estou levando a sério o hobby da Kirino...
- Proposta: **Por que você não leva nada a sério, Onii-san? Eu estou levando a sério o hobby da Kirino...**
- Layout: 1>1 cx; 2 lin; 422 | Por que você não leva nada a sério, Onii-san? / Eu estou levando a sério o hobby da Kirino...
- Motivo: "Ser pouco sério" não é natural em PT. A Ayase opõe 不真面目 a 真面目に, e "levar a sério" mantém a oposição. Mesma forma de _FAYA_0011A@84.

**L3-683** · LEVE · `_FAYA_0005T`@133 · 京介
- JP: 取り敢えず、店に入るだけでも入ってみないか？
- EN: Kyousuke「Let's just enter the shop for now, okay?」
- ES: 「Por ahora entremos a la tienda, está bien?」
- Atual: Por enquanto, que tal só entrar na loja?
- Proposta: **Que tal pelo menos entrar na loja?**
- Layout: 1>1 cx; 1 lin; 324
- Motivo: 取り敢えず…だけでも = ao menos isso. "Por enquanto" se lê como "por ora, até segunda ordem" (critério de L3-319 e L3-672, aprovadas). Par com a @148.

**L3-684** · LEVE · `_FAYA_0005T`@135 · あやせ
- JP: そうですね。見るだけなら……
- EN: Ayase「Fine. If it's just looking at it...」
- ES: 「Bueno. Si es solo para mirar...」
- Atual: Pode ser. Só pra olhar...
- Proposta: **Pode ser. Se for só pra olhar...**
- Layout: 1>1 cx; 1 lin; 286
- Motivo: 見るだけなら é condição (EN "If it's just", ES "Si es solo"). O PT vigente perde a ressalva com que ela aceita.

**L3-685** · LEVE · `_FAYA_0005T`@148 · 京介
- JP: 取り敢えず、店に入るだけでも入ってみないか？
- EN: Kyousuke「For now, let's just enter the shop, okay?」
- ES: 「Por ahora entremos a la tienda, sí?」
- Atual: Por enquanto, que tal só entrar na loja?
- Proposta: **Que tal pelo menos entrar na loja?**
- Layout: 1>1 cx; 1 lin; 324
- Motivo: Mesma fala da @133, no outro ramo.

### `_FAYA_0007A`

**L3-686** · MÉDIA · `_FAYA_0007A`@39 · 京介
- JP: だから、悪かったって
- EN: Kyousuke「Look, I'm sorry.」
- ES: 「Mira, lo siento.」
- Atual: Por isso, já pedi desculpa.
- Proposta: **Já pedi desculpa.**
- Layout: 1>1 cx; 1 lin; 169
- Motivo: だから aqui é insistência ("já falei"), não causa. "Por isso, já pedi desculpa" não tem a que se ligar. A mesma frase já é "Já pedi desculpa" em DSAO_0024A@306 e _FAYA_0022A@153.

**L3-687** · MÉDIA · `_FAYA_0007A`@40 · narração (Kyousuke)
- JP: あやせが機嫌を直してくれるよう、ひたすら謝る。
- EN: I don't really have any choice other than apologizing if I want to cheer Ayase up.
- Atual: Pra Ayase melhorar o humor, eu só peço desculpas.
- Proposta: **Pra Ayase melhorar de humor, eu não paro de pedir desculpas.**
- Layout: 1>1 cx; 2 lin; 381 | Pra Ayase melhorar de humor, eu não paro / de pedir desculpas.
- Motivo: Quem muda é a Ayase: a forma é "melhorar de humor"; "melhorar o humor" pede um complemento que falta. ひたすら = sem parar, como em _KIFK_0031A@143; "só peço desculpas" perde a insistência.

**L3-688** · MÉDIA · `_FAYA_0007A`@78 · 京介
- JP: だって今日、お前結構無理してただろ？
- EN: Kyousuke「Well, you pushed yourself pretty hard today, didn't you?」
- Atual: É que hoje você se esforçou bastante, né?
- Proposta: **É que hoje você se forçou bastante, né?**
- Layout: 1>1 cx; 1 lin; 369
- Motivo: 無理してた = fez o que não queria (EN "pushed yourself"). "Se esforçou" antecipa o 頑張って da @93 e deixa a @81 ("você não tava muito a fim") sem apoio. O projeto usa "se forçado" em EMAN_0060A@31.

**L3-689** · MÉDIA · `_FAYA_0007A`@91 · narração (Kyousuke)
- JP: そんなに簡単に、受け入れられるはずがない。
- EN: There's no way that she'd come to terms with this stuff so easily.
- Atual: Não dá pra aceitar assim tão fácil.
- Proposta: **Não tem como ela aceitar tudo isso assim tão fácil.**
- Layout: 1>1 cx; 1 lin; 454
- Motivo: Falta o sujeito: quem não aceitaria é a Ayase (EN "There's no way that she'd come to terms"). O PT vigente se lê como se o Kyousuke não aceitasse.

**L3-690** · MÉDIA · `_FAYA_0007A`@112 · 京介
- JP: そうか？　それじゃあ、もう少し深いところまで行ってみるか
- EN: Kyousuke「That so? Okay, want to check out some of the deeper places then?」
- Atual: É? Então vamos até os lugares mais profundos?
- Proposta: **É? Então que tal a gente ir a uns lugares um pouco mais profundos?**
- Layout: 1>1 cx; 2 lin; 469 | É? Então que tal a gente ir a uns lugares um pouco / mais profundos?
- Motivo: もう少し = um pouco mais. "Os lugares mais profundos" é o superlativo, outro sentido. "Profundos" fica, porque retoma _FAYA_0002A@34.

**L3-691** · LEVE · `_FAYA_0007A`@118 · あやせ
- JP: そ、そうですね……
- EN: Ayase「O-Okay.」
- ES: 「O-Okay.」
- Atual: É-é...
- Proposta: **T-tudo bem...**
- Layout: 1>1 cx; 1 lin; 139
- Motivo: A Ayase aceita o convite da @112, hesitando (EN e ES "O-Okay"). "É-é..." não responde ao convite.

### `_FAYA_0008B`

**L3-692** · MÉDIA · `_FAYA_0008B`@31 · くろにゃん
- JP: 残念ね、あなたは運命の選択を誤ってしまったわ
- EN: Kuronyan「Unfortunately, your fated choice was misguided.」
- ES: 「Lamentablemente, tu elección del destino fue equivocada.」
- Atual: Que pena. Você fez a escolha errada do destino.
- Proposta: **Que pena. Você errou na escolha que decidia o seu destino.**
- Layout: 1>1 cx; 2 lin; 417 | Que pena. Você errou na escolha que decidia / o seu destino.
- Motivo: "A escolha errada do destino" se lê como se o destino tivesse escolhido errado. 運命の選択 = a escolha que decide o destino do jogador.

**L3-693** · MÉDIA · `_FAYA_0008B`@73 · くろにゃん
- JP: けれどそれは、逆に言えば、必ず『今とは違う結末』が用意されているということよ
- EN: Kuronyan「That said, if you look at it from another perspective, it means that "there are many other different outcomes".」
- Atual: Mas isso quer dizer, ao contrário, que sempre há "um final diferente do de agora" preparado.
- Proposta: **Mas, por outro lado, isso quer dizer que sempre há "um final diferente do de agora" preparado.**
- Layout: 1>1 cx; 2 lin; 475 | Mas, por outro lado, isso quer dizer que sempre há / "um final diferente do de agora" preparado.
- Motivo: "Isso quer dizer, ao contrário, que" é decalque de 逆に言えば. As aspas ficam.

### `_FAYA_0008E`

**L3-694** · LEVE · `_FAYA_0008E`@35 · あやせ
- JP: ……あの、お兄さん？
- EN: Ayase「Um, Onii-san?」
- ES: 「Um, Onii-san?」
- Atual: ......É, Onii-san?
- Proposta: **......Hã, Onii-san?**
- Layout: 1>1 cx; 1 lin; 166
- Motivo: あの chama a atenção dele. "É, Onii-san?" se lê como concordância ou pedido de confirmação (critério de L3-475, aprovada). O projeto já usa "......Hã," para ……あの、 (_EMAN_0005A@140, _EMAN_0030E@270).

### `_FAYA_0010A`

**L3-695** · LEVE · `_FAYA_0010A`@51 · あやせ
- JP: でもやっぱり、いつもと違うところにいると、疲れちゃいますね
- EN: Ayase「But as expected, it's more exhausting to go to different places than usual.」
- Atual: Mas, ficar num lugar diferente do de sempre cansa, né?
- Proposta: **Mas ficar num lugar diferente do de sempre cansa mesmo, né?**
- Layout: 1>1 cx; 2 lin; 462 | Mas ficar num lugar diferente do de sempre cansa / mesmo, né?
- Motivo: A vírgula depois de "Mas" está errada em PT, e o やっぱり ("mesmo") se perdeu. O sinal final fica.
