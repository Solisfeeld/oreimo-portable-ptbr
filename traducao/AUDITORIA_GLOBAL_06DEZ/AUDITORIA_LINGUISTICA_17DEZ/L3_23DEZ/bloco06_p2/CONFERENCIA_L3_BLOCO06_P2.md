# L3, bloco 6, parte 2: rota Manami (`_EMAN_0013A`, `_EMAN_0014A`, `_EMAN_0015T`) — 23/12/2026

**Estado: 36 propostas (L3-405 a L3-440, 18 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B6_P2`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). OBJ em memória pendente na etapa local.**

* Lidas: 318 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 321 registros em `COBERTURA_L3_BLOCO06_P2.tsv`. Cenas: 0013A 144, 0014A 20, 0015T 154.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0013A`@N = @N+218 (72 pares), `_EMAN_0014A`@N = @N+42 (11 pares, 1 deles T-5), `_EMAN_0015T`@N = @N+181 (80 pares, 3 deles T-5). Aprovar ou recusar os dois IDs do par juntos.
* Reservadas: 0. T-5 excluídas e intocadas (8): `_EMAN_0014A`@17 e @59; `_EMAN_0015T`@43, @80, @84, @224, @261 e @265.
* Propostas: 36 (0 graves, 18 médias, 18 leves). `ST: rev1`, decisão T-5 e pontuação do L5 preservados.
* Separadas para revisão humana: nenhuma.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5533, 5537 e 5541); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 476).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0013A`@24: "Enquanto ouvia isso" para そう聞きながら, logo depois da resposta da Manami; 聞く também permite "perguntar", mas o EN lê do mesmo modo e a cena não decide.
* `_EMAN_0013A`@132: "Kyou-chan?" não traz a pausa de きょう、ちゃん？; recuperá-la exigiria reticências novas (pontuação do L5).
* `_EMAN_0013A`@199 e `_EMAN_0015T`@161: "O Kyou-chan é carinhoso, né." para 優しいね, igual nas duas cenas e em 3ª pessoa do começo ao fim.
* `_EMAN_0013A`@214: "Mesmo assim" para にしても, padrão do projeto.
* `_EMAN_0013A`@139, @140, @146 e @148: o duplo sentido cômico da massagem está como no JP; nada a corrigir.
* `_EMAN_0015T`@125: "ela ficou inspirada" para 触発された, como em `CKUR_0150A`@13 (Disco 1).
* `_EMAN_0015T`@170: "*tum, tum*" entre asteriscos, forma já usada no projeto.
* `_EMAN_0015T`@86 e @175: espaço depois do `......` inicial, pontuação do L5.

## Propostas

**L3-405 e L3-406** · LEVE · `_EMAN_0013A`@63 e @281 · 京介
- JP: まだ寝るまで時間があるし、どこかで暇潰すか？
- EN: There's still time before bed. Wanna go kill some time somewhere?
- Atual: Ainda falta um tempo até dormir, vamos passar o tempo em algum lugar?
- Proposta: **Ainda falta um pouco pra hora de dormir, vamos passar o tempo em algum lugar?**
- Layout: 1>1 cx; 2 lin; 453 | Ainda falta um pouco pra hora de dormir, vamos / passar o tempo em algum lugar?
- Motivo: O PT vigente repete "tempo" com dois sentidos ("falta um tempo... passar o tempo"), e "falta um tempo até dormir" é decalque de 寝るまで時間がある.

**L3-407 e L3-408** · LEVE · `_EMAN_0013A`@71 e @289 · narração (Kyousuke)
- JP: 麻奈実を今から外に連れ出すのは良くない。まだ疲れも抜けきってないだろうしな。
- EN: I felt that it wasn't a good idea to take Manami out. She probably hasn't rested enough yet.
- Atual: Levar a Manami pra fora agora não é bom. O cansaço ainda não passou.
- Proposta: **Levar a Manami pra fora agora não é bom. O cansaço dela ainda não deve ter passado.**
- Layout: 1>1 cx; 2 lin; 476 | Levar a Manami pra fora agora não é bom. O cansaço / dela ainda não deve ter passado.
- Motivo: O JP fecha com だろう (suposição do Kyousuke; EN "probably"), e o PT vigente afirma como fato, sem dizer de quem é o cansaço. Mesmo critério de L3-78, aprovada.

**L3-409 e L3-410** · MÉDIA · `_EMAN_0013A`@81 e @299 · 京介
- JP: 気分的にはそうかもしれないが、もっと休めないとダメな部分があるだろ
- EN: It might seem that way, but there's probably some part of you that still needs some recovery.
- Atual: Na cabeça pode ser, mas tem uma parte que precisa descansar mais.
- Proposta: **Você pode até se sentir assim, mas tem uma parte que precisa descansar mais.**
- Layout: 1>1 cx; 2 lin; 465 | Você pode até se sentir assim, mas tem uma parte / que precisa descansar mais.
- Motivo: 気分的には = quanto à sensação dela, que acabou de dizer que está bem (@80). "Na cabeça pode ser", seguido de "tem uma parte" e de "Que parte?" (@82), se lê como a cabeça, parte do corpo.

**L3-411 e L3-412** · LEVE · `_EMAN_0013A`@103 e @321 · narração (Kyousuke)
- JP: 俺はお構いなしに麻奈実のふくらはぎをほぐすようにギュッと握る。
- EN: I ignore her and squeeze her calf tightly.
- ES: La ignoro y le aprieto la pantorrilla con firmeza.
- Atual: Sem dar bola, aperto a panturrilha da Manami pra soltar.
- Proposta: **Sem dar bola, aperto a panturrilha da Manami pra relaxar o músculo.**
- Layout: 1>1 cx; 2 lin; 410 | Sem dar bola, aperto a panturrilha da Manami / pra relaxar o músculo.
- Motivo: ほぐす = desfazer a tensão do músculo. "Aperto... pra soltar", sem objeto, se lê como apertar para depois largar.

**L3-413 e L3-414** · MÉDIA · `_EMAN_0013A`@171 e @389 · 京介
- JP: それに、動くと汗かいちまうだろ
- EN: You'll probably get sweaty too.
- ES: Seguramente te sudarás también.
- Atual: E se mexer vai suar.
- Proposta: **E, se você se mexer, vai suar.**
- Layout: 1>1 cx; 1 lin; 273
- Motivo: Erro de sintaxe: "se mexer" traz só um "se", e falta ou a conjunção ou o pronome; o sujeito também não aparece (EN "You'll probably get sweaty").

**L3-415 e L3-416** · LEVE · `_EMAN_0014A`@34 e @76 · narração (Kyousuke)
- JP: なんというか……実際にこういう物を見せられると、結構クルものがあるな。
- EN: I mean, like... actually seeing this situation unfold before me, it's rather intense.
- Atual: Como é que eu posso dizer... ver uma coisa dessas na sua frente mexe bastante com a gente.
- Proposta: **Como é que eu posso dizer... ver uma coisa dessas bem na minha frente mexe bastante comigo.**
- Layout: 1>1 cx; 2 lin; 452 | Como é que eu posso dizer... ver uma coisa dessas / bem na minha frente mexe bastante comigo.
- Motivo: O PT vigente usa três pessoas na mesma frase ("eu posso dizer", "na sua frente", "com a gente"). É a reação do próprio Kyousuke (EN "before me").

**L3-417 e L3-418** · MÉDIA · `_EMAN_0015T`@29 e @210 · 京介
- JP: そうかもな。高校んとき、ハロウィンの限定商品を試食しに行って……
- EN: You might be right. Last time this happened, we were still attending high school. I went over to your place to sample some Halloween items...
- Atual: Pode ser. No ensino médio, quando a gente foi provar aquele produto especial de Halloween...
- Proposta: **Pode ser. No ensino médio, quando eu fui provar aquele produto especial de Halloween...**
- Layout: 1>1 cx; 2 lin; 457 | Pode ser. No ensino médio, quando eu fui provar / aquele produto especial de Halloween...
- Motivo: Erro de sujeito. 試食しに行って: quem foi provar foi o Kyousuke, na casa da Manami (EN "I went over to your place"), e ela agradece a ele na @32. "A gente foi" põe os dois indo a outro lugar.

**L3-419 e L3-420** · MÉDIA · `_EMAN_0015T`@47 e @228 · 京介
- JP: なんでもない。……それだけ俺も麻奈実に感謝してるってことだよ
- EN: Nothing... I'm just really grateful for you, that's all.
- ES: Nada... Solo estoy muy agradecido contigo, eso es todo.
- Atual: Nada. ......É que eu também sou muito grato à Manami.
- Proposta: **Nada. ......É que eu também sou muito grato a você, Manami.**
- Layout: 1>1 cx; 2 lin; 411 | Nada. ......É que eu também sou muito grato / a você, Manami.
- Motivo: Ele fala com a própria Manami, que responde na @49 (EN "grateful for you", ES "agradecido contigo"). A 3ª pessoa soa como se falasse dela a outra pessoa. Vocativo + "você", como em L3-172, L3-334 e L3-389, aprovadas.

**L3-421 e L3-422** · MÉDIA · `_EMAN_0015T`@49 e @230 · 麻奈実
- JP: きょうちゃんにそう言われると、ちょっとくすぐったいな
- EN: Hearing that from you, I'm kinda embarrassed.
- ES: Escucharte decir eso me da algo de vergüenza.
- Atual: Ouvindo isso do Kyou-chan, dá até um friozinho na barriga.
- Proposta: **Ouvindo isso do Kyou-chan, fico meio sem jeito.**
- Layout: 1>1 cx; 1 lin; 450
- Motivo: くすぐったい aqui = encabulada com o elogio (EN "kinda embarrassed", ES "algo de vergüenza"). "Friozinho na barriga" é nervosismo ou expectativa, outro sentimento.

**L3-423 e L3-424** · LEVE · `_EMAN_0015T`@54 e @235 · narração (Kyousuke)
- JP: 改めてそう言われると気恥ずかしくなる。だってほら、同じ部屋で寝てたんだぜ？　＿……よく間違いが起きなかったもんだ。
- EN: Now I'm feeling all embarrassed. I mean, we actually slept in the same room! Good thing no one took it the wrong way...
- Atual: Ouvindo isso de novo, bate uma vergonha. Afinal, a gente dormiu no mesmo quarto, né? ......Que bom que não aconteceu nenhum deslize.
- Proposta: **Ouvindo isso assim, com todas as letras, bate uma vergonha. Afinal, a gente dormiu no mesmo quarto, né? ......Que bom que não aconteceu nenhum deslize.**
- Layout: 1>1 cx; 3 lin; 470 | Ouvindo isso assim, com todas as letras, bate uma / vergonha. Afinal, a gente dormiu no mesmo quarto, / né? ......Que bom que não aconteceu nenhum deslize.
- Motivo: 改めてそう言われると = ao ouvir isso dito às claras. "De novo" diz que a Manami repetiu a fala, o que não aconteceu. "Com todas as letras" já é usado em `_EMAN_0004A`@242.

**L3-425 e L3-426** · MÉDIA · `_EMAN_0015T`@58 e @239 · 京介
- JP: 何でもないよ。……別にわざわざ言わなくても、麻奈実の気持ちくらいわかってるって
- EN: It's nothing... I know how you feel, even if you don't say it directly.
- Atual: Nada, não. ......Nem precisa dizer, eu sei muito bem o que a Manami sente.
- Proposta: **Nada, não. ......Nem precisa dizer, eu sei muito bem o que você sente, Manami.**
- Layout: 1>1 cx; 2 lin; 371 | Nada, não. ......Nem precisa dizer, eu sei / muito bem o que você sente, Manami.
- Motivo: Resposta direta à Manami, que o chamou na @57 (EN "I know how you feel"). A 3ª pessoa soa como se falasse dela a outra pessoa. Vocativo + "você", como em L3-172, L3-334 e L3-389, aprovadas.

**L3-427 e L3-428** · MÉDIA · `_EMAN_0015T`@77 e @258 · 京介
- JP: そもそも、麻奈実の方が、一緒に入りたがってたんじゃなかったか？
- EN: Besides, weren't you the one who already proposed the idea of taking a bath together?
- Atual: Pra começo de conversa, não era a Manami que queria tomar banho junto?
- Proposta: **Pra começo de conversa, não era você que queria tomar banho junto, Manami?**
- Layout: 1>1 cx; 2 lin; 457 | Pra começo de conversa, não era você que queria / tomar banho junto, Manami?
- Motivo: Pergunta feita à própria Manami, que protesta na @80 (EN "weren't you the one"). A 3ª pessoa soa como se falasse dela a outra pessoa. Vocativo + "você", como em L3-172, L3-334 e L3-389, aprovadas.

**L3-429 e L3-430** · LEVE · `_EMAN_0015T`@83 e @264 · 麻奈実
- JP: でもね、きょうちゃんになら……見られても平気だよ？
- EN: But, if it's with you... I don't mind even if you see me.
- ES: Pero, si es contigo... no me molestaría que me veas.
- Atual: Mas, sabe, se for o Kyou-chan... eu não ligo de você ver.
- Proposta: **Mas, sabe, se for você, Kyou-chan... eu não ligo que veja.**
- Layout: 1>1 cx; 2 lin; 335 | Mas, sabe, se for você, Kyou-chan... / eu não ligo que veja.
- Motivo: O PT vigente mistura "o Kyou-chan" e "você" na mesma frase. Vocativo e 2ª pessoa até o fim, como em L3-158, L3-168 e L3-387, aprovadas.

**L3-431 e L3-432** · LEVE · `_EMAN_0015T`@102 e @283 · narração (Kyousuke)
- JP: あまりの質問に、俺は頭が真っ白になった。
- EN: Faced with such a loaded question, my mind goes blank on me.
- Atual: Com uma pergunta dessas, a minha cabeça deu um branco.
- Proposta: **Com uma pergunta dessas, me deu um branco total.**
- Layout: 1>1 cx; 1 lin; 466
- Motivo: Erro de regência: em PT, "dá um branco" em alguém; a cabeça não "dá um branco". "Total" traz o 真っ白.

**L3-433 e L3-434** · LEVE · `_EMAN_0015T`@104 e @285 · 麻奈実
- JP: やっぱり、いやだよね
- EN: Just as I thought, you wouldn't like it...
- ES: Como pensaba, no te gustaría...
- Atual: Você não quer, né.
- Proposta: **Você não quer mesmo, né.**
- Layout: 1>1 cx; 1 lin; 254
- Motivo: O PT vigente omite o やっぱり (EN "Just as I thought", ES "Como pensaba"): ela já esperava a recusa.

**L3-435 e L3-436** · MÉDIA · `_EMAN_0015T`@108 e @289 · 麻奈実
- JP: いやじゃないの？
- EN: You wouldn't hate it?
- ES: No te disgustaría?
- Atual: Não é que não queira?
- Proposta: **Então não é por não querer?**
- Layout: 1>1 cx; 1 lin; 271
- Motivo: "Não é que não queira?" se lê ao contrário, como se ela suspeitasse que ele não quer. O JP confirma o que ele disse na @105, e a @109 encaixa ("Por que eu não ia querer? — Só que dá vergonha.").

**L3-437 e L3-438** · MÉDIA · `_EMAN_0015T`@112 e @293 · 京介
- JP: ……そう言う麻奈実はどうなんだよ？
- EN: ...What about you, Manami?
- ES: ...Y tú qué, Manami?
- Atual: ......E a Manami, que fala isso?
- Proposta: **......E você, Manami, que tá me perguntando isso?**
- Layout: 1>1 cx; 1 lin; 458
- Motivo: Ele devolve a pergunta à própria Manami (EN "What about you, Manami?", ES "Y tú qué, Manami?"). A 3ª pessoa soa como se falasse dela a outra pessoa. Vocativo + "você", como em L3-172, L3-334 e L3-389, aprovadas.

**L3-439 e L3-440** · LEVE · `_EMAN_0015T`@131 e @312 · 麻奈実
- JP: うん。すごく楽になったよ
- EN: Yup! I feel much better.
- ES: Sip! Me siento mucho mejor.
- Atual: Tá. Melhorou muito.
- Proposta: **Uhum. Melhorou muito.**
- Layout: 1>1 cx; 1 lin; 231
- Motivo: うん confirma a pergunta da @128 ("Melhorou bastante?"). "Tá." em PT aceita um pedido, não responde a pergunta. A Manami já usa "Uhum" para うん nesta cena (@97 e @169).
