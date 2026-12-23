# L3, bloco 7, parte 4: rota Manami (`_EMAN_0029E`, `_EMAN_0030B`, `_EMAN_0030E`) — 23/12/2026

**Estado: 30 propostas (L3-622 a L3-651: 13 pares + 4 avulsas) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B7_P4`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). OBJ em memória pendente na etapa local.** Bloco 7 ENCERRADO NO FONTE (48 + 39 + 46 + 30 = 163 unidades); rota Manami concluída no L3 (bloco 5: 89 + bloco 6: 118 + bloco 7: 163 = 370 unidades da leitura normal, mais 18 da repescagem Opus 5.6 = 388).

* Lidas: 208 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 211 registros em `COBERTURA_L3_BLOCO07_P4.tsv`. Cenas: 0029E 44, 0030B 14, 0030E 150.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0030E`@N = @N+313 (75 pares lidos). Aprovar ou recusar os dois IDs do par juntos. `_EMAN_0029E` e `_EMAN_0030B` não têm repetição.
* T-5 (4), fora da leitura e sem proposta: `_EMAN_0030E`@192, @219, @505 e @532. Reservadas: 0. Separadas: 0.
* Avisos de interface (5), fora da cobertura e intocados: `_EMAN_0029E`@108, @110 e @114; `_EMAN_0030B`@98 e @100.
* Propostas: 30 (0 graves, 10 médias, 20 leves): 0029E 4, 0030B 0, 0030E 26. `ST: rev1` preservado.
* Pontuação: reticências iniciais, travessões e sinal final iguais aos vigentes em todas.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5601, 5605 e 5609); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 478).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (em `_EMAN_0030E`, o mesmo vale para a unidade repetida):

* `_EMAN_0029E`@27: o JP grafa 奈緒 em vez de 菜緒; é a mesma Nao, e o PT está certo.
* `_EMAN_0029E`@49: "igualzinha à Manami de antigamente" é dito à Mio, então a 3ª pessoa fica.
* `_EMAN_0029E`@63: "será que o Kyou-chan vai chorar?" é a 3ª pessoa carinhosa da Manami, sem mistura com "você".
* `_EMAN_0030B`@51: "a sorte dele" e "vocês" conforme a `NT:` da cena.
* `_EMAN_0030E`@35: "Rodando o Kinkaku-ji", como "rodando a loja" em `_CKUR_0007A`@11.
* `_EMAN_0030E`@41: "Vamos pra Cidade do Cinema?" para そろそろ…, igual a `_EMAN_0019A`@20.
* `_EMAN_0030E`@101 e @125: a frase é cortada e retomada depois da fala da Manami, como no JP.
* `_EMAN_0030E`@172: espaço depois do `......` inicial, pontuação do L5.
* `_EMAN_0030E`@185 e @199: "o Onii-san" e "a Onee-san" em 3ª pessoa, tratamento da Ayase no projeto; @270: "o senhor", forma também usada por ela em `_BKIR_0013T` e `_BKIR_0014A`.

## Propostas

### `_EMAN_0029E`

**L3-622** · LEVE · `_EMAN_0029E`@43 · 京介
- JP: 嘘をつくな。それはおかあさんのパンツだろ。菜緒にはまだ早すぎる。没収
- EN: Don't lie. Those are Mommy's, right? You are too young for this. Confiscated.
- Atual: Não mente. Isso é a calcinha da mamãe. É cedo demais pra Nao. Confiscado.
- Proposta: **Não mente. Isso é a calcinha da mamãe. É cedo demais pra você, Nao. Confiscada.**
- Layout: 1>1 cx; 2 lin; 439 | Não mente. Isso é a calcinha da mamãe. É cedo / demais pra você, Nao. Confiscada.
- Motivo: Erro de concordância: o que se confisca é a calcinha ("Confiscada"). A bronca também começa na 2ª pessoa ("Não mente") e passa a falar da Nao na 3ª ("pra Nao"), embora ele fale com ela, como na @41.

**L3-623** · MÉDIA · `_EMAN_0029E`@59 · narração (Manami)
- JP: 新しく増えた家族の菜緒と美緒に振り回される毎日。
- EN: We get caught up in the whirlwind of our new family members' shenanigans on a daily basis.
- Atual: Todo dia levadas de um lado para o outro pela Nao e pela Mio, as novas integrantes da família.
- Proposta: **Todo dia, a Nao e a Mio, as novas integrantes da família, nos fazem correr de um lado para o outro.**
- Layout: 1>1 cx; 2 lin; 475 | Todo dia, a Nao e a Mio, as novas integrantes / da família, nos fazem correr de um lado para o outro.
- Motivo: Erro de referente e de gênero. Quem é arrastado pelas gêmeas é o casal (EN "We get caught up"); sem sujeito, "levadas" exclui o Kyousuke ou se liga às próprias gêmeas.

**L3-624** · LEVE · `_EMAN_0029E`@60 · narração (Manami)
- JP: やんちゃな双子だけど、わたしときょうちゃんのかけがえのない家族。
- EN: They certainly are little rascals, but we wouldn't trade them for anything in the world.
- Atual: São gêmeas arteiras, mas são a família insubstituível minha e do Kyou-chan.
- Proposta: **São gêmeas arteiras, mas, para mim e para o Kyou-chan, são uma família insubstituível.**
- Layout: 1>1 cx; 2 lin; 451 | São gêmeas arteiras, mas, para mim / e para o Kyou-chan, são uma família insubstituível.
- Motivo: "São a família insubstituível minha e do Kyou-chan" separa o possessivo do substantivo e trava a frase. O sentido de わたしときょうちゃんのかけがえのない家族 fica.

**L3-625** · MÉDIA · `_EMAN_0029E`@62 · 京介
- JP: 当たり前だろ。麻奈実と、双子の可愛い娘がいるからな
- EN: Of course. I have you and our two adorable daughters.
- Atual: É claro. Tenho a Manami e duas filhas gêmeas lindas.
- Proposta: **É claro. Tenho você, Manami, e duas filhas gêmeas lindas.**
- Layout: 1>1 cx; 2 lin; 277 | É claro. Tenho você, Manami, / e duas filhas gêmeas lindas.
- Motivo: Resposta direta à pergunta da Manami (@61); EN "I have you and our two adorable daughters". A 3ª pessoa soa como se falasse dela a outra pessoa. Mesmo critério de L3-419 e L3-565, aprovadas.

### `_EMAN_0030B`

0 novas propostas.

### `_EMAN_0030E`

**L3-626 e L3-627** · LEVE · `_EMAN_0030E`@24 e @337 · 麻奈実
- JP: 何か心配事があったら、ちゃんと言ってね？
- EN: If you're worried about something, you can tell me, okay?
- Atual: Se tiver alguma preocupação, fala direitinho, tá?
- Proposta: **Se tiver alguma preocupação, não deixa de me contar, tá?**
- Layout: 1>1 cx; 2 lin; 371 | Se tiver alguma preocupação, não deixa / de me contar, tá?
- Motivo: ちゃんと言ってね pede que ele não guarde a preocupação para si (EN "you can tell me"). "Fala direitinho" em PT se lê como pedido para falar com boa dicção ou bons modos.

**L3-628 e L3-629** · LEVE · `_EMAN_0030E`@26 e @339 · narração (Kyousuke)
- JP: 軽く言葉を返しながらも、心の中では麻奈実の気遣いに感謝していた。
- EN: Although I say that, I do appreciate her concern.
- ES: Aunque diga eso, sí aprecio su preocupación.
- Atual: Respondi de leve, mas, por dentro, agradecia a atenção da Manami.
- Proposta: **Respondi num tom leve, mas, por dentro, agradecia a atenção da Manami.**
- Layout: 1>1 cx; 2 lin; 461 | Respondi num tom leve, mas, por dentro, agradecia / a atenção da Manami.
- Motivo: 軽く言葉を返す = responder em tom despreocupado. "De leve" descreve a força de um toque, não uma resposta (critério de L3-467, aprovada).

**L3-630 e L3-631** · LEVE · `_EMAN_0030E`@36 e @349 · narração (Kyousuke)
- JP: ……いい加減、次に行かねえと日が暮れるな。
- EN: ...We better get going soon before it gets dark.
- ES: ...Mejor nos vamos pronto antes de que oscurezca.
- Atual: ......Já é hora de ir pro próximo, ou vai escurecer.
- Proposta: **......A gente precisa ir logo pro próximo lugar, ou vai escurecer.**
- Layout: 1>1 cx; 2 lin; 405 | ......A gente precisa ir logo pro próximo lugar, / ou vai escurecer.
- Motivo: "Ir pro próximo" fica sem substantivo: não se diz próximo o quê. "Precisa ir logo" traz o いい加減…行かねえと (EN "We better get going soon").

**L3-632 e L3-633** · LEVE · `_EMAN_0030E`@43 e @356 · 麻奈実
- JP: うん、そうだね
- EN: Yeah, sure.
- ES: Sí, claro.
- Atual: Vamos, é mesmo.
- Proposta: **É, vamos, sim.**
- Layout: 1>1 cx; 1 lin; 144
- Motivo: "Vamos, é mesmo." é decalque de うん、そうだね na ordem errada: "é mesmo" fica solto depois da resposta. EN "Yeah, sure", ES "Sí, claro".

**L3-634 e L3-635** · MÉDIA · `_EMAN_0030E`@100 e @413 · 京介
- JP: ……ははは、いや、まさかそんな訳ないじゃないか！
- EN: ...Hahaha, there's no way that can be true!
- ES: ...Jajaja, no hay forma de que eso sea verdad!
- Atual: ......Hahaha, não, imagina, como ia ser isso!
- Proposta: **......Hahaha, não, imagina, é claro que não!**
- Layout: 1>1 cx; 1 lin; 392
- Motivo: "Como ia ser isso!" não é frase do PT. そんな訳ないじゃないか é negação enfática, e o projeto traduz そんなわけない por "claro que não" (AKYO_0030A@138 e @248, FAYA_0001A@59).

**L3-636 e L3-637** · MÉDIA · `_EMAN_0030E`@150 e @463 · 桐乃
- JP: あ～もう、気分悪っ！　帰る
- EN: Well this ruined EVERYTHING! I'm going home.
- ES: Bueno, esto arruinó TODO! Me voy a casa.
- Atual: Aaah, chega, que mau humor! Vou embora.
- Proposta: **Aaah, chega, isso acabou com o meu humor! Vou embora.**
- Layout: 1>1 cx; 2 lin; 416 | Aaah, chega, isso acabou com o meu humor! / Vou embora.
- Motivo: 気分悪っ é o que a Kirino sente com a descoberta (EN "this ruined everything"). "Que mau humor!" se lê como comentário sobre o mau humor de outra pessoa.

**L3-638 e L3-639** · LEVE · `_EMAN_0030E`@199 e @512 · あやせ
- JP: ここで会ったのも何かの縁ですし！　お姉さんも、そのほうが楽しいですよねッ！？
- EN: Meeting here must be some sign, after all! Wouldn't it be more fun?!
- Atual: Já que nos encontramos aqui, deve ser o destino! A Onee-san também ia achar mais divertido, né!?
- Proposta: **Nos encontrarmos aqui deve ser coisa do destino! A Onee-san também ia achar mais divertido, né!?**
- Layout: 1>1 cx; 2 lin; 464 | Nos encontrarmos aqui deve ser coisa do destino! / A Onee-san também ia achar mais divertido, né!?
- Motivo: "Já que nos encontramos aqui, deve ser o destino" liga as orações por uma causa que não existe: o encontro é o próprio sinal do destino (ここで会ったのも何かの縁).

**L3-640 e L3-641** · MÉDIA · `_EMAN_0030E`@214 e @527 · 麻奈実
- JP: うん、いいよ
- EN: Sure, let's go.
- ES: Claro, vamos.
- Atual: Tá, pode ser.
- Proposta: **Claro, vamos sim.**
- Layout: 1>1 cx; 1 lin; 175
- Motivo: A narração seguinte (@215) diz que ela aceitou na hora e sorrindo (笑顔で快諾). "Tá, pode ser." em PT é aceitação morna e contradiz a piada. EN "Sure, let's go", ES "Claro, vamos".

**L3-642 e L3-643** · LEVE · `_EMAN_0030E`@220 e @533 · narração (Kyousuke)
- JP: 俺は思わず天を振り仰ぎながら、心の中で絶叫した。
- EN: I spontaneously look up at the sky, screaming internally.
- Atual: Olhei pro céu sem querer e berrei por dentro.
- Proposta: **Por reflexo, olhei pro céu e berrei por dentro.**
- Layout: 1>1 cx; 1 lin; 402
- Motivo: 思わず = por impulso. "Olhei pro céu sem querer" se lê como olhar por acidente (critério de L3-537, aprovada).

**L3-644 e L3-645** · LEVE · `_EMAN_0030E`@245 e @558 · 桐乃
- JP: あたしははじめてなの！
- EN: Well it's the first time for me!
- ES: Bueno, es mi primera vez!
- Atual: É a minha primeira vez!
- Proposta: **Mas pra mim é a primeira vez!**
- Layout: 1>1 cx; 1 lin; 286
- Motivo: O は de あたしは faz o contraste com a @238 ("A gente viu isso ontem!"; EN "it's the first time for me"). O PT vigente perde a réplica.

**L3-646 e L3-647** · LEVE · `_EMAN_0030E`@284 e @597 · narração (Kyousuke)
- JP: ……麻奈実？　あいつなら、さっきから桐乃にずっと手を引かれてんよ。＿桐乃のやつ、絶対わざとだな、ありゃ……
- EN: Manami? Well, she's being dragged along by the hand, courtesy of Kirino. The way Kirino's acting, she must be doing this on purpose...
- Atual: ......A Manami? Faz tempo que ela tá sendo puxada pela mão pela Kirino. A Kirino tá fazendo de propósito, com certeza...
- Proposta: **......A Manami? Faz tempo que a Kirino tá puxando ela pela mão. A Kirino tá fazendo de propósito, com certeza...**
- Layout: 1>1 cx; 3 lin; 478 | ......A Manami? Faz tempo que a Kirino tá puxando ela / pela mão. A Kirino tá fazendo de propósito, / com certeza...
- Motivo: "Puxada pela mão pela Kirino" repete "pela" com duas funções e trava a frase. Na voz ativa, o sentido é o mesmo.

**L3-648 e L3-649** · MÉDIA · `_EMAN_0030E`@287 e @600 · narração (Kyousuke)
- JP: そんなこんなで、桐乃たちに振り回されているうちに、二泊三日の旅行はあっさりと終わってしまった。
- EN: And so, our 3-day 2-night trip drew to a close, being pulled around by Kirino and Ayase.
- Atual: E assim, levado de um lado para o outro pela Kirino e pela Ayase, a viagem de três dias e duas noites acabou num instante.
- Proposta: **E assim, com a Kirino e a Ayase arrastando a gente de um lado para o outro, a viagem de três dias e duas noites acabou num instante.**
- Layout: 1>1 cx; 3 lin; 452 | E assim, com a Kirino e a Ayase arrastando a gente / de um lado para o outro, a viagem de três dias / e duas noites acabou num instante.
- Motivo: Particípio solto: "levado de um lado para o outro..." se liga gramaticalmente a "a viagem". Quem é arrastado são os dois viajantes.

**L3-650 e L3-651** · LEVE · `_EMAN_0030E`@309 e @622 · narração (Kyousuke)
- JP: こうして俺と麻奈実のはじめての旅行は、何事もなく――本っ当に何事も無く、終わりを迎えたのだった……
- EN: And that's how my first vacation with Manami ended. With nothing happening... absolutely nothing.
- Atual: E assim a primeira viagem minha e da Manami terminou sem nada acontecer — mas sem nada mesmo...
- Proposta: **E assim a minha primeira viagem com a Manami terminou sem acontecer nada — mas nada mesmo...**
- Layout: 1>1 cx; 2 lin; 463 | E assim a minha primeira viagem com a Manami / terminou sem acontecer nada — mas nada mesmo...
- Motivo: "A primeira viagem minha e da Manami" e "sem nada acontecer — mas sem nada mesmo" travam a frase, que é o fecho cômico da cena (EN "my first vacation with Manami").
