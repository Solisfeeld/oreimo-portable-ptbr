# L3, bloco 11, parte 2: rota Sena (`_GSEN_0023A` a `_GSEN_0025A`) — 23/12/2026

**Estado: 25 propostas (L3-868 a L3-892) APROVADAS (autonomia editorial; a L3-871 com ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B11_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local. Parte 3 do bloco 11 a ler.**

* Cobertura: 366 falas L3 (MAPA_L3) + 3 títulos = 369 registros. Cenas: 0023A 71, 0024A 167, 0025A 128. O `COBERTURA_L3_BLOCO11_P2.tsv` tem 431 linhas: os 369 registros e mais 62 "EXCLUÍDA" (19 reservadas do MAPA_L3 e 45 T-5, com 2 nas duas listas). Bate com o pedido.
* **Divergência das reservadas em `_GSEN_0025A`:** o `revisao_humana/` lista 16 falas, e o MAPA_L3 conta 14. As 2 a mais são **@70 e @240**. O MAPA conta como reservada a fala cuja `NT:` traz o grupo G2, G3 ou "303 reservadas" (regra deduzida; reproduz a contagem das 239 cenas do MAPA). A `NT:` da @70 é do grupo G4, e a da @240, do G1. As duas foram para `SEPARADAS_REVISAO_HUMANA.tsv`, sem avaliação nem proposta.
* **Alcance real da leitura:** 364 falas lidas contra JP, EN e ES (onde há): 71 + 167 + 126. O texto das reservadas, das T-5 e das linhas do `revisao_humana/` ficou fora da extração. Seis reservadas apareceram, no todo ou em parte, em buscas e na conferência dos formatos (`_GSEN_0023A`@77 e @119; `_GSEN_0025A`@81, @198, @201 e @340) e não foram avaliadas.
* Reservadas (MAPA_L3), intocadas (19): `_GSEN_0023A` @77, @119, @120, @121; `_GSEN_0024A` @27; `_GSEN_0025A` @71, @81, @84, @100, @156, @157, @195, @198, @200, @201, @202, @203, @339, @340.
* T-5 (45), intocadas: `_GSEN_0023A` @33, @79, @98, @144, @223, @257; `_GSEN_0024A` @25, @28, @56, @100, @114, @166, @187, @192, @203, @204, @212, @216, @217, @237, @257, @275, @313, @314, @320, @328, @329, @332, @381; `_GSEN_0025A` @20, @64, @72, @84, @85, @102, @111, @124, @142, @159, @164, @172, @195, @215, @225, @269. Também reservadas: `_GSEN_0025A` @84, @195.
* Separadas por critério desta leitura, sem proposta (44): `_GSEN_0023A` @56, @57, @58, @118, @165, @166, @167, @168, @169, @184; `_GSEN_0024A` @21, @46, @53, @182, @253, @271, @321; `_GSEN_0025A` @19, @66, @69, @82, @83, @99, @101, @110, @155, @158, @190, @204, @205, @206, @207, @226, @227, @228, @230, @231, @232, @233, @234, @235, @236, @308, @310.
* Propostas: 25 (0 graves, 15 médias, 10 leves): 0023A 5, 0024A 9, 0025A 11. `ST: rev1` preservado.
* Pontuação: sinal final, reticências e travessões iguais aos vigentes em todas (conferido por script).
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 6029, 6033, 6037); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Não há avisos de interface nestas cenas.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 480). O medidor reproduziu 19 dos 19 valores registrados na parte 1.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **Grupo do "mano" (L3-879 e L3-885 a L3-892):** as 9 falas herdadas. Aprovadas em conjunto (com a L3-875), para a Sena não alternar os dois tratamentos. A T-5 `_GSEN_0012A`@114 continua com "Mano".
* **L3-875 ("maninho" → "Onii-chan"):** mesmo critério, mas fora da lista herdada: é o que a Sena escreveu no desenho. Aprovada com o grupo.
* **L3-890 (`_GSEN_0025A`@238):** a fala é uma declaração de amor. A mudança é só do vocativo, sem tocar no conteúdo da declaração. Aprovada com o grupo.
* **L3-872 (telefone):** o PT passa a nomear o Makabe, que o JP deixa subentendido. Aprovada: o contexto (@131, @146 e @153) confirma que a voz comparada é a do Makabe. Continua em 2 caixas.
* **L3-871 (人違い):** aprovada com ajuste; o texto aplicado está na própria proposta, abaixo.

## Separadas com possível correção (decisão humana)

Intocadas nesta aplicação.

* `_GSEN_0023A`@58: 甘えてくる = fazer manha (EN "acting like a spoiled kid"); "se joga em cima" acrescenta um contato físico que o JP não diz.
* `_GSEN_0023A`@167: "E... isso é de mim, né." fica truncado e perde o gaguejo de お……俺のこと.
* `_GSEN_0024A`@271: o fecho ", não já?" não é PT natural (EN "I seem to recall..."; よな？ pede confirmação).
* `_GSEN_0025A`@66: "não dá dano grande coisa" não forma sentido; 大したダメージじゃない = não chega a ser grande dano.

## Lidos e mantidos de propósito

* `_GSEN_0024A`@201 e `_GSEN_0025A`@192: "o maninho" para お兄ちゃん dito pelo Akagi sobre si mesmo. Não há erro objetivo: é a forma dele também em `_GSEN_0016A`@46 e @118, e o `GLOSSARIO.md` só fixa "Onii-chan" para a Sena.
* `_GSEN_0023A`@131, @134 e @153; `_GSEN_0025A`@40, @46 e @308: "o meu irmão" em 3ª pessoa, porque a Sena fala com o Kyousuke.
* `_GSEN_0023A`@242: "isto é uma atração?" literal; o EN acrescenta "part of".
* `_GSEN_0024A`@240: "um desenho" pela segunda vez; a ordem depende das escolhas da batalha, e não conferi os ramos.
* `_GSEN_0024A`@301: "Como outro irmão que também tem uma irmã", já aceito como precedente na repescagem do bloco 3.
* `_GSEN_0024A`@157, @177 e @178: LUTAR, ATACAR e DEFENDER em maiúsculas, conforme a `NT:` do título.

## Propostas

### `_GSEN_0023A`

**L3-868** · LEVE · `_GSEN_0023A`@51 · 瀬菜

- JP: 先輩にご馳走してもらうと、思い出しますねー
- EN: Sena「Having you treat me to ice cream brought up some fond memories-」
- Atual: Quando o senpai paga, me lembra
- Proposta: **Quando o senpai paga, eu me lembro**
- Layout: 1>1 cx; 1 lin; 354
- Motivo: Sem sujeito, "me lembra" se lê como pedido ("me lembre"). Quem lembra é a Sena (思い出しますねー). A frase continua na @53 ("de quando eu ficava até tarde..."), que fica como está. Mesmo critério de L3-455, aprovada.

**L3-869** · LEVE · `_GSEN_0023A`@94 · 瀬菜

- JP: え？　別に、あたしは気になりませんけど……？
- EN: Sena「Huh? It doesn't really seem that way to me though...?」
- Atual: Hã? Eu não tô sentindo nada, não...?
- Proposta: **Hã? Eu não tô sentindo nada, não, viu...?**
- Layout: 1>1 cx; 1 lin; 379
- Motivo: 気になりませんけど……？ é afirmação hesitante. Sem a partícula, "Eu não tô sentindo nada, não...?" vira pergunta sobre o que ela mesma sente. Mesmo critério de L3-320, L3-381 e L3-606, aprovadas. A pontuação fica.

**L3-870** · LEVE · `_GSEN_0023A`@128 · 瀬菜

- JP: ねえ先輩、笑っちゃう話があるんですけど
- EN: Sena「Hey Senpai, I have a funny story to tell you.」
- ES: 「Oiga Senpai, tengo una historia graciosa que contarle.」
- Atual: Escuta, senpai, tem uma história de rir.
- Proposta: **Escuta, senpai, tenho uma história engraçada.**
- Layout: 1>1 cx; 1 lin; 422
- Motivo: "História de rir" não é combinação do PT, e é a única ocorrência nos dois discos. 笑っちゃう話 = história engraçada (EN "funny story to tell you").

**L3-871** · LEVE · `_GSEN_0023A`@154 · 京介

- JP: まさか……人違いだったとは
- EN: Kyousuke「Wow... What a case of mistaken identity.」
- ES: 「Vaya... Qué caso de identidad equivocada.」
- Atual: Quem diria... era engano de pessoa.
- Proposta: **Quem diria... ele confundiu a pessoa.**
- **Aplicado com ajuste (decisão editorial de 24/12): "Quem diria... era a pessoa errada."** Layout: 1 cx; 1 lin; 315. Motivo do ajuste: 人違い = a suspeita caiu na pessoa errada; é PT natural, sem decalque. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 1 lin; 345
- Motivo: "Engano de pessoa" é decalque de 人違い (única ocorrência nos dois discos). O Akagi achou que a voz do CD era a de um namorado da irmã.

**L3-872** · MÉDIA · `_GSEN_0023A`@156 · 瀬菜

- JP: ＣＤ繰り返し聞きすぎたのもあるし、たまたまあたしが真壁先輩と電話してる時の声も聞いてたらしくて……＿『同じ声だ！』って
- EN: Sena「Well I did listen to that CD a lot, and he heard me talking to Makabe-senpai on the phone which led to him concluding, "It's the same voice!"」
- Atual: Eu ouvi o CD vezes demais, e parece que,＿por acaso, ele também ouviu a minha voz quando＿eu falava com o Makabe-senpai ao telefone... "É a mesma voz!"
- Proposta: **Eu ouvi o CD vezes demais, e parece que,＿por acaso, ele também ouviu a voz do Makabe-senpai＿quando eu falava com ele ao telefone... "É a mesma voz!"**
- Layout: 2>2 cx; 3 lin; 385 | Eu ouvi o CD vezes demais, e parece que, / por acaso, ele também ouviu a voz / do Makabe-senpai ¶ quando eu falava com ele ao telefone... / "É a mesma voz!"
- Motivo: Erro de sentido. A voz igual à do CD é a do Makabe (@146), não a da Sena: com "ouviu a minha voz", a conclusão "É a mesma voz!" não se explica. O JP só diz "a voz de quando eu falava com ele ao telefone" (電話してる時の声), sem "minha"; o PT passa a nomear o Makabe. As 2 quebras manuais e as 2 caixas ficam.

### `_GSEN_0024A`

**L3-873** · LEVE · `_GSEN_0024A`@42 · narração (Kyousuke)

- JP: ばらまいた写真には、俺と瀬菜が一緒にいる様子が映し出されている。
- EN: The scattered photos were of Sena and me together.
- Atual: As fotos espalhadas mostram eu e a Sena juntos.
- Proposta: **Nas fotos espalhadas, eu e a Sena aparecemos juntos.**
- Layout: 1>1 cx; 1 lin; 480
- Motivo: "Mostram eu e a Sena" usa pronome reto como objeto. Mesmo critério de L3-138, aprovada.

**L3-874** · MÉDIA · `_GSEN_0024A`@50 · 京介

- JP: おまえの怒りは……もっともだ
- EN: Kyousuke「You're right to be angry.」
- ES: 「Tienes razón en estar enojado.」
- Atual: A sua raiva... tem toda a razão.
- Proposta: **A sua raiva... é mais do que justa.**
- Layout: 1>1 cx; 1 lin; 315
- Motivo: Combinação errada: quem "tem razão" é a pessoa, não a raiva. もっともだ = é justificada (EN "You're right to be angry"). A pausa fica.

**L3-875** · MÉDIA · `_GSEN_0024A`@129 · 赤城

- JP: 幼い瀬菜ちゃんの字で『おにいちゃんだいすき』と……書かれているんだッ……！
- EN: Akagi「The young Sena-chan wrote, "I love you Onii-chan!"」
- ES: 「La pequeña Sena-chan escribió, "Te quiero, Onii-chan!"」
- Atual: Na letrinha da Sena-chan pequena, tá escrito "eu amo o maninho"...!
- Proposta: **Na letrinha da Sena-chan pequena, tá escrito "eu amo o Onii-chan"...!**
- Layout: 1>1 cx; 2 lin; 415 | Na letrinha da Sena-chan pequena, tá escrito / "eu amo o Onii-chan"...!
- Motivo: O Akagi lê o que a própria Sena escreveu (『おにいちゃんだいすき』; EN e ES mantêm "Onii-chan"). É o tratamento dela, que o `GLOSSARIO.md` (§4) fixa; "maninho" é só como o Akagi chama a si mesmo. Mesmo critério de L3-785 e L3-849. Não estava na lista de pendências herdadas.

**L3-876** · MÉDIA · `_GSEN_0024A`@152 · 京介

- JP: ……おまえ……それわざわざ、家から持ってきたのか？
- EN: Kyousuke「...You actually brought those from your house, just for this?」
- Atual: ......Cara... você trouxe isso tudo de casa de propósito?
- Proposta: **......Cara... você se deu ao trabalho de trazer isso tudo de casa?**
- Layout: 1>1 cx; 2 lin; 446 | ......Cara... você se deu ao trabalho de trazer isso / tudo de casa?
- Motivo: わざわざ = dar-se ao trabalho. "De propósito" é o oposto de "sem querer" e deixa a pergunta estranha. Mesmo caso de L3-280, aprovada, que já registrava esta fala como pendente.

**L3-877** · LEVE · `_GSEN_0024A`@155 · narração (Kyousuke)

- JP: んなもん見せられて、幼少時代の微笑ましいエピソードだね、以外のどんな感想を持てっていうんだ……？
- EN: Even if you show me that stuff, it's just pleasant memories from her youth. Are you expecting me to react in some other way...?
- Atual: Me mostra uma coisa dessas, e que outra coisa eu vou sentir além de "que histórias bonitinhas da infância"...?
- Proposta: **Vendo uma coisa dessas, que outra coisa eu vou sentir além de "que histórias bonitinhas da infância"...?**
- Layout: 1>1 cx; 3 lin; 431 | Vendo uma coisa dessas, que outra coisa eu vou / sentir além de "que histórias bonitinhas / da infância"...?
- Motivo: "Me mostra uma coisa dessas" no começo da frase se lê como pedido, e o "e que outra coisa" fica solto. んなもん見せられて é a condição da reação dele.

**L3-878** · LEVE · `_GSEN_0024A`@158 · 赤城

- JP: ふふふ……そんなことでは俺は倒せないぜ？
- EN: Akagi「Fufufu... You cannot defeat me like that.」
- ES: 「Fufufu... No puedes derrotarme así.」
- Atual: Hehehe... assim você não me derruba, não?
- Proposta: **Hehehe... assim você não me derruba, viu?**
- Layout: 1>1 cx; 1 lin; 395
- Motivo: 倒せないぜ？ é provocação, não dúvida. "Não me derruba, não?" vira pergunta de verdade. Mesmo critério de L3-320 e L3-606, aprovadas.

**L3-879** · MÉDIA · `_GSEN_0024A`@165 · 赤城

- JP: あの頃の瀬菜ちゃんは、『高坂先輩ってセクハラっぽい、お兄ちゃんからもなんとか言ってやってよ』って、俺に相談してたんだぜ！
- EN: Akagi「That time, Sena came to me for advice, saying, "Kousaka-senpai is acting like a sexual offender! Onii-chan, please say something to him!"」
- Atual: Naquela época, a Sena-chan vinha me pedir conselho: "o Kousaka-senpai é meio assediador, fala alguma coisa pra ele, mano"!
- Proposta: **Naquela época, a Sena-chan vinha me pedir conselho: "o Kousaka-senpai é meio assediador, fala alguma coisa pra ele, Onii-chan"!**
- Layout: 1>1 cx; 3 lin; 445 | Naquela época, a Sena-chan vinha me pedir / conselho: "o Kousaka-senpai é meio assediador, / fala alguma coisa pra ele, Onii-chan"!
- Motivo: Fala da Sena citada pelo Akagi, com お兄ちゃん no JP (EN "Onii-chan, please say something to him!"). Só muda o vocativo; mesmo critério de L3-785 e L3-849. Pendência herdada da parte 1.

**L3-880** · MÉDIA · `_GSEN_0024A`@302 · narração (Kyousuke)

- JP: だからこそ、全力を出しておまえとは決着を付けたい。＿俺だってそう思ってるんだ──。
- EN: But that's exactly why I will go all out and settle this. That's my belief.
- Atual: E é justamente por isso que eu quero acabar com isso com você usando tudo o que eu tenho. Eu também penso assim—
- Proposta: **E é justamente por isso que eu quero dar tudo de mim pra acertar as contas com você. Eu também penso assim—**
- Layout: 1>1 cx; 3 lin; 459 | E é justamente por isso que eu quero dar tudo / de mim pra acertar as contas com você. Eu também / penso assim—
- Motivo: "Acabar com isso com você usando tudo o que eu tenho" repete "com" e deixa dúvida sobre quem usa o quê. 全力を出しておまえとは決着を付けたい: quem dá tudo de si é o Kyousuke. O corte final fica.

**L3-881** · LEVE · `_GSEN_0024A`@307 · 赤城

- JP: ハッタリを言いやがって……。いいだろう、出してみろよ、その必殺の一撃とやらを
- EN: Akagi「Trying to lie to me... Fine, I'll call your bluff, unleash this instant kill move of yours.」
- Atual: Tá blefando... Tá bom, pode usar, esse tal golpe fatal.
- Proposta: **Tá blefando... Tá bom, pode usar esse tal golpe fatal.**
- Layout: 1>1 cx; 2 lin; 285 | Tá blefando... Tá bom, / pode usar esse tal golpe fatal.
- Motivo: A vírgula separa o verbo do objeto ("pode usar, esse tal golpe"). Só sai essa vírgula interna; reticências e ponto final ficam.

### `_GSEN_0025A`

**L3-882** · MÉDIA · `_GSEN_0025A`@49 · narração (Kyousuke)

- JP: ゲーム的な飲み込みも早すぎるぞ、おまえ。＿あっさりこの状況に順応しやがった。
- EN: This girl just grasped the gist of the game too easily! Talk about adapting to the situation...
- Atual: Você também entende de jogo rápido demais. Se adaptou à situação sem pestanejar.
- Proposta: **Até pra entender lógica de jogo você é rápida demais. Se adaptou à situação sem pestanejar.**
- Layout: 1>1 cx; 2 lin; 414 | Até pra entender lógica de jogo você é rápida / demais. Se adaptou à situação sem pestanejar.
- Motivo: "Entende de jogo rápido demais" se lê como entender de "jogo rápido". ゲーム的な飲み込みも早すぎる = ela também pega depressa a lógica de jogo, retomando a @45 ("ela pega rápido").

**L3-883** · LEVE · `_GSEN_0025A`@53 · 瀬菜

- JP: デバッグやらせすぎて、暇さえあればＲＰＧしかやってなかったせいかもしれません……
- EN: Sena「I probably went overboard forcing him to debug and play RPGs whenever he has free time...」
- Atual: Talvez seja porque eu fiz ele depurar demais, e todo tempo livre ele só jogava RPG...
- Proposta: **Talvez seja porque eu fiz ele depurar demais e, no tempo livre, ele só jogava RPG...**
- Layout: 1>1 cx; 2 lin; 432 | Talvez seja porque eu fiz ele depurar demais e, / no tempo livre, ele só jogava RPG...
- Motivo: Erro de regência: "todo tempo livre ele só jogava" fica sem a preposição. A causa e a consequência ficam iguais.

**L3-884** · LEVE · `_GSEN_0025A`@58 · 赤城

- JP: 今度の俺はひと味違うぞ……？　もうなにを言われても、まったく動じることはない
- EN: Akagi「This time is different, you know...? I won't be moved by anything you say.」
- Atual: Desta vez eu tô diferente...? Não importa o que digam, eu não me abalo nem um pouco.
- Proposta: **Desta vez eu tô diferente, viu...? Não importa o que digam, eu não me abalo nem um pouco.**
- Layout: 1>1 cx; 2 lin; 435 | Desta vez eu tô diferente, viu...? Não importa / o que digam, eu não me abalo nem um pouco.
- Motivo: ひと味違うぞ……？ é ameaça, não pergunta. "Eu tô diferente...?" parece dúvida dele sobre si mesmo. Mesmo critério de L3-320 e L3-606, aprovadas. A pontuação fica.

**L3-885** · MÉDIA · `_GSEN_0025A`@211 · 瀬菜

- JP: お兄ちゃん。あたし……お兄ちゃんに言わないといけないことがあるんだ
- EN: Sena「Onii-chan. I need to say something to you.」
- ES: 「Onii-chan. Necesito decirte algo.」
- Atual: Mano. Eu... tenho uma coisa pra te dizer.
- Proposta: **Onii-chan. Eu... tenho uma coisa pra te dizer.**
- Layout: 1>1 cx; 1 lin; 414
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Só muda o vocativo. Grupo do "mano".

**L3-886** · MÉDIA · `_GSEN_0025A`@214 · 瀬菜

- JP: お兄ちゃん……あのね。あたし、お兄ちゃんのこと…………大好きだよ
- EN: Sena「Onii-chan... umm. I... love you Onii-chan.」
- ES: 「Onii-chan... umm. Yo... te quiero, Onii-chan.」
- Atual: Mano... então. Eu...... amo muito você, mano.
- Proposta: **Onii-chan... então. Eu...... amo muito você, Onii-chan.**
- Layout: 1>1 cx; 2 lin; 263 | Onii-chan... então. Eu...... / amo muito você, Onii-chan.
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. O JP repete お兄ちゃん. Só mudam os dois tratamentos. Grupo do "mano".

**L3-887** · MÉDIA · `_GSEN_0025A`@221 · 瀬菜

- JP: あのね、お兄ちゃん。いつもあたしのことを気にかけてくれて、ＢＬゲー買ってきてって頼めば買ってきてくれて、絵のモデルにもなってくれて
- EN: Sena「Hey, Onii-chan. You always care for me, buy me BL games if I ask, and even model for my drawings.」
- Atual: Então, mano. Você sempre se preocupa comigo, compra jogo de BL quando eu peço e até serve de modelo pros meus desenhos.
- Proposta: **Então, Onii-chan. Você sempre se preocupa comigo, compra jogo de BL quando eu peço e até serve de modelo pros meus desenhos.**
- Layout: 1>1 cx; 3 lin; 415 | Então, Onii-chan. Você sempre se preocupa / comigo, compra jogo de BL quando eu peço / e até serve de modelo pros meus desenhos.
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Só muda o vocativo. Grupo do "mano".

**L3-888** · MÉDIA · `_GSEN_0025A`@222 · 瀬菜

- JP: そんな優しいお兄ちゃん、大好き。つきまとわれたり変なこと言われたりするのは嫌だけど……。それでも、嫌いにはなれないよ
- EN: Sena「I love that kind Onii-chan. I might hate it when you follow me and say weird things, but... even then I will not hate you.」
- Atual: Eu amo esse mano gentil. Não gosto quando você fica no meu pé ou fala coisa esquisita... Mesmo assim, não consigo te odiar.
- Proposta: **Eu amo esse Onii-chan gentil. Não gosto quando você fica no meu pé ou fala coisa esquisita... Mesmo assim, não consigo te odiar.**
- Layout: 1>1 cx; 3 lin; 455 | Eu amo esse Onii-chan gentil. Não gosto quando / você fica no meu pé ou fala coisa esquisita... / Mesmo assim, não consigo te odiar.
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Aqui é そんな優しいお兄ちゃん (EN "that kind Onii-chan"), ainda falando com ele. Grupo do "mano".

**L3-889** · MÉDIA · `_GSEN_0025A`@224 · 瀬菜

- JP: でもね、お兄ちゃん。高坂先輩は……お兄ちゃんみたいに優しい人なんだよ
- EN: Sena「But you know, Onii-chan. Kousaka-senpai is... also a kind person, just like you.」
- Atual: Mas, mano. O Kousaka-senpai... é uma pessoa gentil, igual a você.
- Proposta: **Mas, Onii-chan. O Kousaka-senpai... é uma pessoa gentil, igual a você.**
- Layout: 1>1 cx; 2 lin; 465 | Mas, Onii-chan. O Kousaka-senpai... é uma pessoa / gentil, igual a você.
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Só muda o vocativo. Grupo do "mano".

**L3-890** · MÉDIA · `_GSEN_0025A`@238 · 瀬菜

- JP: お兄ちゃん。……あたし、この人のことが、大好きです
- EN: Sena「Onii-chan... I love this person.」
- ES: 「Onii-chan... Amo a esta persona.」
- Atual: Mano. ......Eu amo muito esta pessoa.
- Proposta: **Onii-chan. ......Eu amo muito esta pessoa.**
- Layout: 1>1 cx; 1 lin; 383
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Só muda o vocativo: a declaração, que faz parte do trecho romântico separado, fica como está e não foi avaliada para proposta. Grupo do "mano".

**L3-891** · MÉDIA · `_GSEN_0025A`@260 · 瀬菜

- JP: お兄ちゃん！
- EN: Sena「Onii-chan!」
- ES: 「Onii-chan!」
- Atual: Mano!
- Proposta: **Onii-chan!**
- Layout: 1>1 cx; 1 lin; 108
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Só muda o vocativo. Grupo do "mano".

**L3-892** · MÉDIA · `_GSEN_0025A`@282 · 瀬菜

- JP: お兄ちゃん汗臭い
- EN: Sena「Onii-chan, you reek of sweat.」
- ES: 「Onii-chan, apestas a sudor.」
- Atual: Mano, você tá fedendo a suor.
- Proposta: **Onii-chan, você tá fedendo a suor.**
- Layout: 1>1 cx; 1 lin; 323
- Motivo: お兄ちゃん dito ao próprio irmão. O `GLOSSARIO.md` (§4) fixa "Onii-chan" para a Sena; mesmo critério de L3-785, do grupo L3-833 e de L3-849, aprovadas. Só muda o vocativo. Grupo do "mano".
