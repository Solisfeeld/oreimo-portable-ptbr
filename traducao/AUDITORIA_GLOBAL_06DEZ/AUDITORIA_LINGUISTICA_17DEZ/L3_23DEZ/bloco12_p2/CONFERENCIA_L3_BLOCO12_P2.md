# L3, bloco 12, parte 2: rota Kanako (`_KIFK_0005A` a `_KIFK_0009A`) — 24/12/2026

**Estado: 27 propostas (L3-925 a L3-951) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B12_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 402 falas L3 (MAPA_L3) + 5 títulos = 407 registros. Cenas: 0005A 130, 0006T 31, 0007A 51, 0008A 87, 0009A 103. O `COBERTURA_L3_BLOCO12_P2.tsv` tem 415 linhas: os 407 registros e mais 8 "EXCLUÍDA" (3 reservadas e 6 T-5, com 1 sobreposição em `_KIFK_0007A`@120). Não há avisos de interface. Bate com o pedido.
* **Alcance real da leitura:** das 402 falas, 130 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 272 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das reservadas e das T-5 também não foi exibido. Em `_KIFK_0007A` só 6 falas eram elegíveis.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 3, mas os arquivos `traducao/disco2/revisao_humana/_KIFK_0005A` a `_KIFK_0009A.tsv` listam 137 unidades (30 + 18 + 48 + 21 + 20): as 3 reservadas, o título `_KIFK_0007A`@1, 3 T-5 não reservadas (`_KIFK_0007A`@121, `_KIFK_0008A`@143, `_KIFK_0009A`@37) e 130 falas L3 importadas na A6, sem aprovação humana registrada. Nenhuma recebeu proposta.
* Reservadas (MAPA_L3), intocadas (3): `_KIFK_0006T` @60, @63; `_KIFK_0007A` @120.
* T-5, intocadas (6): `_KIFK_0007A` @120, @121; `_KIFK_0008A` @143; `_KIFK_0009A` @37, @90, @149.
* Separadas por critério desta leitura, sem proposta (28):
  * falas curtas de reação, vizinhas do `revisao_humana/`: `_KIFK_0005A` @152, @204, @205; `_KIFK_0006T` @32, @33; `_KIFK_0007A` @43, @117, @119, @127; `_KIFK_0008A` @132; `_KIFK_0009A` @84, @101, @215;
  * contexto de namoro com personagem menor de idade, ou fala vizinha: `_KIFK_0005A` @22, @23; `_KIFK_0008A` @18, @21, @22, @23, @24, @25, @26, @27, @28, @131; `_KIFK_0009A` @31, @52, @53.
* Propostas: 27 (0 graves, 8 médias, 19 leves): 0005A 9, 0006T 3, 0007A 0, 0008A 4, 0009A 11. `ST: rev1` preservado.
* Pontuação: reticências iniciais, travessões e sinal final iguais aos vigentes em todas (conferido por script). Só a L3-947 muda pontuação interna ("!" para "!?"), com motivo registrado.
* Títulos: os 5 são iguais no `envpsp.tsv` (`_KIFK_0005A` 5793; `_KIFK_0006T` 5797; `_KIFK_0007A` 5801; `_KIFK_0008A` 5805; `_KIFK_0009A` 5809); nenhuma proposta. O `_KIFK_0007A`@1 está no `revisao_humana/` e foi só comparado por script.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 465). O medidor reproduziu 12 dos 12 valores registrados na parte 1.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **L3-948 ("Ih"):** a fala não está no `revisao_humana/` e é susto, não nojo; alinhada a L3-917 e L3-919, como pedido. Aprovada. `_KIFK_0025A`@61, fora deste escopo, continua com "Eca" e fica anotado para o bloco 13, parte 2.
* **L3-927 + L3-929 (誤解):** mesma regra do `GLOSSARIO.md`; aprovadas juntas.
* **L3-947:** única que muda pontuação ("!" interno para "!?"; sinal final preservado). Aprovada.
* **L3-941 ("querido"):** a @94 mantém "mãe" na boca do Daisuke, forma usada no projeto. Aprovada. `_JDAI_0001A`@254 também usa "pai" para o marido; só registrado.
* **L3-930 (`_KIFK_0005A`@208):** aprovada; na decisão editorial, a continuidade com a @210 ("mangaká?") foi conferida.

## Separada com possível correção (decisão humana)

Intocada nesta aplicação; fica para a auditoria `RH_B12`.

* `_KIFK_0009A`@53: "aqui fora da casa" põe quem fala do lado de fora, e o Kyousuke está à mesa com a família.

## Lidos e mantidos de propósito

* `_KIFK_0005A`@69: "Bem-vindaaa" para おかえりー, igual a `_KIFK_0017A`@26.
* `_KIFK_0005A`@76 e @92: "aquela voz agora" nas duas, frase incompleta como no JP.
* `_KIFK_0005A`@98 e @99: "a minha irmã" / "I-irmã?" para 姉貴 em 3ª pessoa, conforme o `GLOSSARIO.md`; "Aneki" no chamado (@266).
* `_KIFK_0005A`@138 e @223: "Pensando bem" para そういえば, padrão do projeto.
* `_KIFK_0005A`@141 e @158: "cortada" para ツッコミ, nas duas falas.
* `_KIFK_0005A`@151: "mestre" para ご主人さま, forma das maids no projeto.
* `_KIFK_0008A`@80: igual a `_KIFK_0005A`@56, que a cena relembra.
* `_KIFK_0008A`@102: "Assim você me ajuda" é seco, mas claro.
* `_KIFK_0009A`@221: "É, é..." para あ、あのぉ, próximo de `_DSAO_0003T`@46 e `_DSAO_0006A`@213.

**Fora do escopo, só registrado:** `AKYO_0145A`@629 (Disco 1) também tem "uns um ano" (L3-926); `_KIFK_0016A`@59 também perde o gaguejo de は、はぁ (L3-944).

## Propostas

### `_KIFK_0005A`

**L3-925** · LEVE · `_KIFK_0005A`@127 · narração (Kyousuke)

- JP: この人も加奈子みたいに、猫を被ってたりして。
- EN: This person is like Kanako, feigning friendliness.
- ES: Esta persona es como Kanako, fingiendo amabilidad.
- Atual: Vai ver ela também esconde o jogo, que nem a Kanako.
- Proposta: **Vai ver ela também faz pose de boa moça, que nem a Kanako.**
- Layout: 1>1 cx; 2 lin; 377 | Vai ver ela também faz pose de boa moça, / que nem a Kanako.
- Motivo: 猫を被る = fingir-se de boazinha (EN "feigning friendliness"). "Esconde o jogo" em PT é ocultar as intenções, outro sentido. "Fazer pose de boa moça/boazinha" já traduz a expressão em `_KIFK_0009A`@124 e `_BKIR_0019A`@154.

**L3-926** · MÉDIA · `_KIFK_0005A`@139 · きらら

- JP: 一年と二ヶ月くらい前でしたっけ？
- EN: Kirara「About a year and two months ago was it?」
- ES: 「Fue hace un año y dos meses, verdad?」
- Atual: Foi uns um ano e dois meses atrás?
- Proposta: **Foi há mais ou menos um ano e dois meses?**
- Layout: 1>1 cx; 1 lin; 416
- Motivo: Erro de concordância: "uns um ano" não existe em PT. くらい前 = há mais ou menos (EN "About a year and two months ago").

**L3-927** · MÉDIA · `_KIFK_0005A`@154 · 京介

- JP: 違う誤解だ聞いてくれ！
- EN: Kyousuke「You're wrong it's a misunderstanding listen to me!」
- ES: 「Te equivocas es un malentendido escúchame!」
- Atual: Não, é mal-entendido, me escuta!
- Proposta: **Não, é um mal-entendido, me escuta!**
- Layout: 1>1 cx; 1 lin; 351
- Motivo: O `GLOSSARIO.md` fixa 誤解 predicativo como "é um mal-entendido", com artigo. Mesmo caso de L3-147 e L3-235, aprovadas.

**L3-928** · LEVE · `_KIFK_0005A`@155 · 京介

- JP: マジ勘弁してくださいよ！　なに？　この前といい今といい、あんた俺の世間体を破壊するのが趣味なんすか？
- EN: Kyousuke「Give me a break, seriously! What? It's the same last time and even now, is destroying my reputation your hobby?!」
- Atual: Me poupa, sério! O quê? Outro dia e agora: é hobby seu destruir a minha reputação?
- Proposta: **Me poupa, sério! Qual é? Outro dia e agora de novo: é hobby seu destruir a minha reputação?**
- Layout: 1>1 cx; 2 lin; 464 | Me poupa, sério! Qual é? Outro dia e agora / de novo: é hobby seu destruir a minha reputação?
- Motivo: "O quê? Outro dia e agora:" é decalque de なに？　この前といい今といい e fica truncado. "Qual é?" traz a indignação, e "agora de novo" diz que é a segunda vez, que é a queixa dele.

**L3-929** · MÉDIA · `_KIFK_0005A`@197 · 彼方

- JP: そっか、誤解だったみたいだね～。ごめんごめん
- EN: Kanata「I see, looks like it was a misunderstanding~. Sorry sorry~~」
- Atual: Ah, então foi mal-entendido~. Desculpa, desculpa.
- Proposta: **Ah, então foi um mal-entendido~. Desculpa, desculpa.**
- Layout: 1>1 cx; 2 lin; 321 | Ah, então foi um mal-entendido~. / Desculpa, desculpa.
- Motivo: Mesma regra da L3-927: 誤解 predicativo leva artigo. Com esta e a L3-927, não sobra nas falas consultadas dos dois discos nenhum "é/foi mal-entendido" sem artigo.

**L3-930** · LEVE · `_KIFK_0005A`@208 · 京介

- JP: お姉さんは、その――もしかして
- EN: Kyousuke「Could it be, Onee-san is...」
- ES: 「Podría ser que Onee-san sea...」
- Atual: A senhora é... por acaso...
- Proposta: **Você é... por acaso...**
- Layout: 1>1 cx; 1 lin; 200
- Motivo: お姉さん aqui é só a forma de se dirigir à Kanata, que é jovem (@120, "Que fofa!"). "A senhora" em PT a envelhece. O Kyousuke a trata por "você" em `_DSAO_0014A`@257 e `_DSAO_0016A`@186. A frase continua na @210.

**L3-931** · LEVE · `_KIFK_0005A`@223 · narração (Kyousuke)

- JP: そういえばこの人には、くららさんの他にもたくさん妹がいて、みんなそっくりの顔をしているのだ。
- EN: Come to think of it, this person has other little sisters besides Kurara-san, all of them sharing the exact same face.
- Atual: Pensando bem, além da Kurara-san, essa moça tem um monte de irmãs, todas parecidas.
- Proposta: **Pensando bem, além da Kurara-san, essa moça tem um monte de irmãs, todas com a mesma cara.**
- Layout: 1>1 cx; 2 lin; 456 | Pensando bem, além da Kurara-san, essa moça tem / um monte de irmãs, todas com a mesma cara.
- Motivo: そっくりの顔 = o mesmo rosto (EN "the exact same face"). "Todas parecidas" enfraquece e perde a piada das irmãs idênticas.

**L3-932** · LEVE · `_KIFK_0005A`@256 · 京介

- JP: お邪魔しましたー
- EN: Kyousuke「Thanks for having me over.」
- ES: 「Gracias por recibirme.」
- Atual: Obrigado pela recepção.
- Proposta: **Obrigado por me receber.**
- Layout: 1>1 cx; 1 lin; 249
- Motivo: お邪魔しました é a despedida de quem sai da casa de alguém (EN "Thanks for having me over", ES "Gracias por recibirme"). "Recepção" em PT é cerimônia ou balcão. O "De nada" da @258 continua respondendo bem.

**L3-933** · MÉDIA · `_KIFK_0005A`@260 · narração (Kyousuke)

- JP: また来ることも……あるだろう、きっと。
- EN: I'll surely be coming over again... For sure.
- ES: Seguramente vendré otra vez... Seguro.
- Atual: Vou voltar... aqui, com certeza.
- Proposta: **Ainda vou voltar aqui... com certeza.**
- Layout: 1>1 cx; 1 lin; 323
- Motivo: "Vou voltar... aqui, com certeza." põe a pausa entre o verbo e o lugar, onde ela não faz sentido. No JP a pausa vem antes da conclusão (また来ることも……あるだろう、きっと).

### `_KIFK_0006T`

**L3-934** · MÉDIA · `_KIFK_0006T`@25 · 加奈子

- JP: おう。悪かったな、うるせー姉貴で
- EN: Kanako「Sure. Sorry about my noisy Aneki.」
- ES: 「Claro. Perdón por mi Aneki tan ruidosa.」
- Atual: De nada. Foi mal pela irmã barulhenta.
- Proposta: **De nada. Foi mal pela minha irmã barulhenta.**
- Layout: 1>1 cx; 1 lin; 420
- Motivo: 姉貴 é a irmã da própria Kanako (EN "my noisy Aneki", ES "mi Aneki"), e o `GLOSSARIO.md` (§4) fixa "a minha irmã" em 3ª pessoa. Sem o possessivo, não se sabe de quem é a irmã. Mesmo caso de L3-120 e L3-244, aprovadas.

**L3-935** · LEVE · `_KIFK_0006T`@29 · narração (Kyousuke)

- JP: 性格はちょいとチャラいけどな。
- EN: Personality is kinda meh, though.
- ES: La personalidad es algo meh, aunque.
- Atual: O jeito é meio descolado demais, mas.
- Proposta: **Se bem que o jeito dela é um pouco descolado demais.**
- Layout: 1>1 cx; 2 lin; 323 | Se bem que o jeito dela é um pouco / descolado demais.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento (mesmo achado de L3-102, L3-143 e L3-214, aprovadas). "Se bem que" traz a ressalva do けどな. "Descolado" para チャラい fica, como em `_DSAO_0014A`@112.

**L3-936** · LEVE · `_KIFK_0006T`@86 · 加奈子

- JP: ……そーだけどぉ
- EN: Kanako「Yeah, but...」
- ES: 「Sí, pero...」
- Atual: ......Isso é verdade, mas.
- Proposta: **......Isso até que é verdade.**
- Layout: 1>1 cx; 1 lin; 254
- Motivo: Mesmo achado da L3-935: ", mas." solto no fim. "Até que é" mantém a concessão contrariada do そーだけどぉ. O sinal final não muda.

### `_KIFK_0007A`

0 propostas.

### `_KIFK_0008A`

**L3-937** · LEVE · `_KIFK_0008A`@40 · 加奈子

- JP: でさー
- EN: Kanako「So anyway-」
- ES: 「Así que de todos modos-」
- Atual: E aí~
- Proposta: **Então~**
- Layout: 1>1 cx; 1 lin; 82
- Motivo: でさー retoma a conversa de onde parou (EN "So anyway"), e a graça é ela continuar falando de dentro do banheiro. "E aí~" em PT se lê como cumprimento ou pergunta.

**L3-938** · MÉDIA · `_KIFK_0008A`@57 · 彼方

- JP: ――あたしたち、親と仲が悪くてさ。で――いま姉妹で二人暮らししてんだよね
- EN: Kanata「-We're on bad terms with our parents, see. So, we siblings are living with just the two of us.」
- Atual: —A gente não se dá bem com os pais. E aí — agora a gente mora só nós duas, irmãs.
- Proposta: **—A gente não se dá bem com os nossos pais. E aí — agora a gente mora junto, só as duas irmãs.**
- Layout: 1>1 cx; 2 lin; 465 | —A gente não se dá bem com os nossos pais. E aí / — agora a gente mora junto, só as duas irmãs.
- Motivo: "A gente mora só nós duas, irmãs" tem dois sujeitos e não fecha em PT. "Com os pais", sem possessivo, também fica vago. Os travessões ficam.

**L3-939** · LEVE · `_KIFK_0008A`@101 · narração (Kyousuke)

- JP: 複雑な家庭環境――か。
- EN: "Complicated family background", huh.
- ES: "Antecedentes familiares complicados", eh.
- Atual: Ambiente familiar complicado — é.
- Proposta: **Ambiente familiar complicado — hein.**
- Layout: 1>1 cx; 1 lin; 337
- Motivo: O か final é de quem repete, pensativo, o que ouviu (EN "huh"). "— é." fica truncado. Mesmo caso de L3-586, aprovada. O travessão fica.

**L3-940** · LEVE · `_KIFK_0008A`@108 · 京介

- JP: フォローします、俺が
- EN: Kyousuke「I'll back her up.」
- ES: 「La respaldaré.」
- Atual: Eu dou apoio.
- Proposta: **Eu dou uma força pra ela.**
- Layout: 1>1 cx; 1 lin; 245
- Motivo: フォローします é amparar a Kanako diante da família (EN "I'll back her up"). "Eu dou apoio", sem objeto, não diz a quem. "Dar uma força" já traduz フォロー em `_KIFK_0009A`@186.

### `_KIFK_0009A`

**L3-941** · LEVE · `_KIFK_0009A`@95 · 佳乃

- JP: お父さんこそ
- EN: Yoshino「You too, Dear.」
- ES: 「Tú también, Querido.」
- Atual: Você também, pai.
- Proposta: **Você também, querido.**
- Layout: 1>1 cx; 1 lin; 225
- Motivo: A Yoshino chama o marido de "querido" nesta mesma cena (@166 e @223), como registra a `NT:` da @166. É também a forma mais usada no projeto (`_KIFK_0024A`@55, @142 e @217; `EMAN_0080E`@15). "Pai", depois de o Daisuke falar com ela, confunde com a fala de um filho.

**L3-942** · LEVE · `_KIFK_0009A`@131 · 加奈子

- JP: ……あ、あれ
- EN: Kanako「...H-Huh?」
- ES: 「...E-Eh?」
- Atual: ......Ué...
- Proposta: **......U-ué...**
- Layout: 1>1 cx; 1 lin; 106
- Motivo: O JP gagueja (あ、あれ), e EN e ES mantêm ("H-Huh?", "E-Eh?"). O projeto usa "U-ué" em `FAYA_0005A`@147, `FAYA_0013A`@57 e `_FAYA_0028A`@129. Mesmo critério de L3-212 e L3-232, aprovadas.

**L3-943** · LEVE · `_KIFK_0009A`@132 · 加奈子

- JP: ……おい、すべったんじゃね？
- EN: Kanako「...Hey, I just fucked up, didn't I?」
- ES: 「...Oye, la cagué, no fue así?」
- Atual: ......Ei, não deu errado, não?
- Proposta: **......Ei, acho que deu errado, né?**
- Layout: 1>1 cx; 1 lin; 299
- Motivo: すべったんじゃね？ = ela desconfia que a entrada foi um fiasco. "Não deu errado, não?" tem negação dupla e deixa ambíguo o "parece que sim" da @133.

**L3-944** · LEVE · `_KIFK_0009A`@141 · 加奈子

- JP: は、はぁ
- EN: Kanako「H-Huh.」
- ES: 「H-Huh.」
- Atual: Ah, tá.
- Proposta: **A-ah, tá.**
- Layout: 1>1 cx; 1 lin; 93
- Motivo: O JP gagueja (は、はぁ), e EN e ES mantêm ("H-Huh"). É o nervosismo que o Daisuke comenta na @143. Mesmo critério da L3-942.

**L3-945** · LEVE · `_KIFK_0009A`@143 · 大介

- JP: そうかたくならず、普通に話してくれ
- EN: Daisuke「No need to be so tense, speak normally.」
- ES: 「No hay necesidad de estar tan tensa, habla normal.」
- Atual: Não fique tão rígida; fale normalmente.
- Proposta: **Não fique tão tensa; fale normalmente.**
- Layout: 1>1 cx; 1 lin; 363
- Motivo: かたくなる = ficar tensa (EN "so tense", ES "tan tensa"). "Rígida", dito de pessoa, se lê como severa.

**L3-946** · MÉDIA · `_KIFK_0009A`@147 · narração (Kyousuke)

- JP: ……うお、一発で見破られてるじゃねーか。
- EN: ...Whoa, it was seen through instantly, wasn't it?
- ES: ...Whoa, fue vista a través instantáneamente, no fue así?
- Atual: ......Uou, desmascarou de primeira.
- Proposta: **......Uou, ela foi desmascarada de primeira.**
- Layout: 1>1 cx; 1 lin; 375
- Motivo: O JP é passivo (見破られてる): quem foi desmascarada é a Kanako. "Desmascarou de primeira", sem sujeito nem objeto, se lê como se ela tivesse desmascarado alguém.

**L3-947** · LEVE · `_KIFK_0009A`@154 · 加奈子

- JP: マジッスかー！　じゃー普通に話しまーーす
- EN: Kanako「For real?! I'll just talk normally then~」
- ES: 「En serio?! Entonces solo hablaré normal~」
- Atual: Sério! Então vou falar normal!
- Proposta: **Sério!? Então vou falar normal!**
- Layout: 1>1 cx; 1 lin; 289
- Motivo: マジッスか é pergunta de surpresa (EN "For real?!", ES "En serio?!"). "Sério!", sem "?", se lê como "estou falando sério". Muda a pontuação interna: "!" vira "!?". O sinal final não muda.

**L3-948** · MÉDIA · `_KIFK_0009A`@156 · 京介

- JP: ……げ
- EN: Kyousuke「...Geh.」
- ES: 「...Geh.」
- Atual: ......Eca.
- Proposta: **......Ih.**
- Layout: 1>1 cx; 1 lin; 70
- Motivo: げ é o susto do Kyousuke ao ouvir a Kanako largar a pose diante do pai dele, não nojo. "Ih" é a forma aprovada para a mesma interjeição em L3-917 e L3-919. A fala não está no `revisao_humana/`.

**L3-949** · LEVE · `_KIFK_0009A`@197 · 大介

- JP: ……演技が得意とのことだが、部活動か何かかね？
- EN: Daisuke「...About your acting specialty, did you mean your club activities or something?」
- Atual: ......Disse que é boa em atuar; faz algum clube?
- Proposta: **......Disse que é boa em atuar; participa de algum clube da escola?**
- Layout: 1>1 cx; 2 lin; 451 | ......Disse que é boa em atuar; participa de algum / clube da escola?
- Motivo: 部活動 = atividade de clube escolar (EN "club activities"). "Faz algum clube" não é combinação do PT; o projeto usa "participa de clube" em `AKYO_0040A`@27.

**L3-950** · LEVE · `_KIFK_0009A`@200 · 加奈子

- JP: 歌ってぇ、踊ってぇ、女優としても活躍するよてーだから
- EN: Kanako「Since I plan on singing, dancing, and becoming an actress.」
- Atual: Cantar, dançar e também atuar como atriz, é o plano.
- Proposta: **O plano é cantar, dançar e também brilhar como atriz.**
- Layout: 1>1 cx; 2 lin; 393 | O plano é cantar, dançar e também brilhar / como atriz.
- Motivo: "Atuar como atriz" é pleonasmo, e "é o plano" fica solto depois da vírgula. 活躍する já é "brilhar" em `AKYO_0048A`@95.

**L3-951** · LEVE · `_KIFK_0009A`@207 · narração (Kyousuke)

- JP: ありのままを見せなくちゃ意味がないという考え方もある。
- EN: I'll think of it as "There's no point in this if they didn't see her true self".
- Atual: Também dá pra pensar que, se não mostrar como é de verdade, não faz sentido.
- Proposta: **Também dá pra pensar que, se ela não se mostrar como é de verdade, não faz sentido.**
- Layout: 1>1 cx; 2 lin; 444 | Também dá pra pensar que, se ela não se mostrar / como é de verdade, não faz sentido.
- Motivo: "Se não mostrar como é" não diz quem mostra nem o quê. É a Kanako (EN "if they didn't see her true self"), e falta o pronome de "mostrar-se".
