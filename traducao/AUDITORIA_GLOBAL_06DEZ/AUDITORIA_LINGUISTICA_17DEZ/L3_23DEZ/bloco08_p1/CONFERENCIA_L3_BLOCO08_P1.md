# L3, bloco 8, parte 1: rota Ayase (`_FAYA_0000A` a `_FAYA_0003A`) — 23/12/2026

**Estado: 27 propostas (L3-652 a L3-678) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B8_P1`, `--sem-obj`; 0 recusadas; o par L3-674/L3-675 aplicado junto). OBJ em memória pendente na etapa local.** Critério conservador confirmado na aprovação: as unidades de `traducao/disco2/revisao_humana/_FAYA_*.tsv` seguem separadas, sem proposta automática, no resto da rota Ayase.

* Lidas: 329 falas L3 (EN e ES onde o arquivo tem) + 4 títulos = 333 registros. Cenas: 0000A 162, 0001A 75, 0002A 67, 0003A 25. O `COBERTURA_L3_BLOCO08_P1.tsv` tem 340 linhas: os 333 registros e mais 7 linhas marcadas "EXCLUÍDA" (2 reservadas e 5 T-5).
* Reservadas (2), intocadas: `_FAYA_0000A`@215 e `_FAYA_0002A`@121. T-5 (5), intocadas: `_FAYA_0001A`@102, @111 e @199; `_FAYA_0002A`@64 e @159.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 2, mas os arquivos `traducao/disco2/revisao_humana/_FAYA_0000A` a `_0003A` listam 72 unidades (romance com personagem menor de idade), todas com o estado "PENDENTE DE TRADUÇÃO EXTERNA". São as 2 reservadas, 2 das T-5 (`_FAYA_0001A`@111 e `_FAYA_0002A`@64), 2 títulos (`_FAYA_0000A` e `_FAYA_0001A`) e 66 falas L3 (importadas na A6, sem aprovação humana registrada). Nenhuma recebeu proposta.
* Separadas para revisão humana, sem proposta: 80 falas L3, sendo 66 do `revisao_humana/` e 14 por critério desta leitura (`_FAYA_0000A` @77, @78, @79, @181, @216, @247, @255; `_FAYA_0001A` @105, @116, @123; `_FAYA_0002A` @50, @59, @86, @125). O `SEPARADAS_REVISAO_HUMANA.tsv` lista também as 2 reservadas, as 2 T-5 e os 2 títulos citados acima.
* Duas separadas têm problema só de texto, para a decisão humana: `_FAYA_0001A`@123 ("eu sabia?", afirmação com ponto de interrogação) e `_FAYA_0000A`@181 ("Sério, hein." perde o eco do "a sério" da @180).
* Propostas: 27 (0 graves, 15 médias, 12 leves): 0000A 13, 0001A 7, 0002A 5, 0003A 2. `ST: rev1` preservado. L3-674 e L3-675 são par: aprovar ou recusar juntas.
* Trechos repetidos em ramos: nenhum nestas cenas (conferido por script).
* Pontuação: reticências iniciais, travessões e sinal final iguais aos vigentes em todas.
* Títulos: os 4 são iguais no `envpsp.tsv` (tokens 5613, 5617, 5621 e 5625); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 477).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Lidos e mantidos de propósito:

* `_FAYA_0000A`@46: "Mesmo assim..." para にしても, padrão do projeto.
* `_FAYA_0000A`@188: "Enquanto respondia" tem sujeito oculto; a @187 resolve.
* `_FAYA_0000A`@336 e `_FAYA_0001A`@134: têm quebra manual (＿); texto e quebra mantidos.
* `_FAYA_0001A`@43: "Masch... Maschera, era?" reproduz a hesitação de マス……ケラ？.
* `_FAYA_0001A`@195: "É... Ayase-san...?" para あ、あの; aqui a pausa deixa clara a hesitação.
* `_FAYA_0002A`@34 e @35: "profundos" e "estreitos" mantêm a oposição 深い / 狭い do JP.
* `_FAYA_0002A`@176: "Não pode—?" traz o travessão do JP para o fim; pontuação do L5.
* `_FAYA_0003A`@28: narração em 3ª pessoa ("a Ayase tava assustadora"), não fala dirigida a ela.

## Propostas

### `_FAYA_0000A`

**L3-652** · MÉDIA · `_FAYA_0000A`@49 · narração (Kyousuke)
- JP: 思えば――
- EN: Thinking back...
- ES: Recordando eso...
- Atual: Pensando bem—
- Proposta: **Olhando pra trás—**
- Layout: 1>1 cx; 1 lin; 168
- Motivo: 思えば abre a lembrança de como o namoro começou (EN "Thinking back", ES "Recordando"). "Pensando bem" em PT indica mudança de opinião. O travessão fica.

**L3-653** · LEVE · `_FAYA_0000A`@73 · narração (Kyousuke)
- JP: ギャルゲーの特訓（？）中に桐乃に襲来されたり……
- EN: Kirino barging into the room in the middle of a special galge training session...
- Atual: Levei uma invasão da Kirino no meio do treino (?) de galge...
- Proposta: **A Kirino invadiu o nosso treino (?) de galge...**
- Layout: 1>1 cx; 1 lin; 403
- Motivo: "Levei uma invasão da Kirino" é decalque da passiva 襲来され. O sentido e o "(?)" ficam.

**L3-654** · LEVE · `_FAYA_0000A`@208 · narração (Kyousuke)
- JP: そしていつもの公園に差し掛かったとき、 急にあやせが足を止めた。
- EN: Then we arrived at the usual park and Ayase stopped.
- Atual: E, quando passamos pelo parque de sempre, a Ayase parou de repente.
- Proposta: **E, quando chegamos ao parque de sempre, a Ayase parou de repente.**
- Layout: 1>1 cx; 2 lin; 459 | E, quando chegamos ao parque de sempre, a Ayase / parou de repente.
- Motivo: 差し掛かった = chegar a (EN "arrived at"). "Quando passamos pelo parque" diz que eles seguiram adiante, e a cena continua ali.

**L3-655** · MÉDIA · `_FAYA_0000A`@269 · 京介
- JP: 俺の好きなところ？
- EN: Somewhere I'd like to go?
- ES: Un lugar que me gustaría a mí?
- Atual: Aonde eu gosto?
- Proposta: **Um lugar de que eu gosto?**
- Layout: 1>1 cx; 1 lin; 261
- Motivo: Erro de regência: "aonde" não combina com "gostar". Ele repete o que ela disse na @268 ("um lugar de que você gosta").

**L3-656** · LEVE · `_FAYA_0000A`@303 · 京介
- JP: おう。……で、どこに行きたいかだっけ？
- EN: Yeah. So, we were talking about where to go.
- ES: Sí. Bueno, estábamos hablando de a dónde ir.
- Atual: Pode deixar. ......E aí, aonde a gente quer ir?
- Proposta: **Pode deixar. ......E aí, a pergunta era aonde eu quero ir, né?**
- Layout: 1>1 cx; 2 lin; 422 | Pode deixar. ......E aí, a pergunta era aonde eu / quero ir, né?
- Motivo: だっけ retoma o assunto interrompido pela conversa do vestibular (EN "we were talking about where to go"). O PT vigente faz uma pergunta nova, e o "Isso" da Ayase (@305) fica sem apoio.

**L3-657** · MÉDIA · `_FAYA_0000A`@311 · 京介
- JP: え？　だって、どこでもいいんだろ？
- EN: Eh? Didn't you say anywhere is fine?
- ES: Eh? No dijiste que cualquier lugar estaba bien?
- Atual: Hã? Mas não era qualquer lugar?
- Proposta: **Hã? Mas não podia ser qualquer lugar?**
- Layout: 1>1 cx; 1 lin; 366
- Motivo: どこでもいい = qualquer lugar serve (EN "anywhere is fine"). "Mas não era qualquer lugar?" pode ser lido como "era um lugar especial".

**L3-658** · MÉDIA · `_FAYA_0000A`@327 · あやせ
- JP: 選択の幅が極端に狭いというか…… 妙に同じところばっかり選ぶし……
- EN: Or rather, your range of choices is extremely small and you always end up choosing the same places.
- Atual: As opções são estreitíssimas, sei lá... você sempre escolhe os mesmos lugares...
- Proposta: **As suas opções são limitadas demais, eu diria... você sempre escolhe os mesmos lugares...**
- Layout: 1>1 cx; 2 lin; 439 | As suas opções são limitadas demais, eu diria... / você sempre escolhe os mesmos lugares...
- Motivo: "Opções estreitíssimas" é decalque de 選択の幅が狭い. "Sei lá" para というか também destoa da Ayase, que fala com educação (GLOSSARIO §4).

**L3-659** · MÉDIA · `_FAYA_0000A`@330 · narração (Kyousuke)
- JP: さすがに、ここで秋葉原はないだろ……
- EN: I can't just say Akihabara in this situation, can I?
- ES: No puedo simplemente decir Akihabara en esta situación, verdad?
- Atual: Aqui, Akihabara não dá, né...
- Proposta: **Numa hora dessas, falar em Akihabara não dá, né...**
- Layout: 1>1 cx; 1 lin; 454
- Motivo: ここで = neste ponto da conversa (EN "in this situation", ES "en esta situación"). "Aqui" se lê como o lugar onde eles estão.

**L3-660** · MÉDIA · `_FAYA_0000A`@334 · narração (Kyousuke)
- JP: 俺の答えに、あやせは呆れたようにため息をついた。
- EN: Hearing my answer, Ayase sighed.
- ES: Al escuchar mi respuesta, Ayase suspiró.
- Atual: Com a minha resposta, a Ayase suspirou, pasma.
- Proposta: **Com a minha resposta, a Ayase suspirou, como quem perde a paciência.**
- Layout: 1>1 cx; 2 lin; 477 | Com a minha resposta, a Ayase suspirou, como quem / perde a paciência.
- Motivo: 呆れたように = cansada da resposta dele, como na @333 ("Pense um pouco, vai..."). "Pasma" é espanto. Mesmo critério de L3-383, aprovada.

**L3-661** · LEVE · `_FAYA_0000A`@374 · narração (Kyousuke)
- JP: どうやらあやせは、今までずっと俺に合わせてくれてたらしい。
- EN: It seems like Ayase has gone along with what I've wanted since the beginning.
- Atual: Pelo jeito, a Ayase sempre foi se adaptando a mim.
- Proposta: **Pelo jeito, esse tempo todo a Ayase vinha fazendo o que eu queria.**
- Layout: 1>1 cx; 2 lin; 448 | Pelo jeito, esse tempo todo a Ayase vinha fazendo / o que eu queria.
- Motivo: 俺に合わせてくれてた = ceder ao gosto dele (EN "gone along with what I've wanted"). "Foi se adaptando a mim" sugere mudança gradual do jeito dela.

**L3-662** · LEVE · `_FAYA_0000A`@376 · 京介
- JP: 今度からは、もっといろいろ候補に入れて考えてみるか
- EN: Let's think up some more places to go to from now on then.
- Atual: Da próxima vez, vou pensar em mais opções.
- Proposta: **Daqui pra frente, vou pensar em mais opções.**
- Layout: 1>1 cx; 1 lin; 426
- Motivo: 今度からは vale de agora em diante (EN "from now on"). "Da próxima vez" fala de uma ocasião só, e desta vez quem escolhe é ela (@388).

**L3-663** · MÉDIA · `_FAYA_0000A`@416 · narração (Kyousuke)
- JP: こうして俺は、再びあやせと秋葉原に出向くことになった。
- EN: And thus, we decided to visit Akihabara again.
- ES: Y así, decidimos visitar Akihabara otra vez.
- Atual: E assim, eu acabei indo de novo a Akihabara com a Ayase.
- Proposta: **E assim ficou decidido que eu iria de novo a Akihabara com a Ayase.**
- Layout: 1>1 cx; 2 lin; 376 | E assim ficou decidido que eu iria de novo / a Akihabara com a Ayase.
- Motivo: 出向くことになった = ficou combinado (EN "we decided to visit"). "Acabei indo" conta a ida como já feita, mas ela só acontece na cena seguinte, e a @417 fala da preocupação de antes.

**L3-664** · LEVE · `_FAYA_0000A`@417 · narração (Kyousuke)
- JP: なんというか……不安だ。
- EN: How should I put this... It's making me uneasy.
- ES: Cómo decirlo... me pone incómodo.
- Atual: Como dizer... tô inseguro.
- Proposta: **Como dizer... tô preocupado.**
- Layout: 1>1 cx; 1 lin; 260
- Motivo: 不安だ = apreensão com o passeio (EN "uneasy"). "Inseguro" em PT é falta de confiança em si.

### `_FAYA_0001A`

**L3-665** · MÉDIA · `_FAYA_0001A`@14 · narração (Kyousuke)
- JP: 俺は普段決して感じることのない衆目の視線に、ため息をついた。
- EN: I sighed when I felt the unprecedented attention that we attracted.
- Atual: Suspirei sob olhares do público que eu normalmente nunca sinto.
- Proposta: **Suspirei sob os olhares das pessoas em volta, coisa que eu normalmente nunca sinto.**
- Layout: 1>1 cx; 2 lin; 459 | Suspirei sob os olhares das pessoas em volta, coisa / que eu normalmente nunca sinto.
- Motivo: "Olhares do público que eu nunca sinto" é decalque de 衆目の視線, e o "que" se liga a "público".

**L3-666** · MÉDIA · `_FAYA_0001A`@127 · narração (Kyousuke)
- JP: ……すこし杓子定規だが。
- EN: And she's quite a stickler for the rules.
- ES: Y es bastante estricta con las reglas.
- Atual: ......Meio inflexível, mas.
- Proposta: **......Embora seja meio inflexível.**
- Layout: 1>1 cx; 1 lin; 275
- Motivo: "..., mas." termina solto, sem complemento. Mesmo achado de L3-133 e L3-143, aprovadas. Continua a @126 ("o jeito de pensar da Ayase").

**L3-667** · LEVE · `_FAYA_0001A`@135 · narração (Kyousuke)
- JP: 俺がそう言って一枚の紙を取り出すと、 あやせも興味深そうにのぞき込んできた。
- EN: As I said that, I took out a piece of paper that Ayase immediately showed great interest in.
- Atual: Quando tirei uma folha de papel, a Ayase também espiou, interessada.
- Proposta: **Quando eu disse isso e tirei uma folha de papel, a Ayase espiou, interessada.**
- Layout: 1>1 cx; 2 lin; 428 | Quando eu disse isso e tirei uma folha de papel, / a Ayase espiou, interessada.
- Motivo: O PT vigente omite 俺がそう言って, e "também espiou" dá a entender que mais alguém espiava.

**L3-668** · LEVE · `_FAYA_0001A`@143 · narração (Kyousuke)
- JP: 一般向けのライトなところから、かなりディープなところまで、詳細に書いてある。
- EN: From places aimed at the general public to the more specialised stores, everything was thoroughly described.
- Atual: Tem de tudo escrito em detalhe, dos lugares leves, pro público geral, até os bem profundos.
- Proposta: **Tem de tudo escrito em detalhe, dos lugares leves, pro público geral, até os bem barra-pesada.**
- Layout: 1>1 cx; 2 lin; 452 | Tem de tudo escrito em detalhe, dos lugares leves, / pro público geral, até os bem barra-pesada.
- Motivo: "Lugares profundos" é decalque de ディープ. O Disco 1 já usa "bem barra-pesada" para かなりディープな (GIFG_0037A@48).

**L3-669** · LEVE · `_FAYA_0001A`@154 · narração (Kyousuke)
- JP: 俺はあやせに秋葉原の知識を教えながら、目的の場所に向かって歩き出した。
- EN: I taught Ayase all I knew about Akihabara as we were walking to our first stop.
- Atual: Ensinando à Ayase o que eu sabia de Akihabara, fui andando até o lugar que a gente queria.
- Proposta: **Ensinando à Ayase o que eu sabia de Akihabara, saí andando rumo ao nosso destino.**
- Layout: 1>1 cx; 2 lin; 458 | Ensinando à Ayase o que eu sabia de Akihabara, saí / andando rumo ao nosso destino.
- Motivo: 歩き出した = começou a andar. "Fui andando até o lugar" já conta a chegada, que só vem na @171.

**L3-670** · LEVE · `_FAYA_0001A`@173 · narração (Kyousuke)
- JP: 桐乃たちのおかげで、この手のことにすっかり 慣れちまったけど、改めて言われるとたしかに 凄まじい光景だ。
- EN: I've gotten used to it thanks to Kirino and the others, but like Ayase said, it really is an intense environment.
- Atual: Graças à Kirino e às outras, eu me acostumei totalmente com isso, mas, dito assim de novo, é de fato uma cena impressionante.
- Proposta: **Graças à Kirino e às outras, eu me acostumei totalmente com isso, mas, agora que ela falou, é de fato uma cena impressionante.**
- Layout: 1>1 cx; 3 lin; 431 | Graças à Kirino e às outras, eu me acostumei / totalmente com isso, mas, agora que ela falou, é / de fato uma cena impressionante.
- Motivo: 改めて言われると = ao ouvir alguém comentar (EN "like Ayase said"). "Dito assim de novo" diz que ela repetiu a fala. Mesmo critério de L3-423, aprovada.

**L3-671** · MÉDIA · `_FAYA_0001A`@200 · narração (Kyousuke)
- JP: 刃物を撫でるあやせたんの瞳の色に、不気味な感じが するのは気のせいだろうか？
- EN: It could be my imagination, but I think I felt something ominous in Ayase's eyes as she was caressing the edged tool.
- Atual: Será impressão minha que os olhos da Ayase-tan, alisando as lâminas, têm algo de sinistro?
- Proposta: **Será impressão minha que, enquanto ela alisa as lâminas, os olhos da Ayase-tan têm algo de sinistro?**
- Layout: 1>1 cx; 2 lin; 469 | Será impressão minha que, enquanto ela alisa as / lâminas, os olhos da Ayase-tan têm algo de sinistro?
- Motivo: Erro de referente: no PT vigente, são os olhos que alisam as lâminas. "Ayase-tan" fica.

### `_FAYA_0002A`

**L3-672** · LEVE · `_FAYA_0002A`@30 · 京介
- JP: それでどうする？ 取り敢えず、軽いところは一通り回ったけど
- EN: So what's next? We've gone around to the moderate places already.
- Atual: E aí, o que fazemos? Já passamos pelos lugares leves, por enquanto.
- Proposta: **E aí, o que fazemos? Pelos lugares leves, pelo menos, a gente já passou.**
- Layout: 1>1 cx; 2 lin; 377 | E aí, o que fazemos? Pelos lugares leves, / pelo menos, a gente já passou.
- Motivo: 取り敢えず…一通り = ao menos essa parte já foi vista. "Por enquanto" depois de "já passamos" não fecha sentido. Critério próximo de L3-319, aprovada.

**L3-673** · LEVE · `_FAYA_0002A`@96 · narração (Kyousuke)
- JP: 突然、俺の携帯がメールの着信を告げた。
- EN: Suddenly, my phone mail notification rang.
- ES: De repente, sonó la notificación de un mensaje en mi celular.
- Atual: De repente, o meu celular avisou que chegou e-mail.
- Proposta: **De repente, o meu celular avisou que tinha chegado um e-mail.**
- Layout: 1>1 cx; 2 lin; 461 | De repente, o meu celular avisou que tinha chegado / um e-mail.
- Motivo: Falta o artigo, e o tempo verbal não combina ("avisou que chegou").

**L3-674** · MÉDIA · `_FAYA_0002A`@137 · 京介
- JP: あ、悪い。ちょっと知り合いからメールでさ
- EN: Ah, sorry. I got a mail from someone I know.
- ES: Ah, perdón. Recibí un mensaje de alguien que conozco.
- Atual: Ah, desculpa. É um e-mail de um conhecido.
- Proposta: **Ah, desculpa. É um e-mail de gente conhecida.**
- Layout: 1>1 cx; 1 lin; 431
- Motivo: 知り合い não tem gênero, e a pessoa é a Saori (@147). "Um conhecido" vira mentira na boca dele, justo na cena em que a Ayase desconfia; o JP só é vago. Par com a @139.

**L3-675** · MÉDIA · `_FAYA_0002A`@139 · あやせ
- JP: 知り合い、ですか……
- EN: Someone you know...?
- ES: Alguien que conoces...?
- Atual: Conhecido...
- Proposta: **Gente conhecida...**
- Layout: 1>1 cx; 1 lin; 180
- Motivo: A Ayase repete a expressão dele. Par com a @137.

**L3-676** · MÉDIA · `_FAYA_0002A`@170 · narração (Kyousuke)
- JP: なんでそうなんの！？ ただメール読んだだけですよ！？
- EN: Where did she get that from!? I was just reading a mail, right!?
- Atual: Por que isso agora!? Eu só li um e-mail!?
- Proposta: **Como você chegou nisso!? Eu só li um e-mail!?**
- Layout: 1>1 cx; 1 lin; 416
- Motivo: なんでそうなんの contesta a conclusão dela; não há "agora" no JP. A mesma frase já é "Como você chegou nisso" em _BKIR_0018A@318. Mesmo critério de L3-75, aprovada.

### `_FAYA_0003A`

**L3-677** · MÉDIA · `_FAYA_0003A`@27 · あやせ
- JP: それはそうなんですけど…… ちょっとは抵抗してください！
- EN: That's true but... You should've resisted a bit!
- ES: Eso es verdad, pero... deberías haber opuesto un poco de resistencia!
- Atual: Isso é verdade, mas... resista um pouco, né!
- Proposta: **Isso é verdade, mas... você podia ter resistido um pouco!**
- Layout: 1>1 cx; 2 lin; 425 | Isso é verdade, mas... você podia ter resistido / um pouco!
- Motivo: Ela reclama do que já passou (EN "You should've resisted", ES "deberías haber opuesto"). "Resista um pouco" pede uma ação futura.

**L3-678** · MÉDIA · `_FAYA_0003A`@40 · 京介
- JP: なにが？
- EN: What for?
- ES: Por qué?
- Atual: O quê?
- Proposta: **Com o quê?**
- Layout: 1>1 cx; 1 lin; 125
- Motivo: Responde a "Mas eu fiquei feliz" (@39): fica-se feliz com alguma coisa (EN "What for?"). "O quê?" se lê como espanto ou como quem não ouviu.
