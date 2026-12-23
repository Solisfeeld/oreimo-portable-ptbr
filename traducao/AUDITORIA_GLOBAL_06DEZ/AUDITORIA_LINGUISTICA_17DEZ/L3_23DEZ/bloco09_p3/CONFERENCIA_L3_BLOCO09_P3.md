# L3, bloco 9, parte 3: rota Ayase (`_FAYA_0027A` a `_FAYA_0033E`) — 23/12/2026

**Estado: 15 propostas (L3-753 a L3-767) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B9_P3`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 327 falas L3 + 8 títulos = 335 registros. Cenas: 0027A 11, 0028A 54, 0029A 60, 0030A 46, 0031B 14, 0031E 23, 0032A 55, 0033E 64. O `COBERTURA_L3_BLOCO09_P3.tsv` tem 442 linhas: os 335 registros e mais 107 linhas "EXCLUÍDA" (103 reservadas e 6 T-5, com 2 nas duas listas).
* **Alcance real da leitura:** das 327 falas, 119 estão no `revisao_humana/` e foram só identificadas e separadas pelo script, sem avaliação do texto (na cobertura, linhas "SEPARADA"). As outras 208 foram lidas contra JP, EN e ES (onde há). A `_FAYA_0032A` está inteira no `revisao_humana/`: nenhuma fala dela foi lida.
* Reservadas (MAPA_L3), intocadas (103): `_FAYA_0027A` @17, @20, @21, @23, @24, @26, @27, @28, @30, @31, @33, @34, @36, @37, @38, @40, @41, @43, @44, @46, @52, @53, @54, @55, @59, @60, @61, @65, @66, @67, @68, @69, @73, @74, @75, @76, @77, @78, @79, @80, @81, @82, @83, @94, @100, @101, @102, @111, @113, @114, @116, @117; `_FAYA_0029A` @127, @128, @129, @130, @131, @135, @136, @137, @138, @139, @140, @141, @142, @143, @144, @145, @146, @147, @148, @155, @156, @157, @158, @159, @160, @161, @162, @163, @211; `_FAYA_0030A` @46, @116, @119, @121, @130, @142, @148; `_FAYA_0031E` @17, @18, @19, @40, @67, @69, @75, @76, @77, @78, @81; `_FAYA_0032A` @57, @64, @65, @74.
* T-5 (6), intocadas: `_FAYA_0030A` @116, @118, @130; `_FAYA_0031E` @68, @86, @92. Também reservadas: `_FAYA_0030A`@116 e @130.
* `revisao_humana/` (227 linhas: 223 falas e 4 títulos), todas separadas e sem proposta.
* Separadas por critério desta leitura, sem proposta (43): `_FAYA_0028A` @63, @88, @89, @146, @147, @173; `_FAYA_0029A` @75, @77, @78, @98, @99, @102, @103, @119, @120, @121, @122, @123, @177, @186, @189, @202, @203, @209; `_FAYA_0030A` @47, @78, @80, @106, @107, @120, @123, @129, @132; `_FAYA_0031E` @25, @26, @28, @39, @41; `_FAYA_0033E` @45, @46, @47, @48, @93.
* Propostas: 15 (0 graves, 3 médias, 12 leves): 0027A 0, 0028A 2, 0029A 4, 0030A 0, 0031B 2, 0031E 2, 0032A 0, 0033E 5. `ST: rev1` preservado.
* Pontuação: só a L3-757 muda o sinal final ("." para "...", como no JP); a L3-764 muda pontuação interna. Travessões iguais aos vigentes.
* Títulos: os 8 são iguais no `envpsp.tsv` (tokens 5741, 5745, 5749, 5753, 5757, 5761, 5765, 5769); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Os avisos de interface `_FAYA_0031B`@105 e @107 e `_FAYA_0033E`@141, @143 e @147 ficaram fora da cobertura e intocados.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 470). O medidor reproduziu os 21 valores registrados na parte 2.
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Conferência dos números do pedido: todos batem com o `MAPA_L3.tsv` e com as marcas `NT`. Única observação: o título `_FAYA_0027A`@1 também traz a marca de reserva na `NT`; ele não conta entre as 103 reservadas, que são falas, e já está no `revisao_humana/`.

`_FAYA_0028A`@27 ("como se fosse mentira"), citada no pedido, está no `revisao_humana/`: ficou separada, sem proposta.

Observações nas separadas por critério, para a revisão humana (sem proposta):

* `_FAYA_0029A`@98: "Sei lá" para なんだか, coloquial demais para a Ayase (critério de L3-74 e L3-141).
* `_FAYA_0030A`@80: o Kyousuke fala com a própria Ayase, e o PT diz "essa é a Ayase" (critério de L3-172).

Lidos e mantidos de propósito:

* `_FAYA_0028A`@55: "a vendedora", decisão editorial já registrada na `NT:` da cena.
* `_FAYA_0028A`@130 e @172: "rua grande" e "avenida", porque o JP também varia (大きな通り e 大通り).
* `_FAYA_0029A`@66: なんとか fica implícito em "conseguimos um quarto".
* `_FAYA_0029A`@242: "a primeira viagem minha e da Ayase", um pouco pesado, mas correto.
* `_FAYA_0031E`@42: "Mesmo assim" para それにしても, padrão do projeto; a L3-761 só troca "pra onde".
* `_FAYA_0033E`@63: "coruja" para 溺愛, natural também para tia.

Fora do escopo, só registrado: `_CKUR_0003A`@221 e `_KIFK_0017A`@251 também usam "por enquanto" para とりあえず (mesmo caso da L3-754).

## Propostas

### `_FAYA_0028A`

**L3-753** · LEVE · `_FAYA_0028A`@103 · あやせ

- JP: あれ？　ここってさっきも通りましたっけ？
- EN: Ayase「Wait. Didn't we pass by here earlier?」
- ES: 「Espera. No pasamos por aquí antes?」
- Atual: Ué? A gente já passou por aqui?
- Proposta: **Ué? A gente não passou por aqui agora há pouco?**
- Layout: 1>1 cx; 1 lin; 470
- Motivo: さっきも = "agora há pouco também", que o PT vigente omite (EN "earlier", ES "antes"). Sem ele, a Ayase parece perguntar por curiosidade, e não desconfiar de que os dois estão andando em círculos (@105).

**L3-754** · LEVE · `_FAYA_0028A`@111 · あやせ

- JP: う～ん、とりあえず駅前を目指しましょうか？
- EN: Ayase「Hmm, we should try finding the station at least, don't you think?」
- Atual: Hmm~, por enquanto, vamos tentar ir pra frente da estação?
- Proposta: **Hmm~, pra começar, vamos tentar ir pra frente da estação?**
- Layout: 1>1 cx; 2 lin; 437 | Hmm~, pra começar, vamos tentar ir pra frente / da estação?
- Motivo: とりあえず aqui = "antes de mais nada". "Por enquanto" quer dizer "por ora" e deixa a sugestão provisória. Mesmo critério de L3-319, aprovada.

### `_FAYA_0029A`

**L3-755** · LEVE · `_FAYA_0029A`@20 · narração (Kyousuke)

- JP: 俺は建物から出てすぐのところで待っていたあやせに、首を横に振った。
- EN: I left the building and went straight for where Ayase was waiting, shaking my head.
- Atual: Saindo do prédio, balancei a cabeça pra Ayase, que me esperava logo ali.
- Proposta: **Saindo do prédio, fiz que não com a cabeça pra Ayase, que me esperava logo ali.**
- Layout: 1>1 cx; 2 lin; 390 | Saindo do prédio, fiz que não com a cabeça / pra Ayase, que me esperava logo ali.
- Motivo: 首を横に振った é o gesto de negação, que antecipa o "Não deu" da @21. "Balancei a cabeça" não diz se é sim ou não. Mesmo critério de L3-170, aprovada.

**L3-756** · MÉDIA · `_FAYA_0029A`@46 · 京介

- JP: 空いてるかもしれない宿を聞いてきた。そこに行ってみよう
- EN: Kyousuke「Actually, I asked around and there might just be a place. Want to take a look?」
- Atual: Perguntei de uma pousada que talvez tenha vaga. Vamos lá.
- Proposta: **Perguntei por aí, e tem uma pousada que talvez tenha vaga. Vamos lá.**
- Layout: 1>1 cx; 2 lin; 443 | Perguntei por aí, e tem uma pousada que talvez / tenha vaga. Vamos lá.
- Motivo: 聞いてきた = ele se informou e volta com a indicação (EN "I asked around and there might just be a place"). "Perguntei de uma pousada" tem regência truncada e não diz que ele conseguiu a informação.

**L3-757** · MÉDIA · `_FAYA_0029A`@97 · narração (Kyousuke)

- JP: 窓の外では、未だに雨と風の音が鳴り響いている。ニュースだと、今晩中には通り過ぎるって話だったけど……
- EN: The rain and wind were still loud outside the windows. The news had said the storm would pass during the evening, but...
- Atual: Lá fora, ainda se ouve a chuva e o vento. No noticiário, diziam que passava ainda esta noite.
- Proposta: **Lá fora, ainda se ouve a chuva e o vento. No noticiário, diziam que o tufão ia passar ainda esta noite, mas...**
- Layout: 1>1 cx; 3 lin; 432 | Lá fora, ainda se ouve a chuva e o vento. / No noticiário, diziam que o tufão ia passar ainda / esta noite, mas...
- Motivo: O PT vigente omite o けど…… (EN "but..."), que marca a dúvida do Kyousuke, e "diziam que passava" fica sem sujeito. Muda a pontuação final: "." vira "...", como no JP (motivo explícito, para decisão).

**L3-758** · LEVE · `_FAYA_0029A`@226 · あやせ

- JP: それじゃあ、ここで……
- EN: Ayase「Okay, I'm going this way, so...」
- ES: 「Okay, yo voy por aquí, así que...」
- Atual: Então, aqui...
- Proposta: **Então, eu fico por aqui...**
- Layout: 1>1 cx; 1 lin; 234
- Motivo: ここで é a despedida cortada (EN "I'm going this way"). "Então, aqui..." é decalque e não se entende como despedida. Mesma fala e mesma solução da Ayase em FAYA_0035A@161 (Disco 1).

### `_FAYA_0031B`

**L3-759** · LEVE · `_FAYA_0031B`@29 · きりりん

- JP: 今度こそハッピーエンドまでもうすぐだったんだけどなぁ～
- EN: Kiririn「And you were so close to a happy ending~」
- ES: 「Y estabas tan cerca de un final feliz~」
- Atual: Desta vez já tava quase no Happy End, viu~
- Proposta: **Puxa, desta vez já tava quase no Happy End~**
- Layout: 1>1 cx; 1 lin; 421
- Motivo: だったんだけどなぁ～ é lamento pela chance perdida. "Viu~" transforma a fala em aviso ao jogador. "Happy End" segue o GLOSSARIO.md.

**L3-760** · LEVE · `_FAYA_0031B`@83 · きりりん

- JP: そーそー、がんばって！　それじゃ、まったね～
- EN: Kiririn「That's right, good luck! Welp, see ya!」
- ES: 「Eso es, buena suerte! Bueno, nos vemos!」
- Atual: Isso, isso, se esforça! Então, até a próxima~!
- Proposta: **Isso, isso, boa sorte! Então, até a próxima~!**
- Layout: 1>1 cx; 1 lin; 408
- Motivo: がんばって aqui é incentivo de despedida (EN "good luck", ES "buena suerte"). "Se esforça!" soa como cobrança. O projeto usa "boa sorte" em _CKUR_0001T@174, _CKUR_0014A@45 e FAYA_0035A@21.

### `_FAYA_0031E`

**L3-761** · LEVE · `_FAYA_0031E`@42 · narração (Kyousuke)

- JP: それにしてもあやせ、どこに電話かけてるんだ？
- EN: Still, who are you calling, Ayase?
- ES: Aun así, a quién llamas, Ayase?
- Atual: Mesmo assim, pra onde a Ayase tá ligando?
- Proposta: **Mesmo assim, pra quem a Ayase tá ligando?**
- Layout: 1>1 cx; 1 lin; 397
- Motivo: どこに電話 pergunta com quem ela fala (EN "who are you calling", ES "a quién llamas"), e a resposta da @60 são duas pessoas. "Pra onde" é decalque. O projeto já usa "Pra quem" em GIFG_0000A@203.

**L3-762** · LEVE · `_FAYA_0031E`@113 · narração (Kyousuke)

- JP: ――やたらと重たい音とともに、頭の中が真っ赤に染まった。
- EN: Along with a heavy sound, my head was stained red.
- Atual: —com um barulho pesadíssimo, a minha cabeça ficou toda vermelha por dentro.
- Proposta: **—com um barulho pesadíssimo, tudo na minha cabeça se tingiu de vermelho.**
- Layout: 1>1 cx; 2 lin; 350 | —com um barulho pesadíssimo, tudo / na minha cabeça se tingiu de vermelho.
- Motivo: 頭の中が真っ赤に染まった é a imagem da consciência tomada pelo vermelho. "A minha cabeça ficou toda vermelha por dentro" se lê como descrição anatômica e quebra o tom da cena. O travessão inicial fica.

### `_FAYA_0033E`

**L3-763** · LEVE · `_FAYA_0033E`@17 · 京介

- JP: そんなこと言ったってよ……緊張しちまって
- EN: Kyousuke「Even if you say that... I'm just so nervous.」
- ES: 「Aunque digas eso... Es que estoy tan nervioso.」
- Atual: Você fala isso, mas... eu fico nervoso.
- Proposta: **Você fala isso, mas... é que eu tô nervoso.**
- Layout: 1>1 cx; 1 lin; 390
- Motivo: 緊張しちまって é o estado dele agora (EN "I'm just so nervous"). "Eu fico nervoso" descreve um hábito.

**L3-764** · MÉDIA · `_FAYA_0033E`@20 · 京介

- JP: そりゃそうだけどよ。なんつーの？　緊張の種類が違うんだよ
- EN: Kyousuke「Well, yeah. But you know, this kind of nervousness is completely different.」
- Atual: Isso é verdade, mas. Como dizer? O tipo de nervosismo é outro.
- Proposta: **Isso é verdade. Mas, como dizer? O tipo de nervosismo é outro.**
- Layout: 1>1 cx; 2 lin; 377 | Isso é verdade. Mas, como dizer? O tipo / de nervosismo é outro.
- Motivo: "Isso é verdade, mas." termina com "mas" solto, sem complemento (mesmo achado de L3-102, L3-133 e L3-214, aprovadas). A ressalva passa para a frase seguinte, sem perder nada; só muda a pontuação interna.

**L3-765** · LEVE · `_FAYA_0033E`@36 · 京介

- JP: 覚悟決めて行くか。――遅れたら、２５０万払えって言われそうだ
- EN: Kyousuke「Okay, I'm ready, let's be off. If we're late, I have a feeling I'll have to pay someone 2.5 million.」
- Atual: Vamos criar coragem e ir. —Se a gente se atrasar, ela é capaz de mandar pagar os dois milhões e meio.
- Proposta: **Vamos criar coragem e ir. —Se a gente se atrasar, ela é capaz de me mandar pagar os dois milhões e meio.**
- Layout: 1>1 cx; 3 lin; 457 | Vamos criar coragem e ir. —Se a gente se atrasar, / ela é capaz de me mandar pagar os dois milhões / e meio.
- Motivo: Falta o objeto: quem teria de pagar é o Kyousuke (EN "I'll have to pay"). "Mandar pagar" não diz quem paga. O travessão fica.

**L3-766** · LEVE · `_FAYA_0033E`@38 · narração (Kyousuke)

- JP: そう。
- EN: Yes.
- ES: Así es.
- Atual: Isso.
- Proposta: **Sim.**
- Layout: 1>1 cx; 1 lin; 38
- Motivo: そう。 abre a revelação das @39 e @40 (EN "Yes."). "Isso." sozinho na narração se lê como aprovação a alguém ou como pronome sem referente.

**L3-767** · LEVE · `_FAYA_0033E`@62 · あやせ

- JP: その間に、ちとせったら、桐乃のことすっかり忘れちゃってたみたいで……
- EN: Ayase「It seems like Chitose completely forgot about Kirino while she was away.」
- Atual: Nesse tempo, a Chitose esqueceu completamente da Kirino...
- Proposta: **Nesse tempo, parece que a Chitose se esqueceu completamente da Kirino...**
- Layout: 1>1 cx; 2 lin; 444 | Nesse tempo, parece que a Chitose se esqueceu / completamente da Kirino...
- Motivo: みたいで marca suposição (EN "It seems like"); o PT vigente afirma como fato (critério de L3-78 e L3-407, aprovadas). Também acerta a regência: "esquecer-se de".
