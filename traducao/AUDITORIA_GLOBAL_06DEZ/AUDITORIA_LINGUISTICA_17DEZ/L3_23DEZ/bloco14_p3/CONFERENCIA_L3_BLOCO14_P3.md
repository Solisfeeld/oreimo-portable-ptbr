# L3, bloco 14, parte 3: Cenários das irmãs da Kuroneko (`_LTAM_0001A` a `_LTAM_0003A`) — 24/12/2026

**Estado: 21 propostas (L3-1087 a L3-1107) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B14_P3`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** BLOCO 14 ENCERRADO NO FONTE (25 + 19 + 21 = 65 unidades).

* Cobertura: 345 falas L3 (MAPA_L3) + 3 títulos + 2 avisos = 350 registros. Cenas: 0001A 121, 0002A 154, 0003A 70. O `COBERTURA_L3_BLOCO14_P3.tsv` tem 418 linhas: os 350 registros e mais 68 excluídas (67 reservadas canônicas + 2 T-5, com 1 sobreposição). Bate com o pedido.
* **Alcance real da leitura:** das 345 falas, 47 (todas de `_LTAM_0002A`) estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi avaliado (na cobertura, linhas "SEPARADA"). As outras 298 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. Ao conferir o formato do `revisao_humana/_LTAM_0001A.tsv`, o começo do arquivo (4 linhas de dados: @1, @65, @71 e @72, com o contexto vizinho) apareceu na saída; nada disso foi avaliado nem usado.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 67, mas os arquivos `traducao/disco2/revisao_humana/` destas cenas listam 117 unidades (45 + 53 + 19): as 67 canônicas, 2 títulos (`_LTAM_0001A`@1 e `_LTAM_0003A`@1), 1 T-5 que não é canônica (`_LTAM_0002A`@387) e 47 falas L3. A outra T-5 (`_LTAM_0003A`@33) já está entre as canônicas. Nenhuma recebeu proposta.
* Reservadas canônicas, intocadas (67): `_LTAM_0001A` @65, @71, @72, @74, @75, @81, @88, @91, @104, @106, @107, @115, @116, @147, @155, @156, @158, @160, @162, @164, @165, @188, @190, @196, @197, @198, @349, @351, @352, @353, @354, @355, @437, @443, @444, @450, @451, @457, @458, @460, @525, @532, @538, @539; `_LTAM_0002A` @401, @403, @404, @439, @440; `_LTAM_0003A` @29, @31, @33, @35, @51, @73, @79, @80, @81, @82, @88, @89, @150, @151, @277, @279, @317, @318. O mapa só traz a contagem; em `_LTAM_0002A` os índices vêm de `FASE13_REVISAO_EDITORIAL_AUTONOMA/PENDENCIAS_NAO_VERIFICADAS.tsv`, e nas outras duas são as linhas do `revisao_humana/` menos o título.
* T-5, intocadas (2): `_LTAM_0002A`@387 e `_LTAM_0003A`@33 (também reservada).
* Separadas por critério desta leitura, sem proposta (28), falas vizinhas do `revisao_humana/` ou do mesmo trecho pessoal: `_LTAM_0001A` @64, @73, @82, @83, @87, @94, @103, @186, @187, @524, @531; `_LTAM_0002A` @33, @46, @54, @89, @365, @419, @435; `_LTAM_0003A` @30, @37, @39, @50, @60, @63, @71, @168, @278, @316.
* Propostas: 21 (0 graves, 10 médias, 11 leves): 0001A 9, 0002A 4, 0003A 8. `ST: rev1` preservado.
* Pontuação: reticências, travessões, aspas, glifos e sinal final comparados por script; nenhuma proposta muda a pontuação do L5.
* Títulos: os 3 são iguais no `envpsp.tsv` (`_LTAM_0001A` 6101; `_LTAM_0002A` 6105; `_LTAM_0003A` 6109). Os de `_LTAM_0001A` e `_LTAM_0003A` estão no `revisao_humana/` e foram só comparados por script. Sobre o de `_LTAM_0002A`, ver a fila humana.
* Avisos: os 2 (`_LTAM_0003A`@364 e @366) citam os nomes de opção iguais aos do `envpsp.tsv` (tokens 4474 e 4478). Sem erro objetivo, intocados.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente; até 3 linhas; até 480 u; maior: 462). O medidor reproduziu 19 dos 19 valores registrados na parte 2 do bloco 14.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

* **Título `_LTAM_0002A`@1, "Amiga da Tamaki" (token 6105 do `envpsp.tsv`):** possível erro de gênero. 珠希と仲良し não diz quem é amigo da Tamaki (EN "Getting Along With Tamaki", ES "Llevándonos Bien Con Tamaki"), e "Amiga" exclui o Kyousuke, que passa a maior parte da cena brincando com ela (a Kirino sai na @165). Sem proposta e sem edição; registrado na Issue #2. Se for mudado, a cena e o `envpsp.tsv` mudam juntos.

## Pontos decididos na aprovação

* **L3-1087 a L3-1107:** as 21 aprovadas como propostas.
* **L3-1087 ("Como é que é?"):** aprovada; あ゛？ é ameaça, não dúvida (as veias saltam na @251).
* **L3-1090:** aprovada; segue o `GLOSSARIO.md` (邪気眼厨二病女 = "pirada do olho maligno, chuuni").
* **L3-1103 e L3-1104 (`_LTAM_0003A`@241 e @245):** aprovadas juntas; おねぇちゃん é a Hinata, "Onee-chan", em paralelo com "A Nee-sama é o bebê!".
* **L3-1091, L3-1100 e L3-1101:** aprovadas; não estão no `revisao_humana/` e corrigem só interjeição e termo omitido.
* **Título `_LTAM_0002A`@1 (token 6105):** registrado na Issue #2; não editado.
* **Separadas para revisão humana (28) e as 117 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B14`.

## Lidos e mantidos de propósito

* `_LTAM_0001A`@236, @300 e @306: "Senhora Bitch" e "bitch" em inglês sustentam a piada do falso sentido ("mulher maneira"). O Disco 1 usa "Vadia" (`CKUR_0168A`@59), que aqui desfaria a piada.
* `_LTAM_0001A`@180: "Não, chama a Kuroneko." para うん; em PT a resposta à pergunta negativa da @179 pede "não".
* `_LTAM_0001A`@393: "encontro" para オフ会, como em `_DSAO_0015A`@362 e `_DSAO_0031A`@285.
* `_LTAM_0001A`@409: "Ah, é?" para そっか, forma usada em outras falas do projeto (`_IYAM_0001A`@76, `_KIFK_0037A`@56).
* `_LTAM_0001A`@411: "É... Kirino-san." é hesitação, marcada pelas reticências; diferente da @357.
* `_LTAM_0002A`@234 e @248: "Hmph" para ふふん e フッ, formas usuais; não são a risada ふふ.
* `_LTAM_0002A`@470: "achar um cobertor e cobrir ela" para 布団…かけてやる, claro e natural.
* `_LTAM_0003A`@315: "sem ligar pra idade" para 年甲斐もなく.

## Propostas

### `_LTAM_0001A`

**L3-1087** · LEVE · `_LTAM_0001A`@237 · 桐乃

- JP: ……あ゛？
- EN: Kirino「...Ah?」
- ES: 「...Ah?」
- Atual: ......Hã?
- Proposta: **......Como é que é?**
- Layout: 1>1 cx; 1 lin; 181
- Motivo: あ゛？ (com o dakuten) é a reação ameaçadora de quem ouviu a ofensa: na @251 as veias já saltam na têmpora dela. "Hã?" é a pergunta neutra de quem não entendeu e perde a raiva.

**L3-1088** · LEVE · `_LTAM_0001A`@268 · 桐乃

- JP: で、でもいまこのガキ――
- EN: Kirino「B-But this brat-」
- ES: 「P-Pero esta mocosa-」
- Atual: M-mas essa pirralha agora—
- Proposta: **M-mas essa pirralha acabou de—**
- Layout: 1>1 cx; 1 lin; 313
- Motivo: いま aqui é "agora há pouco": a Hinata acabou de chamá-la de bitch (@236). "Essa pirralha agora—" se lê como "neste momento". Mesmo critério de L3-130, aprovada. O gaguejo e o corte ficam.

**L3-1089** · LEVE · `_LTAM_0001A`@288 · 桐乃

- JP: やっぱこのガキ、絶対あたしのことおちょくってるって！
- EN: Kirino「I knew this brat was trying to piss me off!」
- ES: 「Sabía que esta mocosa estaba tratando de hacerme enojar!」
- Atual: Essa pirralha tá tirando sarro de mim, com certeza!
- Proposta: **Eu sabia, essa pirralha tá tirando sarro de mim, com certeza!**
- Layout: 1>1 cx; 2 lin; 435 | Eu sabia, essa pirralha tá tirando sarro de mim, / com certeza!
- Motivo: O PT vigente omite o やっぱ: a Kirino já desconfiava e agora confirma (EN "I knew", ES "Sabía que"). Mesmo critério de L3-433, aprovada.

**L3-1090** · MÉDIA · `_LTAM_0001A`@320 · 桐乃

- JP: うう……くっそー、あの邪気眼厨二病女め
- EN: Kirino「Uu... Damn it, that evil-eyed Chuunibyou...」
- ES: 「Uu... Maldita sea, esa chuunibyou de ojo maligno...」
- Atual: Uuh... droga, aquela doente da oitava série com olho maligno...
- Proposta: **Uuh... droga, aquela pirada do olho maligno, aquela chuuni...**
- Layout: 1>1 cx; 2 lin; 418 | Uuh... droga, aquela pirada do olho maligno, / aquela chuuni...
- Motivo: O `GLOSSARIO.md` (§4b, apelidos e insultos recorrentes) fixa 邪気眼厨二病女 como "pirada do olho maligno, chuuni". "Doente da oitava série" é decalque e não se entende como insulto. As outras duas falas com o termo, no Disco 1, também usam "chuuni" e "olho maligno" (`AKYO_0039A`@330, `BKIR_0107A`@313).

**L3-1091** · LEVE · `_LTAM_0001A`@357 · 日向

- JP: あのっ、桐乃さん――
- EN: Hinata「Umm, Kirino-san...」
- ES: 「Este, Kirino-san...」
- Atual: É, Kirino-san—
- Proposta: **Hã, Kirino-san—**
- Layout: 1>1 cx; 1 lin; 161
- Motivo: あのっ só chama a atenção da Kirino. "É, Kirino-san—" se lê como concordância. "Hã," já traduz あの em `_CKUR_0017A`@30 e `_CKUR_0007A`@163. Mesmo caso de L3-475, aprovada.

**L3-1092** · MÉDIA · `_LTAM_0001A`@403 · 桐乃

- JP: あたしもあいつも――好きで友達、やってんだからさ
- EN: Kirino「Me and her... We're fond of each other, that's why we're friends.」
- Atual: Eu e ela — somos amigas porque gostamos, sabe.
- Proposta: **Eu e ela — somos amigas porque a gente quer, sabe.**
- Layout: 1>1 cx; 2 lin; 386 | Eu e ela — somos amigas porque a gente / quer, sabe.
- Motivo: 好きで…やってんだ = fazer por vontade própria; é por isso que ela dispensa o agradecimento (@401). "Porque gostamos" fica sem objeto e não diz isso. O EN toma o 好き ao pé da letra ("We're fond of each other"); prevalece o JP. O travessão fica.

**L3-1093** · MÉDIA · `_LTAM_0001A`@417 · 日向

- JP: ……あたしとも仲良く、してくれる？
- EN: Hinata「...Can you be my friend too?」
- ES: 「...Puedes ser mi amiga también?」
- Atual: ......Você também vai ser minha amiga?
- Proposta: **......Quer ser minha amiga também?**
- Layout: 1>1 cx; 1 lin; 331
- Motivo: してくれる？ é pedido (EN "Can you be my friend too?"), e o PT vigente pergunta como previsão. O "também" ficou ligado a "você", como se outra pessoa já fosse amiga da Hinata; o も recai sobre あたし.

**L3-1094** · LEVE · `_LTAM_0001A`@425 · 桐乃

- JP: じゃ、桐乃さん、なんて堅苦しい呼び方やめよーよ。あたしもひなちゃんて呼ぶし
- EN: Kirino「Then, don't call me "Kirino-san", it's way too formal. I call you Hina-chan after all.」
- Atual: Então, chega desse "Kirino-san" todo formal. Eu também te chamo de Hina-chan.
- Proposta: **Então, chega desse "Kirino-san" todo formal. Eu também vou te chamar de Hina-chan.**
- Layout: 1>1 cx; 2 lin; 414 | Então, chega desse "Kirino-san" todo formal. / Eu também vou te chamar de Hina-chan.
- Motivo: 呼ぶし é o que ela passa a fazer a partir de agora, em troca do novo tratamento. "Eu também te chamo de Hina-chan" se lê como hábito, e as duas acabaram de se conhecer. As aspas ficam.

**L3-1095** · LEVE · `_LTAM_0001A`@512 · narração (Kyousuke)

- JP: くいくい、と珠希ちゃんがズボンを引っ張ってきた。
- EN: Tamaki started tugging at my pants.
- ES: Tamaki empezó a tirar de mis pantalones.
- Atual: a Tamaki-chan puxou a minha calça, puxa-puxa.
- Proposta: **a Tamaki-chan deu uns puxõezinhos na minha calça.**
- Layout: 1>1 cx; 1 lin; 462
- Motivo: くいくい descreve puxões leves e repetidos. "Puxou a minha calça, puxa-puxa" repete o verbo, e a onomatopeia inventada não é corrente em PT. Continua a frase da @511.

### `_LTAM_0002A`

**L3-1096** · MÉDIA · `_LTAM_0002A`@136 · 日向

- JP: ルリ姉の部屋ねー、キリ姉の写真とかあんだよ
- EN: Hinata「There's a picture of you in her room, Kiri-nee.」
- ES: 「Hay una foto tuya en su cuarto, Kiri-nee.」
- Atual: No quarto da Ruri-nee tem foto da Kiri-nee e tudo.
- Proposta: **No quarto da Ruri-nee tem foto sua e tudo, Kiri-nee.**
- Layout: 1>1 cx; 2 lin; 301 | No quarto da Ruri-nee tem foto / sua e tudo, Kiri-nee.
- Motivo: A Hinata fala com a própria Kirino, que responde na @138 (EN "a picture of you", ES "una foto tuya"). "Foto da Kiri-nee" soa como se falasse de outra pessoa. Vocativo e 2ª pessoa, como em L3-172, aprovada.

**L3-1097** · LEVE · `_LTAM_0002A`@204 · 京介

- JP: 黒猫のやつ、メルルのＤＶＤなんか持ってたんだ……
- EN: Kyousuke「Kuroneko actually owns Meruru DVDs...」
- ES: 「Con que Kuroneko sí tiene DVDs de Meruru...」
- Atual: A Kuroneko tinha os DVDs da Meruru...
- Proposta: **Então a Kuroneko tinha os DVDs da Meruru...**
- Layout: 1>1 cx; 1 lin; 420
- Motivo: なんか持ってたんだ marca a surpresa da descoberta (EN "actually owns", ES "Con que Kuroneko sí tiene"). O PT vigente só afirma. Mesmo critério de L3-1069, aprovada.

**L3-1098** · LEVE · `_LTAM_0002A`@347 · 京介

- JP: 次は何して遊ぶ？　メルルの続き、観るか？
- EN: Kyousuke「What do you wanna do now? Wanna watch the next episode?」
- Atual: E agora, do que vamos brincar? Vemos a continuação da Meruru?
- Proposta: **E agora, do que vamos brincar? Quer ver a continuação da Meruru?**
- Layout: 1>1 cx; 2 lin; 381 | E agora, do que vamos brincar? Quer ver / a continuação da Meruru?
- Motivo: 観るか？ é convite (EN "Wanna watch the next episode?"). "Vemos a continuação...?" no presente não é forma natural de convidar em PT-BR.

**L3-1099** · MÉDIA · `_LTAM_0002A`@468 · narração (Kyousuke)

- JP: どうやら、遊び疲れて眠ってしまったらしい。
- EN: Looks like she fell asleep from playing so much.
- ES: Parece que se quedó dormida de tanto jugar.
- Atual: Parece que ela cansou de brincar e pegou no sono.
- Proposta: **Parece que ela se cansou de tanto brincar e pegou no sono.**
- Layout: 1>1 cx; 2 lin; 447 | Parece que ela se cansou de tanto brincar e pegou / no sono.
- Motivo: 遊び疲れて = exausta de tanto brincar (EN "from playing so much", ES "de tanto jugar"). "Cansou de brincar" em PT quer dizer que ela enjoou da brincadeira.

### `_LTAM_0003A`

**L3-1100** · LEVE · `_LTAM_0003A`@61 · 京介

- JP: げっ
- EN: Kyousuke「Geh!」
- ES: 「Gah!」
- Atual: Ugh.
- Proposta: **Ih.**
- Layout: 1>1 cx; 1 lin; 40
- Motivo: げっ é a contrariedade de quem é pego: a Kuroneko voltou (@62). "Ugh" é nojo ou dor. Forma fixada no projeto para げ / げっ: `_KIFK_0025A`@61 e `FAYA_0002A`@53 (Disco 1).

**L3-1101** · MÉDIA · `_LTAM_0003A`@147 · 黒猫

- JP: 珠希がこんなに懐くなんて……意外と子守の才能があるのね、先輩
- EN: Kuroneko「For Tamaki to be so emotionally attached to you... you've got an unexpected talent with babysitting, Senpai.」
- Atual: A Tamaki se apegar tanto assim... você tem talento pra cuidar de criança, senpai.
- Proposta: **A Tamaki se apegar tanto assim... você tem um talento inesperado para cuidar de criança, senpai.**
- Layout: 1>1 cx; 2 lin; 457 | A Tamaki se apegar tanto assim... você tem um / talento inesperado para cuidar de criança, senpai.
- Motivo: O PT vigente omite o 意外と (EN "an unexpected talent"), que é a alfinetada da Kuroneko. Também troca "pra" por "para", no registro formal dela (`GLOSSARIO.md` §4).

**L3-1102** · MÉDIA · `_LTAM_0003A`@219 · 京介

- JP: だってよ
- EN: Kyousuke「You heard her.」
- ES: 「Ya la oyeron.」
- Atual: Ela disse.
- Proposta: **Vocês ouviram.**
- Layout: 1>1 cx; 1 lin; 153
- Motivo: だってよ passa adiante, aos outros, o convite da Tamaki (@192): EN "You heard her", ES "Ya la oyeron". "Ela disse." fica truncado, sem objeto. O Disco 1 traduz o mesmo uso por "Ouviu, Kuroneko?" (`CKUR_0107A`@33).

**L3-1103** · MÉDIA · `_LTAM_0003A`@241 · 珠希

- JP: おねぇちゃんは――ねこ！
- EN: Tamaki「Onee-chan is... a cat!」
- ES: 「Onee-chan es... un gato!」
- Atual: A irmã é — o gato!
- Proposta: **A Onee-chan é — o gato!**
- Layout: 1>1 cx; 1 lin; 242
- Motivo: O `GLOSSARIO.md` (§4) fixa "Onee-chan" para a Tamaki se referir à Hinata, como em `CKUR_0168A`@17 (Disco 1). "A irmã" fica sem dono e destoa de "A Nee-sama é o bebê!" (@249). O travessão fica.

**L3-1104** · LEVE · `_LTAM_0003A`@245 · 日向

- JP: あたし猫なんだ！
- EN: Hinata「I'm a cat?!」
- ES: 「Yo soy un gato?!」
- Atual: Eu sou o gato!
- Proposta: **Então eu sou o gato!**
- Layout: 1>1 cx; 1 lin; 203
- Motivo: あたし猫なんだ！ é a surpresa de quem acaba de saber o papel que recebeu (EN "I'm a cat?!"). "Eu sou o gato!" se lê como se ela escolhesse o papel. Mesmo critério de L3-1069, aprovada.

**L3-1105** · MÉDIA · `_LTAM_0003A`@247 · 日向

- JP: ……いいけどさ
- EN: Hinata「...I'm okay with it though.」
- ES: 「...Aunque me parece bien.」
- Atual: ......Tudo bem, mas.
- Proposta: **......Por mim, tudo bem.**
- Layout: 1>1 cx; 1 lin; 226
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento. いいけどさ é aceitar com ressalva. Mesmo achado de L3-214 e L3-219, aprovadas. As reticências e o ponto ficam.

**L3-1106** · LEVE · `_LTAM_0003A`@255 · 黒猫

- JP: ……な……この私が……赤ちゃん、ですって……
- EN: Kuroneko「...What... me... a baby...」
- ES: 「...Qué... yo... un bebé...」
- Atual: ......O quê... eu... o bebê...
- Proposta: **......O quê... logo eu... o bebê...**
- Layout: 1>1 cx; 1 lin; 289
- Motivo: この私が é a altivez ferida da Kuroneko ("logo eu"). Só "eu" perde a ênfase, que é a graça da fala. As pausas ficam.

**L3-1107** · MÉDIA · `_LTAM_0003A`@310 · 珠希

- JP: えへへ……きょうはたくさんあそんでもらって、うれしいです
- EN: Tamaki「Ehehe... I'm so happy we can play a lot today.」
- ES: 「Ehehe... estoy muy feliz de que hoy podamos jugar mucho.」
- Atual: Hehe... hoje brincaram muito comigo, que bom.
- Proposta: **Hehe... hoje vocês brincaram bastante comigo, estou feliz.**
- Layout: 1>1 cx; 2 lin; 432 | Hehe... hoje vocês brincaram bastante comigo, / estou feliz.
- Motivo: "Brincaram muito comigo", sem sujeito, se lê como sujeito indeterminado, e ela fala com os próprios que brincaram. うれしいです é o que a Tamaki sente; "que bom" vira comentário genérico. "Bastante" segue a fala dela na @109.
