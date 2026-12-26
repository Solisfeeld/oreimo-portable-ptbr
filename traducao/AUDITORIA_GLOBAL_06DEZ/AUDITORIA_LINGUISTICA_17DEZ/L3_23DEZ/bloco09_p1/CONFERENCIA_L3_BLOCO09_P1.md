# L3, bloco 9, parte 1: rota Ayase (`_FAYA_0015A` a `_FAYA_0021A`) — 23/12/2026

**Estado: 23 propostas (L3-709 a L3-731) APROVADAS (autonomia editorial; a L3-723 com ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B9_P1`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 285 falas L3 + 8 títulos = 293 registros. Cenas: 0015A 71, 0016A 11, 0017T 62, 0018A 30, 0019A 47, 0020B 18, 0020E 23, 0021A 23. O `COBERTURA_L3_BLOCO09_P1.tsv` tem 305 linhas: os 293 registros e mais 12 linhas "EXCLUÍDA" (2 reservadas e 10 T-5).
* **Alcance real da leitura:** das 285 falas, 61 estão no `revisao_humana/` e foram só identificadas e separadas pelo script, sem avaliação do texto (na cobertura, linhas "SEPARADA"). As outras 224 foram lidas contra JP, EN e ES (onde há).
* Reservadas (MAPA_L3), intocadas: `_FAYA_0019A` @18, @19.
* T-5 (10), intocadas: `_FAYA_0017T` @114; `_FAYA_0018A` @79, @81, @120, @128, @145; `_FAYA_0019A` @84; `_FAYA_0020E` @21, @37; `_FAYA_0021A` @93.
* `revisao_humana/` (65 linhas), todas separadas e sem proposta: 61 falas L3, as 2 reservadas e 2 T-5 (`_FAYA_0017T`@114 e `_FAYA_0021A`@93).
* Separadas por critério desta leitura, sem proposta (35): `_FAYA_0015A` @121, @153, @156, @157, @184, @185, @187, @188, @195, @196; `_FAYA_0017T` @50, @54, @55, @56, @58, @59, @81; `_FAYA_0018A` @44, @100, @101, @109, @110, @112, @113, @119, @121, @122; `_FAYA_0020E` @43, @49, @52, @58, @60, @67; `_FAYA_0021A` @24, @82.
* Propostas: 23 (0 graves, 13 médias, 10 leves): 0015A 6, 0016A 1, 0017T 2, 0018A 1, 0019A 8, 0020B 3, 0020E 0, 0021A 2. `ST: rev1` preservado.
* Pontuação: reticências, travessões e sinal final iguais aos vigentes, salvo o "?" interno da `_FAYA_0019A`@31, que vira "." (motivo na proposta).
* Títulos: os 8 são iguais no `envpsp.tsv` (tokens 5681, 5685, 5689, 5693, 5697, 5701, 5705 e 5709); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item. Os avisos de interface `_FAYA_0020B`@125 e @127 ficaram fora da cobertura e intocados.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 477).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Observações nas separadas por critério, para a revisão humana (sem proposta):

* `_FAYA_0015A`@157: "E aí, o que foi?" para それでなんだって？, que pede para repetir o que ela dizia.
* `_FAYA_0018A`@110: "Normalmente?" para 普通。, que pergunta se aquilo é normal.
* `_FAYA_0020E`@43: "de dedos leves" para 手癖の悪い; a expressão em PT é "de mão leve".

Lidos e mantidos de propósito:

* `_FAYA_0015A`@46: "Por enquanto" para とりあえず; a conversa fica para depois, e "por ora" cabe.
* `_FAYA_0017T`@27: "a gente tava" na fala da Ayase; ela alterna "tá/tava" e "está/estava" nos dois discos.
* `_FAYA_0019A`@15: "Mesmo assim" para にしても, padrão do projeto.
* `_FAYA_0019A`@72: "dezenas de minutos" para 数十分, já mantido na leitura do bloco 6.
* `_FAYA_0020E`@24, @78, @99 e @101: a repetição e as frases cortadas seguem o JP.

Fora do escopo, só registrado: `_FAYA_0024A`@60 e `_KIFK_0000A`@162 também trazem "Como você tá aqui" para どうしてここに (mesmo caso da `_FAYA_0019A`@162).

## Propostas

### `_FAYA_0015A`

**L3-709** · LEVE · `_FAYA_0015A`@41 · narração (Kyousuke)

- JP: あやせの剣幕に押されてメールを確認する。 ……加奈子からかよっ！
- EN: Pressured by Ayase's threatening attitude, I checked my phone's inbox... It's from Kanako?!
- Atual: Pressionado pelo jeito da Ayase, confiro o e-mail. ......Da Kanako!?
- Proposta: **Intimidado pelo jeito ameaçador da Ayase, confiro o e-mail. ......Da Kanako!?**
- Layout: 1>1 cx; 2 lin; 449 | Intimidado pelo jeito ameaçador da Ayase, confiro / o e-mail. ......Da Kanako!?
- Motivo: 剣幕 = atitude furiosa, que intimida (EN "threatening attitude"). "Pressionado pelo jeito da Ayase" não diz que jeito é esse.

**L3-710** · MÉDIA · `_FAYA_0015A`@43 · 加奈子

- JP: マネージャーさぁ、イマヒマ？　ヒマに決まってるよね？　ちょっと相談があるんだけどさー
- EN: Kanako「Hey Manager, you free? 'Course you're free. I need some advice.」
- Atual: Empresário, tá livre agora? Claro que tá, né? Tenho um negócio pra te pedir.
- Proposta: **Empresário, tá livre agora? Claro que tá, né? Tô precisando de um conselho.**
- Layout: 1>1 cx; 2 lin; 409 | Empresário, tá livre agora? Claro que tá, né? / Tô precisando de um conselho.
- Motivo: 相談がある = quer um conselho (EN "I need some advice"). "Um negócio pra te pedir" anuncia um favor. O projeto traduz 相談がある por "preciso de um conselho" (KIFK_0001A@15, FAYA_0041A@22). Par com a proposta da _FAYA_0019A@41, em que ela retoma este e-mail.

**L3-711** · LEVE · `_FAYA_0015A`@45 · narração (Kyousuke)

- JP: なんつーか、あいつは俺のことを小間使いかなにかと勘違いしてるんじゃないだろうか？
- EN: The way she's using me like some servant, I wonder if she's misunderstood something?
- Atual: Como dizer, será que ela não me confunde com um faz-tudo, não?
- Proposta: **Como dizer, será que ela não tá me confundindo com um criado ou coisa do tipo?**
- Layout: 1>1 cx; 2 lin; 432 | Como dizer, será que ela não tá me confundindo / com um criado ou coisa do tipo?
- Motivo: 小間使い = criado (EN "servant"); "faz-tudo" em PT é quem faz pequenos consertos. O PT vigente também omite かなにか ("ou coisa do tipo") e fecha com um segundo "não" que sobra na frase.

**L3-712** · LEVE · `_FAYA_0015A`@87 · narração (Kyousuke)

- JP: だから、笑顔で不機嫌になるの止めてくれよ！　怖いから！
- EN: Don't say that with a smile like that on your face! It's scary!
- Atual: Por isso, para de ficar de mau humor sorrindo! Dá medo!
- Proposta: **Olha, para de ficar de mau humor sorrindo! Dá medo!**
- Layout: 1>1 cx; 1 lin; 476
- Motivo: だから aqui é só ênfase de quem reclama. "Por isso" pede uma causa dita antes, e não há nenhuma.

**L3-713** · MÉDIA · `_FAYA_0015A`@108 · narração (Kyousuke)

- JP: 俺は携帯を仕舞うと、気持ちを切り替えることにした。
- EN: I put my phone away and tried to improve the mood again.
- Atual: Guardei o celular e resolvi mudar de ares.
- Proposta: **Guardei o celular e resolvi pensar em outra coisa.**
- Layout: 1>1 cx; 1 lin; 437
- Motivo: 気持ちを切り替える = deixar o assunto de lado e mudar o estado de espírito. "Mudar de ares" em PT é ir para outro lugar, e os dois continuam no parque.

**L3-714** · LEVE · `_FAYA_0015A`@142 · narração (Kyousuke)

- JP: 俺は戻って来たあやせの手にソフトクリームがひとつしかないことに気づいて、思わず疑問を投げかけた。
- EN: I asked out of curiosity as I saw her carrying only one ice cream in her hand.
- Atual: Percebi que a Ayase voltou com uma casquinha só e perguntei sem querer.
- Proposta: **Percebi que a Ayase voltou com uma casquinha só, e a pergunta escapou.**
- Layout: 1>1 cx; 2 lin; 454 | Percebi que a Ayase voltou com uma casquinha só, / e a pergunta escapou.
- Motivo: 思わず = sem se conter. "Perguntei sem querer" se lê como perguntar por acidente (mesmo critério de L3-537, aprovada).

### `_FAYA_0016A`

**L3-715** · MÉDIA · `_FAYA_0016A`@34 · narração (Kyousuke)

- JP: 確かに、今からだとどこに行くにしても日が暮れちまいそうだな……
- EN: True, if we were to go visit those places, we wouldn't be back by nightfall...
- Atual: De fato, agora, pra qualquer lugar que a gente fosse, ia escurecer...
- Proposta: **De fato, saindo agora, pelo jeito ia escurecer, fosse qual fosse o lugar...**
- Layout: 1>1 cx; 2 lin; 453 | De fato, saindo agora, pelo jeito ia escurecer, fosse / qual fosse o lugar...
- Motivo: "Agora, pra qualquer lugar que a gente fosse, ia escurecer" não fecha a ligação entre as partes. 今からだと = saindo a esta hora; どこに行くにしても = seja qual for o lugar; そうだ marca suposição ("pelo jeito").

### `_FAYA_0017T`

**L3-716** · LEVE · `_FAYA_0017T`@92 · narração (Kyousuke)

- JP: 今日俺が出たときにはまだ家に居たみたいだったし、大方自分の部屋でギャルゲーでもしてるんだろう。
- EN: Seemed like she was still at home when I left, so she's probably stuck in her room playing some galge.
- Atual: Quando eu saí hoje, ela parecia ainda estar em casa; deve tá no quarto jogando galge.
- Proposta: **Quando eu saí hoje, ela parecia ainda estar em casa; deve estar no quarto jogando galge.**
- Layout: 1>1 cx; 2 lin; 462 | Quando eu saí hoje, ela parecia ainda estar em casa; / deve estar no quarto jogando galge.
- Motivo: Erro de forma verbal: depois de "deve" vai o infinitivo, e "tá" é a 3ª pessoa ("está"). É o único "deve tá" nas cenas dos dois discos.

**L3-717** · MÉDIA · `_FAYA_0017T`@140 · あやせ

- JP: 空から見る景色っていうのも、結構面白かったですね
- EN: Ayase「It was pretty interesting seeing everything from above, don't you think?」
- Atual: Ver a paisagem do céu foi bem interessante, né?
- Proposta: **Ver a paisagem lá do alto foi bem interessante, né?**
- Layout: 1>1 cx; 1 lin; 472
- Motivo: 空から見る = ver do alto (EN "from above"). "Ver a paisagem do céu" se lê como olhar para o céu.

### `_FAYA_0018A`

**L3-718** · LEVE · `_FAYA_0018A`@147 · narração (Kyousuke)

- JP: 今度こそ、反論の暇もなくあやせのハイキックに意識を持っていかれた……
- EN: This time, before I had the chance to complain, Ayase's high kick swiftly snatched my consciousness away.
- Atual: Desta vez, sem tempo nem de protestar, o chute alto da Ayase levou a minha consciência embora...
- Proposta: **Desta vez, antes que eu pudesse protestar, o chute alto da Ayase levou a minha consciência embora...**
- Layout: 1>1 cx; 2 lin; 452 | Desta vez, antes que eu pudesse protestar, o chute / alto da Ayase levou a minha consciência embora...
- Motivo: Erro de referente: em "sem tempo nem de protestar, o chute alto...", quem fica sem tempo é o chute. No JP é o Kyousuke (EN "before I had the chance").

### `_FAYA_0019A`

**L3-719** · LEVE · `_FAYA_0019A`@31 · 加奈子

- JP: 別に？　ただちょっと通りかかっただけ
- EN: Kanako「Nothing, really. Just passing by.」
- ES: 「Nada en especial. Solo pasaba por aquí.」
- Atual: Nada? Só tava passando.
- Proposta: **Nada. Só tava passando.**
- Layout: 1>1 cx; 1 lin; 238
- Motivo: 別に？ é resposta de pouco caso, não pergunta. "Nada?" soa como se ela estranhasse a palavra. O Disco 1 traduz 別に？ por "Nada." em EMAN_0015A@259, FAYA_0005A@134 e FAYA_0120E@69. Muda a pontuação interna: "?" vira ".".

**L3-720** · MÉDIA · `_FAYA_0019A`@39 · 京介

- JP: なんでって……疲れてるんだよ、俺。用があるなら早くしてくんないか？
- EN: Kyousuke「Hey, I'm tired. If you want something, hurry up and say so.」
- Atual: Por quê... eu tô cansado. Se quer alguma coisa, dá pra ser rápida?
- Proposta: **Como assim, quem disse... eu tô cansado. Se quer alguma coisa, dá pra ser rápida?**
- Layout: 1>1 cx; 2 lin; 463 | Como assim, quem disse... eu tô cansado. Se quer / alguma coisa, dá pra ser rápida?
- Motivo: なんでって devolve a pergunta que acabou de ouvir. Em PT, a pergunta da @38 é "Quem disse que você pode ir embora?", e "Por quê..." não responde a ela.

**L3-721** · MÉDIA · `_FAYA_0019A`@41 · 加奈子

- JP: 昼間にメールしたじゃん。仕事のことで相談があるってぇ……
- EN: Kanako「I sent a mail around noon. I said I wanted some work-related advice...」
- Atual: Eu te mandei e-mail de dia, né? Que tinha um negócio do trabalho pra te pedir...
- Proposta: **Eu te mandei e-mail de dia, né? Que eu precisava de um conselho sobre o trabalho...**
- Layout: 1>1 cx; 2 lin; 453 | Eu te mandei e-mail de dia, né? Que eu precisava / de um conselho sobre o trabalho...
- Motivo: Mesmo termo (相談がある) e mesmo e-mail da _FAYA_0015A@43; a @121 já diz "pedido de conselho da Kanako".

**L3-722** · MÉDIA · `_FAYA_0019A`@61 · narração (Kyousuke)

- JP: ――なんて思っていたちょっと前の自分を殴り飛ばしてえ……
- EN: --I really feel like beating up the past version of myself for thinking that way...
- Atual: —Que vontade de dar um soco em mim mesmo, de pouco antes, por ter pensado isso...
- Proposta: **—Que vontade de me dar um soco por ter pensado isso agora há pouco...**
- Layout: 1>1 cx; 2 lin; 459 | —Que vontade de me dar um soco por ter pensado / isso agora há pouco...
- Motivo: "Dar um soco em mim mesmo, de pouco antes, por ter pensado isso" é decalque de ちょっと前の自分を殴り飛ばしてえ, e o "de pouco antes" fica solto. O travessão e as reticências ficam.

**L3-723** · MÉDIA · `_FAYA_0019A`@71 · 加奈子

- JP: だからさ～、今のマネージャーがほんっっと使えなくって～
- EN: Kanako「So, like, my current manager's totally useless.」
- ES: 「Entonces, o sea, mi mánager actual es totalmente inútil.」
- Atual: Então~, a empresária atual é inútil demais~
- Proposta: **Então~, quem me empresaria agora é inútil demais~**
- **Aplicado com ajuste (decisão editorial de 23/12): "Então~, o empresário atual é inútil demais~"** Layout: 1 cx; 1 lin; 408 | Então~, o empresário atual é inútil demais~. Motivo do ajuste: "quem me empresaria agora" soa artificial na boca da Kanako; o masculino genérico não marca gênero em PT e mantém o termo do projeto. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 2 lin; 352 | Então~, quem me empresaria agora é / inútil demais~
- Motivo: 今のマネージャー não diz o gênero (EN "my current manager"), e uma busca pelo termo nas cenas não achou quem é essa pessoa. "A empresária atual" fixa uma mulher sem base no JP. "Quem me empresaria" mantém o termo do projeto (empresário) sem gênero.

**L3-724** · MÉDIA · `_FAYA_0019A`@162 · 京介

- JP: あ、あやせ！？　どうしてここに……？
- EN: Kyousuke「A-Ayase?! Why are you here...?」
- ES: 「A-Ayase?! Por qué estás aquí...?」
- Atual: A-Ayase!? Como você tá aqui...?
- Proposta: **A-Ayase!? Por que você tá aqui...?**
- Layout: 1>1 cx; 1 lin; 318
- Motivo: どうしてここに pergunta o motivo (EN "Why", ES "Por qué"). "Como você tá aqui" não é pergunta natural em PT. O Disco 1 usa "Por que você tá aqui" em BKIR_0045A@104 e DSAO_0070A@65. Par com a @204.

**L3-725** · MÉDIA · `_FAYA_0019A`@164 · narração (Kyousuke)

- JP: 変に誤解されるのもアレだし、加奈子のことは伏せておくか。
- EN: It's possible she might misunderstand me, so I'll just avoid mentioning Kanako.
- Atual: Pra não gerar mal-entendido, melhor esconder a Kanako.
- Proposta: **Pra não gerar mal-entendido, melhor não falar da Kanako.**
- Layout: 1>1 cx; 2 lin; 260 | Pra não gerar mal-entendido, / melhor não falar da Kanako.
- Motivo: 加奈子のことは伏せておく = não mencionar (EN "avoid mentioning"). "Esconder a Kanako" se lê como escondê-la fisicamente, e ela está sentada com ele.

**L3-726** · MÉDIA · `_FAYA_0019A`@204 · 京介

- JP: あ、あやせ！？　どうしてここに……？
- EN: Kyousuke「A-Ayase?! Why are you here...?」
- ES: 「A-Ayase?! Por qué estás aquí...?」
- Atual: A-Ayase!? Como você tá aqui...?
- Proposta: **A-Ayase!? Por que você tá aqui...?**
- Layout: 1>1 cx; 1 lin; 318
- Motivo: Mesma fala da @162, no outro ramo.

### `_FAYA_0020B`

**L3-727** · LEVE · `_FAYA_0020B`@27 · くろにゃん

- JP: そう……彼女もついに侵食を受け入れ、闇の存在へと堕ちてしまったのね……
- EN: Kuronyan「Yes... And in the end, even she has given in, corrupted and consumed by darkness...」
- Atual: Entendo... Então ela finalmente aceitou a corrupção e caiu, tornando-se um ser das trevas...
- Proposta: **Entendo... Então ela também finalmente aceitou a corrupção e caiu, tornando-se um ser das trevas...**
- Layout: 1>1 cx; 2 lin; 477 | Entendo... Então ela também finalmente aceitou / a corrupção e caiu, tornando-se um ser das trevas...
- Motivo: O PT vigente omite o も de 彼女も ("ela também"; EN "even she"). O resto fica.

**L3-728** · LEVE · `_FAYA_0020B`@49 · くろにゃん

- JP: でしょうね。黒き天使の前では、あらゆる《欺瞞：ぎまん》は意味をなさないわ
- EN: Kuronyan「Indeed. Before the angel of darkness, all forms of deception are meaningless.」
- Atual: Imagino. Diante do anjo negro, qualquer engano perde o sentido.
- Proposta: **Imagino. Diante do anjo negro, todo embuste perde o sentido.**
- Layout: 1>1 cx; 2 lin; 427 | Imagino. Diante do anjo negro, todo embuste / perde o sentido.
- Motivo: 欺瞞 = embuste, mentira deliberada (EN "deception"); responde à "mentira mal contada" da @43. "Engano" em PT se lê primeiro como equívoco. O tom solene da Kuronyan fica.

**L3-729** · MÉDIA · `_FAYA_0020B`@91 · くろにゃん

- JP: 迷える子羊よ、今の私達の言葉を道しるべとして、次は、せめて死なない未来へと進むがいいわ……
- EN: Kuronyan「O lost lamb, take our words to heart, it'll be nice if you can at least find a future where you escape the clutches of death...」
- Atual: Ovelha desgarrada, tome nossas palavras como guia e siga rumo a um futuro em que, pelo menos, você não morra...
- Proposta: **Ovelha desgarrada, tome nossas palavras como guia e, da próxima vez, siga rumo a um futuro em que, pelo menos, você não morra...**
- Layout: 1>1 cx; 3 lin; 442 | Ovelha desgarrada, tome nossas palavras como / guia e, da próxima vez, siga rumo a um futuro / em que, pelo menos, você não morra...
- Motivo: O PT vigente omite 次は ("da próxima vez"), que é a dica do teatro: tentar de novo a partir deste fim ruim.

### `_FAYA_0021A`

**L3-730** · LEVE · `_FAYA_0021A`@42 · 加奈子

- JP: し、してないよ？
- EN: Kanako「I-I didn't.」
- ES: 「N-No lo hice.」
- Atual: N-não tava, não?
- Proposta: **N-não tava, não, viu?**
- Layout: 1>1 cx; 1 lin; 207
- Motivo: してないよ？ nega; não pergunta. Sem a partícula, a Kanako parece perguntar se estava mesmo se escondendo. Mesmo critério de L3-320, L3-381 e L3-606, aprovadas.

**L3-731** · MÉDIA · `_FAYA_0021A`@84 · 京介

- JP: いや、真剣に話を聞くためには仕方がないだろ？
- EN: Kyousuke「Yeah but, I have to at least hear her out, right?」
- ES: 「Sí, pero al menos tengo que escucharla, no?」
- Atual: Não, pra ouvir direito, não tem jeito, né?
- Proposta: **Mas, pra ouvir a sério, não tinha outro jeito, né?**
- Layout: 1>1 cx; 1 lin; 446
- Motivo: 仕方がない = era inevitável. "Pra ouvir direito, não tem jeito" se lê como "é impossível ouvir direito". いや contesta a queixa da Ayase, e "Não," parece negar o que ela disse (mesmo critério de L3-124, aprovada).
