# L3, bloco 13, parte 2: rota Kanako (`_KIFK_0025A` a `_KIFK_0032A`) — 24/12/2026

**Estado: 22 propostas (L3-988 a L3-1009) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B13_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** Restante do bloco 13 (`_KIFK_0033T` a `_KIFK_0039E`) a ler.

* Cobertura: 331 falas L3 (MAPA_L3) + 8 títulos = 339 registros. Cenas: 0025A 39, 0026A 40, 0027A 51, 0028T 40, 0029A 49, 0030T 17, 0031A 9, 0032A 86. O `COBERTURA_L3_BLOCO13_P2.tsv` tem 447 linhas: os 339 registros e mais 108 "EXCLUÍDA" (100 reservadas e 15 T-5, com 7 sobreposições). Não há avisos de interface. Bate com o pedido.
* **Alcance real da leitura:** das 331 falas, 51 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 280 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das reservadas e das T-5 também não foi exibido. Em `_KIFK_0026A` só 11 falas eram elegíveis, em `_KIFK_0030T` 17 e em `_KIFK_0031A` 9.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 100, mas os arquivos `traducao/disco2/revisao_humana/` destas cenas listam 155 unidades (0 + 30 + 21 + 0 + 1 + 35 + 67 + 1): as 100 reservadas, 3 títulos (`_KIFK_0026A`@1, `_KIFK_0030T`@1 e `_KIFK_0031A`@1), 1 T-5 não reservada (`_KIFK_0027A` @64) e 51 falas L3. Nenhuma recebeu proposta.
* Reservadas (MAPA_L3), intocadas (100): `_KIFK_0030T` @39, @56, @59, @61, @64, @65, @66, @67, @68, @69, @72, @77, @79, @80, @81, @83, @84, @86, @87, @89, @91, @92, @95, @98, @99, @101, @104, @105, @107, @109, @110, @112, @114, @115; `_KIFK_0031A` @17, @19, @20, @22, @23, @25, @26, @28, @29, @30, @31, @32, @38, @40, @41, @43, @44, @50, @51, @53, @54, @55, @57, @58, @59, @60, @62, @63, @65, @66, @67, @73, @75, @76, @77, @78, @79, @80, @86, @87, @93, @94, @95, @96, @97, @98, @99, @105, @106, @107, @109, @113, @114, @116, @117, @119, @120, @122, @123, @125, @126, @127, @128, @130, @132, @143.
* T-5, intocadas (15): `_KIFK_0025A` @50, @58, @75; `_KIFK_0027A` @64; `_KIFK_0029A` @186; `_KIFK_0030T` @30, @105; `_KIFK_0031A` @65, @86, @87, @117, @130, @132; `_KIFK_0032A` @183, @185.
* Separadas por critério desta leitura, sem proposta (16):
  * reticências vizinhas do `revisao_humana/` (12): `_KIFK_0026A` @32, @83, @120, @153, @185, @200; `_KIFK_0027A` @46; `_KIFK_0030T` @62, @76, @88, @94, @102;
  * lembrança com menção a jogo erótico e personagem menor de idade (4): `_KIFK_0029A` @138, @144, @145, @151.
* Propostas: 22 (0 graves, 7 médias, 15 leves): 0025A 3, 0026A 0, 0027A 4, 0028T 1, 0029A 2, 0030T 1, 0031A 1, 0032A 10. `ST: rev1` preservado.
* Pontuação: reticências, travessões, aspas e sinal final conferidos por script. Só a L3-999 muda o sinal final ("." para "?"), e a L3-996 tira um ponto interno; motivos registrados.
* Títulos: os 8 são iguais no `envpsp.tsv` (`_KIFK_0025A` 5873; `_KIFK_0026A` 5877; `_KIFK_0027A` 5881; `_KIFK_0028T` 5885; `_KIFK_0029A` 5889; `_KIFK_0030T` 5893; `_KIFK_0031A` 5897; `_KIFK_0032A` 5901); nenhuma proposta. Os de `_KIFK_0026A`, `_KIFK_0030T` e `_KIFK_0031A` estão no `revisao_humana/` e foram só comparados por script.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 469). O medidor reproduziu 19 dos 19 valores registrados na parte 1.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **L3-993 + L3-997:** a mesma fala, na cena e na lembrança; aprovadas juntas.
* **L3-1000 + L3-1001:** a frase continua de uma fala para a outra; aprovadas juntas.
* **L3-988 ("Ih"):** conferência pedida; é contrariedade, não nojo. Aprovada.
* **L3-999 ("Sim?"):** única que muda o sinal final. Aprovada, assim como a L3-996, que tira um ponto interno.
* **L3-1009 ("Nós pedimos"):** o JP não diz se foi pedido ou outra forma de levá-lo; a proposta mantém o eufemismo de 〜てもらう. Aprovada.
* **Separadas para revisão humana (16) e as 155 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B13`, no encerramento do bloco 13.

## Lidos e mantidos de propósito

* `_KIFK_0026A`@35: "Cadê o celular." sem "?", como o JP, que também não pergunta (携帯携帯っと).
* `_KIFK_0027A`@178: "Fica olhando!!" é discutível, mas a fala é igual em `_KIFK_0015A`@115 e `_KIFK_0017A`@100.
* `_KIFK_0028T`@42: "aguenta, eu" para 耐えろ俺, mesma forma de "calma, eu" (`_FAYA_0031E`@41, `AKYO_0136T`@126).
* `_KIFK_0029A`@37, @43, @44 e @50: iguais a `_KIFK_0011A`@126, @133, @134 e @136, que a cena relembra.
* `_KIFK_0029A`@85: "a de preto" para 黒いの, padrão do projeto.
* `_KIFK_0029A`@239: "mano" para 兄貴, conforme a `NT:` da cena.
* `_KIFK_0032A`@128: "esse é o espírito" para その意気, forma usada nas 5 ocorrências localizadas.
* `_KIFK_0032A`@138: "Eeeca~" para うへぇ～; aqui é repulsa a estudar, não o susto de げ.

**Só registrado:** `_KIFK_0029A`@138 e @144 (separadas) relembram `FAYA_0003A`@397 e @404 (Disco 1) com texto um pouco diferente ("este jogo" / "este game"; "I-isto..." / "I-isto é...").

## Propostas

### `_KIFK_0025A`

**L3-988** · LEVE · `_KIFK_0025A`@61 · 加奈子

- JP: げ
- EN: Kanako「Geh.」
- ES: 「Guh.」
- Atual: Eca.
- Proposta: **Ih.**
- Layout: 1>1 cx; 1 lin; 40
- Motivo: げ é susto ou contrariedade: a Manami acabou de apontar o corte errado (`@60`). "Eca" é nojo. "Ih" já traduz a mesma reação em `_KIFK_0002A`@97 e `FAYA_0002A`@53 (L3-917, L3-919 e L3-948, aprovadas).

**L3-989** · LEVE · `_KIFK_0025A`@78 · 麻奈実

- JP: もっと基本からやらないと、だね。待ってて、いま、救急箱持ってくるから
- EN: Manami「Maybe we need to start from the basics again, huh? Wait here, I'll go grab a first-aid kit.」
- Atual: Precisa começar mais do básico, né. Espera, vou pegar a caixa de primeiros socorros.
- Proposta: **A gente tem que começar lá do básico, né. Espera, vou pegar a caixa de primeiros socorros.**
- Layout: 1>1 cx; 2 lin; 448 | A gente tem que começar lá do básico, né. / Espera, vou pegar a caixa de primeiros socorros.
- Motivo: "Começar mais do básico" é decalque de もっと基本から e não se diz em PT. O sentido é voltar a um ponto mais elementar (EN "start from the basics again").

**L3-990** · LEVE · `_KIFK_0025A`@80 · 麻奈実

- JP: 一区切り付いたら、次はお掃除のれくちゃーをしてあげるね
- EN: Manami「After you're done here, I'll give you a lecture on cleaning up.」
- Atual: Quando terminar esta parte, depois eu te dou uma aulinha de limpeza.
- Proposta: **Quando terminar esta parte, a próxima aulinha vai ser de limpeza.**
- Layout: 1>1 cx; 2 lin; 462 | Quando terminar esta parte, a próxima aulinha vai / ser de limpeza.
- Motivo: "Quando terminar..., depois eu te dou" marca o tempo duas vezes. 次は = a próxima: depois da cozinha, a limpeza.

### `_KIFK_0027A`

**L3-991** · LEVE · `_KIFK_0027A`@81 · 佳乃

- JP: どう？　今日の肉じゃがは
- EN: Yoshino「Well? How's the stew today?」
- ES: 「Y bien? Cómo está el guiso hoy?」
- Atual: E aí? O nikujaga de hoje?
- Proposta: **E aí? Que tal o nikujaga de hoje?**
- Layout: 1>1 cx; 1 lin; 307
- Motivo: "O nikujaga de hoje?" fica sem verbo e parece perguntar de qual nikujaga se trata. どう？ pede a opinião deles (EN "How's the stew today?").

**L3-992** · MÉDIA · `_KIFK_0027A`@124 · 佳乃

- JP: 京介の部屋をお願いしちゃおうかしら
- EN: Yoshino「I'll leave Kyousuke's room to you.」
- ES: 「Te dejaré el cuarto de Kyousuke a ti.」
- Atual: vou te pedir o quarto do Kyousuke.
- Proposta: **vou deixar o quarto do Kyousuke por sua conta.**
- Layout: 1>1 cx; 1 lin; 447
- Motivo: お願いする = encarregar a Kanako da limpeza (EN "I'll leave Kyousuke's room to you"). "Vou te pedir o quarto" se lê como pedir o quarto emprestado. Continua a frase da `@123`.

**L3-993** · LEVE · `_KIFK_0027A`@193 · 加奈子

- JP: おうっ！　隅から隅までぴっかぴかにしてやんよ！
- EN: Kanako「Yeah! I'll make every nook and cranny sparkle!」
- ES: 「Sí! Haré brillar cada rincón!」
- Atual: Isso! Vou deixar brilhando de ponta a ponta!
- Proposta: **Fechado! Vou deixar brilhando de ponta a ponta!**
- Layout: 1>1 cx; 1 lin; 453
- Motivo: おうっ！ aceita o "conto com você" da `@191`. "Isso!" em PT confirma o que o outro acertou. "Fechado!" já traduz おう！ em `CKUR_0050A`@108. Par com `_KIFK_0029A`@167, que relembra a fala.

**L3-994** · LEVE · `_KIFK_0027A`@211 · narração (Kyousuke)

- JP: こいつの最近の不機嫌っぷりと来たら。
- EN: There's this girl's foul mood as of late.
- ES: Es el mal humor de esta chica últimamente.
- Atual: Essa daqui, com o mau humor dos últimos dias.
- Proposta: **O mau humor dessa daí nos últimos dias, vou te contar.**
- Layout: 1>1 cx; 2 lin; 369 | O mau humor dessa daí nos últimos dias, / vou te contar.
- Motivo: 〜と来たら é queixa sobre o mau humor da Kirino. "Essa daqui, com o mau humor dos últimos dias." fica sem predicado e não soa como queixa. "Essa daí" para こいつ, como em `_KIFK_0031A`@159.

### `_KIFK_0028T`

**L3-995** · LEVE · `_KIFK_0028T`@68 · 京介

- JP: おまえが感じ悪くしてたら、加奈子がかわいそうだろうが
- EN: Kyousuke「If you're in a foul mood, it makes Kanako feel bad, you know.」
- Atual: Se você fica antipática, a Kanako fica numa situação chata, né?
- Proposta: **Com você antipática desse jeito, coitada da Kanako, né?**
- Layout: 1>1 cx; 2 lin; 375 | Com você antipática desse jeito, coitada / da Kanako, né?
- Motivo: かわいそう = dá pena da Kanako. "Fica numa situação chata" troca a pena por incômodo, e o PT vigente repete "fica" duas vezes.

### `_KIFK_0029A`

**L3-996** · LEVE · `_KIFK_0029A`@82 · 桐乃

- JP: 分かってるよ。あんたの言いたいことは
- EN: Kirino「I know what you want to say.」
- ES: 「Sé lo que quieres decir.」
- Atual: Eu sei. O que você quer dizer.
- Proposta: **Eu sei o que você quer dizer.**
- Layout: 1>1 cx; 1 lin; 273
- Motivo: O PT vigente segue a ordem invertida do JP, e "O que você quer dizer." isolado se lê como pergunta. EN e ES têm uma frase só. Muda a pontuação interna (sai um ponto); o sinal final fica.

**L3-997** · LEVE · `_KIFK_0029A`@167 · 加奈子

- JP: おうっ！　隅から隅までぴっかぴかにしてやんよ！
- EN: Kanako「Yeah! I'll make every nook and cranny sparkle!」
- ES: 「Sí! Haré brillar cada rincón!」
- Atual: Isso! Vou deixar brilhando de ponta a ponta!
- Proposta: **Fechado! Vou deixar brilhando de ponta a ponta!**
- Layout: 1>1 cx; 1 lin; 453
- Motivo: Lembrança de `_KIFK_0027A`@193: os dois textos têm de ser iguais.

### `_KIFK_0030T`

**L3-998** · LEVE · `_KIFK_0030T`@38 · 京介

- JP: えーと、掃除をしてくれんのはありがたいんだが――
- EN: Kyousuke「Well, I'm grateful that you want to clean up, but...」
- ES: 「Bueno, agradezco que quieras limpiar, pero...」
- Atual: É, eu agradeço você fazer a faxina, mas—
- Proposta: **Hã, eu agradeço por você fazer a faxina, mas—**
- Layout: 1>1 cx; 1 lin; 432
- Motivo: Regência: agradece-se por algo. えーと é hesitação, e "É," no começo se lê como "sim"; "Hã," é a forma mais usada no projeto (ex.: `EMAN_0046A`@32).

### `_KIFK_0031A`

**L3-999** · MÉDIA · `_KIFK_0031A`@156 · 京介

- JP: ――はい
- EN: Kyousuke「...Yes?」
- ES: 「...Sí?」
- Atual: —Pode entrar.
- Proposta: **—Sim?**
- Layout: 1>1 cx; 1 lin; 78
- Motivo: はい só responde à batida na porta (EN "Yes?", ES "Sí?"). "Pode entrar" contradiz a `@160` ("Espera, já vou abrir"). Muda o sinal final de "." para "?", porque em PT "Sim." seria uma afirmação; `BKIR_0045A`@16 já usa "Sim?".

### `_KIFK_0032A`

**L3-1000** · MÉDIA · `_KIFK_0032A`@69 · 加奈子

- JP: 最初はそりゃ、お人好しすぎてうさんくせーって思ってたけど
- EN: Kanako「It's true, at first I thought you were so softhearted that it was suspicious, but...」
- Atual: No começo, claro, eu achava suspeito alguém ser boazinha demais,
- Proposta: **No começo, claro, eu te achava suspeita, de tão boazinha,**
- Layout: 1>1 cx; 2 lin; 379 | No começo, claro, eu te achava suspeita, / de tão boazinha,
- Motivo: Concordância: "alguém ser boazinha". Além disso, "alguém" generaliza, e a Kanako fala da própria Manami (EN "I thought you were so softhearted that it was suspicious"). A frase continua na `@70`.

**L3-1001** · MÉDIA · `_KIFK_0032A`@70 · 加奈子

- JP: でも、違うじゃん。師匠、そんな人じゃねーし
- EN: Kanako「But I was wrong. Master's not that kind of person.」
- ES: 「Pero estaba equivocada. Maestra no es ese tipo de persona.」
- Atual: mas não é isso, né? A mestra não é desse tipo.
- Proposta: **mas não é isso, né? Você não é desse tipo, mestra.**
- Layout: 1>1 cx; 1 lin; 469
- Motivo: A Kanako fala com a própria Manami; "A mestra não é desse tipo" soa como se falasse dela a outra pessoa. Vocativo e 2ª pessoa, como na `@87` e na `@90` e em L3-172, aprovada.

**L3-1002** · LEVE · `_KIFK_0032A`@106 · 麻奈実

- JP: わたしにだって、企んでることくらいあるんだから
- EN: Manami「I too have schemed about things before.」
- ES: 「Yo también he tramado cosas antes.」
- Atual: Até eu tenho as minhas tramas.
- Proposta: **Até eu ando tramando as minhas coisas.**
- Layout: 1>1 cx; 1 lin; 377
- Motivo: "Tramas" em PT são enredos ou tecidos, não planos. O verbo retoma o "tramando alguma coisa" da Kanako (`@87`) e prepara a `@121`.

**L3-1003** · LEVE · `_KIFK_0032A`@118 · 加奈子

- JP: ――へえ
- EN: Kanako「...Oh yeah?」
- ES: 「...Ah, sí?」
- Atual: —Hã.
- Proposta: **—Hmm.**
- Layout: 1>1 cx; 1 lin; 89
- Motivo: へえ mostra interesse, e a `@119` completa: "Interessante." "Hã." em PT é não ter entendido, sentido que a mesma cena usa na `@179`. "Hmm." já traduz へえ em `KIFK_0003E`@28 e `FAYA_0030A`@206.

**L3-1004** · LEVE · `_KIFK_0032A`@169 · 加奈子

- JP: なんだあやせかよ
- EN: Kanako「Oh, it's just Ayase.」
- ES: 「Oh, es solo Ayase.」
- Atual: Ah, é a Ayase.
- Proposta: **Ah, é só a Ayase.**
- Layout: 1>1 cx; 1 lin; 169
- Motivo: なんだ…かよ é decepção: ela esperava o Kyousuke (`@166`). O PT vigente perde isso (EN "it's just Ayase", ES "es solo Ayase").

**L3-1005** · MÉDIA · `_KIFK_0032A`@176 · ？？

- JP: ――忌まわしき幻想にとらわれしものに告げる
- EN: ??「To the one imprisoned in abominable illusions...」
- ES: 「Para aquel encarcelado en ilusiones abominables...」
- Atual: —Comunico-me com aquela presa a uma ilusão maldita.
- Proposta: **—Dirijo-me àquela que está presa a uma ilusão maldita.**
- Layout: 1>1 cx; 2 lin; 318 | —Dirijo-me àquela que está presa / a uma ilusão maldita.
- Motivo: "Aquela presa" se lê primeiro como substantivo (a presa de um caçador), e "comunico-me com" soa como relato. 告げる é dirigir a palavra a alguém. O tom solene fica.

**L3-1006** · LEVE · `_KIFK_0032A`@192 · 加奈子

- JP: な、なんか頭おかしいやつから電話かかってきて！
- EN: Kanako「S-Someone strange in the head called my phone!」
- ES: 「A-Alguien raro de la cabeza llamó a mi teléfono!」
- Atual: Um-uma doida me ligou!
- Proposta: **U-uma doida me ligou!**
- Layout: 1>1 cx; 1 lin; 224
- Motivo: O gaguejo corta fora da sílaba (u-ma). O projeto usa "U-um" ou "U-uma" nas outras 8 falas localizadas (ex.: `_BKIR_0021A`@46).

**L3-1007** · LEVE · `_KIFK_0032A`@202 · ？？

- JP: ククク……慌てているようね、愚かなる人間よ
- EN: ??「Kukuku... You seem to be flustered, foolish mortal.」
- ES: 「Kukuku... Pareces estar alterada, mortal insensata.」
- Atual: Hehehe... parece aflita, humana tola.
- Proposta: **Kukuku... parece aflita, humana tola.**
- Layout: 1>1 cx; 1 lin; 337
- Motivo: ククク é a risada de vilã da Kuroneko, que o projeto escreve "Kukuku" (`_CKUR_0025E`@28, `_FAYA_0004B`@65, `_KIFK_0038B`@43). "Hehehe" é a forma de ふふふ.

**L3-1008** · MÉDIA · `_KIFK_0032A`@206 · ？？？

- JP: ちゃんと用件を伝えてください！
- EN: ???「Please convey our intentions properly!」
- ES: 「Por favor, transmite bien nuestras intenciones!」
- Atual: Diga direito o que quer!
- Proposta: **Dê o recado direito!**
- Layout: 1>1 cx; 1 lin; 195
- Motivo: 用件を伝える = transmitir o recado: é bronca em quem está ao telefone (EN "convey our intentions properly"). "Diga direito o que quer!" se lê como cobrança à Kanako. A réplica da `@207` ("estou dizendo direito") continua clara.

**L3-1009** · MÉDIA · `_KIFK_0032A`@217 · あやせ

- JP: ……お兄さんには、ここに来てもらってる
- EN: Ayase「...We had Onii-san make his way here.」
- ES: 「...Hicimos que Onii-san viniera hasta aquí.」
- Atual: ......O Onii-san veio até aqui.
- Proposta: **......Nós pedimos para o Onii-san vir até aqui.**
- Layout: 1>1 cx; 1 lin; 420
- Motivo: 来てもらってる = elas o fizeram ir (EN "We had Onii-san make his way here", ES "Hicimos que"). Com "veio até aqui", ele foi por conta própria, e a réplica da `@218` ("Então sequestrou mesmo.") perde a graça. "Nós" como na `@222`.
