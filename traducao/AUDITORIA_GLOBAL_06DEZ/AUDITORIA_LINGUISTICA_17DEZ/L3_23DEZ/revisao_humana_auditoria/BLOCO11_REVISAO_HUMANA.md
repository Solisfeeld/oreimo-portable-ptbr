# Auditoria `revisao_humana/` — Bloco 11 (Sena)

- **Item de aplicação:** `RH_B11` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 13 cenas do Bloco 11 no `MAPA_L3.tsv` (`_GSEN_0017T` a `_GSEN_0029E`)
- **Falas auditadas:** **227** (1 título(s) `@1` ignorado(s) por regra).
- **Resultado:** **22 corrigidas**, **205 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 6 (196 restantes).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Exceção R1 de `_GSEN_0022A`@52 mantida intocada (reduz 2 caixas para 1; reservada à etapa local) e exceções V2 legítimas de `_GSEN_0022A`@56 e `_GSEN_0028A`@288 preservadas.
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B11_22DEZ/` — 10 cena(s): `_GSEN_0017T`, `_GSEN_0018A`, `_GSEN_0019A`, `_GSEN_0020T`, `_GSEN_0021G`, `_GSEN_0022A`, `_GSEN_0023A`, `_GSEN_0024A`, `_GSEN_0025A`, `_GSEN_0028A`).

## Correções aplicadas (22)

### RH-B11-01 · MÉDIA · `_GSEN_0017T`@85 · narração
- **JP:** 聞き分けのいい態度につられ、俺の手はつい瀬菜の頭をぽんぽんと撫でていた。
- **EN:** Being lured in by her obedient attitude, I reflexively＿started petting Sena's head.
- **Antes:** Levado pela atitude obediente dela, a minha mão acabou dando uns tapinhas na cabeça da Sena.
- **Depois:** Levado pela atitude obediente dela, acabei dando uns tapinhas de leve na cabeça da Sena.
- **Layout:** 1 cx; [2] lin; 442 u
- **Motivo:** Corrige concordância masculina/feminina ("Levado..., a minha mão..."; sinalizado na conferência).

### RH-B11-02 · LEVE · `_GSEN_0018A`@16 · 京介
- **JP:** ｛75：おまえが欲しがってた例のギャルゲーのイラスト集、今度貸してやるよ｝
- **EN:** Kyousuke「｛75：You know that Galge art book you wanted? I'll bring it over one day.＿｝」
- **Antes:** Aquele livro de ilustrações de galge que você queria, eu te empresto qualquer dia
- **Depois:** Aquele livro de ilustrações de galge que você queria, eu te empresto qualquer dia.
- **Layout:** 1 cx; [2] lin; 421 u
- **Motivo:** Adiciona ponto final ausente em frase declarativa completa.

### RH-B11-03 · LEVE · `_GSEN_0018A`@223 · narração
- **JP:** また差し入れ持ってきて、居残りを手伝うことにしようと、俺は心に決めた。＿ここにいつも……瀬菜がいるっていうんならな。
- **EN:** I decided, I'll drop by with another bunch of＿"supplies" next time. That is of course, if Sena is＿here.
- **Antes:** Resolvi que ia trazer mais lanches e ajudar a ficar até tarde. Se a Sena estivesse sempre aqui...
- **Depois:** Resolvi que ia trazer mais lanches e ajudar a ficar até tarde. Desde que a Sena esteja sempre aqui...
- **Layout:** 1 cx; [2] lin; 435 u
- **Motivo:** Corrige modo verbal de いるっていうんならな (condição possível, não contrafactual "estivesse"; sinalizado na conferência).

### RH-B11-04 · LEVE · `_GSEN_0019A`@216 · narração
- **JP:** それは……瀬菜の態度に、ある種の決意を感じたからだ。
- **EN:** That's because... I could feel a sense of＿determination coming from Sena's behavior.
- **Antes:** Porque... senti na atitude da Sena um certo tipo de decisão.
- **Depois:** Porque... senti na atitude da Sena uma certa determinação.
- **Layout:** 1 cx; [2] lin; 297 u
- **Motivo:** Remove decalque de ある種の決意 ("um certo tipo de decisão"; EN "a sense of determination"; sinalizado na conferência).

### RH-B11-05 · MÉDIA · `_GSEN_0020T`@132 · 瀬菜
- **JP:** じゃあ……今度は……遊園地とか、どうですか？
- **EN:** Sena「Then... next time... how about, an amusement park or＿something?」
- **Antes:** Então... desta vez... que tal um parque＿de diversões?
- **Depois:** Então... da próxima vez... que tal um parque de diversões?
- **Layout:** 1 cx; [2] lin; 408 u
- **Motivo:** Corrige 今度は = "da próxima vez" (EN "next time"; antes "desta vez"; sinalizado na conferência).

### RH-B11-06 · LEVE · `_GSEN_0020T`@134 · narração
- **JP:** お、おまえ……それって……。＿すっかりデートじゃん。
- **EN:** Y-You... That means... That has to be a date.
- **ES:** T-Tú... Eso significa... Eso tiene que ser una cita.
- **Antes:** V-você... isso aí... É um encontro, de vez.
- **Depois:** V-você... isso aí... É um encontro mesmo.
- **Layout:** 1 cx; [1] lin; 364 u
- **Motivo:** Remove decalque de すっかりデートじゃん ("É um encontro, de vez."; sinalizado na conferência).

### RH-B11-07 · LEVE · `_GSEN_0021G`@41 · narração
- **JP:** こいつの胸も、すげえドキドキ言ってる……。＿いや、これって俺のドキドキかな。＿ダメだ、よくわかんねえや……。
- **EN:** Her chest is beating hard too... Or wait, isn't that＿coming from mine? Crap, I don't know what's going＿on now...
- **Antes:** O coração dela também tá disparado...... Ou será que é o meu? Não dá, não sei dizer......
- **Depois:** O coração dela também tá disparado... Ou será que é o meu? Não dá, não sei dizer...
- **Layout:** 1 cx; [2] lin; 474 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva G2 resolvida).

### RH-B11-08 · MÉDIA · `_GSEN_0022A`@28 · narração
- **JP:** いや断られたら泣いちゃうけども！　お兄ちゃんに言いつけて、その場で裸にひんむいてもらうけど！　キャーそれも捨てがたい！
- **EN:** No wait, if he did, I might've cried! I might tell＿Onii-chan, and he'll use that opportunity to strip him＿bare! Kya~ that option is hard to throw out!
- **Antes:** Não, espera, se ele recusasse eu ia acabar chorando! Mas aí eu contaria pro maninho e pediria pra ele tirar toda a roupa dele ali mesmo! Kyaaa, essa opção também é tentadora!
- **Depois:** Não, espera, se ele recusasse eu ia acabar chorando! Mas aí eu contaria pro meu irmão e pediria pra ele tirar toda a roupa dele ali mesmo! Kyaaa, essa opção também é tentadora!
- **Layout:** 2 cx; [1, 3] lin; 470 u
- **Motivo:** Alinha ao GLOSSARIO.md e norma dos Blocos 10–11: Sena refere-se a Kouhei em 3ª pessoa como "meu irmão" (nunca "maninho", usado só pelo Kouhei sobre si mesmo).

### RH-B11-09 · MÉDIA · `_GSEN_0023A`@58 · narração
- **JP:** 周囲の視線を気にせずに甘えてくる辺り、気を許してくれているのかもな。
- **EN:** Ignoring our surroundings and acting like a spoiled＿kid, she seems more relaxed around me.
- **Antes:** Ela se joga em cima sem ligar para os olhares em volta; deve estar à vontade comigo.
- **Depois:** Ela fica toda manhosa sem ligar pros olhares em volta; deve estar à vontade comigo.
- **Layout:** 1 cx; [2] lin; 397 u
- **Motivo:** Corrige 甘えてくる = fazer manha (EN "acting like a spoiled kid"); "se joga em cima" inseria contato físico ausente no JP (sinalizado na conferência).

### RH-B11-10 · LEVE · `_GSEN_0023A`@167 · narração
- **JP:** お……俺のことだよな、それ。
- **EN:** Th-That's me, right?
- **ES:** E-Ese soy yo, verdad?
- **Antes:** E... isso é de mim, né.
- **Depois:** E-é... de mim que ela tá falando, né.
- **Layout:** 1 cx; [1] lin; 318 u
- **Motivo:** Recupera gaguejo de お……俺のこと e elimina truncamento de "E... isso é de mim, né." (sinalizado na conferência).

### RH-B11-11 · LEVE · `_GSEN_0024A`@27 · narração
- **JP:** ……おっぱいもまだ揉んでないしね！
- **EN:** I haven't even groped her breasts yet!
- **ES:** Ni siquiera le he tocado los pechos todavía!
- **Antes:** ...E eu ainda nem apertei os peitos dela!
- **Depois:** ......E eu ainda nem apertei os peitos dela!
- **Layout:** 1 cx; [1] lin; 368 u
- **Motivo:** Norma L5 R2 ('...' inicial -> '......'; exceção de reserva G3 resolvida).

### RH-B11-12 · LEVE · `_GSEN_0024A`@271 · 赤城
- **JP:** 高坂、おまえは妹ばっかりのエッチなゲーム、発売日の深夜に並んで買ってたことあったよな？
- **EN:** Akagi「Kousaka, I seem to recall you queueing up for a＿midnight video game release... Wasn't it a little sister＿eroge?」
- **Antes:** Kousaka, você já entrou na fila de madrugada, no dia do lançamento, pra comprar um jogo erótico só de irmãzinhas, não já?
- **Depois:** Kousaka, você já entrou na fila de madrugada, no dia do lançamento, pra comprar um jogo erótico só de irmãzinhas, não entrou?
- **Layout:** 1 cx; [3] lin; 428 u
- **Motivo:** Corrige fecho agramatical ", não já?" (sinalizado na conferência).

### RH-B11-13 · MÉDIA · `_GSEN_0025A`@66 · 赤城
- **JP:** ふん……。おまえが瀬菜ちゃんとイチャイチャしていたのを見ていた俺からすれば、そんなことをいまさら言われても大したダメージじゃないんだよ！
- **EN:** Akagi「Hmph... I already saw you and Sena-chan flirt, so＿obviously saying that now doesn't have as much of＿an effect!」
- **Antes:** Hmph... Pra mim, que vi você de chamego com a Sena-chan, ouvir isso agora não dá dano grande coisa!
- **Depois:** Hmph... Pra mim, que vi você de chamego com a Sena-chan, ouvir isso agora não chega a ser grande dano!
- **Layout:** 1 cx; [3] lin; 468 u
- **Motivo:** Corrige construção truncada "não dá dano grande coisa" para 大したダメージじゃない (sinalizado na conferência).

### RH-B11-14 · LEVE · `_GSEN_0025A`@81 · 京介
- **JP:** くっ……まさか、あのカウントダウン中の心の声が、外に漏れていたとは……っ
- **EN:** Kyousuke「Urgh... I never thought that countdown was leaking＿out of my head...」
- **Antes:** Droga...... Quem diria que meus pensamentos durante aquela contagem estavam saindo em voz alta......
- **Depois:** Droga... Quem diria que meus pensamentos durante aquela contagem estavam saindo em voz alta...
- **Layout:** 1 cx; [3] lin; 408 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva G2 resolvida).

### RH-B11-15 · LEVE · `_GSEN_0025A`@198 · 赤城
- **JP:** お、おまえ……やっぱり瀬菜ちゃんをそんな汚れた目で見ていたんだな！！
- **EN:** Akagi「Y-You little... I knew you were looking at Sena-chan＿with those dirty eyes!」
- **Antes:** V-você...... Eu sabia que olhava pra Sena-chan com esses olhos sujos!!
- **Depois:** V-você... Eu sabia que olhava pra Sena-chan com esses olhos sujos!!
- **Layout:** 1 cx; [2] lin; 408 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de reserva G2 resolvida).

### RH-B11-16 · LEVE · `_GSEN_0025A`@201 · 瀬菜
- **JP:** よ……よりによってそのフラグ名はどうかと思いますよ、先輩……
- **EN:** Sena「C-Calling it a flag of all things I have a problem＿with, Senpai...」
- **Antes:** L-logo esse nome pra flag não me parece uma boa escolha, senpai......
- **Depois:** L-logo esse nome pra flag não me parece uma boa escolha, senpai...
- **Layout:** 1 cx; [2] lin; 470 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; exceção de reserva G2 resolvida).

### RH-B11-17 · LEVE · `_GSEN_0025A`@340 · narração
- **JP:** これはもしかして……いけるか？
- **EN:** Does this mean... I might make it?
- **ES:** Esto significa... que podría lograrlo?
- **Antes:** Será que...... agora vai?
- **Depois:** Será que... agora vai?
- **Layout:** 1 cx; [1] lin; 189 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de reserva G2 resolvida).

### RH-B11-18 · LEVE · `_GSEN_0028A`@92 · 瀬菜
- **JP:** …………あ、あの……先輩……？　さ、さっき……
- **EN:** Sena「...U-Um... Senpai...? A-A little while back...」
- **ES:** 「...U-Um... Senpai...? H-Hace un rato...」
- **Antes:** ............É, é... senpai...? A-agora há pouco...
- **Depois:** ............H-hum... senpai...? A-agora há pouco...
- **Layout:** 1 cx; [1] lin; 423 u
- **Motivo:** Corrige あ、あの traduzido como "É, é..." (critério de L3-353 e L3-475; sinalizado na conferência).

### RH-B11-19 · LEVE · `_GSEN_0028A`@97 · 京介
- **JP:** あ、ああ……。変なタイミングになっちまったけど……よ……
- **EN:** Kyousuke「Y-Yeah... that was some weird timing, huh...」
- **ES:** 「S-Sí... fue un momento raro para eso, eh...」
- **Antes:** É, é... Foi numa hora estranha, mas...
- **Depois:** A-ah, sim... Foi numa hora estranha, mas...
- **Layout:** 1 cx; [1] lin; 394 u
- **Motivo:** Corrige あ、ああ de embaraço traduzido como "É, é..." (critério de L3-353; sinalizado na conferência).

### RH-B11-20 · MÉDIA · `_GSEN_0028A`@107 · 京介
- **JP:** お……お、俺も好きだぜ？　瀬菜のこと……
- **EN:** Kyousuke「I-I love you too, Sena.」
- **ES:** 「Y-Yo también te amo, Sena.」
- **Antes:** E-e-eu também gosto de você, viu? Da Sena...
- **Depois:** E-e-eu também gosto de você, viu, Sena...?
- **Layout:** 1 cx; [1] lin; 401 u
- **Motivo:** Corrige salto de 2ª para 3ª pessoa ("de você... Da Sena...") falando diretamente com a Sena (sinalizado na conferência).

### RH-B11-21 · MÉDIA · `_GSEN_0028A`@133 · 京介
- **JP:** そっち！？
- **EN:** Kyousuke「That's your reason!?!」
- **ES:** 「Esa es tu razón?!」
- **Antes:** Esse lado!?
- **Depois:** É por isso!?
- **Layout:** 1 cx; [1] lin; 120 u
- **Motivo:** Corrige decalque opaco "Esse lado!?" para そっち！？ (EN "That's your reason!?!"; sinalizado na conferência).

### RH-B11-22 · LEVE · `_GSEN_0028A`@148 · 瀬菜
- **JP:** あたしなんか、先輩をデートに誘う前からずっと緊張してましたー！　だってあたし、ずっと──
- **EN:** Sena「Well, I was nervous the entire time before I asked＿you out! Because I-」
- **Antes:** Eu tô nervosa desde antes de convidar o senpai pro encontro! Porque eu, faz tempo—
- **Depois:** Eu tava nervosa desde antes de convidar o senpai pro encontro! Porque eu, faz tempo—
- **Layout:** 1 cx; [2] lin; 460 u
- **Motivo:** Corrige tempo verbal de 緊張してました (passado, não presente "tô nervosa"; sinalizado na conferência).
