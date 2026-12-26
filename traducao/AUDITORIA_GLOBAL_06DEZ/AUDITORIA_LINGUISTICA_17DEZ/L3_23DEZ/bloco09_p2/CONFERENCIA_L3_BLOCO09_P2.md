# L3, bloco 9, parte 2: rota Ayase (`_FAYA_0021B` a `_FAYA_0026E`) — 23/12/2026

**Estado: 21 propostas (L3-732 a L3-752) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B9_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 313 falas L3 + 7 títulos = 320 registros. Cenas: 0021B 49, 0022A 51, 0023A 62, 0024A 68, 0025T 53, 0026B 18, 0026E 12. O `COBERTURA_L3_BLOCO09_P2.tsv` tem 355 linhas: os 320 registros e mais 35 linhas "EXCLUÍDA" (22 reservadas e 16 T-5, com 3 nas duas listas).
* **Alcance real da leitura:** das 313 falas, 86 estão no `revisao_humana/` e foram só identificadas e separadas pelo script, sem avaliação do texto (na cobertura, linhas "SEPARADA"). As outras 227 foram lidas contra JP, EN e ES (onde há).
* Reservadas (MAPA_L3), intocadas (22): `_FAYA_0021B` @103, @104, @114, @117, @118, @119, @121, @122, @157, @158, @159, @160; `_FAYA_0022A` @84, @85, @98, @107, @111, @136, @137, @138, @165, @166.
* T-5 (16), intocadas: `_FAYA_0021B` @54, @55, @70, @117; `_FAYA_0022A` @58, @61, @62, @69, @107, @137; `_FAYA_0025T` @93; `_FAYA_0026E` @23, @24, @48, @50, @52. Também reservadas: `_FAYA_0021B`@117, `_FAYA_0022A`@107 e @137.
* `revisao_humana/` (118 linhas: 116 falas e 2 títulos), todas separadas e sem proposta.
* Separadas por critério desta leitura, sem proposta (20): `_FAYA_0021B` @87, @88, @91, @97, @101, @102, @128, @130, @131; `_FAYA_0022A` @52, @60, @66, @72; `_FAYA_0023A` @91, @116, @164, @165, @166; `_FAYA_0025T` @127, @131.
* Propostas: 21 (0 graves, 9 médias, 12 leves): 0021B 2, 0022A 3, 0023A 4, 0024A 8, 0025T 1, 0026B 2, 0026E 1. `ST: rev1` preservado.
* Pontuação: reticências, travessões e sinal final iguais aos vigentes, salvo o "?" interno da `_FAYA_0023A`@50, que continua "?" depois de "sabia".
* Títulos: os 7 são iguais no `envpsp.tsv` (tokens 5713, 5717, 5721, 5725, 5729, 5733, 5737); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Os avisos de interface `_FAYA_0026B`@115 e @117 ficaram fora da cobertura e intocados.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 480). O medidor reproduziu os 23 valores registrados na parte 1.
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Conferência dos números do pedido: todos batem com o `MAPA_L3.tsv` e com as marcas `NT`. Única observação: o título `_FAYA_0022A`@1 também traz a marca de grupo G2/G3 na `NT`; ele não conta entre as 22 reservadas, que são falas, e já está no `revisao_humana/`.

Observações nas separadas por critério, para a revisão humana (sem proposta):

* `_FAYA_0021B`@87: o PT não traz o 意外に ("mais do que parece"), e "Tudo bem, isso aí?" fica vago para 大丈夫なの？.
* `_FAYA_0021B`@91: "Sem saber se a Kanako percebia..., ela começou" prende o "sem saber" à Kanako; quem não sabe é a Ayase.
* `_FAYA_0021B`@128: a Kanako fala com a própria Ayase, e o PT diz "a Ayase é certinha".
* `_FAYA_0025T`@131: "fico confiante" para 心強い (EN "that's reassuring").

Lidos e mantidos de propósito:

* `_FAYA_0021B`@37: "Nadaaa?" para べっつに～？, resposta evasiva.
* `_FAYA_0022A`@24: "sozinho..., solitário" para ひとり寂しく, a mesma solução da `_FAYA_0019A`@14, mantida na parte 1.
* `_FAYA_0023A`@109 e `_FAYA_0024A`@16: "Mesmo assim" para それにしても e にしても, padrão do projeto.
* `_FAYA_0023A`@180: "Uaah." para わぁっ, forma usada também em `_IYAM_0005A`@58 e `_LTAM_0001A`@130.
* `_FAYA_0023A`@204: "A-ah." para あ、ああ, forma mais comum nos dois discos.
* `_FAYA_0024A`@48 a @50: "a fulana" para ヤツ, conforme a `NT:` da cena.
* `_FAYA_0024A`@50: "Por mais que seja" para いくらなんでも, forma recorrente do projeto.
* `_FAYA_0024A`@167: "perigo de vida", expressão corrente em PT.
* `_FAYA_0026E`@44 a @53: as frases cortadas e as vírgulas fora do lugar imitam o JP.

Fora do escopo, só registrado: `_FAYA_0028A`@27 também usa "como se fosse mentira" para ウソのように (mesmo caso da `_FAYA_0023A`@197), e `_KIFK_0000A`@162 segue com "Como você tá aqui" (mesmo caso da `_FAYA_0024A`@60).

## Propostas

### `_FAYA_0021B`

**L3-732** · LEVE · `_FAYA_0021B`@43 · narração (Ayase)

- JP: もっと心を広く持たないと……
- EN: I have to be more accepting...
- ES: Tengo que ser más tolerante...
- Atual: Tenho que ter um coração mais aberto...
- Proposta: **Tenho que ser mais compreensiva...**
- Layout: 1>1 cx; 1 lin; 316
- Motivo: 心を広く持つ = ser tolerante com os outros (EN "more accepting", ES "más tolerante"). "Ter um coração mais aberto" é decalque e em PT se lê como estar mais receptiva ou mais franca, não como dar menos sermão (@42).

**L3-733** · LEVE · `_FAYA_0021B`@143 · あやせ

- JP: ごめん。わたし先に帰るね
- EN: Ayase「Sorry, I have to go.」
- ES: 「Perdón, tengo que irme.」
- Atual: Desculpa. Vou embora primeiro.
- Proposta: **Desculpa. Eu já vou embora.**
- Layout: 1>1 cx; 1 lin; 269
- Motivo: 先に帰る = ir embora antes da outra. "Vou embora primeiro" é decalque: em PT não se diz "ir embora primeiro" numa despedida. O EN também só diz "I have to go".

### `_FAYA_0022A`

**L3-734** · MÉDIA · `_FAYA_0022A`@25 · 京介

- JP: 我ながら、なんてひどい落差なんだ……
- EN: Kyousuke「Can't believe I would sink so low.」
- ES: 「No puedo creer que haya caído tan bajo.」
- Atual: Que queda, até eu reconheço...
- Proposta: **Que contraste cruel, até eu reconheço...**
- Layout: 1>1 cx; 1 lin; 367
- Motivo: 落差 é a distância entre o passeio em Odaiba (@23) e a noite sozinho com um jogo (@24). "Que queda" se lê como tombo ou decadência e perde a comparação. Única ocorrência do termo nos dois discos.

**L3-735** · MÉDIA · `_FAYA_0022A`@26 · narração (Kyousuke)

- JP: ……し、仕方ねえだろ？　だって桐乃が、神ゲーだからプレイしろって押し付けてくんだもん！
- EN: But I had no choice, really. Kirino forced it on me, saying the game was godly.
- Atual: ......F-fazer o quê? A Kirino me empurrou dizendo que é um jogo divino e que eu tinha que jogar!
- Proposta: **......F-fazer o quê? A Kirino me empurrou o jogo, dizendo que é divino e que eu tinha que jogar!**
- Layout: 1>1 cx; 2 lin; 429 | ......F-fazer o quê? A Kirino me empurrou o jogo, / dizendo que é divino e que eu tinha que jogar!
- Motivo: 押し付けてくる = empurrar algo para alguém. Sem o objeto, "a Kirino me empurrou" se lê como empurrão físico (EN "forced it on me").

**L3-736** · LEVE · `_FAYA_0022A`@30 · narração (Kyousuke)

- JP: ……まあ、ギャルゲーもこれはこれですっかり日常の 一部なんだけど。
- EN: ...Well, playing galge has more or less become normal in my life by now.
- Atual: ......Bom, galge já virou de vez parte do meu dia a dia, também.
- Proposta: **......Bom, jogar galge também já virou de vez parte do meu dia a dia.**
- Layout: 1>1 cx; 2 lin; 449 | ......Bom, jogar galge também já virou de vez parte / do meu dia a dia.
- Motivo: ギャルゲーも: o "também" é do galge. No fim da frase, depois da vírgula, ele fica solto e parece sobrar.

### `_FAYA_0023A`

**L3-737** · LEVE · `_FAYA_0023A`@50 · narração (Kyousuke)

- JP: だってあの桐乃が、素直に俺の質問に答えたんだぜ？ 雨、降らないといいんだが……
- EN: I mean, Kirino answering honestly to one of my questions? Hope it doesn't rain today...
- Atual: Afinal, a Kirino respondeu à minha pergunta sem rodeio? Tomara que não chova...
- Proposta: **Afinal, logo a Kirino respondeu à minha pergunta sem rodeios, sabia? Tomara que não chova...**
- Layout: 1>1 cx; 2 lin; 438 | Afinal, logo a Kirino respondeu à minha pergunta / sem rodeios, sabia? Tomara que não chova...
- Motivo: あの桐乃が = "logo a Kirino", o motivo do espanto, que o PT vigente omite. O だぜ？ é ênfase, não dúvida: sem a partícula, a frase vira pergunta de verdade (critério de L3-273 e L3-320, aprovadas). Também acerta a locução "sem rodeios".

**L3-738** · LEVE · `_FAYA_0023A`@115 · あやせ

- JP: はい、本当に……
- EN: Ayase「Yes, it really is...」
- ES: 「Sí, de verdad que sí...」
- Atual: Sim, mesmo...
- Proposta: **Sim, que bom mesmo...**
- Layout: 1>1 cx; 1 lin; 228
- Motivo: Concorda com "que bom que fez sol" (@109). "Sim, mesmo..." é decalque de 本当に e não forma resposta em PT.

**L3-739** · LEVE · `_FAYA_0023A`@181 · narração (Kyousuke)

- JP: 駅から出た途端に、俺とあやせは同時に息をのんだ。
- EN: As we got off the train, both Ayase and I breathed a sigh of admiration at the scene before us.
- Atual: Assim que saímos da estação, eu e a Ayase prendemos a respiração ao mesmo tempo.
- Proposta: **Assim que saímos da estação, eu e a Ayase perdemos o fôlego ao mesmo tempo.**
- Layout: 1>1 cx; 2 lin; 478 | Assim que saímos da estação, eu e a Ayase perdemos / o fôlego ao mesmo tempo.
- Motivo: 息をのむ é a reação de espanto diante da paisagem (EN "a sigh of admiration"). "Prender a respiração" em PT é ato voluntário. O projeto já usa "perder o fôlego" para a mesma expressão (_EMAN_0013A@24 e @127).

**L3-740** · MÉDIA · `_FAYA_0023A`@197 · narração (Kyousuke)

- JP: 普段とは違う空気に接して開放的になったのか、さっきまでの気まずさが嘘のように会話が弾む。
- EN: The change in environment helped a lot. As if the recent embarrassment hadn't existed, a conversation now sprung naturally.
- Atual: Talvez por estar num clima diferente do de sempre, a conversa flui como se o constrangimento de antes fosse mentira.
- Proposta: **Talvez por ficarmos mais à vontade longe do ambiente de sempre, a conversa flui como se o constrangimento de antes nem tivesse existido.**
- Layout: 1>1 cx; 3 lin; 464 | Talvez por ficarmos mais à vontade longe / do ambiente de sempre, a conversa flui como / se o constrangimento de antes nem tivesse existido.
- Motivo: 嘘のように = como se nunca tivesse havido (EN "As if the recent embarrassment hadn't existed"). "Como se o constrangimento fosse mentira" é decalque e sugere fingimento. O PT vigente também omite 開放的になった ("mais à vontade").

### `_FAYA_0024A`

**L3-741** · LEVE · `_FAYA_0024A`@22 · narração (Kyousuke)

- JP: いくら女の子の着替えに時間がかかるつっても、さすがに心配になってくるな……
- EN: Sure, it supposedly takes girls a lot of time to change, but now I'm starting to get worried.
- Atual: Por mais que garota demore pra se trocar, já tá dando preocupação...
- Proposta: **Por mais que garota demore pra se trocar, já tô começando a ficar preocupado...**
- Layout: 1>1 cx; 2 lin; 423 | Por mais que garota demore pra se trocar, já tô / começando a ficar preocupado...
- Motivo: 心配になってくる = ele começa a se preocupar (EN "I'm starting to get worried"). "Já tá dando preocupação" não é construção corrente e deixa a frase sem sujeito.

**L3-742** · MÉDIA · `_FAYA_0024A`@60 · あやせ

- JP: お、お兄さん！？　どうしてここに……？
- EN: Ayase「O-Onii-san? What are you doing here...?」
- ES: 「O-Onii-san? Qué haces tú aquí...?」
- Atual: O-Onii-san!? Como você tá aqui...?
- Proposta: **O-Onii-san!? Por que você tá aqui...?**
- Layout: 1>1 cx; 1 lin; 342
- Motivo: どうしてここに pergunta o motivo. "Como você tá aqui" não é pergunta natural em PT. Mesma fala e mesma solução de L3-724 e L3-726, aprovadas; o caso já tinha sido registrado na parte 1.

**L3-743** · MÉDIA · `_FAYA_0024A`@80 · narração (Kyousuke)

- JP: 確かにこいつが悪いが――この姿はさすがに不憫すぎる。まあ、バカなりに反省してるみたいだし、ここはひとつ穏便に……
- EN: Yup, she's at fault, but this is just too pitiful. I'm sure this idiot has reflected on her actions, I'll try the gentle approach.
- Atual: De fato, a culpa é dela — mas esse estado é dó demais. Bom, do jeito dela, parece arrependida, então, por esta vez, vamos resolver na boa...
- Proposta: **De fato, a culpa é dela — mas esse estado dá dó demais. Bom, do jeito burro dela, parece arrependida, então, por esta vez, vamos resolver na boa...**
- Layout: 1>1 cx; 3 lin; 479 | De fato, a culpa é dela — mas esse estado dá dó / demais. Bom, do jeito burro dela, parece arrependida, / então, por esta vez, vamos resolver na boa...
- Motivo: "Esse estado é dó demais" é erro de construção: algo "dá dó". Além disso, バカなりに = "do jeito burro dela" (EN "this idiot"); o PT vigente apaga a alfinetada do Kyousuke. O travessão e as reticências ficam.

**L3-744** · MÉDIA · `_FAYA_0024A`@86 · narração (Kyousuke)

- JP: 悪い、加奈子。俺は無力だ……
- EN: Sorry, Kanako. I'm in no position to help you...
- ES: Lo siento, Kanako. No estoy en posición de ayudarte...
- Atual: Foi mal, Kanako. Eu sou impotente...
- Proposta: **Foi mal, Kanako. Não posso fazer nada...**
- Layout: 1>1 cx; 1 lin; 361
- Motivo: 俺は無力だ = não ter poder para ajudar (EN "I'm in no position to help you"). "Eu sou impotente", dito por um homem, tem em PT-BR uma leitura sexual imediata que o JP não tem. Mesmo tipo de caso de L3-241, aprovada.

**L3-745** · LEVE · `_FAYA_0024A`@123 · 加奈子

- JP: た、助かった～……
- EN: Kanako「I-I'm saved~」
- ES: 「M-Me salvo~」
- Atual: S-salva~...
- Proposta: **T-tô salva~...**
- Layout: 1>1 cx; 1 lin; 135
- Motivo: 助かった = "estou salva" (EN "I'm saved"). "Salva~" sozinho se lê também como ordem ou pedido ("salva!"). O gaguejo, o til e as reticências ficam.

**L3-746** · LEVE · `_FAYA_0024A`@155 · narração (Kyousuke)

- JP: だが、当然のことながら追いつけない。どころか、その後ろ姿がみるみる小さくなっていく……
- EN: But naturally, I couldn't catch up to her. Her figure quickly got smaller and smaller...
- Atual: Mas, claro, não alcanço. Pelo contrário, as costas dela vão ficando cada vez menores...
- Proposta: **Mas, claro, não alcanço. Pelo contrário, a silhueta dela vai ficando cada vez menor...**
- Layout: 1>1 cx; 2 lin; 480 | Mas, claro, não alcanço. Pelo contrário, a silhueta dela / vai ficando cada vez menor...
- Motivo: 後ろ姿 é a figura de quem se afasta, vista de trás (EN "Her figure"). "As costas dela vão ficando cada vez menores" é decalque e diz que as costas encolhem.

**L3-747** · LEVE · `_FAYA_0024A`@156 · narração (Kyousuke)

- JP: そりゃそうだ、なんせあいつは陸上の選手なんだから。
- EN: Of course things turned out this way. She's on the track team.
- Atual: Óbvio: afinal, ela é atleta de corrida.
- Proposta: **Óbvio: afinal, ela é do atletismo.**
- Layout: 1>1 cx; 1 lin; 287
- Motivo: 陸上 = atletismo (EN "track team"). O projeto usa "atletismo" para a Kirino em AKYO_0000A@34, DSAO_0072T@309 e _BKIR_0008A@109; "corrida" é só uma das provas.

**L3-748** · LEVE · `_FAYA_0024A`@164 · narração (Kyousuke)

- JP: 戻ってきてみると、そこにはあやせがひとりでぽつんと立っていた。
- EN: As I got back, Ayase was standing there alone.
- ES: Al volver, Ayase estaba parada ahí, sola.
- Atual: Quando voltei, a Ayase estava sozinha, de pé, isolada.
- Proposta: **Quando voltei, a Ayase estava lá, de pé, completamente sozinha.**
- Layout: 1>1 cx; 2 lin; 354 | Quando voltei, a Ayase estava lá, de pé, / completamente sozinha.
- Motivo: ひとりでぽつんと é uma imagem só: ela ali, sozinha. "Sozinha, de pé, isolada" repete a ideia em três adjetivos soltos e omite そこには ("lá").

### `_FAYA_0025T`

**L3-749** · MÉDIA · `_FAYA_0025T`@54 · 京介

- JP: まさかあやせが逃がすとは思わなくて……
- EN: Kyousuke「I didn't think you would let her...」
- ES: 「No creí que la dejarías...」
- Atual: Não imaginei que a Ayase fosse deixar ela fugir...
- Proposta: **Não imaginei que você fosse deixar ela fugir, Ayase...**
- Layout: 1>1 cx; 2 lin; 364 | Não imaginei que você fosse deixar ela / fugir, Ayase...
- Motivo: O Kyousuke responde à própria Ayase, que retruca na @57 ("O que você quer dizer com isso?"). A 3ª pessoa soa como se falasse dela a outra pessoa; EN e ES usam a 2ª. Mesmo critério de L3-172 e L3-419, aprovadas.

### `_FAYA_0026B`

**L3-750** · MÉDIA · `_FAYA_0026B`@31 · きりりん

- JP: っていうか！　あたしもとばっちり受けてるんだけど！？
- EN: Kiririn「And hey, don't drag me into that mess!」
- ES: 「Y oye, no me arrastres a ese lío!」
- Atual: Aliás! Eu também sobrei nessa história, sabia!?
- Proposta: **Aliás! Também sobrou pra mim nessa história, sabia!?**
- Layout: 1>1 cx; 2 lin; 352 | Aliás! Também sobrou pra mim nessa / história, sabia!?
- Motivo: とばっちりを受ける = sofrer as consequências sem ter culpa: em PT, "sobrou pra mim". "Eu sobrei nessa história" quer dizer que ela ficou de fora, o contrário do JP (e da própria NT da unidade).

**L3-751** · MÉDIA · `_FAYA_0026B`@93 · きりりん

- JP: とりあえず、巻き添えはカンベンしてよね！　それじゃ、まったね～
- EN: Kiririn「Just don't get me involved again, okay?! Welp, see ya!」
- Atual: Por enquanto, me deixem fora da confusão, tá! Então, até a próxima~!
- Proposta: **De qualquer forma, me deixa fora da confusão, tá! Então, até a próxima~!**
- Layout: 1>1 cx; 2 lin; 462 | De qualquer forma, me deixa fora da confusão, tá! / Então, até a próxima~!
- Motivo: とりあえず aqui encerra o assunto. "Por enquanto" diz que a Kirino aceitaria entrar na confusão mais tarde (critério de L3-319, aprovada). O recado é para o jogador, tratado no singular na @25 e na @87; por isso "me deixa", não "me deixem".

### `_FAYA_0026E`

**L3-752** · LEVE · `_FAYA_0026E`@27 · あやせ

- JP: ――あっ、そうか。だったら、置いて行かれないようにすればいいんだ
- EN: Ayase「--Oh, that's right. I'll just have to render you incapable of abandoning me!」
- Atual: —Ah, já sei. Então é só não deixar que me deixem pra trás.
- Proposta: **—Ah, já sei. Então é só dar um jeito de não ser deixada pra trás.**
- Layout: 1>1 cx; 2 lin; 433 | —Ah, já sei. Então é só dar um jeito de não ser / deixada pra trás.
- Motivo: 置いて行かれないようにする = evitar ser deixada. "Não deixar que me deixem" repete o verbo com dois sentidos e põe no plural quem a deixou, que é só o Kyousuke. O travessão fica.
