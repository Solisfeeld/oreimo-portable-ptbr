# L3, bloco 10, parte 1: rota Sena (`_GSEN_0000A` a `_GSEN_0007A`) — 23/12/2026

**Estado: 25 propostas (L3-768 a L3-792) APROVADAS (autonomia editorial; a L3-792 com ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B10_P1`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 356 falas L3 + 8 títulos = 364 registros. Cenas: 0000A 13, 0001T 23, 0002A 54, 0003A 34, 0004A 50, 0005T 47, 0006A 40, 0007A 95. O `COBERTURA_L3_BLOCO10_P1.tsv` tem 467 linhas: os 364 registros e mais 103 linhas "EXCLUÍDA" (99 reservadas e 12 T-5, com 8 nas duas listas).
* **Alcance real da leitura:** as 356 falas foram lidas contra JP, EN e ES (onde há). As 99 falas do `revisao_humana/` são as mesmas 99 reservadas: foram só identificadas pelo script, sem avaliação do texto, e aparecem na cobertura como "EXCLUÍDA". A única linha "SEPARADA" é o título `_GSEN_0000A`@1.
* Reservadas (MAPA_L3), intocadas (99): `_GSEN_0000A` @43, @44, @45, @47, @52, @71, @72, @78, @80, @82; `_GSEN_0001T` @35, @36, @54, @55, @62, @65, @68, @69, @72, @73, @78; `_GSEN_0002A` @44, @45, @51, @52, @70, @71, @192, @201, @202; `_GSEN_0003A` @18, @19, @20, @21, @22, @23, @24, @25, @52, @53, @54, @55, @56, @57, @58, @59, @60, @61, @63, @64, @66, @67, @68, @69, @70, @71, @72, @73, @75, @76, @77, @78, @81, @82, @83, @84, @85, @86, @87, @88, @89, @90; `_GSEN_0005T` @37, @40, @41, @45, @49, @52, @53, @54, @55, @57, @58, @63, @64, @65, @68; `_GSEN_0006A` @83, @93, @95, @105, @129; `_GSEN_0007A` @52, @58, @59, @77, @164, @168, @183.
* T-5 (12), intocadas: `_GSEN_0002A` @147; `_GSEN_0003A` @52, @56, @61, @72, @73, @81, @89, @98; `_GSEN_0004A` @84, @112; `_GSEN_0005T` @49. Também reservadas: `_GSEN_0003A`@52, `_GSEN_0003A`@56, `_GSEN_0003A`@61, `_GSEN_0003A`@72, `_GSEN_0003A`@73, `_GSEN_0003A`@81, `_GSEN_0003A`@89, `_GSEN_0005T`@49.
* `revisao_humana/` (100 linhas: 99 falas e 1 título), todas separadas e sem proposta. A `_GSEN_0004A` não tem arquivo nessa pasta.
* Separadas por critério desta leitura, sem proposta (26): `_GSEN_0000A` @46; `_GSEN_0001T` @45, @51, @52; `_GSEN_0002A` @170; `_GSEN_0005T` @24, @26, @28, @36, @70, @72, @73, @82, @108, @131; `_GSEN_0006A` @61, @64, @82, @92, @94; `_GSEN_0007A` @62, @63, @120, @122, @166, @167.
* Propostas: 25 (0 graves, 15 médias, 10 leves): 0000A 0, 0001T 2, 0002A 7, 0003A 2, 0004A 1, 0005T 3, 0006A 2, 0007A 8. `ST: rev1` preservado.
* Pontuação: só a L3-771 muda o sinal final ("?" para "!?", como no JP); a L3-776 muda pontuação interna. Reticências e travessões iguais aos vigentes.
* Títulos: os 8 são iguais no `envpsp.tsv` (tokens 5937, 5941, 5945, 5949, 5953, 5957, 5961, 5965); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Não há avisos de interface nestas cenas.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas por caixa, até 480 u; maior: 477). Todas em 1 caixa, menos a L3-791, que já ocupa 2 no PT vigente e continua em 2. O medidor reproduziu os 15 valores registrados na parte 3 do bloco 9.
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Conferência dos números do pedido: todos batem com o `MAPA_L3.tsv` e com as marcas `NT`. Única observação: o título `_GSEN_0000A`@1 também traz a marca de reserva na `NT`; ele não conta entre as 99 reservadas, que são falas, e já está no `revisao_humana/`.

Decididas em conjunto e aprovadas: L3-785 + L3-786 ("Onii-chan" dito ao irmão) e L3-787 + L3-788 (pergunta e resposta).

**Norma para o resto da rota (decisão editorial de 23/12):** a Sena chama o irmão de "Onii-chan" quando fala com ele (`GLOSSARIO.md` §4); em 3ª pessoa, para os outros, segue "o meu irmão". As ocorrências de "mano" citadas abaixo serão avaliadas nas partes seguintes; nada foi alterado fora das 25 falas.

Registro da leitura que levou à norma acima, tratamento do irmão: o `GLOSSARIO.md` (§4) diz que a Sena chama o Akagi de "Onii-chan", e as propostas L3-785 e L3-786 seguem isso. Mais adiante na rota, o PT vigente usa "mano" (`_GSEN_0012A`@114, `_GSEN_0016A`@29, @47, @74 e @136, `_GSEN_0017T`@17, `_GSEN_0025A`@260). Fica só registrado, para as próximas partes.

Observações nas separadas por critério, para a revisão humana (sem proposta):

* `_GSEN_0000A`@46: "Ah" não reproduz o corte de せっ (EN e ES "Se...").
* `_GSEN_0001T`@45: "Assim, agora a culpa é dos outros" é decalque de 人のせいにして (ele põe a culpa nela; EN "you're blaming me").
* `_GSEN_0005T`@131: "o meu irmão comigo ainda—" fica truncado além do corte do JP.
* `_GSEN_0006A`@61: "Mas foi bom. Ter alguém como o senpai." põe no passado um よかった de alívio (EN "thank goodness").

Lidos e mantidos de propósito:

* `_GSEN_0002A`@72 e `_GSEN_0006A`@92: "Mesmo assim" para にしても e それにしても, padrão do projeto.
* `_GSEN_0003A`@46: o presidente cita a Sena pelo nome na reunião, como no JP; "queremos" é a leitura coletiva.
* `_GSEN_0003A`@92 e @95: "Senacchi" para 瀬菜っち, apelido do presidente, distinto de "Senachi" (せなちー).
* `_GSEN_0003A`@107: "Sei lá..." para なんか, no registro do Kyousuke.
* `_GSEN_0004A`@99: "Não é ruim" para 悪い気はしない, seco, mas compreensível depois da @98.
* `_GSEN_0004A`@143 e `_GSEN_0006A`@25 a @31: "nojento" para 気持ち悪い, igual nas duas cenas.
* `_GSEN_0005T`@104: "motivos que não dá pra evitar" para やむにやまれぬ事情, retomado na @108.
* `_GSEN_0007A`@45: "estudo social" para 社会勉強, conforme a `NT:` da cena.
* `_GSEN_0007A`@92 e @95: maiúsculas para a fala em katakana, conforme a `NT:` da cena.

Fora do escopo, só registrado: `_GSEN_0013T`@154 também usa "até a sala do clube" para また部室で (mesmo caso da L3-784), e `_GSEN_0019A`@117 e `_CKUR_0003A`@37 usam "de qualquer jeito que se olhe" para どう見ても (mesmo caso da L3-789).

## Propostas

### `_GSEN_0001T`

**L3-768** · MÉDIA · `_GSEN_0001T`@87 · 瀬菜

- JP: …………そ、そーですね
- EN: Sena「...O-Okay.」
- ES: 「...V-Vale.」
- Atual: ............É-é mesmo.
- Proposta: **............T-tá bom.**
- Layout: 1>1 cx; 1 lin; 166
- Motivo: Responde ao pedido "Fica de bem comigo, tá?" (@84): ela aceita (EN "O-Okay", ES "V-Vale"). "É-é mesmo" concorda com uma afirmação e não responde a um pedido. O gaguejo e as reticências ficam.

**L3-769** · LEVE · `_GSEN_0001T`@89 · 瀬菜

- JP: 先輩がぶつかった原因はこっちにもあるんで、仕方ない……ってことにしといてあげます
- EN: Sena「I hold some responsibility in bumping into you as well, so I'll let this one go.」
- Atual: Uma parte da culpa de você ter trombado é minha também, então... vou deixar como coisa que não tinha jeito.
- Proposta: **Uma parte da culpa de você ter trombado é minha também, então... vou considerar que não teve jeito.**
- Layout: 1>1 cx; 2 lin; 475 | Uma parte da culpa de você ter trombado é minha / também, então... vou considerar que não teve jeito.
- Motivo: 仕方ない……ってことにしといてあげます = ela aceita tratar o caso como inevitável (EN "I'll let this one go"). "Deixar como coisa que não tinha jeito" é decalque de ってことにしとく. A pausa fica.

### `_GSEN_0002A`

**L3-770** · LEVE · `_GSEN_0002A`@23 · 瀬菜

- JP: メール送ってすぐに来てくれるなんて、先輩やる気満々なんじゃないですか？
- EN: Sena「Showing up right after I texted you, well aren't you brimming with energy?」
- Atual: Veio logo depois que eu mandei o e-mail; o senpai tá cheio de vontade, hein?
- Proposta: **Veio logo depois que eu mandei o e-mail; o senpai tá cheio de disposição, hein?**
- Layout: 1>1 cx; 2 lin; 472 | Veio logo depois que eu mandei o e-mail; o senpai / tá cheio de disposição, hein?
- Motivo: やる気満々 = cheio de disposição (EN "brimming with energy"). "Cheio de vontade", sem dizer de quê, fica incompleto e lembra "cheio de vontades" (mimado).

**L3-771** · LEVE · `_GSEN_0002A`@39 · 瀬菜

- JP: ええっ？　そうなんですか！？
- EN: Sena「Ehhh? Really!?」
- ES: 「Ehhh? En serio!?」
- Atual: Hã? Sério?
- Proposta: **Hã? Sério!?**
- Layout: 1>1 cx; 1 lin; 116
- Motivo: O JP fecha com ！？: ela se espanta por ele não ter visto o e-mail (EN "Really!?", ES "En serio!?"). O PT vigente perdeu a exclamação. Muda o sinal final, de "?" para "!?", como no JP.

**L3-772** · LEVE · `_GSEN_0002A`@74 · 瀬菜

- JP: あたし、先輩には制作進行の才能があると見てるんです。今回はその辺をお願いしたいと思ってて
- EN: Sena「I believe you have the talent to manage a project. I'm hoping you can do something along those lines.」
- Atual: Eu acho que o senpai tem talento pra coordenação de produção. Desta vez, queria pedir isso pra você.
- Proposta: **Eu acho que você tem talento pra coordenação de produção, senpai. Desta vez, queria pedir isso pra você.**
- Layout: 1>1 cx; 3 lin; 436 | Eu acho que você tem talento pra coordenação / de produção, senpai. Desta vez, / queria pedir isso pra você.
- Motivo: O PT vigente mistura "o senpai" e "você" na mesma fala. Ela fala com ele: vocativo e 2ª pessoa até o fim. Mesmo critério de L3-158 e L3-168, aprovadas.

**L3-773** · MÉDIA · `_GSEN_0002A`@96 · 京介

- JP: おいおい、あんまり期待すんなよ
- EN: Kyousuke「Hey now, don't expect too much.」
- ES: 「Vamos, no esperes demasiado.」
- Atual: Ei, ei, não espera tanto assim.
- Proposta: **Ei, ei, não cria tanta expectativa.**
- Layout: 1>1 cx; 1 lin; 301
- Motivo: 期待すんな = não criar expectativa (EN "don't expect too much"). Sem complemento, "não espera tanto assim" se lê como não aguardar tanto tempo. Mesmo critério de L3-443, aprovada.

**L3-774** · LEVE · `_GSEN_0002A`@131 · 瀬菜

- JP: 部長が作るゲームは、性格の悪さがにじみ出た超絶難易度の自己満シューティングだけですから
- EN: Sena「The games he makes reveals his mischievous nature well, extremely challenging shooting games that only he can appreciate.」
- Atual: Os jogos que o presidente faz são só shooters egocêntricos de dificuldade absurda, que escancaram o mau caráter dele.
- Proposta: **Os jogos que o presidente faz são só shooters de dificuldade absurda, feitos pra satisfação pessoal, que escancaram o mau caráter dele.**
- Layout: 1>1 cx; 3 lin; 432 | Os jogos que o presidente faz são só shooters / de dificuldade absurda, feitos pra satisfação / pessoal, que escancaram o mau caráter dele.
- Motivo: 自己満 = feito só para a satisfação de quem cria (EN "that only he can appreciate"). "Shooters egocêntricos" dá traço de pessoa ao jogo. O projeto usa "satisfação pessoal" para 自己満足 (BKIR_0090A@48, _GSEN_0019A@104).

**L3-775** · MÉDIA · `_GSEN_0002A`@177 · narração (Kyousuke)

- JP: こいつの怒りももっともだ。 せっかく律儀に会議を進行しようとしてるのに、部員がことごとく部室に集まらねえんだもんな。
- EN: No wonder she's fuming! She made such an honest effort to organize a meeting, yet no one is here.
- Atual: A raiva dela tem razão. Ela se dá ao trabalho de conduzir a reunião, e ninguém do clube aparece.
- Proposta: **Ela tem toda a razão de estar brava. Se dá ao trabalho de conduzir a reunião direitinho, e ninguém do clube aparece.**
- Layout: 1>1 cx; 3 lin; 396 | Ela tem toda a razão de estar brava. Se dá / ao trabalho de conduzir a reunião direitinho, / e ninguém do clube aparece.
- Motivo: 怒りももっともだ = a raiva dela é justificada. "A raiva dela tem razão" é decalque: quem tem razão é a pessoa. O PT vigente também omite 律儀に ("direitinho").

**L3-776** · MÉDIA · `_GSEN_0002A`@184 · 瀬菜

- JP: どーするもこーするも、あたしと高坂先輩だけじゃ何も出来ません！　会議は後日仕切り直しですよ！
- EN: Sena「"What now" you ask? We can't get anything done with just the two of us! We're postponing this meeting!」
- Atual: Fazer o quê, se só tem eu e o Kousaka-senpai, não dá pra fazer nada! A reunião fica pra outro dia!
- Proposta: **Como assim, o que a gente faz? Só com nós dois, Kousaka-senpai, não dá pra fazer nada! A reunião fica pra outro dia!**
- Layout: 1>1 cx; 3 lin; 461 | Como assim, o que a gente faz? Só com nós dois, / Kousaka-senpai, não dá pra fazer nada! A reunião / fica pra outro dia!
- Motivo: どーするもこーするも rebate a pergunta da @178 (EN: "What now" you ask?). No PT vigente a frase não fecha ("Fazer o quê, se só tem..., não dá pra fazer nada"), e ela cita na 3ª pessoa o próprio Kousaka, com quem fala (EN "just the two of us"). A vírgula depois de "quê" vira "?", porque a pergunta é devolvida.

### `_GSEN_0003A`

**L3-777** · LEVE · `_GSEN_0003A`@11 · narração (Kyousuke)

- JP: というわけで後日。 改めて俺たちは部室に集合し、会議を行うことになった。
- EN: A few days later. We have gathered in the clubroom once again, conducting a meeting.
- Atual: E assim, outro dia, nos reunimos de novo na sala do clube para a reunião.
- Proposta: **E assim, alguns dias depois, nos reunimos de novo na sala do clube para a reunião.**
- Layout: 1>1 cx; 2 lin; 453 | E assim, alguns dias depois, nos reunimos de novo / na sala do clube para a reunião.
- Motivo: 後日 = dias depois (EN "A few days later"). "Outro dia" com verbo no passado se lê como "um dia desses", sem ligação com a cena anterior. O projeto já usa "Dias depois" para 後日 (MGIM_0000@847).

**L3-778** · MÉDIA · `_GSEN_0003A`@32 · narração (Kyousuke)

- JP: 部長は俺と同じ三年だが、何年も留年してるらしい。 クソゲーを作ることにかけては右に出るものがなく、なんというか、ダメなオタクだ。
- EN: The president and I are third-year students, but he's been failing to graduate for a while now. There's no one better at making kusoge (shitty games). Basically? A hopeless otaku.
- Atual: O presidente é do 3º ano como eu, mas parece que repetiu vários anos. Ninguém o supera em fazer jogos ruins; como posso dizer, é um otaku sem jeito.
- Proposta: **O presidente é do 3º ano como eu, mas parece que repetiu vários anos. Ninguém o supera em fazer jogos ruins; digamos que é um otaku sem salvação.**
- Layout: 1>1 cx; 3 lin; 464 | O presidente é do 3º ano como eu, mas parece / que repetiu vários anos. Ninguém o supera em fazer / jogos ruins; digamos que é um otaku sem salvação.
- Motivo: ダメなオタク = otaku que não tem conserto (EN "A hopeless otaku"). "Sem jeito" em PT se lê como tímido ou desajeitado, o que o presidente não é. Mesmo critério de L3-309, aprovada. "Digamos que" no lugar de "como posso dizer" (なんというか) é só para manter 1 caixa.

### `_GSEN_0004A`

**L3-779** · LEVE · `_GSEN_0004A`@98 · 京介

- JP: そりゃまた高く買われたもんだな
- EN: Kyousuke「You think way too highly of me.」
- ES: 「Me sobrevaloras mucho.」
- Atual: Que alta conta você faz de mim.
- Proposta: **Você me tem em alta conta, hein.**
- Layout: 1>1 cx; 1 lin; 313
- Motivo: 高く買われたもんだな = ser muito bem avaliado (EN "You think way too highly of me"). A expressão em PT é "ter em alta conta"; "fazer alta conta de" não é corrente, e a ordem invertida trava a fala.

### `_GSEN_0005T`

**L3-780** · LEVE · `_GSEN_0005T`@99 · 京介

- JP: とにかく、アレだ。そういうのってなにかしらの事情があるんじゃね？　赤城には赤城なりのさ
- EN: Kyousuke「Anyways, there may have been a good reason for that. You know your older brother.」
- Atual: Enfim, é o seguinte. Isso não deve ter algum motivo? O Akagi deve ter os dele.
- Proposta: **Enfim, é o seguinte. Será que não tem algum motivo por trás disso? O Akagi deve ter os dele.**
- Layout: 1>1 cx; 2 lin; 449 | Enfim, é o seguinte. Será que não tem algum / motivo por trás disso? O Akagi deve ter os dele.
- Motivo: 事情があるんじゃね？ sugere que há um motivo. "Isso não deve ter algum motivo?" trava em PT: a negação com "deve" se lê primeiro como "não deve ter motivo", o contrário.

**L3-781** · MÉDIA · `_GSEN_0005T`@126 · 瀬菜

- JP: あ、呆れないでくださいよ、先輩！　相談に乗ってくれるんでしょ？
- EN: Sena「D-Don't act so shocked! You're supposed to give me advice, remember?」
- Atual: N-não fica de queixo caído, senpai! Você vai me aconselhar, não vai?
- Proposta: **N-não me ache um caso perdido, senpai! Você vai me aconselhar, não vai?**
- Layout: 1>1 cx; 2 lin; 462 | N-não me ache um caso perdido, senpai! Você vai / me aconselhar, não vai?
- Motivo: 呆れないで = que ele não desista dela depois do que ouviu. "Ficar de queixo caído" é espanto ou admiração. Mesmo critério e mesma solução de L3-383, aprovada; esta fala já tinha sido registrada na parte 1 do bloco 6.

**L3-782** · MÉDIA · `_GSEN_0005T`@128 · narração (Kyousuke)

- JP: それ以前の問題だろ、これ。
- EN: There's a bigger problem than the one counseling for...
- Atual: Isso é antes de qualquer coisa.
- Proposta: **O problema aqui vem antes de qualquer conselho.**
- Layout: 1>1 cx; 1 lin; 448
- Motivo: それ以前の問題だろ = há um problema mais básico do que o assunto do conselho (EN "There's a bigger problem than the one counseling for"). "Isso é antes de qualquer coisa" é decalque, omite 問題 e não forma sentido.

### `_GSEN_0006A`

**L3-783** · MÉDIA · `_GSEN_0006A`@32 · 京介

- JP: 肉親ってのは、普段仲が悪かろうが接点が少なかろうが、どうしてもお互いのことをどっかで気にしてるもんだ
- EN: Kyousuke「When it's about family, it doesn't matter if you're on good or bad terms, or whether you interact enough, you'll always be concerned about each other.」
- Atual: Família é assim: mesmo se dando mal, mesmo com pouco contato, um sempre se preocupa com o outro, em algum lugar.
- Proposta: **Família é assim: mesmo se dando mal, mesmo com pouco contato, no fundo um sempre se preocupa com o outro.**
- Layout: 1>1 cx; 3 lin; 460 | Família é assim: mesmo se dando mal, / mesmo com pouco contato, no fundo um sempre / se preocupa com o outro.
- Motivo: どっかで aqui = "no fundo", em algum canto do coração. "Em algum lugar", solto no fim da frase, é decalque e se lê como lugar físico.

**L3-784** · MÉDIA · `_GSEN_0006A`@72 · 瀬菜

- JP: 今日はありがとうございました。また部室で会いましょう、先輩！
- EN: Sena「Thank you very much for today. Let us meet again in the clubroom. Senpai!」
- Atual: Obrigada por hoje. Até a sala do clube, senpai!
- Proposta: **Obrigada por hoje. Nos vemos de novo na sala do clube, senpai!**
- Layout: 1>1 cx; 2 lin; 439 | Obrigada por hoje. Nos vemos de novo na sala / do clube, senpai!
- Motivo: また部室で会いましょう = ver-se de novo no clube (EN "Let us meet again in the clubroom"). "Até a sala do clube" se lê como "até chegarmos à sala", como se fossem juntos para lá; os dois estão se despedindo no parque.

### `_GSEN_0007A`

**L3-785** · MÉDIA · `_GSEN_0007A`@48 · 瀬菜

- JP: おっ……お兄ちゃんのバカ！
- EN: Sena「O... Onii-chan is an idiot!」
- ES: 「O... Onii-chan es un idiota!」
- Atual: M... meu irmão idiota!
- Proposta: **O... Onii-chan, seu idiota!**
- Layout: 1>1 cx; 1 lin; 242
- Motivo: Ela grita com o próprio irmão, que responde na @49 ("por que comigo agora?"). "Meu irmão idiota!" fala dele na 3ª pessoa. O GLOSSARIO.md (§4) fixa "Onii-chan" para a Sena; EN e ES mantêm. O gaguejo fica. Par com L3-786.

**L3-786** · MÉDIA · `_GSEN_0007A`@50 · 瀬菜

- JP: お兄ちゃんが……お兄ちゃんが、家に急に彼氏を連れてきたりするもんだから、あたし、気になっちゃってそれで仕方なく……
- EN: Sena「Cause Onii-chan... Onii-chan suddenly brought his boyfriend over so, I got curious and couldn't help it...」
- Atual: É que o meu irmão... o meu irmão trouxe o namorado pra casa de repente, e eu fiquei curiosa, aí não teve jeito...
- Proposta: **É que o Onii-chan... o Onii-chan trouxe o namorado pra casa de repente, e eu fiquei curiosa, aí não teve jeito...**
- Layout: 1>1 cx; 3 lin; 477 | É que o Onii-chan... o Onii-chan trouxe o namorado / pra casa de repente, e eu fiquei curiosa, / aí não teve jeito...
- Motivo: Resposta à pergunta do próprio irmão (@49). "O meu irmão", dito a ele, soa como se falasse de outra pessoa. "O Onii-chan" serve de tratamento direto, como no JP e no GLOSSARIO.md (§4). O resto fica, porque a @51 retoma "não teve jeito". Par com L3-785.

**L3-787** · MÉDIA · `_GSEN_0007A`@78 · 京介

- JP: お、おい……。いま、クローゼットの中から声が聞こえなかったか？
- EN: Kyousuke「H-Hey... Did you just hear a voice coming from your closet?」
- Atual: E-ei... agora não deu pra ouvir uma voz de dentro do armário?
- Proposta: **E-ei... você não ouviu uma voz de dentro do armário agora?**
- Layout: 1>1 cx; 2 lin; 381 | E-ei... você não ouviu uma voz de dentro / do armário agora?
- Motivo: 聞こえなかったか？ pergunta se o Akagi também ouviu (EN "Did you just hear a voice"). "Agora não deu pra ouvir uma voz" se lê como se a voz não pudesse ser ouvida. Par com L3-788.

**L3-788** · MÉDIA · `_GSEN_0007A`@79 · 赤城

- JP: き、聞こえたかも……
- EN: Akagi「I-I think I did...」
- ES: 「C-Creo que sí...」
- Atual: A-acho que deu...
- Proposta: **A-acho que ouvi...**
- Layout: 1>1 cx; 1 lin; 179
- Motivo: Resposta à @78, com o mesmo verbo (聞こえたかも, EN "I think I did"). Par com L3-787.

**L3-789** · MÉDIA · `_GSEN_0007A`@94 · 赤城

- JP: ロボットみたいな声で否定しても、どう見ても瀬菜ちゃんだよ！？
- EN: Akagi「Even if you deny this while acting like a robot, you still look like Sena-chan!」
- Atual: Pode negar com voz de robô, é a Sena-chan de qualquer jeito!?
- Proposta: **Mesmo negando com voz de robô, qualquer um vê que é você, Sena-chan!?**
- Layout: 1>1 cx; 2 lin; 475 | Mesmo negando com voz de robô, qualquer um vê / que é você, Sena-chan!?
- Motivo: どう見ても = qualquer um vê que. "É a Sena-chan de qualquer jeito" é decalque e se lê como "seja como for". Ele fala com ela, daí a 2ª pessoa e o vocativo. Mesmo critério de L3-269, aprovada. O "!?" fica.

**L3-790** · LEVE · `_GSEN_0007A`@111 · 赤城

- JP: 一段落したところで、改めて俺の人生相談なんだけどさ
- EN: Akagi「We've already gotten past that, so let's start the life counseling.」
- Atual: Agora que acalmou, de novo o meu conselho de vida.
- Proposta: **Agora que acalmou, vamos voltar ao meu conselho de vida.**
- Layout: 1>1 cx; 2 lin; 317 | Agora que acalmou, vamos voltar / ao meu conselho de vida.
- Motivo: 改めて retoma o assunto interrompido (EN "let's start the life counseling"). "De novo o meu conselho de vida" é fragmento sem verbo e soa como reclamação.

**L3-791** · MÉDIA · `_GSEN_0007A`@118 · 赤城

- JP: いやそもそも、瀬菜ちゃんに見合う彼氏なんかこの世にいるわけがない。だって瀬菜ちゃんは天使なんだから。彼氏なんて一生必要ない
- EN: Akagi「No, in the first place, there's no way there exists a guy who can match up to her. She's an angel after all. No need for a boyfriend in her life.」
- Atual: Não, pra começar, não existe neste mundo um namorado à altura da Sena-chan. Porque a Sena-chan é um anjo. Namorado ela não precisa nunca.
- Proposta: **Não, pra começar, não existe neste mundo um namorado à altura da Sena-chan. Porque a Sena-chan é um anjo. De namorado ela não vai precisar nunca.**
- Layout: 2>2 cx; 2 lin; 451 | Não, pra começar, não existe neste mundo / um namorado à altura da Sena-chan. // Porque a Sena-chan é um anjo. De namorado ela / não vai precisar nunca.
- Motivo: Erro de regência: precisar de. 一生 = a vida toda, daí o futuro.

**L3-792** · LEVE · `_GSEN_0007A`@165 · narração (Kyousuke)

- JP: ──はっ！ そうだ、今更気付いたぞ？
- EN: -Ah! That's it, I just noticed it!
- ES: -Ah! Eso es, acabo de darme cuenta!
- Atual: —Ah! É isso, só agora eu percebi?
- Proposta: **—Ah! É isso, como é que só agora eu percebi?**
- **Aplicado com ajuste (decisão editorial de 23/12): "—Ah! É isso, só agora eu fui perceber, hein?"** Layout: 1 cx; 1 lin; 388. Motivo do ajuste: o diagnóstico procede (constatação, não dúvida), mas "como é que" acrescenta uma pergunta que o JP não faz; ぞ？ é ênfase (critério de L3-273 e L3-320). O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 1 lin; 411
- Motivo: 今更気付いたぞ？ é constatação (EN "I just noticed it!"). "Só agora eu percebi?" vira dúvida de verdade sobre quando ele percebeu. Mesmo critério de L3-273 e L3-320, aprovadas. O travessão e o sinal final ficam.
