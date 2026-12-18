# T-8: as 5 páginas com redação compactada (17/12/2026)

> **17/12 (tarde):** as 5 redações desta versão (v2) foram APROVADAS VISUALMENTE (`AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md`;
> cópia protegida em `AG/T8_APROVADO_V2_17DEZ/`). Em seguida, o Mike apontou construções estranhas nessas páginas e pediu a revisão
> linguística de todas as Dicas. As 5 foram revistas de novo na candidata v3 (`AG/T8_REVISAO_LINGUISTICA_17DEZ/CONFERENCIA_CASOS_REVISADOS.md`).

- Pedido: `AG/PROMPT_MIKE_17DEZ_T8_CINCO_PAGINAS_REDACAO.md`.
- **Estado:** redação revisada aplicada só nas ISOs de TESTE v2. **Aguarda a conferência e a aprovação do Mike.** Nada promovido;
  os `envpsp.tsv` oficiais não foram alterados.

## 1. Por que essas 5 páginas precisam de texto diferente

- A diagramação aprovada dá a cada página 7 linhas de descrição:
  - 4 ao lado da figura, até 360 u (x ≤ 294; a figura começa em x 296);
  - 3 abaixo dela, até 580 u.
- Isso dá 3.180 u no total. Com quebras naturais, sobra na prática até ≈ 2.950 u.
- O texto vigente destas páginas ocupa 3.035–3.377 u e não cabe sem reduzir a fonte, invadir a figura ou descer ao rodapé.
- Por isso a redação tem de ser mais curta. O objetivo desta revisão: **encurtar sem perder informação nem nuance do JP**.

**Método**
1. Para cada página, comparei o JP, o EN, o PT vigente e o PT compactado (E4).
2. Escolhi as linhas à mão, com quebras naturais. As larguras foram conferidas pela mesma medida da diagramação aprovada (`cabe()` de
   `t8_dicas_layout_17dez.py`).
3. As linhas mais largas (580 e 360 u) têm a mesma largura das linhas já aprovadas em outras páginas.

## 2. As 5 páginas

### D1 — No. 05 p1 "Viagem escolar" (token 2533)

**JP:** 高校三年間の締め括りの一つとして、京都市内を三泊四日かけて巡る野外学習。すっかり忘れていたのは、みんなもわかるよね？　修学旅行でのメインイベントは、地域とのふれあいや旅行先の歴史もさることながら、消灯時間後に友人とする好きな人の話である。

**EN:** One of the activities to mark the end of senior high school, it's an outdoors learning experience at Kyoto for three days and two nights. You can understand why I completely forgot about it, right? The main thing about school trips is to enjoy the local culture and history, as well as gossiping about things like love interests with your friends after lights out.

No EN:
- "three days and two nights" está errado: 三泊四日 = 4 dias e 3 noites.
- "You can understand why" interpreta o JP.

**PT vigente:** Atividade de estudo fora da escola, um dos encerramentos dos três anos do colegial: quatro dias e três noites percorrendo Kyoto. Que eu tinha esquecido completamente, vocês sabem, né? O evento principal da viagem, mais do que o contato com a região e a história do lugar, é falar de quem a gente gosta com os amigos depois do toque de recolher.

**PT compactado (E4):** Excursão de estudos, um dos eventos finais dos três anos do colegial: quatro dias e três noites por Kyoto. Que eu tinha esquecido por completo, vocês sabem, né? O evento principal da viagem, além do contato com a região e da história do lugar, é falar de quem a gente gosta com os amigos depois do toque de recolher.

**O que o compactado perdia**
- 野外学習 virou "excursão de estudos", que perde o caráter de estudo de campo.
- 巡る virou "por Kyoto", que perde o "percorrer".

**PT revisado (ISO v2):**
> Um dos encerramentos dos três anos do colegial: estudo de campo de quatro dias e três noites percorrendo Kyoto. Que eu tinha esquecido completamente, vocês sabem, né? O grande evento da viagem, além do contato com a região e da história local, é falar de quem a gente gosta com os amigos após o toque de recolher.

**Notas**
- Segue a ordem do JP: 締め括りの一つ → 野外学習 → 三泊四日 → 巡る.
- "Estudo de campo" traduz 野外学習 e "percorrendo" traduz 巡る.
- "O grande evento" traduz メインイベント.
- "Além do" traduz さることながら. É mais fiel que o "mais do que" do vigente, que hierarquizava; o JP só diz "não só isso".
- "História local" = 旅行先の歴史.
- A frase "Que eu tinha esquecido completamente, vocês sabem, né?" é a do vigente e mantém a ambiguidade do JP.
- 市内 ("dentro da cidade") fica implícito, como no vigente.

**Quebras:** Um dos encerramentos dos três anos / do colegial: estudo de campo / de quatro dias e três noites percorrendo / Kyoto. Que eu tinha esquecido / completamente, vocês sabem, né? O grande evento da viagem, / além do contato com a região e da história local, é falar de quem / a gente gosta com os amigos após o toque de recolher.

### D2 — No. 08 p1 "Convidar Manami" (token 2610)

**JP:** 最近付き合い始めた、幼馴染の麻奈実を誘う。今年はお互いに受験生なわけだが……まあ、俺は一応合格圏内だし、麻奈実の奴も大丈夫そうだ。たった一度きりの、高校生最後の夏――ここらで、ひと夏の思い出を作っておくのも悪くない。しかし、改めて誘うとなると、なんだか照れくさいな……

**EN:** Invite my childhood friend whom I recently started dating, Manami. We are both going to be taking university entrance exams so... well, I think I can pass, Manami will be just fine. We only get to experience this final summer of our high school once, nothing wrong with creating some summer memories. But it's kinda embarrassing to ask her out again...

**PT vigente:** Convidar Manami, a amiga de infância com quem comecei a namorar há pouco. Este ano nós dois somos vestibulandos... bom, eu estou na faixa de aprovação, e a Manami também parece tranquila. O último verão do ensino médio, que só acontece uma vez—não é má ideia criar uma lembrança agora. Mas convidar assim, de propósito, dá uma vergonha...

**PT compactado (E4):** Convidar a Manami, amiga de infância e namorada há pouco tempo. Este ano somos os dois vestibulandos... bom, eu estou na faixa de aprovação, e a Manami também parece tranquila. Último verão do colegial, que é um só—não é má ideia criar agora uma lembrança de verão. Mas convidar assim, todo formal, dá vergonha...

**O que o compactado perdia**
- 一応 ("até que", "em tese"), que o vigente também não tinha.
- なんだか ("uma certa", "meio que").

**PT revisado (ISO v2):**
> Convidar a Manami, amiga de infância e namorada há pouco tempo. Este ano somos os dois vestibulandos... bom, eu até que estou na faixa de aprovação, e a Manami também parece tranquila. Último verão do colegial, que é único—não é má ideia criar já uma lembrança de verão. Mas convidar assim, todo formal, dá uma certa vergonha...

**Notas**
- "Até que estou" traduz 一応: Kyousuke está na faixa de aprovação, mas sem se gabar.
- "Que é único" traduz たった一度きり.
- "Criar já" traduz ここらで ("a esta altura").
- "Lembrança de verão" traduz ひと夏の思い出, que o vigente tinha perdido.
- "Todo formal" traduz 改めて (convidar como algo à parte, já que os dois se veem sempre). O "again" do EN é uma leitura literal.
- "Uma certa vergonha" traduz なんだか照れくさい.
- 「麻奈実の奴」 é coloquial. "A Manami" mantém o tom casual de Kyousuke.

**Quebras:** Convidar a Manami, amiga de infância / e namorada há pouco tempo. Este ano / somos os dois vestibulandos... bom, eu / até que estou na faixa de aprovação, / e a Manami também parece tranquila. Último verão do colegial, / que é único—não é má ideia criar já uma lembrança de verão. / Mas convidar assim, todo formal, dá uma certa vergonha...

### D2 — No. 08 p2 "Convidar Manami" (token 2611)

**JP:** 晴れて大学生になった俺たちは、麻奈実の爺ちゃんの御好意で京都旅行に行くことになった。なかなか進展しない関係に少なからず焦りを覚えていた俺は、一も二もなく飛びついたわけだが……――全てが、爺ちゃんの手のひらの上だったとはな。まあ、おかげでお互いの気持ちも再確認できたし……感謝くらいは、しといてやるか。

**EN:** Sometime during our university student years, Manami's grandfather arranged for us a trip to Kyoto out of his kindness. I blindly accepted it since I was uneasy that our relationship's been slow for such a long time. Can't believe everything was in the palm of his hand. Well, thanks to him, we've reaffirmed each others' feelings; I really appreciate it.

No EN:
- "Sometime during our university student years" está errado: 晴れて大学生になった = "enfim universitários".
- "I really appreciate it" perde o tom relutante de しといてやるか.

**PT vigente:** Depois de finalmente entrarmos na faculdade, graças à gentileza do avô da Manami fomos viajar para Kyoto. Eu, aflito com a nossa relação que não avançava, topei sem pensar duas vezes... —quem diria que estava tudo na palma da mão do vovô. Bom, graças a isso confirmamos o que sentimos um pelo outro... então ao menos um obrigado eu vou dar.

**PT compactado (E4):** Enfim universitários, graças à gentileza do avô da Manami fomos viajar para Kyoto. Eu, bem aflito com a nossa relação que não avançava, topei sem pensar duas vezes... —quem diria que o vovô tinha tudo na palma da mão. Bom, graças a isso cada um confirmou o que sente pelo outro... então ao menos um obrigado eu dou.

**O que o compactado perdia**
- 再確認: "confirmou" perde o "re-". O vigente também perdia.
- しといてやるか: "eu dou" enfraquece a decisão relutante; o "eu vou dar" do vigente era melhor.

**PT revisado (ISO v2):**
> Enfim universitários, graças à gentileza do avô da Manami fomos viajar para Kyoto. Eu, bem aflito com a nossa relação que não avançava, topei sem pensar duas vezes... —quem diria que o vovô tinha tudo na palma da mão. Bom, graças a ele reafirmamos o que sentimos um pelo outro... então ao menos um obrigado eu vou dar.

**Notas**
- "Bem aflito" traduz 少なからず焦り; o vigente não tinha.
- "Reafirmamos" traduz 再確認.
- "Graças a ele" traduz おかげで e se refere ao vovô, citado logo antes.
- "Ao menos um obrigado eu vou dar" traduz 感謝くらいは、しといてやるか (= o vigente).
- "Na palma da mão" fica inteiro numa linha.

**Quebras:** Enfim universitários, graças à gentileza / do avô da Manami fomos viajar / para Kyoto. Eu, bem aflito com a nossa / relação que não avançava, topei / sem pensar duas vezes... —quem diria que o vovô tinha tudo / na palma da mão. Bom, graças a ele reafirmamos o que sentimos / um pelo outro... então ao menos um obrigado eu vou dar.

### D2 — No. 09 p1 "Convidar Ayase" (token 2614)

**JP:** 俺の恋人である、ラブリーマイエンジェルあやせたんを誘う。……おいそこ、キモいとか言うな。秋からは受験シーズン真っ只中で会える時間も減るだろうし、この夏のうちに、山ほど思い出を作っておこうって寸法だ。ちょうど、もうすぐ仕事が終わるってメールも来たし、迎えに行くついでに、それとなく誘ってみることにしよう。

**EN:** Invite my lover, and my lovely angel, Ayase-tan... Hey, don't call me creepy. Starting in Fall, we'll have less time to see each other in the midst of exam season, so we should make a bunch of memories this Summer. I got a text saying her work is wrapping up soon, I'll go pick her up and ask her out somewhere.

**PT vigente:** Convidar a minha namorada, a Lovely My Angel Ayase-tan. ......Ei, você aí, não vem dizer que é nojento. No outono, em plena temporada de vestibular, vamos ter menos tempo pra nos ver, então a ideia é juntar um monte de lembranças neste verão. Chegou um e-mail dizendo que o trabalho dela acaba logo, então vou buscá-la e, de quebra, convidar como quem não quer nada.

**PT compactado (E4):** Convidar a minha namorada, Lovely My Angel Ayase-tan. ......Ei, você aí, nada de "nojento". No outono, em pleno vestibular, vamos nos ver menos, então o plano é encher este verão de lembranças. Ela avisou por e-mail que o trabalho já vai acabar: vou buscá-la e aproveito pra convidar como quem não quer nada.

**O que o compactado perdia**
- ちょうど ("bem a calhar", "justo agora"), que o vigente também não tinha.
- だろう ("provavelmente"), que o vigente também não tinha.
- "Nada de 'nojento'" fica seco para キモいとか言うな.

**PT revisado (ISO v2):**
> Convidar a minha namorada, Lovely My Angel Ayase-tan. ......Ei, você aí, sem essa de "nojento". No outono, em pleno vestibular, devemos nos ver menos, então o plano é encher este verão de lembranças. Bem a calhar, ela avisou por e-mail que o trabalho já vai acabar: vou buscá-la e, de quebra, convidar como quem não quer nada.

**Notas**
- "Sem essa de 'nojento'" traduz キモいとか言うな, a reação de Kyousuke a quem o acha nojento. É natural no registro dele.
- "Devemos nos ver menos" traduz 減るだろう.
- "O plano é encher este verão de lembranças" traduz 山ほど思い出を作っておこうって寸法だ.
- "Bem a calhar" traduz ちょうど.
- "De quebra" traduz ついでに (= o vigente) e "como quem não quer nada" traduz それとなく.
- 誘ってみる ("tentar convidar") continua sem marca própria, como no vigente; acrescentar "tentar" não cabe sem quebra ruim.
- **Quebra "Lovely My / Angel Ayase-tan":** é o mesmo ponto em que o próprio JP quebra a linha (ラブリーマイ／エンジェルあやせたん).

**Quebras:** Convidar a minha namorada, Lovely My / Angel Ayase-tan. ......Ei, você aí, / sem essa de "nojento". No outono, / em pleno vestibular, devemos nos ver / menos, então o plano é encher este verão de lembranças. / Bem a calhar, ela avisou por e-mail que o trabalho já vai acabar: / vou buscá-la e, de quebra, convidar como quem não quer nada.

### D2 — No. 34 p2 "Cartão de pontos dos Tamura" (token 2700): MANTIDA a versão compactada

**JP:** どうやらこのカードの判子は、麻奈実が嬉しかった度に、わざわざ手動で押してくれるようだ。まあ確かに、俺から見れば自動みたいなもんだけどさ……ていうか、最初から判子押しすぎだろ。これじゃあ、すぐにポイントが貯まって……いや、これ以上考えるのはよそう。麻奈実の顔が直視できなくなっちまう。

**EN:** It seems Manami will manually press a seal on the card whenever she is happy. True, from my point of view, it's automatic... You know, she started off with so many the first time. At this rate, it will fill up immediately and... wait, let's not speculate. I won't be able to look at Manami in the eyes after.

**PT vigente:** Pelo visto, os carimbos deste cartão a própria Manami se dá ao trabalho de carimbar à mão toda vez que fica feliz. Bom, do meu ponto de vista é praticamente automático, mesmo... Aliás, já começou com carimbo demais. Assim os pontos enchem rapidinho e... não, melhor não pensar mais nisso. Não vou conseguir olhar a Manami na cara.

**PT compactado (E4) = revisado (sem mudança na ISO v2):**
> Pelo visto, a própria Manami se dá ao trabalho de carimbar este cartão à mão toda vez que fica feliz. Bom, do meu ponto de vista é praticamente automático, mesmo... Aliás, já começou com carimbo demais. Assim os pontos enchem rapidinho e... não, melhor não pensar mais nisso. Não vou conseguir olhar a Manami na cara.

**Notas**
- A versão compactada só reordena a 1ª frase do vigente ("os carimbos deste cartão a própria Manami se dá ao trabalho de carimbar" → "a própria Manami se dá ao trabalho de carimbar este cartão"). Isso tira a repetição "carimbos… carimbar".
- Nenhuma informação foi perdida:
  - わざわざ = "se dá ao trabalho";
  - 確かに = "mesmo";
  - 押しすぎだろ = "carimbo demais";
  - 直視できなくなっちまう = "não vou conseguir olhar… na cara".
- O EN perde わざわざ.
- O benefactivo くれる ("pra mim") não aparece no vigente nem aqui. Testei acrescentá-lo, mas só cabia separando "se dá / ao trabalho" ou com quebras ruins.

**Quebras:** Pelo visto, a própria Manami se dá / ao trabalho de carimbar este cartão / à mão toda vez que fica feliz. Bom, / do meu ponto de vista é praticamente / automático, mesmo... Aliás, já começou com carimbo demais. / Assim os pontos enchem rapidinho e... não, melhor não pensar / mais nisso. Não vou conseguir olhar a Manami na cara.

## 3. ISOs de teste v2 (só estas 4 strings mudam em relação à v1)

| Disco | ISO | md5 | Mudança em relação à v1 |
|---|---|---|---|
| D1 | `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v2.iso` | b676d4c6… | envpsp: só a 2533 (sha256 1fb93694…); EBOOT igual à v1 (47b3286a…) |
| D2 | `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez_v2.iso` | 0c2d0a56… | envpsp: só 2610, 2611 e 2614 (sha256 33b18ef3…) |

**Conferências**
- Os `envpsp_D*_T8.tsv` diferem da versão aprovada visualmente só nessas 4 linhas. A `DIAGRAMACAO_DICAS_D1_D2.tsv` difere só nessas 4 páginas.
- As outras 161 páginas, incluindo a 2700, estão byte a byte iguais.
- No jogo, as 37 páginas recapturadas do D2 (No. 08–34) que não mudaram são idênticas às da v1. Só as 3 páginas novas do D2 diferem.
- As ISOs v1 continuam em `build/iso_teste/` para comparação.
- Backup da versão anterior: `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T8_CINCO_PAGINAS_17DEZ_ANTES/`.

## 4. Capturas reais e medidas

**Folhas** `CONFERENCIA_D<d>_<pág>.png` (PNG sem perda):
- linha 1, software 1× (1:1): ANTES (vigente) | COMPACTADA E4 (ISO v1) | REVISADA (ISO v2);
- linha 2: REVISADA em **OpenGL 2×**, o quadro do vídeo inteiro (960×544).

**Sessões** (em `testes/visuais/T8_17dez/`)

| Sessão | Conteúdo |
|---|---|
| s18 | D1 v2, sw 1× |
| s19 | D2 v2, sw 1×, entradas 08–34 |
| s20 | D1 v2, OpenGL 2×, vídeo |
| s21 | D2 v2, OpenGL 2×, vídeo |

Os vídeos ficam em `build/ppsspp/config/ppsspp/PSP/VIDEO/NPJH50568_2026-12-17_13-38-59.avi` e `NPJH50569_2026-12-17_13-43-52.avi`. Os quadros foram escolhidos por `AG/scripts/t8_quadros_gl2x_17dez.py`, com uma diferença média de 5,8–6,2 por canal em relação à captura sw 1× ampliada ×2 (só aliasing e escala) → `gl2x_D1/`, `gl2x_D2/`.

**Medidas sw 1×** (`MEDIDAS_V2.tsv`, `AG/scripts/t8_medir_cinco_17dez.py`): mesma máscara e mesmos critérios das 165 páginas, com a captura SEM TEXTO da s16/s15.

| Página | Tinta na figura | Faixas no rodapé | x máx. ao lado da figura | Última tinta | y 244–253 vs ANTES | Faixas |
|---|---|---|---|---|---|---|
| D1 No05 p1 | 0 | 0 | 290 | y 237 | 0 px | 8 (título + 7) |
| D2 No08 p1 | 0 | 0 | 287 | y 237 | 0 px | 8 |
| D2 No08 p2 | 0 | 0 | 284 | y 237 | 0 px | 8 |
| D2 No09 p1 | 0 | 0 | 288 | y 237 | 0 px | 8 |
| D2 No34 p2 | 0 | 0 | 279 | y 237 | 0 px | 8 |

**OpenGL 2×:** o mesmo desenho, sem letra na figura nem no rodapé, conferido nos quadros.

**Integridade**
- A configuração isolada foi trocada para OpenGL 2× só nas s20/s21 e restaurada (sha256 699fcc5b… conferido: SoftwareRenderer True, 1×).
- O cartão está igual a `T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`.
- Nenhum PPSSPP ficou aberto.
