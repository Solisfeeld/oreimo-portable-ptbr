# L3, bloco 14, parte 1: Cenários das irmãs da Kuroneko (`_IYAM_0000A` a `_IYAM_0005A`) — 24/12/2026

**Estado: 25 unidades (L3-1043 a L3-1067) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (item `L3_B14_P1`, `--sem-obj`; 0 recusadas): as 23 propostas da leitura, sem ajuste, e 2 acréscimos de consistência. OBJ em memória pendente na etapa local.** Partes 2 e 3 do bloco 14 a ler.

* Cobertura: 306 falas L3 (MAPA_L3) + 6 títulos = 312 registros. Cenas: 0000A 77, 0001A 22, 0002A 75, 0003T 40, 0004A 15, 0005A 77. O `COBERTURA_L3_BLOCO14_P1.tsv` tem 325 linhas: os 312 registros e mais 13 T-5 excluídas. Bate com o pedido.
* **Alcance real da leitura:** das 306 falas, 43 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 263 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. Das 13 T-5, 5 também estão no `revisao_humana/` e não foram exibidas; as outras 8 apareceram na extração só como contexto, sem reavaliação.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 0, mas os arquivos `traducao/disco2/revisao_humana/` destas cenas listam 49 unidades (0 + 0 + 1 + 18 + 9 + 21): 1 título (`_IYAM_0004A`@1), 5 T-5 (`_IYAM_0002A`@93; `_IYAM_0004A`@23; `_IYAM_0005A`@172, @199, @219) e 43 falas L3. Nenhuma recebeu proposta.
* T-5, intocadas (13): `_IYAM_0000A` @92; `_IYAM_0002A` @27, @85, @93, @97, @112; `_IYAM_0004A` @18, @23, @33; `_IYAM_0005A` @67, @172, @199, @219.
* Separadas por critério desta leitura, sem proposta (9), falas vizinhas do `revisao_humana/` ou do mesmo trecho pessoal entre a Kuroneko e o Kyousuke: `_IYAM_0002A` @94; `_IYAM_0003T` @67, @91; `_IYAM_0005A` @92, @203, @260, @261, @269, @274.
* Propostas da leitura: 23 (0 graves, 10 médias, 13 leves): 0000A 6, 0001A 3, 0002A 8, 0003T 1, 0004A 1, 0005A 4. `ST: rev1` preservado.
* Pontuação: reticências, travessões, aspas e sinal final comparados por script; nenhuma proposta muda a pontuação do L5.
* Títulos: os 6 são iguais no `envpsp.tsv` (`_IYAM_0000A` 6057; `_IYAM_0001A` 6061; `_IYAM_0002A` 6065; `_IYAM_0003T` 6069; `_IYAM_0004A` 6073; `_IYAM_0005A` 6077). O de `_IYAM_0004A` está no `revisao_humana/` e foi só comparado por script.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 2 linhas, até 480 u; maior: 473). O medidor reproduziu 33 dos 33 valores registrados na parte 3 do bloco 13.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

Nenhum item novo.

## Pontos decididos na aprovação

* **L3-1043 a L3-1065:** as 23 aprovadas integralmente, como propostas.
* **L3-1044, L3-1053, L3-1054 e L3-1061 (risadas):** aprovadas juntas, conforme o JP (`GLOSSARIO.md` §1b). `_KIFK_0014A`@49, o mesmo ククク da L3-1044, entrou como L3-1067.
* **L3-1049 e L3-1050:** aprovadas; a mesma correção foi para `_CKUR_0008A`@156, como L3-1066.
* **L3-1056 ("máquina"):** aprovada. O JP corta a frase antes do substantivo; "máquina" vem do contexto (`@91`, 他の機械) e do EN ("That thing").
* **L3-1064 ("O-oi."):** aprovada.
* **Separadas para revisão humana (9) e as 49 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B14`.

## Lidos e mantidos de propósito

* `_IYAM_0000A`@154: "tingido de negro" para 黒く染まった, no tom teatral.
* `_IYAM_0000A`@285 e @292: "costuma ir" para 行きそう; o EN diz "may have gone to", mas o sentido na busca é o mesmo.
* `_IYAM_0001A`@65: "não devia saber" mantém o はずなのだが.
* `_IYAM_0002A`@123 e `_IYAM_0005A`@129: "virou rebelde" para グレる, igual nas duas cenas.
* `_IYAM_0002A`@170 e @172: "oitava série" para 中二, conforme a `NT:` da cena.
* `_IYAM_0005A`@135 e @138: "tanto faz" e "Tanto faz nada" são pergunta e réplica; a L3-1063 mantém a ligação.
* `_IYAM_0005A`@228: "um gamer" fica genérico; o JP não dá o gênero.

## Fora do escopo, só registrado

* ククク da Kuroneko também estava como "Hehehe" em `_KIFK_0014A`@49 (corrigida aqui, L3-1067) e está em `_IYAM_0008E`@108 (de parte ainda não lida).

## Propostas

### `_IYAM_0000A`

**L3-1043** · LEVE · `_IYAM_0000A`@57 · narração (Kyousuke)

- JP: 俺にできることなら、なんだってしてやりたい。
- EN: If it's something I can do, I would do anything for them.
- Atual: Se for algo que eu possa fazer, quero fazer qualquer coisa.
- Proposta: **Se estiver ao meu alcance, quero fazer qualquer coisa por elas.**
- Layout: 1>1 cx; 2 lin; 473 | Se estiver ao meu alcance, quero fazer qualquer coisa / por elas.
- Motivo: O PT vigente repete "fazer" na mesma frase e perde o してやりたい, que diz para quem ele quer fazer (EN "for them").

**L3-1044** · MÉDIA · `_IYAM_0000A`@147 · 黒猫

- JP: …………ククク……ああ憎い……憎い……憎いわ
- EN: Kuroneko「...Kukuku... Detestable, how detestable, it is so detestable.」
- Atual: ............Hehehe... ah, que ódio...＿que ódio... que ódio.
- Proposta: **............Kukuku... ah, que ódio...＿que ódio... que ódio.**
- Layout: 1>1 cx; 2 lin; 291 | ............Kukuku... ah, que ódio... / que ódio... que ódio.
- Motivo: ククク é a risada teatral da Kuroneko, "Kukuku": é a forma usada em 7 das 8 falas dela com essa risada no Disco 1. "Hehehe" apaga a marca dela. A quebra ＿ e a pontuação ficam.

**L3-1045** · LEVE · `_IYAM_0000A`@213 · 京介

- JP: おう
- EN: Kyousuke「Yeah.」
- ES: 「Sí.」
- Atual: Tá.
- Proposta: **De nada.**
- Layout: 1>1 cx; 1 lin; 96
- Motivo: Responde ao "Muito obrigada" da Tamaki (@212). "Tá." em PT aceita um pedido, não um agradecimento. Mesma troca de falas em `_IYAM_0005A`@86, já traduzida por "De nada.".

**L3-1046** · MÉDIA · `_IYAM_0000A`@280 · 京介

- JP: おう
- EN: Kyousuke「Yeah.」
- ES: 「Sí.」
- Atual: Tá.
- Proposta: **Sério.**
- Layout: 1>1 cx; 1 lin; 68
- Motivo: おう confirma o "Sério?" da Hinata (@279). "Tá." não responde à pergunta.

**L3-1047** · LEVE · `_IYAM_0000A`@284 · narração (Kyousuke)

- JP: 本人と会って話さないことには、始まらない。
- EN: Looks like we won't get anywhere unless I meet up and talk to her personally.
- Atual: Sem encontrar e falar com ela, não dá pra começar.
- Proposta: **Sem encontrar e falar com ela, a gente não sai do lugar.**
- Layout: 1>1 cx; 2 lin; 268 | Sem encontrar e falar com ela, / a gente não sai do lugar.
- Motivo: 話さないことには、始まらない = sem isso nada se resolve (EN "we won't get anywhere"). "Não dá pra começar" é decalque e não diz o que começaria.

**L3-1048** · LEVE · `_IYAM_0000A`@285 · 京介

- JP: とりあえず、あいつの行きそうなところ、探してみるよ
- EN: Kyousuke「For starters, I'll try searching the places she may have gone to.」
- Atual: Por enquanto, vou procurar nos lugares aonde ela costuma ir.
- Proposta: **Pra começar, vou procurar nos lugares aonde ela costuma ir.**
- Layout: 1>1 cx; 2 lin; 451 | Pra começar, vou procurar nos lugares aonde ela / costuma ir.
- Motivo: とりあえず abre o que ele vai fazer (EN "For starters"). "Por enquanto" soa provisório. Mesmo critério de L3-319, aprovada.

### `_IYAM_0001A`

**L3-1049** · LEVE · `_IYAM_0001A`@63 · narração (Kyousuke)

- JP: シスカリの世界大会ねえ。
- EN: The Siscaly World Tournament, huh?
- ES: El Torneo Mundial de Siscaly, eh?
- Atual: Mundial de Siscaly, é.
- Proposta: **Mundial de Siscaly, hein.**
- Layout: 1>1 cx; 1 lin; 218
- Motivo: ねえ retoma, pensativo, o que a Sena disse. "..., é." fica truncado em PT. Mesmo critério de L3-586, aprovada.

**L3-1050** · LEVE · `_IYAM_0001A`@64 · narração (Kyousuke)

- JP: 以前、黒猫が出場して負けたというアレか。
- EN: The one Kuroneko participated in and lost?
- ES: El que Kuroneko participó y perdió?
- Atual: Aquele em que a Kuroneko participou e perdeu, antes.
- Proposta: **Aquele de que a Kuroneko participou uma vez e perdeu.**
- Layout: 1>1 cx; 2 lin; 410 | Aquele de que a Kuroneko participou uma vez / e perdeu.
- Motivo: Erro de regência (participar de), e o "antes" fica solto no fim da frase. "Uma vez" traz o 以前.

**L3-1051** · MÉDIA · `_IYAM_0001A`@84 · 瀬菜

- JP: 『あなたは我が部の重要な戦力なんですからね』って
- EN: Sena「And let her know, "You're an important asset to our club".」
- Atual: "Você é uma força importante do nosso clube", sabe.
- Proposta: **"Você é uma força importante do nosso clube", fala assim.**
- Layout: 1>1 cx; 2 lin; 436 | "Você é uma força importante do nosso clube", / fala assim.
- Motivo: O って final faz parte do recado que ele deve dar (EN "And let her know"). O "sabe" vigente não diz isso, e a citação parece dirigida ao próprio Kyousuke. "Fala" retoma a @82 ("fala pra ela aparecer").

### `_IYAM_0002A`

**L3-1052** · LEVE · `_IYAM_0002A`@28 · オタク２

- JP: むちゃくちゃ強いなあの《女：ひと》！　しかも美人だし……
- EN: Otaku 2「She's ridiculously strong! And a beauty too...」
- ES: 「Es increíblemente fuerte! Y también es hermosa...」
- Atual: Que forte é aquela moça! E ainda é bonita...
- Proposta: **Aquela moça é forte demais! E ainda é bonita...**
- Layout: 1>1 cx; 1 lin; 435
- Motivo: "Que forte é aquela moça!" não é ordem natural em PT, e むちゃくちゃ (EN "ridiculously") se perdeu.

**L3-1053** · MÉDIA · `_IYAM_0002A`@87 · 黒猫

- JP: ……ふっふ……直感よ。闇の波動を感じ取っているの
- EN: Kuroneko「...Fufu... It's intuition. I am sensing the waves of darkness.」
- Atual: ......Hmph... é intuição. Estou captando a onda das trevas.
- Proposta: **......Fufu... é intuição. Estou captando a onda das trevas.**
- Layout: 1>1 cx; 2 lin; 409 | ......Fufu... é intuição. Estou captando a onda / das trevas.
- Motivo: ふっふ é riso de satisfação (EN "Fufu"). "Hmph" é a forma do projeto para ふん e っふ, de desdém, e aqui ela responde a um elogio. O `GLOSSARIO.md` (§1b) manda seguir o JP nas risadas.

**L3-1054** · LEVE · `_IYAM_0002A`@95 · フェイト

- JP: クフフフ……じゅるっ！　この娘を上手く使えば、ボロもうけ確定じゃない！　勝った！　俺妹完！！
- EN: Fate「Kufufufu... *slurp*! If I can use this girl's skills, I'll definitely be riding the gravy train! Victory! The ending of Oreimo!」
- Atual: Hehehehe... slurp! Usando bem essa menina, o lucro é garantido! Ganhei! OreImo — FIM!
- Proposta: **Kufufufu... slurp! Usando bem essa menina, o lucro é garantido! Ganhei! OreImo — FIM!**
- Layout: 1>1 cx; 2 lin; 468 | Kufufufu... slurp! Usando bem essa menina, o lucro / é garantido! Ganhei! OreImo — FIM!
- Motivo: Risada conforme o JP (`GLOSSARIO.md` §1b). クフフフ é riso maldoso abafado; o projeto usa "Kufufu..." para くふふ em `_BKIR_0029A`@300. O resto fica.

**L3-1055** · LEVE · `_IYAM_0002A`@98 · フェイト

- JP: あ、あら、誰かと思えば京介くんじゃない。どうしたの？
- EN: Fate「O-Oh, I thought it was some random person but it's just Kyousuke-kun. What's up?」
- Atual: A-ora, quem diria, o Kyousuke-kun. O que houve?
- Proposta: **O-ora, quem diria, o Kyousuke-kun. O que houve?**
- Layout: 1>1 cx; 1 lin; 464
- Motivo: Gaguejo inválido: a sílaba repetida tem de ser a de "ora". "O-ora" já é usado em `AKYO_0000A`@139.

**L3-1056** · MÉDIA · `_IYAM_0002A`@106 · フェイト

- JP: 彼女ならきっと攻略できるわ！　何人ものギャンブラーを破滅させたあの――
- EN: Fate「If it's her, she can easily conquer it! That thing which ruined so many gamblers, that-」
- Atual: Ela, com certeza, consegue vencer! Aquela que arruinou tantos apostadores—
- Proposta: **Ela, com certeza, consegue vencer! Aquela máquina que arruinou tantos apostadores—**
- Layout: 1>1 cx; 2 lin; 472 | Ela, com certeza, consegue vencer! Aquela máquina / que arruinou tantos apostadores—
- Motivo: Erro de referente: "Aquela que arruinou tantos apostadores" se lê como a própria Kuroneko. あの fala da máquina que a Fate quer vencer (EN "That thing which ruined so many gamblers"). O corte final fica.

**L3-1057** · LEVE · `_IYAM_0002A`@122 · narração (Kyousuke)

- JP: いかん。
- EN: Not good.
- ES: Esto no es bueno.
- Atual: Não dá.
- Proposta: **Isso não é bom.**
- Layout: 1>1 cx; 1 lin; 143
- Motivo: いかん é alarme com o estado dela (EN "Not good"). "Não dá." em PT é recusa ou impossibilidade.

**L3-1058** · LEVE · `_IYAM_0002A`@166 · フェイト

- JP: 人間風情は、さっさと家に帰りなさいよ！
- EN: Fate「Humans like you should just go back home!」
- ES: 「Humanos como tú deberían simplemente irse a casa!」
- Atual: Um mero humano como você, vá logo pra casa!
- Proposta: **Mero humano, vá logo pra casa!**
- Layout: 1>1 cx; 1 lin; 305
- Motivo: "Um mero humano como você, vá logo" tem sujeito sem verbo. "Mero humano" é a forma do `GLOSSARIO.md` para 人間風情 e funciona como vocativo.

**L3-1059** · MÉDIA · `_IYAM_0002A`@171 · narração (Kyousuke)

- JP: “闇猫”のオーラ恐るべし。
- EN: This aura of "Yamineko" is terrifying.
- ES: Esta aura de "Yamineko" es aterradora.
- Atual: Que aura terrível a do "Yamineko".
- Proposta: **Que aura terrível a da "Yamineko".**
- Layout: 1>1 cx; 1 lin; 302
- Motivo: Erro de gênero: "Yamineko" é a Kuroneko, sempre no feminino no projeto ("a Kuroneko", "A gata que desceu às trevas").

### `_IYAM_0003T`

**L3-1060** · LEVE · `_IYAM_0003T`@50 · 黒猫

- JP: あなたと話すことなど何もないわ
- EN: Kuroneko「I have nothing to say to you.」
- ES: 「No tengo nada que decirte.」
- Atual: Não tenho nada pra conversar com você.
- Proposta: **Não tenho nada para conversar com você.**
- Layout: 1>1 cx; 1 lin; 393
- Motivo: Kuroneko fala em registro formal: "para" em vez de "pra". Mesmo critério de L3-1015, aprovada.

### `_IYAM_0004A`

**L3-1061** · MÉDIA · `_IYAM_0004A`@19 · 黒猫

- JP: フフフ……闇の眷属フェイトよ。……いまの私はもはや “闇猫”ではない
- EN: Kuroneko「Fufufu... Oh Fate, Denizen of Darkness... At present, I'm no longer "Yamineko."」
- Atual: Hehehe... Fate, serva das trevas. ......Agora eu já não sou "Yamineko".
- Proposta: **Fufufu... Fate, serva das trevas. ......Agora eu já não sou "Yamineko".**
- Layout: 1>1 cx; 2 lin; 406 | Fufufu... Fate, serva das trevas. ......Agora eu / já não sou "Yamineko".
- Motivo: フフフ é "Fufufu" (`GLOSSARIO.md` §1b; EN "Fufufu"). As outras falas da Kuroneko com essa risada usam "fufu"; só esta usa "Hehehe".

### `_IYAM_0005A`

**L3-1062** · LEVE · `_IYAM_0005A`@102 · narração (Kyousuke)

- JP: ……よかった。どうやら完全にいつもどおりの黒猫だ。
- EN: ...This is great. Looks like she has completely returned to the usual Kuroneko.
- Atual: ......Que bom. Pelo jeito, é a Kuroneko de sempre, totalmente.
- Proposta: **......Que bom. Pelo jeito, voltou a ser totalmente a Kuroneko de sempre.**
- Layout: 1>1 cx; 2 lin; 425 | ......Que bom. Pelo jeito, voltou a ser totalmente / a Kuroneko de sempre.
- Motivo: "É a Kuroneko de sempre, totalmente" deixa o advérbio solto no fim. EN: "has completely returned to the usual Kuroneko".

**L3-1063** · MÉDIA · `_IYAM_0005A`@138 · 日向

- JP: よくないってば。また心が闇に蝕まれたらどーすんの
- EN: Hinata「That's no good! What if your heart gets corrupted by darkness again?」
- Atual: Tanto faz nada. E se o coração dela for corroído pelas trevas de novo?
- Proposta: **Tanto faz nada. E se o seu coração for corroído pelas trevas de novo?**
- Layout: 1>1 cx; 2 lin; 437 | Tanto faz nada. E se o seu coração for corroído / pelas trevas de novo?
- Motivo: A Hinata rebate a própria Kuroneko: よくないってば responde ao いいじゃない da @135 (EN "your heart"). "O coração dela" fala da irmã como se ela não estivesse na conversa.

**L3-1064** · MÉDIA · `_IYAM_0005A`@216 · 京介

- JP: お、おう
- EN: Kyousuke「Y-Yeah?」
- ES: 「S-Sí?」
- Atual: C-certo.
- Proposta: **O-oi.**
- Layout: 1>1 cx; 1 lin; 63
- Motivo: Responde ao chamado "Senpai." (@215; EN "Y-Yeah?"). "C-certo." concorda com um pedido que ela ainda não fez. O gaguejo fica.

**L3-1065** · MÉDIA · `_IYAM_0005A`@228 · 黒猫

- JP: あなたは知っている？　いま、とても強いゲーマーが、この街に来ているという噂……
- EN: Kuroneko「Have you heard? There is a rumor that an extremely skilled gamer has shown up around here...」
- Atual: você sabe? O boato de que um gamer muito forte está vindo a esta cidade...
- Proposta: **você sabe? O boato de que um gamer muito forte apareceu nesta cidade...**
- Layout: 1>1 cx; 2 lin; 464 | você sabe? O boato de que um gamer muito forte / apareceu nesta cidade...
- Motivo: 来ている = já está aqui (EN "has shown up around here"). "Está vindo" diz que ele ainda não chegou e contradiz a @61 de `_IYAM_0001A`, em que ele já anda pela região.

## Acréscimos de consistência (aprovados e aplicados junto)

Falas de cenas do L3 já lidas, fora das T-5, das reservadas e do `revisao_humana/`. O `COBERTURA_L3_BLOCO14_P1.tsv` registra a leitura e não mudou.

**L3-1066** · LEVE · `_CKUR_0008A`@156 · narração (Kyousuke)

- JP: シスカリの世界大会ねえ。＿前に、黒猫が出場して負けちまったアレか。
- EN: The Siscaly World Tournament. The one Kuroneko participated in and lost.
- Atual: Mundial de Siscaly, é.＿Aquele em que a Kuroneko participou e perdeu.
- Proposta: **Mundial de Siscaly, hein.＿Aquele de que a Kuroneko participou uma vez e perdeu.**
- Layout: 1>1 cx; 3 lin; 410 | Mundial de Siscaly, hein. / Aquele de que a Kuroneko participou uma vez / e perdeu.
- Motivo: Consistência com a L3-1049 e a L3-1050: a mesma narração, aqui numa só fala. "Hein" traz o ねえ pensativo; "participar de" corrige a regência, e "uma vez" traz o 前に. A quebra ＿ fica.

**L3-1067** · MÉDIA · `_KIFK_0014A`@49 · 黒猫

- JP: ……ククク
- EN: Kuroneko「...Ku ku ku.」
- ES: 「...Ku ku ku.」
- Atual: ......Hehehe.
- Proposta: **......Kukuku.**
- Layout: 1>1 cx; 1 lin; 118
- Motivo: Consistência com a L3-1044: ククク é a risada teatral da Kuroneko, "Kukuku" (EN e ES "Ku ku ku"); risada conforme o JP (`GLOSSARIO.md` §1b). A pontuação fica.
