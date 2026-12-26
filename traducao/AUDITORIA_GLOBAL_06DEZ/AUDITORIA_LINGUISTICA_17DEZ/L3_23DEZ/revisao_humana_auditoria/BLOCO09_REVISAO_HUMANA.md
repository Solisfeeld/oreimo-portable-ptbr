# Auditoria `revisao_humana/` — Bloco 9 (Ayase)

- **Item de aplicação:** `RH_B9` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 23 cenas do Bloco 9 no `MAPA_L3.tsv` (`_FAYA_0015A` a `_FAYA_0033E`)
- **Falas auditadas:** **502** (6 título(s) `@1` ignorado(s) por regra).
- **Resultado:** **36 corrigidas**, **466 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 25 (207 restantes).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Exceção V2 legítima de `_FAYA_0028A`@72 ('Oni— Kyousuke-san...', palavra cortada) preservada.
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B9_22DEZ/` — 13 cena(s): `_FAYA_0015A`, `_FAYA_0018A`, `_FAYA_0019A`, `_FAYA_0020E`, `_FAYA_0021B`, `_FAYA_0022A`, `_FAYA_0025T`, `_FAYA_0027A`, `_FAYA_0028A`, `_FAYA_0029A`, `_FAYA_0030A`, `_FAYA_0031E`, `_FAYA_0032A`).

## Correções aplicadas (36)

### RH-B9-01 · LEVE · `_FAYA_0015A`@157 · 京介
- **JP:** いや、なんでもない。それでなんだって？
- **EN:** Kyousuke「Ah, it's nothing. What were you saying again?」
- **ES:** 「Ah, no es nada. Qué decías?」
- **Antes:** Não, nada. E aí, o que foi?
- **Depois:** Não, nada. O que você tava dizendo?
- **Layout:** 1 cx; [1] lin; 350 u
- **Motivo:** Corrige それでなんだって？ (EN "What were you saying again?"; "E aí, o que foi?" perde o pedido para repetir; sinalizado na conferência).

### RH-B9-02 · LEVE · `_FAYA_0018A`@110 · narração
- **JP:** でもさあ、今の雰囲気でハイキックが飛んでくるか？　普通。
- **EN:** But still, a high kick with this mood? That's normal?
- **ES:** Pero aun así, una patada alta con este ambiente? Eso es＿normal?
- **Antes:** Mas, olha, num clima desses, vem um chute alto? Normalmente?
- **Depois:** Mas, olha, num clima desses, vem um chute alto? Isso é normal?
- **Layout:** 1 cx; [2] lin; 438 u
- **Motivo:** Corrige 普通。 (EN "That's normal?"; "Normalmente?" destoava do sentido; sinalizado na conferência).

### RH-B9-03 · MÉDIA · `_FAYA_0019A`@19 · narração
- **JP:** この俺を本気にさせたことを後悔させ――たら、それはそれでダメなんだけど。
- **EN:** You'll regret the day you forced me to become＿serious... or so I'd like to say, but that'll never＿happen.
- **Antes:** Vou fazer você se arrepender de ter me levado a falar sério——mas isso também não seria nada bom.
- **Depois:** Vou fazer você se arrepender de ter me feito levar isso a sério — mas isso também não seria nada bom.
- **Layout:** 1 cx; [2] lin; 473 u
- **Motivo:** Corrige 本気にさせた ("levar isso a sério", não "falar sério") e aplica norma L5 V1/V5 (exceções de reserva G2/fora do escopo resolvidas).

### RH-B9-04 · LEVE · `_FAYA_0020E`@43 · あやせ
- **JP:** 手癖の悪い泥棒猫の躾は後にしましょう。……お兄さん？
- **EN:** Ayase「I will discipline this compulsive home-wrecker later...＿Onii-san?」
- **Antes:** A educação da gata ladra de dedos leves fica pra depois. ......Onii-san?
- **Depois:** A educação da gata ladra de mão leve fica pra depois. ......Onii-san?
- **Layout:** 1 cx; [2] lin; 393 u
- **Motivo:** Corrige expressão idiomática em PT-BR: 手癖の悪い = "de mão leve" (não "de dedos leves"; sinalizado na conferência).

### RH-B9-05 · MÉDIA · `_FAYA_0021B`@87 · 加奈子
- **JP:** でもさあ？　……あいつの周りって、意外に女っ気多いよね？　大丈夫なの？　そこんトコ
- **EN:** Kanako「But you know, there's a bunch of girls swarming＿around that guy, right? You fine with that?」
- **Antes:** Mas, olha? ......Tem bastante mulher em volta dele, né? Tudo bem, isso aí?
- **Depois:** Mas, olha? ......Tem mais mulher em volta dele do que parece, né? Você fica tranquila com isso?
- **Layout:** 1 cx; [2] lin; 449 u
- **Motivo:** Recupera 意外に ("mais do que parece") e torna natural 大丈夫なの？ そこんトコ (sinalizado na conferência).

### RH-B9-06 · MÉDIA · `_FAYA_0021B`@91 · narração
- **JP:** 加奈子は、そんなわたしの心情を知ってか知らずか、我が意を得たりと語り出した。
- **EN:** I don't know if Kanako knew that I felt this way＿when she brought it up, but she seems happy to＿have guessed it.
- **Antes:** Sem saber se a Kanako percebia ou não o que eu sentia, ela começou a falar como quem acertou na mosca.
- **Depois:** Percebendo ou não o que eu sentia, a Kanako começou a falar como quem acertou na mosca.
- **Layout:** 1 cx; [2] lin; 419 u
- **Motivo:** Corrige sujeito ambíguo de "Sem saber se a Kanako percebia..., ela começou" (sinalizado na conferência).

### RH-B9-07 · LEVE · `_FAYA_0021B`@119 · narração
- **JP:** でも、それっていい方法なのかな……？　――じゃなくてっ！　そんなエッチなことっ！　絶対無理っ！！
- **EN:** But maybe that would work...? No way! Something＿that indecent! It's just impossible!!
- **Antes:** Mas será que seria uma boa solução......? ——Não, não é isso! Uma coisa tão indecente! De jeito nenhum!!
- **Depois:** Mas será que seria uma boa solução...? —Não, não é isso! Uma coisa tão indecente! De jeito nenhum!!
- **Layout:** 1 cx; [2] lin; 468 u
- **Motivo:** Norma L5 R1/V3/V5 ('......?' -> '...?' e '——Não' -> '—Não'; 3 exceções de reserva G3/fora do escopo resolvidas).

### RH-B9-08 · LEVE · `_FAYA_0021B`@122 · narração
- **JP:** 加奈子がニヤニヤと笑ってる。この子は本当に……でも、もう少しだけなら……お兄さんに許してあげても……
- **EN:** Kanako is grinning. She's just so... But, I guess I＿could let Onii-san in a little bit closer...
- **Antes:** Kanako está com um sorrisinho. Essa menina, francamente...... Mas, se fosse só um pouquinho mais...... talvez eu pudesse deixar o Onii-san......
- **Depois:** Kanako está com um sorrisinho. Essa menina, francamente... Mas, se fosse só um pouquinho mais... talvez eu pudesse deixar o Onii-san...
- **Layout:** 1 cx; [3] lin; 474 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva G3 resolvida).

### RH-B9-09 · MÉDIA · `_FAYA_0021B`@128 · 加奈子
- **JP:** まあ、あやせは真面目チャンだから、ムリかもしんないけどさ
- **EN:** Kanako「Well, you're so serious all the time, Ayase, so that's＿probably never happening.」
- **Antes:** Bom, a Ayase é certinha, então talvez não consiga, né?
- **Depois:** Bom, você é certinha, Ayase, então talvez não consiga, né?
- **Layout:** 1 cx; [2] lin; 384 u
- **Motivo:** Kanako fala diretamente com a Ayase (2ª pessoa + vocativo; critério de L3-172; sinalizado na conferência).

### RH-B9-10 · LEVE · `_FAYA_0022A`@84 · narração
- **JP:** ……ってことは？＿いやでも日帰りだし、そういう意図はないのか……？＿それとも……
- **EN:** ...Wait. Since this trip is going to take all day, does＿she mean... Or maybe...
- **Antes:** ......Isso quer dizer que...? Mas vamos e voltamos no mesmo dia, então talvez não seja essa a intenção......? Ou será que......
- **Depois:** ......Isso quer dizer que...? Mas vamos e voltamos no mesmo dia, então talvez não seja essa a intenção...? Ou será que...
- **Layout:** 1 cx; [3] lin; 435 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva G3 resolvida).

### RH-B9-11 · LEVE · `_FAYA_0022A`@85 · 京介
- **JP:** いやでも、まさか……！？
- **EN:** Kyousuke「No, but she might...?!」
- **ES:** 「No, pero podría...?!」
- **Antes:** Mas não, não pode ser......!?
- **Depois:** Mas não, não pode ser...!?
- **Layout:** 1 cx; [1] lin; 251 u
- **Motivo:** Norma L5 R1 ('......!?' -> '...!?'; exceção de reserva G2 resolvida).

### RH-B9-12 · LEVE · `_FAYA_0022A`@98 · あやせ
- **JP:** お兄さん……わたし、今日はもう……おうちに帰りたくないんです……
- **EN:** Ayase「Onii-san... I don't... want to go back home tonight...」
- **ES:** 「Onii-san... No... quiero volver a casa esta noche...」
- **Antes:** Onii-san...... eu, hoje...... não quero mais voltar para casa......
- **Depois:** Onii-san... eu, hoje... não quero mais voltar para casa...
- **Layout:** 1 cx; [2] lin; 317 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva G3 resolvida).

### RH-B9-13 · LEVE · `_FAYA_0025T`@131 · 京介
- **JP:** そりゃ心強いな
- **EN:** Kyousuke「Thanks, that's reassuring.」
- **ES:** 「Gracias, eso tranquiliza.」
- **Antes:** Assim eu fico confiante.
- **Depois:** Assim eu fico mais tranquilo.
- **Layout:** 1 cx; [1] lin; 274 u
- **Motivo:** Corrige 心強い (EN "that's reassuring"; "fico confiante" soava artificial; sinalizado na conferência).

### RH-B9-14 · LEVE · `_FAYA_0027A`@67 · あやせ
- **JP:** とにかくっ、早く終わらせてくださいっ……
- **EN:** Ayase「Anyway, just hurry up...」
- **ES:** 「En fin, date prisa...」
- **Antes:** Enfim, termine logo, por favor......!
- **Depois:** Enfim, termine logo, por favor...!
- **Layout:** 1 cx; [1] lin; 305 u
- **Motivo:** Norma L5 R1 ('......!' -> '...!'; exceção de reserva G2 resolvida).

### RH-B9-15 · LEVE · `_FAYA_0027A`@69 · あやせ
- **JP:** は、はい……
- **EN:** Ayase「O-Okay...」
- **ES:** 「V-Vale...」
- **Antes:** S-sim......
- **Depois:** S-sim...
- **Layout:** 1 cx; [1] lin; 83 u
- **Motivo:** Norma L5 R1 ('......' -> '...'; exceção de reserva G2 resolvida).

### RH-B9-16 · LEVE · `_FAYA_0027A`@73 · あやせ
- **JP:** ……んっ……
- **EN:** Ayase「Nh...」
- **ES:** 「Nh...」
- **Antes:** ……Nnh……
- **Depois:** ......Nnh...
- **Layout:** 1 cx; [1] lin; 100 u
- **Motivo:** Substitui reticências tipográficas japonesas '……' (U+2026) por ASCII padrão do projeto ('......' inicial e '...' final).

### RH-B9-17 · LEVE · `_FAYA_0027A`@74 · narração
- **JP:** 同時に、あやせの口から切なげな吐息が――
- **EN:** As I moved my hands, Ayase let out a slightly＿pained sigh...
- **Antes:** Ao mesmo tempo, um suspiro angustiante escapou dos lábios de Ayase—
- **Depois:** Ao mesmo tempo, um suspiro sentido escapou dos lábios de Ayase—
- **Layout:** 1 cx; [2] lin; 421 u
- **Motivo:** Corrige 切なげな吐息 ("suspiro sentido" em vez de "suspiro angustiante", que soava como terror/aflição).

### RH-B9-18 · LEVE · `_FAYA_0027A`@76 · narração
- **JP:** ……あれ、俺はただオイルを塗ってるだけだよな？＿その割にはなんか、背徳感が……
- **EN:** Hey, I'm only rubbing oil on her back here! Ah, I＿feel like I'm being corrupted...
- **Antes:** ...Ué, eu só estou passando óleo, certo? Mas, mesmo assim, sinto como se estivesse fazendo algo proibido...
- **Depois:** ......Ué, eu só estou passando óleo, certo? Mas, mesmo assim, sinto como se estivesse fazendo algo proibido...
- **Layout:** 1 cx; [3] lin; 466 u
- **Motivo:** Norma L5 R2 ('...' inicial -> '......'; exceção de reserva G3 resolvida).

### RH-B9-19 · LEVE · `_FAYA_0028A`@27 · narração
- **JP:** お互い、来た時の緊張がウソのように自然体だった。
- **EN:** We had both long forgotten the nervousness we＿had felt when we first arrived here.
- **Antes:** O nervosismo da chegada tinha sumido como se fosse mentira; estávamos os dois à vontade.
- **Depois:** O nervosismo da chegada tinha sumido por completo; estávamos os dois à vontade.
- **Layout:** 1 cx; [2] lin; 396 u
- **Motivo:** Remove decalque de ウソのように ("como se fosse mentira"; destacado no pedido da rodada).

### RH-B9-20 · LEVE · `_FAYA_0029A`@98 · あやせ
- **JP:** ……なんだか、落ち着きませんね
- **EN:** Ayase「It doesn't seem to be calming down...」
- **ES:** 「No parece calmarse...」
- **Antes:** ......Sei lá, não consigo ficar tranquila.
- **Depois:** ......De algum modo, não consigo ficar tranquila.
- **Layout:** 1 cx; [1] lin; 444 u
- **Motivo:** Ajusta registro da Ayase: "Sei lá" para なんだか (critério de L3-74 e L3-141; sinalizado na conferência).

### RH-B9-21 · LEVE · `_FAYA_0029A`@131 · narração
- **JP:** あやせは笑いながらそう言うと――こてん、と俺の方に頭を倒した。
- **EN:** Ayase smiled as she replied... and her head fell on＿my shoulder.
- **Antes:** A Ayase disse isso sorrindo e—tomp—deitou a cabeça no meu ombro.
- **Depois:** A Ayase disse isso sorrindo e — tomp — deitou a cabeça no meu ombro.
- **Layout:** 1 cx; [2] lin; 425 u
- **Motivo:** Norma L5 V1 (travessões colados 'e—tomp—deitou' -> 'e — tomp — deitou'; exceção de reserva G2 resolvida).

### RH-B9-22 · LEVE · `_FAYA_0029A`@143 · あやせ
- **JP:** お兄さんも今、ドキドキしてるでしょう？　手を握ってるだけで、伝わってきます……
- **EN:** Ayase「Onii-san, your heart is also beating really fast, isn't it?＿I can feel it through your hand...」
- **Antes:** Onii-san, seu coração também está disparado, não está? Só de segurar sua mão, já consigo sentir......
- **Depois:** Onii-san, seu coração também está disparado, não é? Só de segurar sua mão, já consigo sentir...
- **Layout:** 1 cx; [2] lin; 458 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; 'não está?' -> 'não é?' para manter largura <= 480 u; exceção de reserva G3 resolvida).

### RH-B9-23 · LEVE · `_FAYA_0029A`@145 · narração
- **JP:** こ、これは！　……そ、そういうことなのか！？　だとしても、まだ心の準備が……
- **EN:** W-Wait! ...Does she mean... that?! My body is not＿ready...
- **Antes:** I-isso...! ......É-é disso que se trata!? Mesmo que seja, ainda não estou preparado......
- **Depois:** I-isso...! ......É-é disso que se trata!? Mesmo que seja, ainda não estou preparado...
- **Layout:** 1 cx; [2] lin; 467 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; exceção de reserva G3 resolvida).

### RH-B9-24 · LEVE · `_FAYA_0029A`@147 · あやせ
- **JP:** ね、確かめないんですか……？
- **EN:** Ayase「Hey, aren't you going to check...?」
- **ES:** 「Hey, no vas a revisar...?」
- **Antes:** Então, não vai conferir......?
- **Depois:** Então, não vai conferir...?
- **Layout:** 1 cx; [1] lin; 240 u
- **Motivo:** Norma L5 R1 ('......?' -> '...?'; exceção de reserva G3 resolvida).

### RH-B9-25 · LEVE · `_FAYA_0029A`@157 · narração
- **JP:** 覚悟を決めて、あやせの顔をのぞき込んだ俺は――
- **EN:** I made up my mind and turned to look into her＿eyes...
- **Antes:** Tomei coragem e me inclinei pra olhar o rosto de Ayase——
- **Depois:** Tomei coragem e me inclinei pra olhar o rosto de Ayase—
- **Layout:** 1 cx; [2] lin; 411 u
- **Motivo:** Norma L5 V5 ('——' sem traço longo no JP ―― -> '—'; exceção de reserva resolvida).

### RH-B9-26 · MÉDIA · `_FAYA_0030A`@80 · 京介
- **JP:** だって、それがあやせだろ？
- **EN:** Kyousuke「I mean, that's what makes you, you, Ayase.」
- **ES:** 「Digo, eso es lo que te hace tú, Ayase.」
- **Antes:** Afinal, essa é a Ayase, né?
- **Depois:** Afinal, é assim que você é, Ayase, né?
- **Layout:** 1 cx; [1] lin; 351 u
- **Motivo:** Kyousuke fala diretamente com a Ayase (2ª pessoa + vocativo; critério de L3-172; sinalizado na conferência).

### RH-B9-27 · LEVE · `_FAYA_0030A`@116 · あやせ
- **JP:** お、男の人って……＿｛150：好きなんですか、そういうこと！｝
- **EN:** Ayase「D-Do guys... ｛150：like that kind of stuff?｝」
- **ES:** 「D-Dicen que a los chicos... ｛150：les gusta ese tipo de cosas?｝」
- **Antes:** O-os homens...... gostam dessas coisas!?
- **Depois:** O-os homens... gostam dessas coisas!?
- **Layout:** 1 cx; [1] lin; 365 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de reserva G3 resolvida).

### RH-B9-28 · LEVE · `_FAYA_0030A`@142 · 京介
- **JP:** そ、そんなことはねえって。確かに男は基本そんな生き物だけど――俺は紳士だからな
- **EN:** Kyousuke「T-That's not true. I mean, guys are basically like＿that, but I'm a gentleman.」
- **Antes:** N-não é nada disso. É verdade que, em geral, os homens são assim——mas eu sou um cavalheiro.
- **Depois:** N-não é nada disso. É verdade que, em geral, os homens são assim — mas eu sou um cavalheiro.
- **Layout:** 1 cx; [2] lin; 473 u
- **Motivo:** Norma L5 V1/V5 ('——' colado -> ' — '; 2 exceções de reserva G3/fora do escopo resolvidas).

### RH-B9-29 · LEVE · `_FAYA_0031E`@18 · 京介
- **JP:** ま、まあな。そういうのは、双方の合意というか……
- **EN:** Kyousuke「Y-Yeah, I'm not. That's the kind of thing that＿requires mutual consent and you know...」
- **Antes:** B-bem, é. Essas coisas precisam do consentimento dos dois, sabe......
- **Depois:** B-bem, é. Essas coisas precisam do consentimento dos dois, sabe...
- **Layout:** 1 cx; [2] lin; 468 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; exceção de reserva G2 resolvida).

### RH-B9-30 · LEVE · `_FAYA_0031E`@75 · あやせ
- **JP:** でも……お兄さんは、わたしにはそういう気持ちにならないんですよね？
- **EN:** Ayase「But you don't think of me like that... right, Onii-san?」
- **ES:** 「Pero no piensas en mí de esa forma... verdad, Onii-san?」
- **Antes:** Mas...... você não sente esse tipo de vontade comigo, não é, Onii-san?
- **Depois:** Mas... você não sente esse tipo de vontade comigo, não é, Onii-san?
- **Layout:** 1 cx; [2] lin; 479 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de reserva G3 resolvida).

### RH-B9-31 · LEVE · `_FAYA_0032A`@57 · あやせ
- **JP:** お兄さん。実は……両親は遠出してて、今日はもう帰ってこないんです
- **EN:** Ayase「Onii-san, you see... my parents won't be coming＿home today.」
- **Antes:** Onii-san. Na verdade...... meus pais foram viajar e não voltam mais pra casa hoje.
- **Depois:** Onii-san. Na verdade... meus pais foram viajar e não voltam mais pra casa hoje.
- **Layout:** 1 cx; [2] lin; 426 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de 303 reservadas resolvida).

### RH-B9-32 · LEVE · `_FAYA_0032A`@64 · あやせ
- **JP:** まだ心の準備ができてないんですけど……ずっと一緒なら仕方ないです。仕方ないですよね？
- **EN:** Ayase「I'm not prepared for this yet... but if we'll always be＿together, it can't be helped. It can't be helped,＿right?」
- **Antes:** Ainda não me sinto preparada, mas...... se vamos ficar juntos pra sempre, não tem jeito. Não tem jeito, não é?
- **Depois:** Ainda não me sinto preparada, mas... se vamos ficar juntos pra sempre, não tem jeito. Não tem jeito, não é?
- **Layout:** 1 cx; [3] lin; 439 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de reserva G3 resolvida).

### RH-B9-33 · LEVE · `_FAYA_0032A`@74 · あやせ
- **JP:** でも、お兄さんはその……私と……
- **EN:** Ayase「But, Onii-san, if you want to... with me...」
- **ES:** 「Pero, Onii-san, si tú quieres... conmigo...」
- **Antes:** Mas, Onii-san, você, bem...... comigo......
- **Depois:** Mas, Onii-san, você, bem... comigo...
- **Layout:** 1 cx; [1] lin; 345 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva G3 resolvida).

### RH-B9-34 · MÉDIA · `_FAYA_0032A`@75 · 京介
- **JP:** 俺はあやせのことが好きだ。愛してる
- **EN:** Kyousuke「I really like you, Ayase. I love you.」
- **ES:** 「Realmente me gustas, Ayase. Te amo.」
- **Antes:** Eu gosto da Ayase. Eu te amo.
- **Depois:** Eu gosto de você, Ayase. Eu te amo.
- **Layout:** 1 cx; [1] lin; 340 u
- **Motivo:** Evita misturar 3ª e 2ª pessoa ("da Ayase" + "te amo") falando diretamente com ela (critério de L3-172).

### RH-B9-35 · LEVE · `_FAYA_0032A`@135 · あやせ
- **JP:** なんだかわたしたち、すごく恥ずかしいことしてますよね……
- **EN:** Ayase「I was just thinking. We're doing something really＿embarrassing, huh...」
- **Antes:** Sei lá, a gente tá fazendo uma coisa muito vergonhosa, né...
- **Depois:** De algum modo, a gente tá fazendo uma coisa muito vergonhosa, né...
- **Layout:** 1 cx; [2] lin; 433 u
- **Motivo:** Ajusta registro da Ayase: "Sei lá" para なんだか (critério de L3-74 e L3-141).

### RH-B9-36 · MÉDIA · `_FAYA_0032A`@145 · 京介
- **JP:** 俺もあやせのことが――大好きだ
- **EN:** Kyousuke「Me too. I love you, Ayase.」
- **ES:** 「Yo también. Te amo, Ayase.」
- **Antes:** Eu também — amo muito a Ayase.
- **Depois:** Eu também — te amo muito, Ayase.
- **Layout:** 1 cx; [1] lin; 336 u
- **Motivo:** Kyousuke fala diretamente com a Ayase na declaração final (2ª pessoa + vocativo; critério de L3-172).
