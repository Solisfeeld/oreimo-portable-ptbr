# L3, bloco 10, parte 2: rota Sena (`_GSEN_0008A` a `_GSEN_0012A`) — 23/12/2026

**Estado: 28 propostas (L3-793 a L3-820) APROVADAS (autonomia editorial; a L3-801 e a L3-805 com ajuste) e APLICADAS ao fonte em 23/12 (item `L3_B10_P2`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 325 falas L3 + 5 títulos = 330 registros. Cenas: 0008A 51, 0009T 62, 0010A 38, 0011A 116, 0012A 58. O `COBERTURA_L3_BLOCO10_P2.tsv` tem 368 linhas: os 330 registros e mais 38 linhas "EXCLUÍDA" (26 reservadas do MAPA_L3 e 17 T-5, com 5 nas duas listas).
* **Alcance real da leitura:** 324 falas foram lidas contra JP, EN e ES (onde há). A 325ª, `_GSEN_0009T`@184, conta nas falas L3 do `MAPA_L3.tsv`, mas está no `revisao_humana/`: ficou "SEPARADA", sem avaliação do texto. As reservadas também não foram avaliadas, só identificadas pelo script.
* **Diferença em relação ao pedido:** o pedido cita 27 reservadas canônicas; o `MAPA_L3.tsv` traz 26 (na `_GSEN_0009T`, 4, e não 5). A 27ª é a `_GSEN_0009T`@184, do grupo G4, que o mapa conta entre as 62 falas da cena. As 27 estão no `revisao_humana/`, e nenhuma recebeu proposta.
* Reservadas (MAPA_L3), intocadas (26): `_GSEN_0008A` @35; `_GSEN_0009T` @160, @163, @181, @183; `_GSEN_0010A` @48, @63; `_GSEN_0011A` @104, @105, @248, @249, @252, @258, @259, @261, @264, @265, @266, @268, @273, @279, @280, @380; `_GSEN_0012A` @83, @92, @120.
* T-5 (17), intocadas: `_GSEN_0008A` @52, @53, @71; `_GSEN_0009T` @88; `_GSEN_0011A` @79, @129, @252, @268, @273, @279; `_GSEN_0012A` @76, @91, @92, @94, @107, @113, @114. Também reservadas: `_GSEN_0011A` @252, @268, @273, @279; `_GSEN_0012A` @92.
* Separadas por critério desta leitura, sem proposta (26): `_GSEN_0008A` @60, @61, @62; `_GSEN_0009T` @144, @179, @203; `_GSEN_0011A` @77, @116, @124, @139, @246, @281, @317, @356, @357, @362, @390; `_GSEN_0012A` @84, @86, @87, @88, @93, @108, @109, @119, @121.
* Propostas: 28 (0 graves, 9 médias, 19 leves): 0008A 7, 0009T 8, 0010A 5, 0011A 6, 0012A 2. `ST: rev1` preservado.
* Pontuação: só a L3-795 muda o sinal final (entra o ponto que faltava; sai o ", mas"). Reticências e travessões iguais aos vigentes em todas.
* Títulos: os 5 são iguais no `envpsp.tsv` (tokens 5969, 5973, 5977, 5981, 5985); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo. Não há avisos de interface nestas cenas.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas por caixa, até 480 u; maior: 480). Todas em 1 caixa, menos a L3-794, que já ocupa 2 no PT vigente e continua em 2. O medidor reproduziu 25 dos 25 valores registrados na parte 1 do bloco 10.
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Decididas em conjunto e aprovadas: L3-795 + L3-796 (fim de uma fala e começo da outra), L3-804 + L3-809 (雑用) e L3-805 + L3-806 (a Sena fala com o Makabe).

**"Mano" (norma da parte 1):** a única ocorrência nestas cenas é a `_GSEN_0012A`@114, que é T-5 e ficou intocada. Pela norma, a Sena chama o irmão de "Onii-chan"; a troca exige autorização expressa. Nas demais falas lidas, "o meu irmão" em 3ª pessoa segue a norma.

Lidos e mantidos de propósito:

* `_GSEN_0008A`@37: "jogo independente" para 同人ゲーム, como em `_GSEN_0029E`@51.
* `_GSEN_0008A`@54: "respeitem um pouco" para 労われ; "tenham consideração" seria mais próximo, mas o sentido da queixa não muda.
* `_GSEN_0009T`@111: pergunta fechada só com "!", como no JP e na L3-137, aprovada.
* `_GSEN_0010A`@40 e @43, `_GSEN_0011A`@283: "Mesmo assim" para それにしても e とはいえ, padrão do projeto.
* `_GSEN_0011A`@126: "vamos recomeçar" para 気を取り直して, como em `_AKYO_0000A`@45.
* `_GSEN_0011A`@241, @290 e @344, `_GSEN_0012A`@77: "o senpai" em 3ª pessoa, sem mistura com "você" na mesma fala.
* `_GSEN_0011A`@346: "nojento" para 気持ち悪い, como nas partes anteriores da rota.
* `_GSEN_0011A`@368: "Você é carinhoso, senpai." para 優しいですね, como em `_GSEN_0018A`@161; se mudar, mudar as duas.

## Propostas

### `_GSEN_0008A`

**L3-793** · MÉDIA · `_GSEN_0008A`@41 · 瀬菜

- JP: わ、わかりました。その点はあたしも譲歩します。ＢＬ要素は添え物程度にして、ＲＰＧ部分を突き詰めて行きましょう
- EN: Sena「I-I understand. I'll compromise at that point. I'll lighten up on the BL elements and focus more on RPG gameplay.」
- Atual: E-entendi. Nessa parte eu também cedo. O BL fica só como tempero, e a gente caprica na parte de RPG.
- Proposta: **E-entendi. Nessa parte eu também cedo. O BL fica só como tempero, e a gente capricha na parte de RPG.**
- Layout: 1>1 cx; 3 lin; 462 | E-entendi. Nessa parte eu também cedo. O BL fica / só como tempero, e a gente capricha na parte / de RPG.
- Motivo: Erro de digitação: "caprica" não existe; o verbo é "caprichar". Única ocorrência nos dois discos. Só entra o "h".

**L3-794** · LEVE · `_GSEN_0008A`@59 · narração (Kyousuke)

- JP: 返す刀でとどめを刺された部長。さすがに声も出ねえようだ。一度持ち上げてから落とす真壁くんのその手口……恐ろしい……。
- EN: That was the finishing blow. He's completely speechless. Lifting him up to fall... that trick is scary...
- Atual: Com o golpe de volta, o presidente levou o tiro de misericórdia. Nem voz ele tem. Esse jeito do Makabe-kun, de levantar pra derrubar depois... que medo...
- Proposta: **Com o golpe de volta, o presidente levou o tiro de misericórdia. Ficou até sem fala. Esse jeito do Makabe-kun, de levantar pra derrubar depois... que medo...**
- Layout: 2>2 cx; 2 lin; 455 | Com o golpe de volta, o presidente levou o tiro / de misericórdia. Ficou até sem fala. / Esse jeito do Makabe-kun, de levantar pra derrubar / depois... que medo...
- Motivo: "Nem voz ele tem" é decalque de 声も出ねえ (EN "completely speechless"). Em PT, quem não consegue responder "fica sem fala".

**L3-795** · MÉDIA · `_GSEN_0008A`@65 · 瀬菜

- JP: あたしは……ゲーム性を高める部分に関しては、考えたり調整したりするのは比較的得意だと思いますけど
- EN: Sena「I... feel that I'm better suited to handle the tweaking of mechanics to enhance the game.」
- Atual: Eu... acho que sou relativamente boa em pensar e ajustar a parte de jogabilidade, mas
- Proposta: **Eu... acho que sou relativamente boa em pensar e ajustar a parte de jogabilidade.**
- Layout: 1>1 cx; 2 lin; 442 | Eu... acho que sou relativamente boa em pensar / e ajustar a parte de jogabilidade.
- Motivo: A fala termina em ", mas" solto e sem ponto, e quem fala a seguir é a Kuroneko. O けど final só amortece. Mesmo critério de L3-102, L3-133 e L3-214, aprovadas. Entra o ponto final, que faltava. Par com a @66.

**L3-796** · MÉDIA · `_GSEN_0008A`@66 · 黒猫

- JP: でもあなた、今回はプロジェクトを引っ張る役割でしょう？
- EN: Kuroneko「But you're leading the project this time, right?」
- ES: 「Pero tú lideras el proyecto esta vez, verdad?」
- Atual: mas, desta vez, você não é quem vai liderar o projeto?
- Proposta: **Mas, desta vez, você não é quem vai liderar o projeto?**
- Layout: 1>1 cx; 2 lin; 405 | Mas, desta vez, você não é quem vai liderar / o projeto?
- Motivo: É a réplica da Kuroneko, fala nova de outra personagem, e começava em minúscula, como se continuasse a da Sena (mesmo caso de L3-295, aprovada). Só muda a inicial; o "mas" do でも fica aqui. Par com a @65.

**L3-797** · LEVE · `_GSEN_0008A`@67 · 黒猫

- JP: シナリオを書いてコンテを切ってゲームバランスを取って……デバッグもあなたがやるのだろうし、体が追いつかないわ
- EN: Kuroneko「You're gonna write the scenario, cut the content, balance the game... You have to debug the game as well, you can't keep up with all of that.」
- Atual: Escrever o roteiro, fazer o storyboard, balancear o jogo... a depuração também deve ser você; o corpo não aguenta.
- Proposta: **Escrever o roteiro, fazer o storyboard, balancear o jogo... e a depuração também deve ficar com você; o corpo não aguenta.**
- Layout: 1>1 cx; 3 lin; 444 | Escrever o roteiro, fazer o storyboard, balancear / o jogo... e a depuração também deve ficar / com você; o corpo não aguenta.
- Motivo: "A depuração também deve ser você" iguala a tarefa à pessoa. デバッグもあなたがやるのだろうし = a depuração também deve ficar por conta dela.

**L3-798** · MÉDIA · `_GSEN_0008A`@68 · 瀬菜

- JP: それは確かに……。でも、五更さんもあまり得意分野ではないですよね
- EN: Sena「That's true... But, that's not really your field of expertise either.」
- Atual: É verdade... Mas também não é a especialidade da Gokou-san, né.
- Proposta: **É verdade... Mas também não é a sua especialidade, né, Gokou-san.**
- Layout: 1>1 cx; 2 lin; 479 | É verdade... Mas também não é a sua especialidade, / né, Gokou-san.
- Motivo: A Sena responde à própria Kuroneko, que replica na @69; EN "your field of expertise". A 3ª pessoa soa como se falasse dela a outra pessoa. Mesmo critério de L3-172 e L3-776, aprovadas.

**L3-799** · LEVE · `_GSEN_0008A`@77 · 京介

- JP: 実は俺……各自がどんな作業につけばいいか、家で考えてきたんだ
- EN: Kyousuke「Actually... I've thought about it at home, who should be working on what, I mean.」
- Atual: Na verdade... eu pensei em casa em que tarefa cada um devia ficar.
- Proposta: **Na verdade... em casa, eu pensei em quem devia ficar com cada tarefa.**
- Layout: 1>1 cx; 2 lin; 449 | Na verdade... em casa, eu pensei em quem devia / ficar com cada tarefa.
- Motivo: "Pensei em casa em que tarefa cada um devia ficar" tem erro de regência (ficar com uma tarefa) e o "em... em" trava a leitura.

### `_GSEN_0009T`

**L3-800** · LEVE · `_GSEN_0009T`@24 · 瀬菜

- JP: 先輩、事前に役割分担を考えてくれてたんですか？
- EN: Sena「Senpai, do you already know what we should be working on?」
- Atual: Senpai, você pensou na divisão de tarefas antes?
- Proposta: **Senpai, você já tinha pensado na divisão de tarefas?**
- Layout: 1>1 cx; 1 lin; 480
- Motivo: 事前に = de antemão (EN "already"). "Pensou... antes?" no fim da frase fica solto: antes de quê?

**L3-801** · LEVE · `_GSEN_0009T`@57 · 瀬菜

- JP: そう……ですね。可能な限り自分で取り組みたいです
- EN: Sena「You're... right. If it's possible, I want to give it a try, but...」
- Atual: É... quero. O máximo que der, eu mesma.
- Proposta: **É... quero. Eu mesma quero fazer tudo o que der.**
- **Aplicado com ajuste (decisão editorial de 23/12): "É... sim. Eu mesma quero fazer tudo o que der."** Layout: 1 cx; 1 lin; 432. Motivo do ajuste: evita a repetição imediata "quero. Eu mesma quero" e reflete melhor そう……ですね。. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 1 lin; 453
- Motivo: "O máximo que der, eu mesma." fica sem verbo; o JP é frase completa (自分で取り組みたいです).

**L3-802** · MÉDIA · `_GSEN_0009T`@58 · 京介

- JP: だから、一人で出来る部分は瀬菜が担当して、それでもはみ出る作業を横でフォローしてやるのが、黒猫の役割だ
- EN: Kyousuke「That's why you're in charge of the tasks a single person can complete, while Kuroneko follows up with the other tasks.」
- Atual: Então, o que dá pra fazer sozinha fica com a Sena, e o papel da Kuroneko é ajudar do lado no que sobrar.
- Proposta: **Então, o que dá pra fazer sozinha fica com você, Sena, e o papel da Kuroneko é ajudar do lado no que sobrar.**
- Layout: 1>1 cx; 3 lin; 446 | Então, o que dá pra fazer sozinha fica com você, / Sena, e o papel da Kuroneko é ajudar do lado / no que sobrar.
- Motivo: O Kyousuke fala com a própria Sena, que responde na @60; na @54 ele já a trata por "você", e o EN traz "you're in charge". Vocativo + 2ª pessoa, critério de L3-172, aprovada.

**L3-803** · LEVE · `_GSEN_0009T`@68 · 瀬菜

- JP: ……早速つまずかないでくださいよ。すごく不安なんですけど
- EN: Sena「...Don't just stumble right off the bat. You're making me anxious.」
- Atual: ......Não tropeça logo de cara. Tô muito insegura.
- Proposta: **......Não tropeça logo de cara. Assim eu fico muito preocupada.**
- Layout: 1>1 cx; 2 lin; 404 | ......Não tropeça logo de cara. Assim eu fico / muito preocupada.
- Motivo: すごく不安 aqui é preocupação com o plano dele (EN "You're making me anxious"). "Tô muito insegura" se lê como falta de confiança em si mesma.

**L3-804** · LEVE · `_GSEN_0009T`@134 · 京介

- JP: 俺はスケジュール管理だな。あとはデバッグとか、その他の雑用も手伝うけど
- EN: Kyousuke「I'm working on the schedule and deliverables. Not only that, debugging and other small tasks.」
- Atual: Eu fico com o cronograma. E ajudo na depuração e no resto do trabalho braçal.
- Proposta: **Eu fico com o cronograma. E ajudo na depuração e em outras tarefas avulsas.**
- Layout: 1>1 cx; 2 lin; 455 | Eu fico com o cronograma. E ajudo na depuração / e em outras tarefas avulsas.
- Motivo: 雑用 = tarefas miúdas e variadas (EN "other small tasks"). "Trabalho braçal" é esforço físico, que não existe na produção de um jogo. Par com _GSEN_0010A@15, que retoma esta fala.

**L3-805** · MÉDIA · `_GSEN_0009T`@139 · 瀬菜

- JP: 真壁先輩はモデルとしての大切な役割があるじゃないですか
- EN: Sena「You already have the important role of becoming my model.」
- Atual: O Makabe-senpai tem o papel importante de modelo, oras.
- Proposta: **Você tem o papel importante de modelo, Makabe-senpai, oras.**
- **Aplicado com ajuste (decisão editorial de 23/12): "Makabe-senpai, você tem o papel importante de modelo, oras."** Layout: 1 cx; 2 lin; 422. Motivo do ajuste: o vocativo na abertura evita duas vírgulas acumuladas no fecho. O layout e o motivo abaixo são os da proposta original.
- Layout: 1>1 cx; 2 lin; 385 | Você tem o papel importante de modelo, / Makabe-senpai, oras.
- Motivo: A Sena responde à pergunta do próprio Makabe (@137); EN "You already have the important role". Vocativo + 2ª pessoa, critério de L3-776, aprovada. Par com a @141.

**L3-806** · MÉDIA · `_GSEN_0009T`@141 · 瀬菜

- JP: 前にも言いましたけど、このゲームのメインキャラは真壁先輩をモデルにしようと思ってるんで
- EN: Sena「I said it before but, I intend to model the main character after you, Makabe-senpai.」
- Atual: Eu já disse antes, mas quero que o personagem principal deste jogo seja inspirado no Makabe-senpai.
- Proposta: **Eu já disse antes, mas quero que o personagem principal deste jogo seja inspirado em você, Makabe-senpai.**
- Layout: 1>1 cx; 3 lin; 442 | Eu já disse antes, mas quero que o personagem / principal deste jogo seja inspirado / em você, Makabe-senpai.
- Motivo: Continua a @139, dita ao próprio Makabe (EN "after you, Makabe-senpai"). Mesmo critério.

**L3-807** · MÉDIA · `_GSEN_0009T`@170 · 真壁

- JP: もう……いいんです……。僕一人が犠牲になるだけで赤城さんが楽しくゲームが作れるって言うなら、僕はそれで……
- EN: Makabe「It's... fine... If sacrificing me will allow Akagi-san to make her game fun, even I can...」
- Atual: Tudo bem... Se basta eu me sacrificar pra Akagi-san fazer o jogo feliz, então eu...
- Proposta: **Tudo bem... Se basta eu me sacrificar pra Akagi-san se divertir fazendo o jogo, então eu...**
- Layout: 1>1 cx; 2 lin; 477 | Tudo bem... Se basta eu me sacrificar pra Akagi-san / se divertir fazendo o jogo, então eu...
- Motivo: "Fazer o jogo feliz" se lê como "deixar o jogo feliz". 楽しくゲームが作れる = ela se divertir na criação.

### `_GSEN_0010A`

**L3-808** · LEVE · `_GSEN_0010A`@13 · 黒猫

- JP: 勿論あなたがやってくれるのよね、先輩？
- EN: Kuroneko「Of course you'll be handling that, right, Senpai?」
- ES: 「Por supuesto que tú te encargarás de eso, verdad, Senpai?」
- Atual: É claro que vai ser você quem vai fazer isso, senpai?
- Proposta: **É claro que quem vai fazer isso é você, não é, senpai?**
- Layout: 1>1 cx; 2 lin; 360 | É claro que quem vai fazer isso é você, / não é, senpai?
- Motivo: "É claro que..." é afirmação, e o "?" fica sem apoio; 〜のよね？ pede confirmação (EN "right, Senpai?"). A ordem nova também evita "vai ser você quem vai".

**L3-809** · LEVE · `_GSEN_0010A`@15 · 黒猫

- JP: 雑用一般は自分が受け持つと言ったでしょう。それに、あの暴走に歯止めをかけるのも、進行管理の作業の一環よ
- EN: Kuroneko「You said you would be in charge of odd jobs. Besides, keeping her in check is linked to what management entails.」
- Atual: Você disse que ficava com o trabalho braçal em geral. E frear aquele descontrole também faz parte da coordenação.
- Proposta: **Você disse que ficava com as tarefas avulsas em geral. E frear aquele descontrole também faz parte da coordenação.**
- Layout: 1>1 cx; 3 lin; 446 | Você disse que ficava com as tarefas avulsas / em geral. E frear aquele descontrole também faz / parte da coordenação.
- Motivo: Retoma o 雑用 da _GSEN_0009T@134 (EN "odd jobs"); mesmo motivo. Os dois textos têm de usar o mesmo termo.

**L3-810** · LEVE · `_GSEN_0010A`@37 · narração (Kyousuke)

- JP: 瀬菜を除く部員一同が、全力でうなずいた。
- EN: Everyone in the club besides Sena furiously nodded.
- Atual: Todos os membros do clube, menos a Sena, concordaram com força.
- Proposta: **Todos os membros do clube, menos a Sena, balançaram a cabeça com força, concordando.**
- Layout: 1>1 cx; 2 lin; 410 | Todos os membros do clube, menos a Sena, / balançaram a cabeça com força, concordando.
- Motivo: うなずいた é o gesto (EN "furiously nodded"). "Concordaram com força" não forma combinação em PT.

**L3-811** · LEVE · `_GSEN_0010A`@59 · 瀬菜

- JP: でも、今後作業を進めていくに当たって、高坂先輩には一度勉強をしてもらった方がいい気がしますね
- EN: Sena「Still, to ensure that everything goes smooth sailing, I think Kousaka-senpai should have a taste of what's to come.」
- Atual: Mas, pra continuar o trabalho daqui em diante, acho que o Kousaka-senpai devia aprender um pouco.
- Proposta: **Mas, pra continuar o trabalho daqui em diante, acho que você devia estudar um pouco, Kousaka-senpai.**
- Layout: 1>1 cx; 3 lin; 437 | Mas, pra continuar o trabalho daqui em diante, / acho que você devia estudar / um pouco, Kousaka-senpai.
- Motivo: Ela fala com o próprio Kyousuke e o convida na @60; critério de L3-776, aprovada. 勉強 volta como "estudo" na _GSEN_0011A (@13, @126, @401 e @417); "aprender um pouco" quebra essa ligação.

**L3-812** · LEVE · `_GSEN_0010A`@65 · 瀬菜

- JP: 取材ですよ。今後の為に、一度ご一緒したいなって
- EN: Sena「Collecting data. So you know what you're in for, I want you to come with me to try it out once.」
- Atual: Da pesquisa de campo. Pra aprender, queria ir com você uma vez.
- Proposta: **Da pesquisa de campo. Pensando no que vem pela frente, queria ir com você uma vez.**
- Layout: 1>1 cx; 2 lin; 428 | Da pesquisa de campo. Pensando no que vem / pela frente, queria ir com você uma vez.
- Motivo: 今後の為に = pensando no que vem depois. "Pra aprender", sem sujeito, se lê como se fosse a Sena quem precisa aprender.

### `_GSEN_0011A`

**L3-813** · LEVE · `_GSEN_0011A`@85 · 瀬菜

- JP: あれ？　そうなんですか？
- EN: Sena「Huh? Is that so?」
- ES: 「Eh? Es así?」
- Atual: Ué? É isso?
- Proposta: **Ué? É mesmo?**
- Layout: 1>1 cx; 1 lin; 147
- Motivo: そうなんですか？ é surpresa com o que ele disse na @79. "É isso?" em PT pede confirmação de uma resposta ou de um objeto.

**L3-814** · LEVE · `_GSEN_0011A`@89 · narração (Kyousuke)

- JP: 兄貴だけじゃねえぞ、おまえのせいも含まれてるんだからな？ この兄妹の間に入ると、なにかとややこしいわ。
- EN: It's not just your brother, you're at fault too. It sure is complicated getting between these two siblings.
- Atual: Não é só o irmão, a culpa também é sua, viu? Ficar no meio desses dois é complicação na certa.
- Proposta: **Não é só do seu irmão, a culpa também é sua, viu? Ficar no meio desses dois é complicação na certa.**
- Layout: 1>1 cx; 2 lin; 454 | Não é só do seu irmão, a culpa também é sua, viu? / Ficar no meio desses dois é complicação na certa.
- Motivo: Responde a "é culpa do meu irmão" (@88): falta o "do", e "o irmão" não diz de quem (EN "your brother").

**L3-815** · LEVE · `_GSEN_0011A`@161 · 瀬菜

- JP: あたしが割と雑食でなんでも行けちゃうんで、先輩なんかはいろんなジャンルがいっしょくたになってるとは思うんですけど……
- EN: Sena「I'm a bit of an omnivore so I would go for anything, but I think you're the type to mix a lot of genres together...」
- Atual: Como eu sou bem eclética e curto de tudo, acho que pro senpai os vários gêneros devem parecer tudo misturado, mas...
- Proposta: **Como eu sou bem eclética e curto de tudo, acho que pro senpai os vários gêneros devem parecer todos misturados, mas...**
- Layout: 1>1 cx; 3 lin; 450 | Como eu sou bem eclética e curto de tudo, acho / que pro senpai os vários gêneros devem parecer / todos misturados, mas...
- Motivo: Erro de concordância: "os vários gêneros" com "tudo misturado".

**L3-816** · LEVE · `_GSEN_0011A`@231 · narração (Kyousuke)

- JP: 俺がそれに付き合わされる理由がよくわからん！
- EN: I don't know why I have to be here though!
- ES: Aunque no sé por qué tengo que estar yo aquí!
- Atual: Não entendo por que eu tenho que acompanhar!
- Proposta: **Não entendo por que eu tenho que participar disso!**
- Layout: 1>1 cx; 1 lin; 463
- Motivo: "Acompanhar" fica sem objeto; それに付き合わされる = ser arrastado para aquilo.

**L3-817** · LEVE · `_GSEN_0011A`@298 · narração (Kyousuke)

- JP: それはそれで……興味があるような、触れてはならないような話だな。
- EN: Yeah well... that does sound interesting, but it doesn't sound like something I have to experience.
- Atual: Isso é... um assunto que dá curiosidade, mas que é melhor não tocar.
- Proposta: **Isso é... um assunto que dá curiosidade, mas em que é melhor não tocar.**
- Layout: 1>1 cx; 2 lin; 398 | Isso é... um assunto que dá curiosidade, mas / em que é melhor não tocar.
- Motivo: Erro de regência: toca-se em um assunto.

**L3-818** · LEVE · `_GSEN_0011A`@378 · 瀬菜

- JP: 先輩なら、前にお兄ちゃんとアキバに来てたこともありますし。どういう物をプレゼントすれば喜んでくれるか、わかりますよね？
- EN: Sena「You've gone to Akiba with him before, so you should know what kind of present he would like?」
- Atual: O senpai já veio pra Akiba com o meu irmão. Você sabe que tipo de presente deixaria ele contente, né?
- Proposta: **Você já veio pra Akiba com o meu irmão, senpai. Sabe que tipo de presente deixaria ele contente, né?**
- Layout: 1>1 cx; 3 lin; 452 | Você já veio pra Akiba com o meu irmão, senpai. / Sabe que tipo de presente deixaria ele / contente, né?
- Motivo: O PT vigente mistura "o senpai" e "você" na mesma fala. Vocativo e 2ª pessoa até o fim, critério de L3-772, aprovada.

### `_GSEN_0012A`

**L3-819** · LEVE · `_GSEN_0012A`@115 · 京介

- JP: 指が触れたぐらいで大騒ぎすんな！
- EN: Kyousuke「You're making too much out of just fingers touching!」
- Atual: Não faz escândalo por causa de um encostar de dedo!
- Proposta: **Não faz escândalo só porque os dedos se encostaram!**
- Layout: 1>1 cx; 2 lin; 365 | Não faz escândalo só porque os dedos / se encostaram!
- Motivo: "Por causa de um encostar de dedo" é decalque de 指が触れたぐらいで. "Só porque" traz o ぐらい.

**L3-820** · MÉDIA · `_GSEN_0012A`@145 · narração (Kyousuke)

- JP: 俺と執事を並べてキャーキャー言うお姉さんたちに囲まれていたような、そんな気もする。
- EN: There's also the feeling of being surrounded by a bunch of elder sisters going nuts over me and the butler.
- Atual: Também tenho a impressão de estar cercado de moças gritando ao me ver ao lado do mordomo.
- Proposta: **Também tenho a impressão de que fiquei cercado de moças gritando ao me ver ao lado do mordomo.**
- Layout: 1>1 cx; 2 lin; 464 | Também tenho a impressão de que fiquei cercado / de moças gritando ao me ver ao lado do mordomo.
- Motivo: Erro de tempo verbal: 囲まれていた é passado, dentro do que ele mal lembra (@135 e @137). "Tenho a impressão de estar cercado" põe a cena no presente.
