# L3, bloco 15, parte 2: Cenários extras (`_JDAI_0003A` e `_JDAI_0004A`) — 24/12/2026

**Estado: 20 propostas (L3-1125 a L3-1144) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B15_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** Parte 3 do bloco 15 (`_JDAI_0006A` e `_JDAI_0007A`) a ler.

* Cobertura: 387 falas L3 (238 + 149) + 2 títulos = 389 registros. O `COBERTURA_L3_BLOCO15_P2.tsv` tem 394 linhas: os 389 registros e as 5 T-5 excluídas. Bate com o pedido.
* **Alcance real da leitura:** das 387 falas, 16 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado. As outras 371 (238 + 133) foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das T-5 também não foi exibido.
* **Variantes da `_JDAI_0003A`:** as falas de @301 a @543 repetem as de @27 a @269 (+274). O script comparou locutor, JP e PT: iguais em todas. EN ou ES só diferem na @96 e na @205 e seus pares. A leitura foi feita na 1ª variante e vale para a 2ª.
* **Divergência das reservadas:** o `MAPA_L3.tsv` conta 0, mas `traducao/disco2/revisao_humana/_JDAI_0004A.tsv` lista 16 unidades, todas falas L3: @96, @127, @129, @130, @132, @135, @147, @148, @154, @164, @268, @270, @271, @278, @283, @287. Nenhuma recebeu proposta.
* T-5, intocadas (5): `_JDAI_0003A` @254 e @528; `_JDAI_0004A` @171, @209 e @311.
* Separadas por critério desta leitura, sem proposta (46): `_JDAI_0003A` @157, @158, @163, @180, @189, @191, @192 e os pares (+274); `_JDAI_0004A` @75, @76, @81, @93, @99, @101, @103, @105, @108, @118, @119, @122, @125, @136, @139, @150, @152, @207, @210, @211, @213 a @215, @217 a @219, @221, @223, @273, @275, @277, @280.
* Propostas: 20 (0 graves, 12 médias, 8 leves): 0003A 10 (5 pares), 0004A 10. Todas em fala `ST: rev1`, fora das exceções do L5.
* Pontuação: `violacoes()` sem ocorrência nos 20 textos. Reticências, travessões, quebra ＿ e sinal final comparados por script; iguais aos vigentes.
* Layout: medido com `construir.layout`; todas em 1 caixa, como o PT vigente, até 3 linhas e no máximo 472 u (L3-1139). O medidor reproduziu 17 dos 17 valores registrados na parte 1.
* Títulos `@1` ("Manami", "Ayase"): sem erro objetivo. O `envpsp.tsv` não tem token com 麻奈実編 ou あやせ編 sozinhos; os tokens 6187 e 6188 só trazem o nome do arquivo da cena. Não há texto a comparar.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

Nenhum item novo.

## Pontos decididos na aprovação

* **L3-1125 a L3-1144:** as 20 aprovadas como propostas.
* **Pares da `_JDAI_0003A` (L3-1125 a L3-1134):** aprovados e aplicados nos dois lados, com texto idêntico.
* **L3-1138 a L3-1141:** a mesma conversa sobre namoro e casamento (恋人 × 夫婦); aprovadas juntas.
* **Separadas com decalque, sem texto proposto:** `_JDAI_0003A`@189/@463 ("que eu sou conveniente"), `_JDAI_0004A`@119 ("cumpre a melhor qualidade") e `_JDAI_0004A`@152 ("S-sei lá", caso de L3-74 e L3-141). Ficam para a revisão humana.
* **Idade da Manami:** a cena não a diz. Como a Ayase se apresenta aqui como aluna do 中学三年生, a Manami pode ser menor nesta época; por isso as falas amorosas dela foram separadas.
* **Separadas para revisão humana (46) e as 16 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B15`.

## Papel da Yoshino (佳乃)

O mesmo da parte 1: mulher do Daisuke (あなた, 旦那様, 母さん) e apresentadora do quadro, em tom polido.

## Lidos e mantidos de propósito

* `_JDAI_0003A`@108/@382: "É-é sério!" para 本当ですかっ！, sem "?", como em `_GSEN_0019A`@149 e `_GSEN_0020T`@138.
* `_JDAI_0003A`@153, @154, @159, @197 e @198: "mole" para 甘い, termo que liga toda a consulta.
* `_JDAI_0003A`@165/@439: termina em "Mas", sem ponto, porque a frase continua na fala seguinte.
* `_JDAI_0003A`@211 e @213: "acabe em feridas", retomado pela Manami; literal, mas compreensível.
* `_JDAI_0004A`@66: "terceiro ano do fundamental" para 中学三年生; a norma dos níveis escolares não é desta parte.
* `_JDAI_0004A`@169 e @174: "conforme-se" para あきらめろ; o EN entende "desista dele", mas a sequência do JP (@177 a @204) confirma a leitura do PT.
* `_JDAI_0004A`@260: "são, em geral, isso" para なべてそういうことなのだ, duro, mas claro.
* `_JDAI_0004A`@328: "Hum" para むぅ; a divergência já está listada na parte 1.
* Aberturas e encerramentos da Yoshino: mesmo texto da parte 1.

## Propostas

### `_JDAI_0003A`

**L3-1125** · MÉDIA · `_JDAI_0003A`@81 · 麻奈実

- JP: 和菓子で作った入れ歯です……もったいないから、家族みんなで食べましたけど
- EN: Manami「He made it out of Japanese candy... we didn't want to waste it, so we all decided to eat it.」
- Atual: Uma dentadura feita de doce japonês... Como era desperdício, a família toda comeu, mas.
- Proposta: **Uma dentadura feita de doce japonês... Pra não desperdiçar, a família toda comeu.**
- Layout: 1>1 cx; 2 lin; 396 | Uma dentadura feita de doce japonês... / Pra não desperdiçar, a família toda comeu.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento (mesmo achado de L3-102, L3-133 e L3-214, aprovadas); o けど só amortece a frase. "Como era desperdício" também diz que comer é que era desperdício: もったいないから = para não desperdiçar (EN "we didn't want to waste it").

**L3-1126** · MÉDIA · `_JDAI_0003A`@355 · 麻奈実

- JP: 和菓子で作った入れ歯です……もったいないから、家族みんなで食べましたけど
- EN: Manami「He made it out of Japanese candy... we didn't want to waste it, so we all decided to eat it.」
- Atual: Uma dentadura feita de doce japonês... Como era desperdício, a família toda comeu, mas.
- Proposta: **Uma dentadura feita de doce japonês... Pra não desperdiçar, a família toda comeu.**
- Layout: 1>1 cx; 2 lin; 396 | Uma dentadura feita de doce japonês... / Pra não desperdiçar, a família toda comeu.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento (mesmo achado de L3-102, L3-133 e L3-214, aprovadas); o けど só amortece a frase. "Como era desperdício" também diz que comer é que era desperdício: もったいないから = para não desperdiçar (EN "we didn't want to waste it").

**L3-1127** · LEVE · `_JDAI_0003A`@177 · 大介

- JP: だからと言って、他人に遠慮するぐらいなら、いっそのこと恨まれてしまうがよかろう
- EN: Daisuke「Nevertheless, if you are holding back against others, it might be better for you to be hated instead.」
- Atual: Dito isso, se for para se conter por causa dos outros, é melhor de uma vez ser odiada.
- Proposta: **Dito isso, se for para se conter por causa dos outros, é melhor ser odiada de uma vez.**
- Layout: 1>1 cx; 2 lin; 415 | Dito isso, se for para se conter por causa / dos outros, é melhor ser odiada de uma vez.
- Motivo: "É melhor de uma vez ser odiada" tem a locução fora do lugar e trava a frase. いっそのこと é "de uma vez", no fim da oração, como em `DSAO_0058T`@238 (Disco 1). Só muda a ordem.

**L3-1128** · LEVE · `_JDAI_0003A`@451 · 大介

- JP: だからと言って、他人に遠慮するぐらいなら、いっそのこと恨まれてしまうがよかろう
- EN: Daisuke「Nevertheless, if you are holding back against others, it might be better for you to be hated instead.」
- Atual: Dito isso, se for para se conter por causa dos outros, é melhor de uma vez ser odiada.
- Proposta: **Dito isso, se for para se conter por causa dos outros, é melhor ser odiada de uma vez.**
- Layout: 1>1 cx; 2 lin; 415 | Dito isso, se for para se conter por causa / dos outros, é melhor ser odiada de uma vez.
- Motivo: "É melhor de uma vez ser odiada" tem a locução fora do lugar e trava a frase. いっそのこと é "de uma vez", no fim da oração, como em `DSAO_0058T`@238 (Disco 1). Só muda a ordem.

**L3-1129** · MÉDIA · `_JDAI_0003A`@199 · 大介

- JP: いつか、その甘さが最大の敵となるぞ
- EN: Daisuke「There will come a time, that niceness will become your worst enemy.」
- Atual: Um dia, essa moleza vai ser a sua maior inimiga.
- Proposta: **Um dia, esse coração mole vai ser o seu maior inimigo.**
- Layout: 1>1 cx; 2 lin; 319 | Um dia, esse coração mole vai ser / o seu maior inimigo.
- Motivo: 甘さ é o "lado mole" que a Manami citou na @153/@427. Em PT-BR, "moleza" é preguiça ou coisa fácil, e o projeto usa a palavra assim (`KIFK_0000A`@313, `_EMAN_0018T`@94); a exceção é `DSAO_0072T`@313, para 甘っちょろく. "Coração mole" mantém o eco de "mole" das falas anteriores.

**L3-1130** · MÉDIA · `_JDAI_0003A`@473 · 大介

- JP: いつか、その甘さが最大の敵となるぞ
- EN: Daisuke「There will come a time, that niceness will become your worst enemy.」
- Atual: Um dia, essa moleza vai ser a sua maior inimiga.
- Proposta: **Um dia, esse coração mole vai ser o seu maior inimigo.**
- Layout: 1>1 cx; 2 lin; 319 | Um dia, esse coração mole vai ser / o seu maior inimigo.
- Motivo: 甘さ é o "lado mole" que a Manami citou na @153/@427. Em PT-BR, "moleza" é preguiça ou coisa fácil, e o projeto usa a palavra assim (`KIFK_0000A`@313, `_EMAN_0018T`@94); a exceção é `DSAO_0072T`@313, para 甘っちょろく. "Coração mole" mantém o eco de "mole" das falas anteriores.

**L3-1131** · MÉDIA · `_JDAI_0003A`@215 · 大介

- JP: 伝わるだろう、伝わっているだろうという期待に縋ってはいけない
- EN: Daisuke「There cannot be any ambiguity on their end.」
- ES: 「No puede haber ninguna ambigüedad de su parte.」
- Atual: Não se apegue à esperança de que vai ser entendido, de que já foi entendido.
- Proposta: **Não se apegue à esperança de que o outro vai entender, de que já entendeu.**
- Layout: 1>1 cx; 2 lin; 432 | Não se apegue à esperança de que o outro vai / entender, de que já entendeu.
- Motivo: Erro de referente e de gênero: o Daisuke fala com a Manami, e "vai ser entendido... já foi entendido", no masculino e sem sujeito, não diz quem ou o que é entendido. 伝わるだろう、伝わっているだろう é a mensagem chegar ao outro; "o outro" já é a forma da @214/@488.

**L3-1132** · MÉDIA · `_JDAI_0003A`@489 · 大介

- JP: 伝わるだろう、伝わっているだろうという期待に縋ってはいけない
- EN: Daisuke「There cannot be any ambiguity on their end.」
- ES: 「No puede haber ninguna ambigüedad de su parte.」
- Atual: Não se apegue à esperança de que vai ser entendido, de que já foi entendido.
- Proposta: **Não se apegue à esperança de que o outro vai entender, de que já entendeu.**
- Layout: 1>1 cx; 2 lin; 432 | Não se apegue à esperança de que o outro vai / entender, de que já entendeu.
- Motivo: Erro de referente e de gênero: o Daisuke fala com a Manami, e "vai ser entendido... já foi entendido", no masculino e sem sujeito, não diz quem ou o que é entendido. 伝わるだろう、伝わっているだろう é a mensagem chegar ao outro; "o outro" já é a forma da @214/@488.

**L3-1133** · MÉDIA · `_JDAI_0003A`@266 · 大介

- JP: それにしても……あの娘、どこかで見たような
- EN: Daisuke「Still... I feel like I've seen that girl somewhere before...」
- Atual: Mesmo assim... aquela moça, eu já a vi em algum lugar.
- Proposta: **Mesmo assim... tenho a impressão de já ter visto aquela moça em algum lugar.**
- Layout: 1>1 cx; 2 lin; 453 | Mesmo assim... tenho a impressão de já ter visto / aquela moça em algum lugar.
- Motivo: どこかで見たような é impressão vaga (EN "I feel like I've seen"). O PT vigente afirma como fato, e a surpresa da Yoshino na fala seguinte ("Você não tinha percebido?") perde força. Mesmo critério de L3-78 e L3-407, aprovadas. "Mesmo assim" para それにしても é padrão do projeto e fica.

**L3-1134** · MÉDIA · `_JDAI_0003A`@540 · 大介

- JP: それにしても……あの娘、どこかで見たような
- EN: Daisuke「Still... I feel like I've seen that girl somewhere before...」
- Atual: Mesmo assim... aquela moça, eu já a vi em algum lugar.
- Proposta: **Mesmo assim... tenho a impressão de já ter visto aquela moça em algum lugar.**
- Layout: 1>1 cx; 2 lin; 453 | Mesmo assim... tenho a impressão de já ter visto / aquela moça em algum lugar.
- Motivo: どこかで見たような é impressão vaga (EN "I feel like I've seen"). O PT vigente afirma como fato, e a surpresa da Yoshino na fala seguinte ("Você não tinha percebido?") perde força. Mesmo critério de L3-78 e L3-407, aprovadas. "Mesmo assim" para それにしても é padrão do projeto e fica.

### `_JDAI_0004A`

**L3-1135** · LEVE · `_JDAI_0004A`@73 · あやせ

- JP: ……ええ、相談というのは――
- EN: Ayase「Well, about that...」
- ES: 「Bueno, sobre eso...」
- Atual: ......Bem, o conselho é—
- Proposta: **......Bem, o conselho que eu queria é—**
- Layout: 1>1 cx; 1 lin; 356
- Motivo: 相談というのは é o que ela veio perguntar. "O conselho é—" se lê como se a Ayase fosse dar o conselho. O corte final fica.

**L3-1136** · LEVE · `_JDAI_0004A`@90 · 大介

- JP: 相手のために努力する姿勢は素晴らしいと思うが、己を殺しては心が持たんぞ
- EN: Daisuke「It's wonderful that you're ready to work hard for your partner, but you won’t last if you destroy your real self.」
- Atual: A atitude de se esforçar pelo outro é admirável, mas, anulando a si mesma, o coração não aguenta.
- Proposta: **A atitude de se esforçar pelo outro é admirável, mas, se você anular a si mesma, o coração não aguenta.**
- Layout: 1>1 cx; 3 lin; 441 | A atitude de se esforçar pelo outro é admirável, / mas, se você anular a si mesma, o coração / não aguenta.
- Motivo: Gerúndio sem sujeito: em "anulando a si mesma, o coração não aguenta", quem se anula é o coração. 己を殺しては é condição ("se você...").

**L3-1137** · LEVE · `_JDAI_0004A`@166 · 大介

- JP: そうだな……秘訣という意味では、もう一言付け加えさせてもらおう
- EN: Daisuke「Let's see... I guess there is one thing that could count as that.」
- Atual: Vejamos... no sentido de segredo, permita-me acrescentar mais uma coisa.
- Proposta: **Vejamos... já que o assunto é esse segredo, permita-me acrescentar mais uma coisa.**
- Layout: 1>1 cx; 2 lin; 404 | Vejamos... já que o assunto é esse segredo, / permita-me acrescentar mais uma coisa.
- Motivo: "No sentido de segredo" é decalque de 秘訣という意味では e se lê como "em segredo". Retoma "O segredo para durar..." da @165.

**L3-1138** · LEVE · `_JDAI_0004A`@185 · あやせ

- JP: でも、恋人が結婚して夫婦になるわけですから
- EN: Ayase「But lovers will still become a family if they marry, won't they?」
- Atual: Mas é o namorado que casa e vira marido.
- Proposta: **Mas são os namorados que se casam e viram marido e mulher.**
- Layout: 1>1 cx; 2 lin; 421 | Mas são os namorados que se casam e viram / marido e mulher.
- Motivo: 夫婦 é o casal. O PT vigente fala só do homem ("o namorado que casa e vira marido"), sem base no JP nem no EN ("lovers will still become a family").

**L3-1139** · MÉDIA · `_JDAI_0004A`@188 · あやせ

- JP: 恋人関係の先にないというのであれば、お付き合いする意味がないじゃないですか……！
- EN: Ayase「Besides, what's the point of dating if being lovers won't lead to anything?」
- Atual: Se não estiver depois do namoro, então nem faz sentido namorar...!
- Proposta: **Se o casamento não vem depois do namoro, então nem faz sentido namorar...!**
- Layout: 1>1 cx; 2 lin; 472 | Se o casamento não vem depois do namoro, então / nem faz sentido namorar...!
- Motivo: "Se não estiver depois do namoro" fica sem sujeito: não diz o que deveria vir depois. O assunto é o casamento (@185 e @189).

**L3-1140** · MÉDIA · `_JDAI_0004A`@193 · 大介

- JP: 恋人と夫婦は違うということだ
- EN: Daisuke「It basically means that being lovers and being married are two completely different things.」
- Atual: É que namorados e casal são coisas diferentes.
- Proposta: **É que namoro e casamento são coisas diferentes.**
- Layout: 1>1 cx; 1 lin; 454
- Motivo: Em PT-BR, namorados também são um casal, e a oposição do JP (恋人 × 夫婦) se perde: "namorados e casal são coisas diferentes" se contradiz. EN "being lovers and being married".

**L3-1141** · MÉDIA · `_JDAI_0004A`@194 · 大介

- JP: 恋人の場合は気に入らなければ別れればいいだけの話。だが夫婦はそういうわけにいかない
- EN: Daisuke「If you're lovers, you can just break up if you lose interest in each other. However, that is not the case for a married couple.」
- Atual: Entre namorados, se algo não agrada, basta terminar. Mas num casal não é assim.
- Proposta: **Entre namorados, se algo não agrada, basta terminar. Mas num casamento não é assim.**
- Layout: 1>1 cx; 2 lin; 409 | Entre namorados, se algo não agrada, basta / terminar. Mas num casamento não é assim.
- Motivo: Par com a L3-1140: "num casal" não se opõe a "entre namorados". EN "for a married couple". A @251 já usa "num casamento" para 夫婦という関係.

**L3-1142** · MÉDIA · `_JDAI_0004A`@242 · 大介

- JP: それでは相手を確実にしとめることはできん！
- EN: Daisuke「You won't be able to defeat your opponent with that!」
- Atual: Assim não vai abater o adversário com certeza!
- Proposta: **Assim não há como ter certeza de abater o adversário!**
- Layout: 1>1 cx; 2 lin; 381 | Assim não há como ter certeza de abater / o adversário!
- Motivo: 確実に modifica "abater": o golpe não garante o resultado. "Não vai abater o adversário com certeza" se lê como "com certeza não vai abater".

**L3-1143** · LEVE · `_JDAI_0004A`@308 · narração (Daisuke)

- JP: あの蹴りならば、日本代表を狙えるかもしれんな……
- EN: She can represent Japan someday with that kick...
- ES: Con esa patada podrá representar a Japón algún día...
- Atual: Com aquele chute, ela talvez pudesse mirar a seleção japonesa...
- Proposta: **Com aquele chute, talvez ela consiga uma vaga na seleção japonesa...**
- Layout: 1>1 cx; 2 lin; 436 | Com aquele chute, talvez ela consiga uma vaga / na seleção japonesa...
- Motivo: 日本代表を狙える = ter nível para disputar um lugar na seleção (EN "represent Japan"). "Mirar a seleção", logo depois de um golpe "mirando o ponto vital" (@240), se lê como chutar a seleção.

**L3-1144** · LEVE · `_JDAI_0004A`@325 · 佳乃

- JP: ふふふっ。冗談ですよ。……そんなの、とっくにもうやり終えてますからねぇ……
- EN: Yoshino「Fufufu. I'm kidding... I've already finished that long ago...」
- Atual: Hihihi. É brincadeira. ......Isso eu já terminei faz tempo...
- Proposta: **Fufufu. É brincadeira. ......Isso eu já terminei faz tempo...**
- Layout: 1>1 cx; 2 lin; 401 | Fufufu. É brincadeira. ......Isso eu já terminei / faz tempo...
- Motivo: ふふふっ é "Fufufu" pela regra das risadas (§1b), forma já usada em `_EMAN_0001A`@202 e `EMAN_0020A`@48. "Hihihi" é a forma de ひひひ. A pontuação fica.
