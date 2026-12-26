# Auditoria `revisao_humana/` — Bloco 2 (Kuroneko (incl. 3 cenas 100% reservadas))

- **Item de aplicação:** `RH_B2` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 27 cenas do Bloco 2 no MAPA_L3.tsv + 3 cenas 100% reservadas da rota Kuroneko em revisao_humana/ (_CKUR_0017B, _CKUR_0018A, _CKUR_0018B)
- **Falas auditadas:** **518** (1 título(s) `@1` ignorado(s) por regra).
- **Resultado:** **58 corrigidas**, **460 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 50.
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado.
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B2_22DEZ/`).

## Correções aplicadas (58)

### RH-B2-01 · LEVE · `_CKUR_0000A`@116 · narração
- **JP:** ここは海で、今は夏で――＿当然、黒猫は水着姿だった。
- **EN:** Since we're at the beach, and it's summer...＿naturally, Kuroneko was in a swimsuit.
- **Antes:** Estamos na praia, é verão—então, claro, a Kuroneko estava de roupa de banho.
- **Depois:** Estamos na praia, é verão — então, claro, a Kuroneko estava de roupa de banho.
- **Layout:** 1 cx; [2] lin; 473 u
- **Motivo:** Norma L5 V1: pausa no meio da frase usa travessão com espaços dos dois lados (exceção de reserva resolvida).

### RH-B2-02 · LEVE · `_CKUR_0000A`@197 · 日向
- **JP:** 妄言？　いいや違うねっ！　ルリ姉が彼氏の前で水着を見せたがらないのも、その辺に理由が……
- **EN:** Hinata「Nonsense? Oh no, you're so wrong! Since you won't＿show your swimsuit to your boyfriend, the reason＿has to be...」
- **Antes:** Bobagem? Nada disso! Ruri-nee não querer aparecer de roupa de banho pro namorado também tem a ver com isso......
- **Depois:** Bobagem? Nada disso! A Ruri-nee não querer aparecer de roupa de banho pro namorado também tem a ver com isso...
- **Layout:** 1 cx; [3] lin; 424 u
- **Motivo:** Norma L5 R1 ('......' final -> '...') + artigo antes de 'Ruri-nee' como sujeito de infinitivo.

### RH-B2-03 · LEVE · `_CKUR_0000A`@204 · 日向
- **JP:** だったら、どーしてそんなに顔が真っ赤なのか言ってみ？　ほら言ってみっ！
- **EN:** Hinata「Yeah? Then tell me why you're blushing so much!＿Well? Try saying it!」
- **Antes:** Então explica por que tá com a cara tão vermelha? Vai, explica!
- **Depois:** Então me diz: por que tá com a cara tão vermelha? Vai, explica!
- **Layout:** 1 cx; [2] lin; 469 u
- **Motivo:** Corrige frase imperativa com interrogação ('Então explica por que...?'), mantendo a pergunta natural em PT.

### RH-B2-04 · MEDIA · `_CKUR_0013A`@79 · 日向
- **JP:** 嫌がってたんじゃなくて恥ずかしがってたのっ！
- **EN:** Hinata「It wasn't that she didn't want to, she was just shy!」
- **ES:** 「No es que no quisiera, solo era tímida!」
- **Antes:** Ela não não queria, ela tava com vergonha!
- **Depois:** Não é que ela não queria, ela tava com vergonha!
- **Layout:** 1 cx; [1] lin; 458 u
- **Motivo:** Corrige 'Ela não não queria' (duplicação truncada de 'não') seguindo 嫌がってたんじゃなくて.

### RH-B2-05 · MEDIA · `_CKUR_0013A`@88 · 日向
- **JP:** なんなら、あたしが個人的にレクチャーしてあげようか？　お子様な高坂くんに
- **EN:** Hinata「I could give you a lecture if you'd like? For a child＿like you.」
- **Antes:** Se quiser, eu te dou umas aulas particulares? Pro criança do Kousaka-kun.
- **Depois:** Se quiser, eu te dou umas aulas particulares? Pro Kousaka-kun, que ainda é criança.
- **Layout:** 1 cx; [2] lin; 416 u
- **Motivo:** Corrige erro de concordância de gênero em 'Pro criança do Kousaka-kun' ('criança' é feminino).

### RH-B2-06 · LEVE · `_CKUR_0014A`@118 · narração
- **JP:** そういえば、この間日向ちゃんが言ってたよな。＿大切なのはムードだって。
- **EN:** Oh yeah, the other day, Hinata mentioned it. The＿importance of setting the mood.
- **Antes:** Por falar nisso, outro dia a Hinata-chan disse. Que o importante é o clima.
- **Depois:** Por falar nisso, outro dia a Hinata-chan disse que o importante é o clima.
- **Layout:** 1 cx; [2] lin; 398 u
- **Motivo:** Remove ponto cortando oração subordinada ('disse. Que o importante...'), decalque da quebra do JP.

### RH-B2-07 · LEVE · `_CKUR_0015A`@54 · 京介
- **JP:** これ――って、このケースの中のやつのことか？
- **EN:** Kyousuke「"This"...? You mean what's inside the small box?」
- **ES:** 「"Esto"...? Te refieres a lo que está dentro de la caja＿pequeña?」
- **Antes:** "Isto"—quer dizer o que tem nesta caixinha?
- **Depois:** "Isso" — quer dizer o que tem nesta caixinha?
- **Layout:** 1 cx; [1] lin; 422 u
- **Motivo:** Norma L5 V1 (travessão com espaços) + harmonia com 'isso' citado da fala anterior @53.

### RH-B2-08 · MEDIA · `_CKUR_0015A`@63 · narração
- **JP:** 夜の活力ってもしかしてアレか？　元気になっちゃう薬か？　これはさすがにやばいだろっ！？
- **EN:** "Nightlife", you mean THAT? An aphrodisiac?! Isn't＿this some crazy stuff?!
- **Antes:** "Vitalidade Noturna"... por acaso é AQUILO? Um afrodisíaco?! Isso é perigoso demais, não é?!
- **Depois:** "Energia pra noite"... por acaso é AQUILO? Um afrodisíaco?! Isso é perigoso demais, não é?!
- **Layout:** 1 cx; [2] lin; 434 u
- **Motivo:** Consistência direta com o texto do bilhete em @56 ('energia pra noite'), que não usava 'Vitalidade Noturna'.

### RH-B2-09 · LEVE · `_CKUR_0015A`@64 · narração
- **JP:** 裏のメモ先に読んじまったよ。でも、こういうのってほんとに効くのかね？　……………。
- **EN:** I've read the back of the memo. But, does it really＿work...?
- **Antes:** Acabei lendo a nota no verso primeiro. Mas será que esse tipo de coisa realmente funciona? ...
- **Depois:** Acabei lendo o verso do bilhete primeiro. Mas será que esse tipo de coisa realmente funciona? ......
- **Layout:** 1 cx; [2] lin; 454 u
- **Motivo:** Norma L5 R2 ('...' após '?' para …………… -> '......') + uniformização 'bilhete' (como @52/@53).

### RH-B2-10 · LEVE · `_CKUR_0015A`@69 · 京介
- **JP:** ……こういうのって、俺も飲んだほうがいいのかな？
- **EN:** Kyousuke「Hang on. Shouldn't I have some of this too?」
- **ES:** 「Espera. No debería yo tomar algo de esto también?」
- **Antes:** ...Será que eu também deveria tomar um desses?
- **Depois:** ......Será que eu também deveria tomar um desses?
- **Layout:** 1 cx; [1] lin; 468 u
- **Motivo:** Norma L5 R2: reticências de abertura de fala = '......' (exceção de reserva resolvida).

### RH-B2-11 · LEVE · `_CKUR_0017A`@18 · narração
- **JP:** 俺だって、そんなの信じちゃいないよ、うん。＿……なんだ、その疑いの目は！？
- **EN:** I didn't believe it either, yeah... What? What's with＿those doubtful eyes!?
- **Antes:** Eu também não acredito nessas coisas, viu. ...Que olhar desconfiado é esse!?
- **Depois:** Eu também não acredito nessas coisas, viu. ......Que olhar desconfiado é esse!?
- **Layout:** 1 cx; [2] lin; 383 u
- **Motivo:** Norma L5 R2: silêncio que abre a frase seguinte (。……) = '......' (exceção de reserva resolvida).

### RH-B2-12 · MEDIA · `_CKUR_0017A`@26 · 黒猫
- **JP:** 例え本物だとして――卑しくも闇の眷属であるこの私に、そのようなまやかしが通じる訳が――
- **EN:** Kuroneko「If it's genuine... one in the vile family of darkness＿such as I will not be affected by these deceptive-」
- **Antes:** Mesmo que fosse de verdade——logo eu, uma integrante do clã das trevas, jamais seria afetada por uma ilusão dessas——
- **Depois:** Mesmo que fosse de verdade — logo eu, da estirpe das trevas, jamais seria afetada por uma ilusão dessas—
- **Layout:** 1 cx; [3] lin; 477 u
- **Motivo:** GLOSSARIO.md §2 (闇の眷属 = 'estirpe das trevas', não 'clã das trevas') + norma L5 V1/V5.

### RH-B2-13 · LEVE · `_CKUR_0017A`@29 · 黒猫
- **JP:** げ、現に今、私には、この薬は全く効いていないわ――そう、まったく……
- **EN:** Kuroneko「R-Right now, this medicine has no effect on me. Yes,＿none at...」
- **Antes:** D-de fato, neste momento, esse remédio não está tendo efeito algum em mim——Isso mesmo, nenhum......
- **Depois:** D-de fato, neste momento, esse remédio não está tendo efeito algum em mim — isso mesmo, nenhum...
- **Layout:** 1 cx; [3] lin; 462 u
- **Motivo:** Norma L5 R1/V1/V5 ('——Isso' -> ' — isso', '......' final -> '...'; exceções de reserva resolvidas).

### RH-B2-14 · LEVE · `_CKUR_0017A`@68 · narração
- **JP:** ちょっとした好奇心のはずが、なんかとんでもないことになっちまった……。黒猫のやつ、大丈夫か？
- **EN:** It was just done out of curiosity, but it kinda blew＿up out of proportion... Is she going to be okay?
- **Antes:** Era pra ser só uma curiosidade boba, mas acabou virando uma confusão daquelas...... Será que Kuroneko tá bem?
- **Depois:** Era pra ser só uma curiosidade boba, mas acabou virando uma confusão daquelas... Será que a Kuroneko tá bem?
- **Layout:** 1 cx; [3] lin; 442 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; exceção de reserva resolvida).

### RH-B2-15 · LEVE · `_CKUR_0017B`@28 · narração
- **JP:** そんなもの、現実にあるわけなんてないじゃない。……まあ、さっきは少し慌ててしまったけれど。
- **EN:** Those things just don't exist in reality... Even if I did＿get a little flustered earlier.
- **Antes:** Uma coisa dessas não existe na realidade. ...Bom, agora há pouco eu fiquei um pouco afobada, mas.
- **Depois:** Uma coisa dessas não existe na realidade. ......Bom, agora há pouco eu fiquei um pouco afobada, é verdade.
- **Layout:** 1 cx; [3] lin; 400 u
- **Motivo:** Norma L5 R2 ('...Bom' -> '......Bom') + elimina 'mas.' solto no fim da frase.

### RH-B2-16 · MEDIA · `_CKUR_0017B`@29 · 黒猫
- **JP:** 先輩も先輩だわ。あんなもの飲まなくても、契約はいずれ果たされるというのに……
- **EN:** Kuroneko「And senpai, really. Our contract will eventually be＿sealed, even if you don't resort to that...」
- **Antes:** E você também, senpai. Nosso contrato acabaria sendo selado de qualquer jeito, mesmo que você não recorresse a algo assim...
- **Depois:** E você também, senpai. Nosso pacto acabaria sendo selado de qualquer jeito, mesmo que você não recorresse a algo assim...
- **Layout:** 1 cx; [3] lin; 455 u
- **Motivo:** GLOSSARIO.md §2: 契約 (chuuni da Kuroneko) = 'pacto', não 'contrato'.

### RH-B2-17 · LEVE · `_CKUR_0017B`@30 · narração
- **JP:** はっ、私は一体なにを考えているの……？　ま、まだ私たちには、そういうことは早すぎるわ……
- **EN:** Ah! What in the world am I thinking...? I-It's still too＿early for us...
- **Antes:** Ah, mas o que eu estou pensando......? A-ainda é cedo demais para nós fazermos esse tipo de coisa......
- **Depois:** Ah, mas o que eu estou pensando...? A-ainda é cedo demais para nós fazermos esse tipo de coisa...
- **Layout:** 1 cx; [2] lin; 467 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva resolvida).

### RH-B2-18 · LEVE · `_CKUR_0017B`@51 · narração
- **JP:** ……でもまあ、今回は感謝しておいてあげようかしら……
- **EN:** ...But fine, this time I'll just accept her gratitude...
- **ES:** ...Pero está bien, esta vez simplemente aceptaré su gratitud...
- **Antes:** ...Mas, bom, desta vez acho que vou agradecer.
- **Depois:** ......Mas, bom, desta vez acho que vou agradecer...
- **Layout:** 1 cx; [1] lin; 447 u
- **Motivo:** Norma L5 R2 ('...' inicial -> '......') + preserva reticências finais do JP.

### RH-B2-19 · LEVE · `_CKUR_0017B`@62 · narração
- **JP:** 自分の心をいつものように鼓舞し、景気づけにコップの中身を一息に煽る。
- **EN:** Encouraging myself like always, I drink the contents＿of the cup in one swig.
- **Antes:** Como sempre, tratei de me encorajar e, pra tomar ânimo, virei o conteúdo do copo de uma vez.
- **Depois:** Como sempre, tratei de me encorajar e, para tomar ânimo, virei o conteúdo do copo de uma vez.
- **Layout:** 1 cx; [2] lin; 454 u
- **Motivo:** Registro da narradora Kuroneko (GLOSSARIO.md §4): 'para' em vez de 'pra', coerente com o resto da cena.

### RH-B2-20 · LEVE · `_CKUR_0017B`@64 · 黒猫
- **JP:** ……なにかしら、これ。懐かしいような、でもなんだか不思議な香りがして──
- **EN:** Kuroneko「...What is this? It feels like something I had before＿but, it has a strange smell-」
- **Antes:** ......O que será isto? Tem um aroma que parece familiar, mas, ao mesmo tempo, um tanto estranho——
- **Depois:** ......O que será isto? Tem um aroma que parece familiar, mas, ao mesmo tempo, um tanto estranho—
- **Layout:** 1 cx; [3] lin; 435 u
- **Motivo:** Norma L5 V5 ('——' final sem traço longo no JP -> '—'; exceção de reserva resolvida).

### RH-B2-21 · MEDIA · `_CKUR_0017B`@71 · 黒猫
- **JP:** な、なに……？　なんだか、体が……
- **EN:** Kuroneko「W-What...? My body...」
- **ES:** 「Q-Qué...? Mi cuerpo...」
- **Antes:** O-O que...? Meu corpo está...
- **Depois:** O-o quê...? Meu corpo está...
- **Layout:** 1 cx; [1] lin; 276 u
- **Motivo:** Corrige maiúscula indevida após hífen ('O-O') e falta de acento circunflexo em 'quê' tônico.

### RH-B2-22 · LEVE · `_CKUR_0017B`@74 · 黒猫
- **JP:** ｛80：これは……まさか本当に……？｝
- **EN:** Kuroneko「｛80：Wait, this can't be...?｝」
- **ES:** 「｛80：Espera, esto no puede ser...?｝」
- **Antes:** Isto...... será mesmo......?
- **Depois:** Isto... será mesmo...?
- **Layout:** 1 cx; [1] lin; 204 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; exceção de reserva resolvida).

### RH-B2-23 · GRAVE · `_CKUR_0017B`@75 · 黒猫
- **JP:** これが『《夜魔の女王：クイーン・オブ・ナイトメア》』がうけたという、魅惑の魔力……？
- **EN:** Kuroneko「Is this the Queen of Nightmare's enchantment＿magic...?」
- **Antes:** Será que este é o poder mágico de sedução que a «Rainha dos Pesadelos: Queen of Nightmare» recebeu...?
- **Depois:** Será que este é o poder mágico de sedução que a "Rainha do Pesadelo" recebeu...?
- **Layout:** 1 cx; [2] lin; 408 u
- **Motivo:** Remove aspas francesas «» e rubi literal ': Queen of Nightmare' (GLOSSARIO.md §1) e uniformiza com @53 e _DSAO_0034A.

### RH-B2-24 · LEVE · `_CKUR_0017B`@86 · narração
- **JP:** その文字を見た瞬間、ぐにゃりと世界が歪んだ気がした。現実と作品と原作と二次創作が判然としないまま、頭の中で混じり合うような……
- **EN:** Upon reading the note, I felt my whole world was＿distorted. Reality, fiction, canon or fan works, unable＿to tell them apart, only chaos in my mind...
- **Antes:** Ao ler aquilo, senti o mundo se deformar. Realidade, ficção, obra original e fanfic se confundiam na minha cabeça......
- **Depois:** Ao ler aquilo, senti o mundo se deformar. Realidade, ficção, obra original e fanfic se confundiam na minha cabeça...
- **Layout:** 1 cx; [3] lin; 477 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; exceção de reserva resolvida).

### RH-B2-25 · LEVE · `_CKUR_0017B`@87 · 黒猫
- **JP:** クイーンオブナイトメアに超媚薬……これは危険よ……
- **EN:** Kuroneko「Giving the Queen of Nightmare a potent＿aphrodisiac... This is dangerous...」
- **Antes:** Dar um afrodisíaco potente para a Rainha dos Pesadelos... Isso é perigoso...
- **Depois:** Dar um afrodisíaco potente para a Rainha do Pesadelo... Isso é perigoso...
- **Layout:** 1 cx; [2] lin; 426 u
- **Motivo:** Uniformiza 'Rainha do Pesadelo' (singular) com @53, @75 e _DSAO_0034A.

### RH-B2-26 · LEVE · `_CKUR_0018A`@24 · 京介
- **JP:** いや、俺が悪いのはわかってるけど……なに、この状況？
- **EN:** Kyousuke「No, I know I'm at fault... But how did this happen?」
- **ES:** 「No, sé que es mi culpa... Pero cómo pasó esto?」
- **Antes:** Eu sei que a culpa é minha, mas...... que situação é essa?
- **Depois:** Eu sei que a culpa é minha, mas... que situação é essa?
- **Layout:** 1 cx; [2] lin; 315 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; par com _CKUR_0018B@24).

### RH-B2-27 · LEVE · `_CKUR_0018A`@30 · narração
- **JP:** 落ち着けよ、俺。冷静になるんだ……！＿ま、まずは深呼吸だ。
- **EN:** Settle down, Kyousuke! Calm yourself...! F-First, take＿a deep breath.
- **Antes:** Calma, eu preciso me acalmar......! P-primeiro, respirar fundo.
- **Depois:** Calma, eu preciso me acalmar...! P-primeiro, respirar fundo.
- **Layout:** 1 cx; [2] lin; 283 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; par com _CKUR_0018B@30).

### RH-B2-28 · LEVE · `_CKUR_0018A`@34 · 京介
- **JP:** く、黒猫か？　調子はどう――
- **EN:** Kyousuke「K-Kuroneko? How are you feel-」
- **ES:** 「K-Kuroneko? Cómo te sien--」
- **Antes:** K-Kuroneko? Como você está se sentindo——
- **Depois:** K-Kuroneko? Como você está se sentindo—
- **Layout:** 1 cx; [1] lin; 406 u
- **Motivo:** Norma L5 V5 ('——' final -> '—'; par com _CKUR_0018B@34).

### RH-B2-29 · LEVE · `_CKUR_0018A`@45 · narração
- **JP:** 俺はわざと大きな声で言って、テレビのリモコンを手に取る。なんとか、この場の空気を変えねぇと……！
- **EN:** As I purposely said that loudly, I grabbed hold of＿the remote. I gotta change the mood somehow or＿else...!
- **Antes:** Falei bem alto de propósito e peguei o controle da TV. Preciso dar um jeito de mudar esse clima......!
- **Depois:** Falei bem alto de propósito e peguei o controle da TV. Preciso dar um jeito de mudar esse clima...!
- **Layout:** 1 cx; [2] lin; 446 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@45).

### RH-B2-30 · LEVE · `_CKUR_0018A`@46 · テレビ１
- **JP:** あっ、ダメよジョージ……こんなところで……
- **EN:** TV 1「Ah, stop, George... not in a place like this...」
- **ES:** 「Ah, detente, George... No en un lugar como este...」
- **Antes:** Ah, não, George...... num lugar destes......
- **Depois:** Ah, não, George... num lugar destes...
- **Layout:** 1 cx; [1] lin; 351 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; par com _CKUR_0018B@46).

### RH-B2-31 · LEVE · `_CKUR_0018A`@47 · テレビ２
- **JP:** サマンサ、僕はもう……
- **EN:** TV 2「Samantha, I can't hold back...」
- **ES:** 「Samantha, no puedo contenerme...」
- **Antes:** Samantha, eu já......
- **Depois:** Samantha, eu já...
- **Layout:** 1 cx; [1] lin; 173 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@47).

### RH-B2-32 · LEVE · `_CKUR_0018A`@49 · 黒猫
- **JP:** 京介……
- **EN:** Kuroneko「Kyousuke...」
- **ES:** 「Kyousuke...」
- **Antes:** Kyousuke......
- **Depois:** Kyousuke...
- **Layout:** 1 cx; [1] lin; 118 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@49).

### RH-B2-33 · LEVE · `_CKUR_0018A`@55 · 京介
- **JP:** あ、ああ……
- **EN:** Kyousuke「Y-Yeah...」
- **ES:** 「S-Sí...」
- **Antes:** A-aham......
- **Depois:** A-aham...
- **Layout:** 1 cx; [1] lin; 102 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@55).

### RH-B2-34 · LEVE · `_CKUR_0018A`@60 · 黒猫
- **JP:** なにかしら……？
- **EN:** Kuroneko「What is it...?」
- **ES:** 「Qué ocurre...?」
- **Antes:** O que foi......?
- **Depois:** O que foi...?
- **Layout:** 1 cx; [1] lin; 125 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@60).

### RH-B2-35 · LEVE · `_CKUR_0018A`@63 · 京介
- **JP:** どうしてって……
- **EN:** Kyousuke「Why, you say...」
- **ES:** 「Cómo que por qué...」
- **Antes:** Como assim, por quê......?
- **Depois:** Como assim, por quê...?
- **Layout:** 1 cx; [1] lin; 232 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@63).

### RH-B2-36 · LEVE · `_CKUR_0018A`@69 · 京介
- **JP:** いや、だってそれは……
- **EN:** Kyousuke「Well, that's...」
- **ES:** 「Bueno, eso es...」
- **Antes:** Não, é que......
- **Depois:** Não, é que...
- **Layout:** 1 cx; [1] lin; 130 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018B@78).

### RH-B2-37 · LEVE · `_CKUR_0018A`@90 · 黒猫
- **JP:** ……見たいのでしょう？
- **EN:** Kuroneko「...You want to see, don't you?」
- **ES:** 「...Quieres ver, verdad?」
- **Antes:** ...Você quer ver, não quer?
- **Depois:** ......Você quer ver, não quer?
- **Layout:** 1 cx; [1] lin; 269 u
- **Motivo:** Norma L5 R2 ('...' inicial -> '......').

### RH-B2-38 · LEVE · `_CKUR_0018A`@91 · narração
- **JP:** そこまでされても、俺は動くことができなかった。＿だってそうだろ？＿今の黒猫は、あの薬でおかしくなってるだけで……！
- **EN:** Even with her going this far, I didn't dare make a＿single move. I mean, isn't it obvious? She's acting＿strange because of that drug right now...!
- **Antes:** Mesmo com tudo aquilo, não consegui me mexer. É óbvio, né? Kuroneko só tá estranha por causa daquele remédio......!
- **Depois:** Mesmo com tudo aquilo, não consegui me mexer. É óbvio, né? A Kuroneko só tá estranha por causa daquele remédio...!
- **Layout:** 1 cx; [3] lin; 445 u
- **Motivo:** Norma L5 R1 ('......' final -> '...').

### RH-B2-39 · GRAVE · `_CKUR_0018A`@93 · narração
- **JP:** ここで俺が手を出すわけにはっ！＿しかし、青春真っ盛りの一男子としてこの状況でなにもしないというのも……。
- **EN:** There's no way I'll get involved! But if a guy in the＿springtime of his youth doesn't react in a situation＿like this...
- **Antes:** Eu não posso simplesmente me envolver nisso! Mas, como um cara no auge da juventude, não fazer nada numa situação dessas seria...
- **Depois:** Eu não posso me aproveitar dela agora! Mas, como um cara no auge da juventude, não fazer nada numa situação dessas também...
- **Layout:** 1 cx; [3] lin; 458 u
- **Motivo:** Corrige decalque grave do EN ('get involved' -> 'me envolver nisso'): JP 手を出す = 'tocar / avançar / se aproveitar dela'.

### RH-B2-40 · LEVE · `_CKUR_0018B`@24 · 京介
- **JP:** いや、俺が悪いのはわかってるけど……なに、この状況？
- **EN:** Kyousuke「No, I know I'm at fault... But how did this happen?」
- **ES:** 「No, sé que es mi culpa... Pero cómo pasó esto?」
- **Antes:** Eu sei que a culpa é minha, mas...... que situação é essa?
- **Depois:** Eu sei que a culpa é minha, mas... que situação é essa?
- **Layout:** 1 cx; [2] lin; 315 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; par com _CKUR_0018A@24).

### RH-B2-41 · LEVE · `_CKUR_0018B`@30 · narração
- **JP:** 落ち着けよ、俺。冷静になるんだ……！＿ま、まずは深呼吸だ。
- **EN:** Settle down, Kyousuke! Calm yourself...! F-First, take＿a deep breath.
- **Antes:** Calma, eu preciso me acalmar......! P-primeiro, respirar fundo.
- **Depois:** Calma, eu preciso me acalmar...! P-primeiro, respirar fundo.
- **Layout:** 1 cx; [2] lin; 283 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...'; par com _CKUR_0018A@30).

### RH-B2-42 · LEVE · `_CKUR_0018B`@34 · 京介
- **JP:** く、黒猫か？　調子はどう――
- **EN:** Kyousuke「K-Kuroneko? How are you feel-」
- **ES:** 「K-Kuroneko? Cómo te sien--」
- **Antes:** K-Kuroneko? Como você está se sentindo——
- **Depois:** K-Kuroneko? Como você está se sentindo—
- **Layout:** 1 cx; [1] lin; 406 u
- **Motivo:** Norma L5 V5 ('——' final -> '—'; par com _CKUR_0018A@34).

### RH-B2-43 · LEVE · `_CKUR_0018B`@45 · narração
- **JP:** 俺はわざと大きな声で言って、テレビのリモコンを手に取る。なんとか、この場の空気を変えねぇと……！
- **EN:** As I purposely said that loudly, I grabbed hold of＿the remote. I gotta change the mood somehow or＿else...!
- **Antes:** Falei bem alto de propósito e peguei o controle da TV. Preciso dar um jeito de mudar esse clima......!
- **Depois:** Falei bem alto de propósito e peguei o controle da TV. Preciso dar um jeito de mudar esse clima...!
- **Layout:** 1 cx; [2] lin; 446 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@45).

### RH-B2-44 · LEVE · `_CKUR_0018B`@46 · テレビ１
- **JP:** あっ、ダメよジョージ……こんなところで……
- **EN:** TV 1「Ah, stop, George...not in a place like this...」
- **ES:** 「Ah, detente, George... No en un lugar como este...」
- **Antes:** Ah, não, George...... num lugar destes......
- **Depois:** Ah, não, George... num lugar destes...
- **Layout:** 1 cx; [1] lin; 351 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...'; par com _CKUR_0018A@46).

### RH-B2-45 · LEVE · `_CKUR_0018B`@47 · テレビ２
- **JP:** サマンサ、僕はもう……
- **EN:** TV 2「Samantha, I can't hold back...」
- **ES:** 「Samantha, no puedo contenerme...」
- **Antes:** Samantha, eu já......
- **Depois:** Samantha, eu já...
- **Layout:** 1 cx; [1] lin; 173 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@47).

### RH-B2-46 · LEVE · `_CKUR_0018B`@49 · 黒猫
- **JP:** 京介……
- **EN:** Kuroneko「Kyousuke...」
- **ES:** 「Kyousuke...」
- **Antes:** Kyousuke......
- **Depois:** Kyousuke...
- **Layout:** 1 cx; [1] lin; 118 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@49).

### RH-B2-47 · LEVE · `_CKUR_0018B`@55 · 京介
- **JP:** あ、ああ……
- **EN:** Kyousuke「Y-Yeah...」
- **ES:** 「S-Sí...」
- **Antes:** A-aham......
- **Depois:** A-aham...
- **Layout:** 1 cx; [1] lin; 102 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@55).

### RH-B2-48 · LEVE · `_CKUR_0018B`@60 · 黒猫
- **JP:** なにかしら……？
- **EN:** Kuroneko「What is it...?」
- **ES:** 「Qué ocurre...?」
- **Antes:** O que foi......?
- **Depois:** O que foi...?
- **Layout:** 1 cx; [1] lin; 125 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@60).

### RH-B2-49 · LEVE · `_CKUR_0018B`@63 · 京介
- **JP:** どうしてって……
- **EN:** Kyousuke「Why, you say...」
- **ES:** 「Cómo que por qué...」
- **Antes:** Como assim, por quê......?
- **Depois:** Como assim, por quê...?
- **Layout:** 1 cx; [1] lin; 232 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@63).

### RH-B2-50 · LEVE · `_CKUR_0018B`@78 · 京介
- **JP:** いや、だってそれは……
- **EN:** Kyousuke「Well, that's...」
- **ES:** 「Bueno, eso es...」
- **Antes:** Não, é que......
- **Depois:** Não, é que...
- **Layout:** 1 cx; [1] lin; 130 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; par com _CKUR_0018A@69).

### RH-B2-51 · LEVE · `_CKUR_0018B`@84 · 京介
- **JP:** く、黒猫……？
- **EN:** Kyousuke「K-Kuroneko...?」
- **ES:** 「K-Kuroneko...?」
- **Antes:** K-Kuroneko......?
- **Depois:** K-Kuroneko...?
- **Layout:** 1 cx; [1] lin; 147 u
- **Motivo:** Norma L5 R1 ('......' final -> '...').

### RH-B2-52 · LEVE · `_CKUR_0018B`@86 · 黒猫
- **JP:** あ、違……っ
- **EN:** Kuroneko「Ah, no...」
- **ES:** 「Ah, no...」
- **Antes:** Ah, não é......
- **Depois:** Ah, não é...
- **Layout:** 1 cx; [1] lin; 117 u
- **Motivo:** Norma L5 R1 ('......' final -> '...').

### RH-B2-53 · LEVE · `_CKUR_0018B`@105 · narração
- **JP:** 何度呼びかけても返事はなく――俺は仕方なく、家に帰った。
- **EN:** No matter how many times I called out to her, she＿didn't answer. Helpless, I went home.
- **Antes:** Por mais que eu chamasse, não houve resposta—e, sem alternativa, voltei para casa.
- **Depois:** Por mais que eu chamasse, não houve resposta — e, sem alternativa, voltei para casa.
- **Layout:** 1 cx; [2] lin; 465 u
- **Motivo:** Norma L5 V1 (travessão com espaços no meio da frase).

### RH-B2-54 · LEVE · `_CKUR_0020T`@62 · 黒猫
- **JP:** でも……見たのでしょう？
- **EN:** Kuroneko「But... you saw, didn't you?」
- **ES:** 「Pero... Viste, verdad?」
- **Antes:** Mas...... você viu, não viu?
- **Depois:** Mas... você viu, não viu?
- **Layout:** 1 cx; [1] lin; 234 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...').

### RH-B2-55 · LEVE · `_CKUR_0020T`@79 · 京介
- **JP:** そ、それは……
- **EN:** Kyousuke「B-Because...」
- **ES:** 「P-Porque...」
- **Antes:** É-é que......
- **Depois:** É-é que...
- **Layout:** 1 cx; [1] lin; 100 u
- **Motivo:** Norma L5 R1 ('......' final -> '...').

### RH-B2-56 · LEVE · `_CKUR_0020T`@80 · 京介
- **JP:** そりゃ見たかったけど……ちょっとずるいかなって思ってさ
- **EN:** Kyousuke「Of course, I wanted to see, but... I didn't want to＿take advantage of you.」
- **Antes:** Claro que eu queria ver, mas...... achei que seria meio desleal.
- **Depois:** Claro que eu queria ver, mas... achei que seria meio desleal.
- **Layout:** 1 cx; [2] lin; 423 u
- **Motivo:** Norma L5 R1 ('......' interno -> '...').

### RH-B2-57 · LEVE · `_CKUR_0020T`@84 · 京介
- **JP:** もちろん俺だって男だし、そういうことを想像したりもするけど……
- **EN:** Kyousuke「I'm a guy so naturally, I imagine things like that...」
- **ES:** 「Soy un hombre así que naturalmente imagino ese tipo＿de cosas...」
- **Antes:** Claro que eu também sou homem e imagino essas coisas, mas......
- **Depois:** Claro que eu também sou homem e imagino essas coisas, mas...
- **Layout:** 1 cx; [2] lin; 414 u
- **Motivo:** Norma L5 R1 ('......' final -> '...').

### RH-B2-58 · LEVE · `_CKUR_0020T`@85 · 京介
- **JP:** お互いの同意っていうか……ああいうなし崩しじゃなくて、ちゃんとしたいっていうか……
- **EN:** Kyousuke「I just want the feeling to be mutual... not rushing＿into anything, but only when both of us are ready.」
- **Antes:** Tem que ter o consentimento dos dois, sabe...... Quero que seja direito, em vez de só deixar acontecer daquele jeito......
- **Depois:** Tem que ter o consentimento dos dois, sabe... Quero que seja direito, em vez de só deixar acontecer daquele jeito...
- **Layout:** 1 cx; [3] lin; 430 u
- **Motivo:** Norma L5 R1 ('......' interno/final -> '...').
