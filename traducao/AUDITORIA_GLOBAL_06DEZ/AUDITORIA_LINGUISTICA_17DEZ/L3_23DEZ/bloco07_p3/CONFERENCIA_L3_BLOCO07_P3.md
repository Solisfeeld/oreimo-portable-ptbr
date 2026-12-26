# L3, bloco 7, parte 3: rota Manami (`_EMAN_0027A`, `_EMAN_0028A`) — 23/12/2026

**Estado: 46 propostas (L3-576 a L3-621: 23 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B7_P3`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). OBJ em memória pendente na etapa local.**

* Lidas: 258 falas L3 (EN e ES onde o arquivo tem) + 2 títulos = 260 registros em `COBERTURA_L3_BLOCO07_P3.tsv`. Cenas: 0027A 128, 0028A 130.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0027A`@N = @N+141 (64 pares), `_EMAN_0028A`@N = @N+218 (65 pares). Aprovar ou recusar os dois IDs do par juntos.
* Reservadas (14), fora da leitura e sem proposta: `_EMAN_0027A`@74 a @77, @81 a @83, @215 a @218 e @222 a @224 (`SEPARADAS_REVISAO_HUMANA.tsv`). T-5: 0.
* Propostas: 46 (0 graves, 18 médias, 28 leves): 0027A 24, 0028A 22. `ST: rev1` preservado.
* Pontuação: só `_EMAN_0027A`@124 e @265 mudam o sinal final ("!" vira "!?"), com o motivo na proposta e aprovação expressa. Reticências e travessões iguais aos vigentes.
* Títulos: os 2 são iguais no `envpsp.tsv` (tokens 5593 e 5597); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 478).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0027A`@22: "Dormindo gostoso." sem sujeito, porque continua "A Manami..." da @20.
* `_EMAN_0027A`@72: "Dá pra ficar de molho com calma" fala desse tipo de banheira, como no JP.
* `_EMAN_0027A`@102, @121 e @123; `_EMAN_0028A`@157: "o Kyou-chan" em 3ª pessoa carinhosa da Manami, sem mistura com "você".
* `_EMAN_0028A`@168: "Eu também amo o Kyou-chan.", mesmo critério; com a L3-620 aplicada, a resposta continua clara.
* `_EMAN_0028A`@50 e @51: "Cheguei" para ただいま, dito por cada um.
* `_EMAN_0028A`@97 e @101: "foi atrás" sem objeto; o contexto (@93) resolve.
* `_EMAN_0028A`@98 e @100: "Endureci o coração" e a retomada na narração; "raposa ou texugo" conforme a `NT:` da cena.
* `_EMAN_0028A`@195 e @196: a frase continua de uma narração para a outra.

## Propostas

### `_EMAN_0027A`

**L3-576 e L3-577** · MÉDIA · `_EMAN_0027A`@28 e @169 · 京介
- JP: これからちょっと露天風呂に入りに行ってくるから、麻奈実は寝てていいぞ
- EN: I'm just going to the outdoor hot spring. You can keep sleeping if you want to.
- Atual: Vou dar uma passada nas termas ao ar livre; a Manami pode continuar dormindo.
- Proposta: **Vou dar uma passada nas termas ao ar livre; você pode continuar dormindo, Manami.**
- Layout: 1>1 cx; 2 lin; 458 | Vou dar uma passada nas termas ao ar livre; você / pode continuar dormindo, Manami.
- Motivo: Ele fala com a própria Manami, que responde na @29; "a Manami pode continuar dormindo" soa como se falasse dela a outra pessoa. Vocativo + "você", como em L3-172, L3-419 e L3-549, aprovadas.

**L3-578 e L3-579** · LEVE · `_EMAN_0027A`@31 e @172 · 麻奈実
- JP: それじゃ、好きにするね
- EN: Well, guess I'll do just that, then.
- ES: Bueno, supongo que haré justo eso, entonces.
- Atual: Então, vou fazer como quero.
- Proposta: **Então, vou fazer como eu quiser.**
- Layout: 1>1 cx; 1 lin; 308
- Motivo: Ela devolve o 好きにしろ da @30 ("faz como quiser"). "Vou fazer como quero" quebra o eco e usa o indicativo onde o PT pede "como eu quiser".

**L3-580 e L3-581** · MÉDIA · `_EMAN_0027A`@61 e @202 · 京介
- JP: いい湯加減だな。……麻奈実は？　熱くないか？
- EN: The temperature's just right. How about you, Manami? Is it too warm?
- Atual: A água tá numa temperatura ótima. ......E a Manami? Não tá quente?
- Proposta: **A água tá numa temperatura ótima. ......E pra você, Manami? Não tá quente demais?**
- Layout: 1>1 cx; 2 lin; 467 | A água tá numa temperatura ótima. ......E pra você, / Manami? Não tá quente demais?
- Motivo: Pergunta feita à própria Manami (critério de L3-419). 熱くないか é "quente demais" (EN "too warm"): em termas, "Não tá quente?" se lê como se a água devesse estar quente e não estivesse. Decidir junto com a fala seguinte (@65).

**L3-582 e L3-583** · MÉDIA · `_EMAN_0027A`@65 e @206 · 麻奈実
- JP: ふぇっ！　う、うん、お湯加減は丁度いいよ？
- EN: Eh? N-Not at all, it's perfect.
- ES: Eh? N-Para nada, está perfecta.
- Atual: Ah! T-tá, a água tá na temperatura certinha, viu?
- Proposta: **Ah! N-não, a água tá na temperatura certinha, viu?**
- Layout: 1>1 cx; 1 lin; 465
- Motivo: うん confirma que não está quente demais (EN "N-Not at all"). "T-tá", em resposta a "Não tá quente?", diz que está quente e contradiz o resto da fala. O gaguejo fica.

**L3-584 e L3-585** · LEVE · `_EMAN_0027A`@67 e @208 · narração (Kyousuke)
- JP: それはこの露天風呂が混浴だったということだ……
- EN: The issue was that this is a mixed bath.
- ES: El problema era que este es un baño mixto.
- Atual: O problema é que estas termas eram mistas...
- Proposta: **O problema era que estas termas eram mistas...**
- Layout: 1>1 cx; 1 lin; 423
- Motivo: Tempo verbal: "O problema é... eram mistas" mistura presente e passado. A narração vem no passado (@60, "só havia um problema"), e o JP também (だった).

**L3-586 e L3-587** · LEVE · `_EMAN_0027A`@93 e @234 · 京介
- JP: 平凡な家庭か。確かに、そういうのってなんか良いよな……
- EN: Just a normal family, huh. True, that does sound nice...
- Atual: Uma família comum, é. É verdade, essas coisas são boas...
- Proposta: **Uma família comum, hein. É verdade, isso parece bom...**
- Layout: 1>1 cx; 2 lin; 277 | Uma família comum, hein. / É verdade, isso parece bom...
- Motivo: 平凡な家庭か retoma, pensativo, o que ela disse. "Uma família comum, é. É verdade" repete o "é" e trava; "essas coisas são boas" é decalque de そういうの e fica sem referente claro (EN "that does sound nice").

**L3-588 e L3-589** · LEVE · `_EMAN_0027A`@100 e @241 · 麻奈実
- JP: おじいちゃんとおばあちゃんになっても一緒なんだろうなって、勝手に思ってたの
- EN: Eventually becoming a grandpa and grandma, we'll always be together... is what I've always imagined.
- Atual: achava, por conta própria, que a gente ia continuar junto mesmo depois de virar vovô e vovó.
- Proposta: **achava, cá comigo, que a gente ia continuar junto mesmo depois de virar vovô e vovó.**
- Layout: 1>1 cx; 2 lin; 459 | achava, cá comigo, que a gente ia continuar junto / mesmo depois de virar vovô e vovó.
- Motivo: 勝手に思ってた = imaginava sozinha, sem perguntar a ele. "Por conta própria" em PT se diz de agir por iniciativa própria, não de achar. A frase continua a da @99, que fica como está.

**L3-590 e L3-591** · LEVE · `_EMAN_0027A`@119 e @260 · 麻奈実
- JP: 他にお風呂に入っている人がいなくて良かったね
- EN: Good thing there's no one else in this bath.
- ES: Qué bueno que no haya nadie más en este baño.
- Atual: Ainda bem que não tinha mais ninguém no banho, né.
- Proposta: **Ainda bem que não tem ninguém além da gente no banho, né.**
- Layout: 1>1 cx; 2 lin; 447 | Ainda bem que não tem ninguém além da gente / no banho, né.
- Motivo: Os dois ainda estão na água (@125 a @128). "Não tinha mais ninguém" põe a cena no passado, como se o banho tivesse acabado (EN "there's no one else").

**L3-592 e L3-593** · MÉDIA · `_EMAN_0027A`@123 e @264 · 麻奈実
- JP: 平気じゃないよ。でも、見られるならきょうちゃんだけにしたいかな
- EN: I'm not. But, if someone has to see me like this, Kyou-chan has to be the one.
- Atual: Não tá tudo bem. Mas, se for pra alguém ver, quero que seja só o Kyou-chan.
- Proposta: **Claro que dá vergonha. Mas, se for pra alguém ver, quero que seja só o Kyou-chan.**
- Layout: 1>1 cx; 2 lin; 473 | Claro que dá vergonha. Mas, se for pra alguém ver, / quero que seja só o Kyou-chan.
- Motivo: 平気じゃないよ responde à @122: ela tem vergonha, sim. "Não tá tudo bem" em PT quer dizer que há algo errado. "Dá vergonha" retoma a @120 e a @125.

**L3-594 e L3-595** · MÉDIA · `_EMAN_0027A`@124 e @265 · narração (Kyousuke)
- JP: くっ……ああ神様、こんな幸せでいいんですか俺！
- EN: Ng... Oh, dear God. Is this happiness even okay?!
- ES: Ng... Ay, Dios mío. Está bien que sea tan feliz?
- Atual: Ngh... ai, meu Deus, eu mereço tanta felicidade assim!
- Proposta: **Ngh... ai, meu Deus, será que eu mereço tanta felicidade assim!?**
- Layout: 1>1 cx; 2 lin; 408 | Ngh... ai, meu Deus, será que eu mereço tanta / felicidade assim!?
- Motivo: いいんですか é pergunta (EN "Is this happiness even okay?!"). O PT vigente afirma "eu mereço tanta felicidade assim!", o contrário da incredulidade dele. Muda a pontuação final: "!" vira "!?", porque em PT a pergunta não se marca sem o "?".

**L3-596 e L3-597** · LEVE · `_EMAN_0027A`@130 e @271 · 麻奈実
- JP: でも、帰らないとおじーちゃん達が心配すると思うよ
- EN: But, if we don't go home, everyone will worry about us.
- Atual: Mas, se não voltar, o vovô e todo mundo vão ficar preocupados.
- Proposta: **Mas, se a gente não voltar, o vovô e todo mundo vão ficar preocupados.**
- Layout: 1>1 cx; 2 lin; 460 | Mas, se a gente não voltar, o vovô e todo mundo / vão ficar preocupados.
- Motivo: Sem sujeito, "se não voltar" se lê no singular (ele, ela ou você). São os dois (EN "if we don't go home").

**L3-598 e L3-599** · LEVE · `_EMAN_0027A`@131 e @272 · 京介
- JP: もう一泊していきたい気もするけどな。どうせ夏休みなんだし、困らないだろ？
- EN: Well, we could stay just one more day. I mean, it is summer vacation after all, so it's not like it'd cause any problems.
- Atual: Até queria ficar mais uma noite. É férias de verão mesmo, não ia ter problema, né?
- Proposta: **Até queria ficar mais uma noite. A gente tá de férias de verão mesmo, não ia ter problema, né?**
- Layout: 1>1 cx; 2 lin; 478 | Até queria ficar mais uma noite. A gente tá de férias / de verão mesmo, não ia ter problema, né?
- Motivo: Erro de concordância: "É férias". "A gente tá de férias" corrige e mantém o registro do Kyousuke.

### `_EMAN_0028A`

**L3-600 e L3-601** · LEVE · `_EMAN_0028A`@21 e @239 · 京介
- JP: ほんの少しの間、離れてただけなのに、ちょっと懐かしい気がするな
- EN: We've only been away for a short time, but this place already feels nostalgic.
- Atual: Ficamos fora só um pouquinho, mas já dá uma saudade.
- Proposta: **Ficamos fora só um pouquinho, mas dá até uma nostalgia de ver tudo isto aqui.**
- Layout: 1>1 cx; 2 lin; 373 | Ficamos fora só um pouquinho, mas dá / até uma nostalgia de ver tudo isto aqui.
- Motivo: 懐かしい é o que ele sente ao rever o lugar (EN "this place already feels nostalgic"). "Já dá uma saudade" se lê como saudade da viagem que acabou.

**L3-602 e L3-603** · LEVE · `_EMAN_0028A`@34 e @252 · 京介
- JP: 今更照れるなよ。俺まで恥ずかしくなってくるだろ？
- EN: What are you getting so flustered about? You're making me embarrassed...
- Atual: Não fica com vergonha a essa altura. Eu também fico com vergonha, né?
- Proposta: **Não fica com vergonha a essa altura. Assim eu também acabo ficando, né?**
- Layout: 1>1 cx; 2 lin; 431 | Não fica com vergonha a essa altura. Assim eu / também acabo ficando, né?
- Motivo: 俺まで恥ずかしくなってくる é consequência da vergonha dela (EN "You're making me embarrassed"). O PT vigente põe as duas frases lado a lado, sem a ligação, e repete "fica/fico com vergonha".

**L3-604 e L3-605** · LEVE · `_EMAN_0028A`@71 e @289 · 爺ちゃん
- JP: おーよく帰ってきたのぅ。まだかまだかと待ちくたびれたわ
- EN: Ooh, you're finally back. We've all been twiddling our thumbs wondering, "Are they back yet?"
- Atual: Opa, que bom que voltaram! Cansei de esperar, toda hora pensando "e aí, e aí?".
- Proposta: **Opa, que bom que voltaram! Cansei de esperar, toda hora pensando "já chegaram, já chegaram?".**
- Layout: 1>1 cx; 2 lin; 457 | Opa, que bom que voltaram! Cansei de esperar, / toda hora pensando "já chegaram, já chegaram?".
- Motivo: まだかまだか é a impaciência pela chegada (EN "Are they back yet?"). "E aí, e aí?" em PT é cumprimento ou pedido de novidade e não diz o que ele esperava. As aspas e o ponto final ficam.

**L3-606 e L3-607** · LEVE · `_EMAN_0028A`@76 e @294 · 麻奈実
- JP: な、なんか、話が見えないよ？
- EN: I-I have no idea what you're talking about.
- ES: N-No tengo idea de qué están hablando.
- Atual: N-não tô entendendo nada da conversa?
- Proposta: **N-não tô entendendo nada dessa conversa, viu?**
- Layout: 1>1 cx; 1 lin; 446
- Motivo: 話が見えないよ？ é afirmação, não pergunta. Sem a partícula, o "?" faz a Manami perguntar se ela mesma entende. Mesmo critério de L3-320 e L3-381, aprovadas.

**L3-608 e L3-609** · LEVE · `_EMAN_0028A`@78 e @296 · 爺ちゃん
- JP: とぼけんでもいいぞきょうちゃん。旅行の途中まではなかなかポイントを貯められずぎくしゃくして心配してたんじゃが
- EN: Don't play dumb, Kyou-chan. I was so worried that you won't be able to score points during your vacation.
- Atual: Não precisa se fazer de bobo, Kyou-chan. No começo da viagem, vocês não conseguiam juntar ponto, todo travados, e eu fiquei preocupado, mas
- Proposta: **Não precisa se fazer de bobo, Kyou-chan. No começo da viagem, vocês não conseguiam juntar ponto, todos travados, e fiquei preocupado, mas**
- Layout: 1>1 cx; 3 lin; 454 | Não precisa se fazer de bobo, Kyou-chan. No / começo da viagem, vocês não conseguiam juntar / ponto, todos travados, e fiquei preocupado, mas
- Motivo: Erro de concordância: "vocês... todo travados". O "eu" sai só para caber: com ele, a fala passaria para 2 caixas. A frase continua na @79.

**L3-610 e L3-611** · LEVE · `_EMAN_0028A`@95 e @313 · 爺ちゃん
- JP: 気付かんきょうちゃんが悪いんじゃよ
- EN: Well, it's your fault for not noticing, Kyou-chan.
- ES: Bueno, es tu culpa por no notarlo, Kyou-chan.
- Atual: A culpa é do Kyou-chan, que não percebeu.
- Proposta: **A culpa é sua, Kyou-chan, que não percebeu.**
- Layout: 1>1 cx; 1 lin; 416
- Motivo: O vovô responde ao próprio Kyousuke (@93), e EN e ES usam a 2ª pessoa. Ele já o trata assim na @108 ("Como você é frio, Kyou-chan").

**L3-612 e L3-613** · LEVE · `_EMAN_0028A`@127 e @345 · 麻奈実
- JP: きょうちゃん、そこまで送るよ？
- EN: Kyou-chan, let me walk you home.
- ES: Kyou-chan, déjame acompañarte a casa.
- Atual: Kyou-chan, eu te levo até ali?
- Proposta: **Kyou-chan, eu te levo até ali, tá?**
- Layout: 1>1 cx; 1 lin; 306
- Motivo: 送るよ？ é oferecimento já decidido, não dúvida; "eu te levo até ali?" soa como se ela perguntasse se vai levá-lo. Mesmo critério de L3-320 e L3-381, aprovadas.

**L3-614 e L3-615** · MÉDIA · `_EMAN_0028A`@129 e @347 · 京介
- JP: おいおい、麻奈実を送ったのに俺が麻奈実に送られたら意味ねえじゃねえか
- EN: Hey now, I just finished escorting you back home and now you want to do the reverse?
- Atual: Ei, ei, eu trouxe a Manami pra casa, se a Manami me levar não tem sentido, né.
- Proposta: **Ei, ei, eu te trouxe pra casa, se você me levar não tem sentido, né, Manami.**
- Layout: 1>1 cx; 2 lin; 413 | Ei, ei, eu te trouxe pra casa, se você me levar / não tem sentido, né, Manami.
- Motivo: Ele fala com a própria Manami, que responde na @135; o PT vigente a cita duas vezes na 3ª pessoa. Mesmo critério de L3-419 e L3-549, aprovadas.

**L3-616 e L3-617** · MÉDIA · `_EMAN_0028A`@142 e @360 · 京介
- JP: 仕方のない奴だな。すぐそこまで、な
- EN: Geez, you're so pushy. Just up to that point then.
- ES: Vaya, eres tan insistente. Solo hasta ahí, entonces.
- Atual: Que garota. Só até ali, tá.
- Proposta: **Você não tem jeito, hein. Só até ali, tá.**
- Layout: 1>1 cx; 1 lin; 359
- Motivo: 仕方のない奴だな é a rendição carinhosa de quem cede. "Que garota." fica truncado e pode ser lido como elogio.

**L3-618 e L3-619** · MÉDIA · `_EMAN_0028A`@158 e @376 · 京介
- JP: 当たり前だろ。俺は……麻奈実のこと好きだって良く分かったし、お前以外はあり得ないよ
- EN: Of course. I... I realize how much I care for you, and... I can't imagine myself with anyone else.
- Atual: É claro. Eu... entendi muito bem que eu amo a Manami; ninguém além de você.
- Proposta: **É claro. Eu... entendi muito bem que eu te amo, Manami; não pode ser ninguém além de você.**
- Layout: 1>1 cx; 2 lin; 438 | É claro. Eu... entendi muito bem que eu te amo, / Manami; não pode ser ninguém além de você.
- Motivo: Declaração feita à própria Manami: o PT vigente passa de "a Manami" para "você" no meio da fala. "Ninguém além de você", sem verbo, também não traduz あり得ない. Mesmo critério de L3-547 e L3-567, aprovadas.

**L3-620 e L3-621** · MÉDIA · `_EMAN_0028A`@162 e @380 · 京介
- JP: 俺は、麻奈実が好きだ
- EN: I love you, Manami.
- ES: Te amo, Manami.
- Atual: Eu amo a Manami.
- Proposta: **Eu te amo, Manami.**
- Layout: 1>1 cx; 1 lin; 194
- Motivo: É a declaração, dita a ela (EN "I love you, Manami", ES "Te amo, Manami"). "Eu amo a Manami" soa como confissão a outra pessoa. Mesmo critério de L3-567, aprovada.
