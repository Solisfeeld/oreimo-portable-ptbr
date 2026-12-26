# L3, bloco 11, parte 3: rota Sena (`_GSEN_0027B` a `_GSEN_0029E`) — 24/12/2026

**Estado: 20 propostas (L3-893 a L3-912) APROVADAS (autonomia editorial; a L3-910 com ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B11_P3`, `--sem-obj`; 0 recusadas). BLOCO 11 ENCERRADO NO FONTE (19 + 25 + 20 = 64 unidades); rota Sena concluída no L3 (bloco 10: 81 + bloco 11: 64 = 145 unidades). OBJ em memória pendente na etapa local.**

* Cobertura: 263 falas L3 (MAPA_L3) + 4 títulos = 267 registros. Cenas: 0027B 12, 0027E 42, 0028A 112, 0029E 97. O `COBERTURA_L3_BLOCO11_P3.tsv` tem 281 linhas: os 267 registros, 9 "EXCLUÍDA" (8 reservadas e 1 T-5) e 5 "aviso (interface, sem proposta)". Bate com o pedido.
* **Avisos de interface:** foram listados na própria cobertura (não à parte). São `_GSEN_0027B`@97 e @99 e `_GSEN_0029E`@146, @148 e @152. Lidos contra JP e EN, sem erro objetivo.
* **Alcance real da leitura:** 263 falas lidas contra JP, EN e ES (onde há). O texto de 5 das 8 reservadas (`_GSEN_0027E`@13 e @15; `_GSEN_0028A`@65, @131 e @176) e o da T-5 `_GSEN_0027E`@80 apareceram na extração das cenas, que não os filtrou; não foram avaliados. As outras 3 (`_GSEN_0028A`@278 a @280) ficaram fora da extração.
* Reservadas, intocadas (8): `_GSEN_0027E` @13, @15; `_GSEN_0028A` @65, @131, @176, @278, @279, @280. A lista é igual à do `revisao_humana/`.
* T-5, intocada (1): `_GSEN_0027E` @80.
* Separadas por critério desta leitura, sem proposta (61), todas em `_GSEN_0028A` (a Sena ainda é aluna): @43, @44, @66, @68, @92, @94, @95, @96, @97, @98, @100, @101, @103, @104, @105, @106, @107, @113, @119, @121, @133, @135, @145, @148, @150, @151, @152, @158, @161, @162, @165, @166, @186, @188, @189, @193, @194, @195, @196, @197, @198, @199, @200, @201, @202, @203, @204, @205, @206, @207, @217, @223, @224, @257, @258, @281, @282, @283, @284, @287, @288.
* `_GSEN_0027E` e `_GSEN_0029E` se passam anos depois, com todos adultos (`NT:` dos títulos); nelas nada foi separado por esse critério.
* Propostas: 20 (0 graves, 13 médias, 7 leves): 0027E 8, 0029E 12; 0027B e 0028A sem proposta. `ST: rev1` preservado.
* Varredura de "mano"/"maninho" nas 4 cenas: 1 ocorrência, `_GSEN_0029E`@54 (L3-906).
* Pontuação: reticências, travessões e sinal final iguais aos vigentes em todas (conferido por script).
* Títulos: os 4 são iguais no `envpsp.tsv` (tokens 6041, 6045, 6049, 6053); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 475). O medidor reproduziu 25 dos 25 valores registrados na parte 2.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **Grupo 設定 (L3-902 a L3-905):** "configuração de namorados" → "história de namorados". Aprovadas em conjunto, pelo precedente `_FAYA_0020B`@55.
* **L3-906 (`_GSEN_0029E`@54):** "Onii-chaaan" aprovado pela norma da Sena (`GLOSSARIO.md` §4).
* **L3-910 (abraço, `_GSEN_0029E`@101):** aprovada com ajuste, para não nomear a Sena, que o JP deixa subentendida; o texto aplicado está na própria proposta, abaixo.

## Separadas com possível correção (decisão humana)

Intocadas nesta aplicação.

* `_GSEN_0028A`@92: あ、あの só chama a atenção dele; "É, é..." se lê como concordância (mesmo achado de L3-353 e L3-475).
* `_GSEN_0028A`@97: あ、ああ é gaguejo de embaraço; "É, é..." se lê como concordância impaciente (mesmo achado de L3-353).
* `_GSEN_0028A`@107: "gosto de você, viu? Da Sena..." passa da 2ª para a 3ª pessoa falando com a própria Sena.
* `_GSEN_0028A`@133: "Esse lado!?" é decalque de そっち！？ e não se entende em PT (EN "That's your reason!?!").
* `_GSEN_0028A`@148: 緊張してました está no passado; "Eu tô nervosa desde antes" põe no presente.

## Lidos e mantidos de propósito

* `_GSEN_0027B`@33: "fundo do poço da história" para どん詰まり; leitura livre, mas clara no teatro.
* `_GSEN_0027E`@54 e @55; `_GSEN_0029E`@27, @35, @36 e @43: "o meu irmão" em 3ª pessoa, porque a Sena não fala com ele.
* `_GSEN_0028A`@21: "É... né." para そう……だな; hesitação do Kyousuke.
* `_GSEN_0028A`@254: "Hã." sem interrogação, como o えっ do JP; pontuação não alterada.
* `_GSEN_0029E`@15, @20 e @104: "o presidente" em 3ª pessoa, tratamento respeitoso como o "o senpai" do projeto.
* `_GSEN_0029E`@90: "os conhecidos" é um pouco mais fraco que 身内, sem erro de sentido na cena.
* `_GSEN_0029E`@108: "outros homens que não sejam eu" é redundante, mas natural na fala.

## Propostas

### `_GSEN_0027B`

0 propostas.

### `_GSEN_0027E`

**L3-893** · LEVE · `_GSEN_0027E`@20 · 真壁

- JP: それは僕のセリフですよ。お二人は前から仲が良かったみたいですけど、そこに僕が加わることになるなんて
- EN: Makabe「That's what I should be saying. You two knew each other from way back, but here I am, the new addition.」
- Atual: Quem devia dizer isso sou eu. Vocês dois já eram amigos de antes, mas eu ia acabar entrando no meio, quem diria.
- Proposta: **Quem devia dizer isso sou eu. Vocês dois já eram amigos de antes, mas quem diria que eu ia acabar entrando no meio.**
- Layout: 1>1 cx; 3 lin; 463 | Quem devia dizer isso sou eu. Vocês dois já eram / amigos de antes, mas quem diria que eu ia acabar / entrando no meio.
- Motivo: No PT vigente, "mas eu ia acabar entrando no meio, quem diria" afirma primeiro e só depois marca a surpresa, e a frase trava. 加わることになるなんて é a surpresa: "quem diria" passa para antes da oração.

**L3-894** · MÉDIA · `_GSEN_0027E`@21 · 赤城

- JP: そうは言うけど、俺たちゲーム制作つながりで一緒にいるわけだろ？　意外って言えば俺のほうが意外だよ。なんで一緒にいるんだか
- EN: Akagi「You say that, but we were together when we made that game, right? If we're talking unexpected, I'm the odd one out here. Why am I here with you guys?」
- Atual: Você fala isso, mas a gente tá junto por causa de fazer jogos, né? Se é pra falar de surpresa, o surpreso sou eu. Por que é que a gente tá junto?
- Proposta: **Você fala isso, mas a gente tá junto por causa de fazer jogos, né? Se é pra falar de surpresa, a maior aqui sou eu. Por que é que eu tô junto?**
- Layout: 1>1 cx; 3 lin; 466 | Você fala isso, mas a gente tá junto por causa de / fazer jogos, né? Se é pra falar de surpresa, a maior / aqui sou eu. Por que é que eu tô junto?
- Motivo: 俺のほうが意外 = a presença dele é que é a surpresa (EN "I'm the odd one out here. Why am I here with you guys?"). "O surpreso sou eu" diz que ele se surpreendeu, e "por que é que a gente tá junto?" contradiz a 1ª frase, que acabou de dar o motivo.

**L3-895** · LEVE · `_GSEN_0027E`@25 · narração (Kyousuke)

- JP: そこで偶然、たまたま同じ大学を受けていた現役の真壁くんと再会し、なんとなく流れでゲームを作り続け……、この度なんとゲーム会社に就職することになったのだ。
- EN: Then, by chance, we met Makabe there, somehow it led to us making games again... We even ended up getting a job at the same game company.
- Atual: Lá, por acaso, reencontramos o Makabe-kun, que tinha prestado a mesma faculdade e passado de primeira, continuamos fazendo jogos meio no embalo... e agora, acredite, fomos contratados por uma empresa de games.
- Proposta: **Lá, por acaso, reencontramos o Makabe-kun, que tinha prestado vestibular pra mesma faculdade e passado de primeira, continuamos fazendo jogos meio no embalo... e agora, acredite, fomos contratados por uma empresa de games.**
- Layout: 2>2 cx; 3 lin; 455 | Lá, por acaso, reencontramos o Makabe-kun, / que tinha prestado vestibular pra mesma faculdade / e passado de primeira, ¶ continuamos fazendo jogos meio no embalo... / e agora, acredite, fomos contratados / por uma empresa de games.
- Motivo: Erro de regência: presta-se vestibular (ou exame) para uma faculdade, não se "presta uma faculdade". Em 2 caixas, como o PT vigente.

**L3-896** · LEVE · `_GSEN_0027E`@27 · 京介

- JP: ああ……。まさかあの人、この期に及んでまだ留年してるとは思わなかったぜ……
- EN: Kyousuke「Yeah... I never thought he would still be repeating the same year yet again...」
- Atual: É... Nunca imaginei que aquela pessoa, a essa altura, ainda estivesse repetindo de ano...
- Proposta: **É... Nunca imaginei que ele, a essa altura, ainda estivesse repetindo de ano...**
- Layout: 1>1 cx; 2 lin; 436 | É... Nunca imaginei que ele, a essa altura, ainda / estivesse repetindo de ano...
- Motivo: "Aquela pessoa" é decalque de あの人 e soa como se o Kyousuke não quisesse dizer o nome. É o presidente do clube, citado na @26 (EN "he"), e a @28 já diz "ele".

**L3-897** · MÉDIA · `_GSEN_0027E`@30 · 京介

- JP: そうだな。いまだにおまえがなんの役に立つのかはわかんないけど
- EN: Kyousuke「Yeah. Even though I still have no idea what you do when it comes to work.」
- Atual: É. Até hoje eu não sei pra que você serve, mas.
- Proposta: **É. Se bem que até hoje eu não sei pra que você serve.**
- Layout: 1>1 cx; 2 lin; 317 | É. Se bem que até hoje eu não sei / pra que você serve.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento. わかんないけど é ressalva: "se bem que". Mesmo critério de L3-102, L3-133 e L3-214, aprovadas.

**L3-898** · MÉDIA · `_GSEN_0027E`@39 · 真壁

- JP: 僕ら三人、これからこの会社でうまくやっていけるんですかね……？
- EN: Makabe「I wonder if we'll get along within the company...」
- ES: 「Me pregunto si nos llevaremos bien dentro de la empresa...」
- Atual: Será que a gente três vai se dar bem nesta empresa...?
- Proposta: **Será que nós três vamos nos dar bem nesta empresa...?**
- Layout: 1>1 cx; 2 lin; 309 | Será que nós três vamos nos dar / bem nesta empresa...?
- Motivo: Erro de português: "a gente três" não existe. É a única ocorrência nos dois discos; o projeto usa "nós três" em outras 4 falas (ex.: `_BKIR_0031A`@199).

**L3-899** · LEVE · `_GSEN_0027E`@41 · narração (Kyousuke)

- JP: そんな返事を真壁くんにしつつ、俺の心は静かに燃えていた。
- EN: As I was replying to Makabe, I was silently getting fired up.
- Atual: Enquanto respondia isso ao Makabe-kun, o meu coração ardia em silêncio.
- Proposta: **Enquanto eu respondia isso ao Makabe-kun, o meu coração ardia em silêncio.**
- Layout: 1>1 cx; 2 lin; 395 | Enquanto eu respondia isso ao Makabe-kun, / o meu coração ardia em silêncio.
- Motivo: Sem sujeito, quem "respondia" parece ser o coração. É o Kyousuke (EN "As I was replying").

**L3-900** · MÉDIA · `_GSEN_0027E`@63 · narração (Kyousuke)

- JP: まあ気のせいだ──とりあえず。
- EN: Probably just my imagination. At any rate...
- ES: Probablemente solo sea mi imaginación. En fin...
- Atual: Bom, deve ser impressão — por enquanto.
- Proposta: **Bom, deve ser impressão — enfim.**
- Layout: 1>1 cx; 1 lin; 307
- Motivo: とりあえず aqui deixa o assunto de lado e passa à frase final da @64 (EN "At any rate", ES "En fin"). "Deve ser impressão — por enquanto" diz que a impressão é provisória. Mesmo critério de L3-319, aprovada. O travessão fica.

### `_GSEN_0028A`

0 propostas.

### `_GSEN_0029E`

**L3-901** · MÉDIA · `_GSEN_0029E`@26 · 黒猫

- JP: まったく、仕事するにも保護者同伴？　あなたのブラコンぶりにも困ったものね
- EN: Kuroneko「Good grief, do you plan on having your guardian around while working? Your brother complex is quite bothersome.」
- Atual: Francamente, até pra trabalhar vem com acompanhante? Esse seu lado brocon também é um problema.
- Proposta: **Francamente, até pra trabalhar você traz o responsável junto? Esse seu lado brocon também é um problema.**
- Layout: 1>1 cx; 3 lin; 475 | Francamente, até pra trabalhar você traz / o responsável junto? Esse seu lado brocon também / é um problema.
- Motivo: 保護者 = responsável, como o de uma criança (EN "guardian"). É a piada da Kuroneko com a Sena, que trabalha ao lado do irmão. "Acompanhante" perde isso, e, em PT-BR, pode ser lido como acompanhante de aluguel.

**L3-902** · MÉDIA · `_GSEN_0029E`@31 · 赤城

- JP: どういうことだ高坂、瀬菜ちゃんの脳内での俺とおまえの恋人設定に水を差すようなことを言うんじゃねーぞ？
- EN: Akagi「What are you saying, Kousaka? Don't just flat out reject the settings Sena's made in her mind of us being lovers.」
- Atual: Como assim, Kousaka? Não vem estragar a nossa configuração de namorados na cabeça da Sena-chan!
- Proposta: **Como assim, Kousaka? Não vem estragar a nossa história de namorados na cabeça da Sena-chan!**
- Layout: 1>1 cx; 2 lin; 458 | Como assim, Kousaka? Não vem estragar a nossa / história de namorados na cabeça da Sena-chan!
- Motivo: 設定 é a premissa que a Sena inventou para os dois. "Configuração de namorados" é decalque e em PT lembra ajuste de aparelho. O projeto já traduz 設定 nesse sentido por "história" em `_FAYA_0020B`@55. Grupo: L3-902 a L3-905.

**L3-903** · MÉDIA · `_GSEN_0029E`@41 · 黒猫

- JP: ……それでも男二人の恋人設定は、継続されてるのね……
- EN: Kuroneko「...Even so, you continue to pair men in your mind...」
- ES: 「...Aun así, siguen emparejando hombres en tu mente...」
- Atual: ......E mesmo assim a configuração de namorados entre os dois homens continua...
- Proposta: **......E mesmo assim a história de namorados entre os dois homens continua...**
- Layout: 1>1 cx; 2 lin; 407 | ......E mesmo assim a história de namorados / entre os dois homens continua...
- Motivo: Mesmo termo da @31 (設定). Grupo: L3-902 a L3-905.

**L3-904** · MÉDIA · `_GSEN_0029E`@42 · 京介

- JP: そうなんだよ。俺が瀬菜と付き合い始めたら、赤城との恋人設定はなくなるのかと思ってたんだけど……むしろ最近、さらに妄想がひどくなっててよ……
- EN: Kyousuke「Yeah. I thought when I started going out with her that she would stop doing that, but... on the contrary, it's been getting worse lately...」
- Atual: Pois é. Eu achava que, quando eu começasse a namorar a Sena, a configuração de namorado com o Akagi ia acabar... mas, pelo contrário, ultimamente as fantasias dela pioraram ainda mais...
- Proposta: **Pois é. Eu achava que, quando eu começasse a namorar a Sena, a história de namorado com o Akagi ia acabar... mas, pelo contrário, ultimamente as fantasias dela pioraram ainda mais...**
- Layout: 2>2 cx; 3 lin; 462 | Pois é. Eu achava que, quando eu começasse / a namorar a Sena, a história de namorado / com o Akagi ia acabar... ¶ mas, pelo contrário, ultimamente as fantasias dela / pioraram ainda mais...
- Motivo: Mesmo termo da @31 (設定). Grupo: L3-902 a L3-905.

**L3-905** · MÉDIA · `_GSEN_0029E`@43 · 瀬菜

- JP: だってこの設定だと、お兄ちゃんが実の妹に嫉妬して、とか、高坂先輩は本当はバイでとか、さらにそこに部長と真壁先輩も絡んで、妄想が膨らんでいくんですよ！
- EN: Sena「But with this setting, Onii-chan is jealous of his sister. And Kousaka-senpai is really bi and the President with Makabe is added. Then the delusion grows!」
- Atual: Mas é que, com essa configuração, tem o meu irmão com ciúme da própria irmã, tem o Kousaka-senpai que no fundo é bi, e ainda entram o presidente e o Makabe-senpai, e a fantasia vai crescendo!
- Proposta: **Mas é que, com essa história, tem o meu irmão com ciúme da própria irmã, tem o Kousaka-senpai que no fundo é bi, e ainda entram o presidente e o Makabe-senpai, e a fantasia vai crescendo!**
- Layout: 2>2 cx; 3 lin; 455 | Mas é que, com essa história, tem o meu irmão / com ciúme da própria irmã, ¶ tem o Kousaka-senpai que no fundo é bi, e ainda / entram o presidente e o Makabe-senpai, / e a fantasia vai crescendo!
- Motivo: Mesmo termo da @31 (設定). Grupo: L3-902 a L3-905.

**L3-906** · MÉDIA · `_GSEN_0029E`@54 · 瀬菜

- JP: お兄ちゃーん、高坂先輩がひどいよー
- EN: Sena「Onii-chan, Kousaka-senpai is being mean.」
- ES: 「Onii-chan, Kousaka-senpai está siendo cruel.」
- Atual: Maninhooo, o Kousaka-senpai tá sendo mau comigo~
- Proposta: **Onii-chaaan, o Kousaka-senpai tá sendo mau comigo~**
- Layout: 1>1 cx; 2 lin; 374 | Onii-chaaan, o Kousaka-senpai tá sendo / mau comigo~
- Motivo: A Sena chama o irmão (お兄ちゃーん). Norma "Onii-chan" para ela, como em L3-785, L3-849 e L3-885 a L3-892, aprovadas. É a única ocorrência de "mano"/"maninho" nas 4 cenas. O alongamento e o "~" ficam.

**L3-907** · MÉDIA · `_GSEN_0029E`@56 · 京介

- JP: うわっ、おい、兄貴を味方につけるんじゃねえ！
- EN: Kyousuke「Whoa, hey. Don't just pull your brother in to protect you!」
- Atual: Uau, ei, não vai pôr o seu irmão do seu lado!
- Proposta: **Eita, ei, não chama o seu irmão pra te defender!**
- Layout: 1>1 cx; 1 lin; 441
- Motivo: 味方につける = conseguir o irmão como aliado (EN "pull your brother in to protect you"). "Pôr o seu irmão do seu lado" se lê como colocá-lo ao lado dela. うわっ é susto, e "Uau" em PT é admiração; "Eita" já traduz うわっ em `_CKUR_0000A`@175.

**L3-908** · MÉDIA · `_GSEN_0029E`@71 · 京介

- JP: ま、おまえが趣味と実益が兼ねられる仕事ができたってのは……よかったけどな
- EN: Kyousuke「Well, good for you, finding a job where you can make money doing what you love.」
- Atual: Bom, você ter conseguido um trabalho que junta hobby e ganha-pão... isso foi bom, mas.
- Proposta: **Bom, você ter conseguido um trabalho que junta hobby e ganha-pão... isso foi bom, viu.**
- Layout: 1>1 cx; 2 lin; 453 | Bom, você ter conseguido um trabalho que junta / hobby e ganha-pão... isso foi bom, viu.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento. けどな só amortece. Mesmo critério de L3-214 e L3-219, aprovadas.

**L3-909** · MÉDIA · `_GSEN_0029E`@82 · 瀬菜

- JP: もちろん……もっと大事なコトも、いっぱいありますけど
- EN: Sena「Of course... there are many other important reasons though.」
- Atual: Claro... tem muitas coisas mais importantes também, mas.
- Proposta: **Claro... também tem muitas coisas mais importantes.**
- Layout: 1>1 cx; 2 lin; 323 | Claro... também tem muitas coisas / mais importantes.
- Motivo: Mesmo caso da @71: ", mas." solto no fim da fala. ありますけど só amortece, e a pausa do JP fica.

**L3-910** · LEVE · `_GSEN_0029E`@101 · narração (Kyousuke)

- JP: 俺は目の前の小さな背中を、そっと抱き寄せた。
- EN: I gently held the small back in front of me.
- ES: Sostuve suavemente la pequeña espalda frente a mí.
- Atual: Puxei com cuidado pra perto de mim as costas pequenas à minha frente.
- Proposta: **Abracei com cuidado as costas pequenas à minha frente, trazendo a Sena pra perto de mim.**
- **Aplicado com ajuste (decisão editorial de 24/12): "Envolvi com cuidado as costas pequenas à minha frente e a trouxe pra perto."** Layout: 1 cx; 2 lin; 362. Motivo do ajuste: evita o decalque "puxar as costas" e não nomeia a Sena, subentendida no JP; mantém 小さな背中, そっと e 抱き寄せた. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 2 lin; 447 | Abracei com cuidado as costas pequenas / à minha frente, trazendo a Sena pra perto de mim.
- Motivo: "Puxei... as costas" é decalque de 背中を抱き寄せた: em PT não se puxam as costas de alguém. 抱き寄せる = abraçar trazendo para perto. É a Sena, encostada nele desde a @83.

**L3-911** · LEVE · `_GSEN_0029E`@103 · 部長

- JP: ……ハァ～。俺、社長権限で社内恋愛禁止しちまおうかなあ。ラブラブすぎて目の毒だわ
- EN: President「...*sigh* Should I use my position to ban inter-office relationships? It's so lovey-dovey, it hurts my eyes.」
- Atual: ......Haa~. Acho que vou usar a minha autoridade de presidente e proibir namoro dentro da empresa. É tanto melado que faz mal pros olhos.
- Proposta: **......Haa~. Acho que vou usar a minha autoridade de presidente e proibir namoro dentro da empresa. É tanta melação que faz mal pros olhos.**
- Layout: 1>1 cx; 3 lin; 475 | ......Haa~. Acho que vou usar a minha autoridade / de presidente e proibir namoro dentro da empresa. / É tanta melação que faz mal pros olhos.
- Motivo: "Melado" como substantivo é o xarope. O excesso de carinho é "melação", forma já usada em `_FAYA_0028A`@74.

**L3-912** · LEVE · `_GSEN_0029E`@112 · narração (Kyousuke)

- JP: これはこれで、ある意味悪くない関係かもしれないな。
- EN: This, in a way isn't a bad relationship.
- ES: Esto, en cierto modo no es una mala relación.
- Atual: Talvez isso, do seu jeito, não seja uma relação tão ruim.
- Proposta: **Talvez, a seu modo, esta não seja uma relação tão ruim.**
- Layout: 1>1 cx; 2 lin; 410 | Talvez, a seu modo, esta não seja uma relação / tão ruim.
- Motivo: これはこれで = a seu modo. "Isso, do seu jeito" se lê como "do jeito que você quer", porque a narração não tem outro referente para "seu". Mesmo achado de L3-111, aprovada.
