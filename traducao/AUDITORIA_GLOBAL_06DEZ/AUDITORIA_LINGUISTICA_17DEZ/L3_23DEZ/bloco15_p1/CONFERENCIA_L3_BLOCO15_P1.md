# L3, bloco 15, parte 1: Cenários extras (`_JDAI_0000A` a `_JDAI_0002A`) — 24/12/2026

**Estado: 17 propostas (L3-1108 a L3-1124) APROVADAS (autonomia editorial; a L3-1120 com ajuste); 16 APLICADAS ao fonte em 24/12 (item `L3_B15_P1`, `--sem-obj`; 0 recusadas) e a L3-1123 RETIRADA, com o texto vigente mantido (ver os pontos decididos). OBJ em memória pendente na etapa local.** Partes 2 e 3 do bloco 15 a ler.

* Cobertura: 327 falas L3 (109 + 114 + 104) + 3 títulos = 330 registros. O `COBERTURA_L3_BLOCO15_P1.tsv` tem 340 linhas: os 330 registros e as 10 T-5 excluídas. Bate com o pedido.
* **Alcance real da leitura:** das 327 falas, 37 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado. As outras 290 (72 + 114 + 104) foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das T-5 também não foi exibido.
* **Divergência das reservadas:** o `MAPA_L3.tsv` conta 0, mas `traducao/disco2/revisao_humana/_JDAI_0000A.tsv` lista 38 unidades: 37 falas L3 e a T-5 @168. Nenhuma recebeu proposta.
* T-5, intocadas (10): `_JDAI_0000A` @82, @122, @168, @192, @253; `_JDAI_0001A` @136, @238; `_JDAI_0002A` @140, @184, @266.
* Separadas por critério desta leitura, sem proposta (32): `_JDAI_0000A` @98 e as 26 falas da consulta entre a @119 e a @234 que não estão no `revisao_humana/`; `_JDAI_0001A` @199, @200, @203, @254, @255.
* `_JDAI_0001A` @168 e @169 (`ST: ok`, T-1): lidas, intocadas, sem proposta.
* Propostas: 17 (0 graves, 8 médias, 9 leves): 0000A 4, 0001A 6, 0002A 7. Todas em fala `ST: rev1`.
* Pontuação: reticências, travessões, aspas, quebra ＿ e sinal final comparados por script; iguais aos vigentes. Dentro da L3-1120, o "?" do meio da fala vira ".", como o 。 do JP (também no texto ajustado).
* Layout: medido com `construir.layout`; todas em 1 caixa, como o PT vigente, até 2 linhas e no máximo 480 u (L3-1117, no limite exato). O medidor reproduziu 21 dos 21 valores registrados na parte 3 do bloco 14.
* Títulos `@1` ("Kirino", "Kuroneko", "Saori"): sem erro objetivo. O `envpsp.tsv` não tem token com 桐乃編, 黒猫編 ou 沙織編 sozinhos; os tokens 6184 a 6186 só trazem o nome do arquivo da cena. Não há, portanto, texto a comparar.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local)

Nenhum item novo.

## Pontos decididos na aprovação

* **L3-1108 a L3-1119 e L3-1121 a L3-1124:** as 16 aprovadas como propostas.

* **L3-1120 (`_JDAI_0002A`@75):** aprovada com ajuste: "Não sou seu titio. Chame-me de professor." O decalque é real, mas "coisa nenhuma" é coloquial demais para o Daisuke (formal e seco, `GLOSSARIO.md` §4).
* **L3-1123 (`_JDAI_0002A`@136): retirada; texto vigente mantido (decisão da rodada 96, 24/12).** Registro do motivo: "apare— cof" é travessão da regra V2 (palavra cortada), que só passa com exceção de texto exato em `testes/pontuacao_l5_excecoes.tsv`. A exceção existente vale para o texto vigente ("apar— cof"), e o pedido da rodada não autoriza alterar esse arquivo. Com a L3-1123 aplicada, `teste_pontuacao_travessao_reticencias.py` acusou 1 falha; ela não foi aplicada, e a cena ficou com o texto vigente.
* **L3-1117:** aprovada; mede exatamente 480 u, dentro do limite.
* **オジサマ diverge entre as cenas do bloco:** "titio" em `_JDAI_0002A` @74 e @75 (Saori); "coroa"/"senhor coroa" em `_JDAI_0006A` @64, @67, @97, @116, @124, @126, @129, @137 e @170 e "o senhor" na @119 (Sena). Sem mudança: depende da persona de quem fala. Reavaliar a `_JDAI_0006A` na parte 3.
* **むぅ do Daisuke diverge:** "Hum" em `_JDAI_0000A`@270, `_JDAI_0004A`@328, `_JDAI_0007A`@96 e @318; "Hmm" em `_JDAI_0001A`@257 e `_JDAI_0002A`@281. Só listado; sem mudança.
* **小娘 diverge:** "menina" em `_JDAI_0000A`@71 e "mocinha" em `_JDAI_0002A`@123 (aqui, em tom de bronca). Só listado; sem mudança.
* **`_JDAI_0001A`@254 (separada):** "de qualquer jeito que se olhe" é decalque de どう考えても. Fica para a revisão humana, sem texto proposto.
* **Separadas para revisão humana (32) e as 38 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B15`.

## Papel da Yoshino (佳乃)

Mãe da Kirino e do Kyousuke e mulher do Daisuke (母さん, お父さん, あなた). Nestas cenas, é a apresentadora do quadro (@24 a @29 e o encerramento), em tom polido, e depois conversa com o marido. O PT vigente segue os dois registros.

## Lidos e mantidos de propósito

* `_JDAI_0000A`@71 e `_JDAI_0001A`@59: "Seja bem-vinda" para よく来たな, conforme a `NT:`.
* `_JDAI_0000A`@265: "Mesmo assim" para それにしても, padrão do projeto.
* `_JDAI_0000A`@266 e `_JDAI_0001A`@253: "Mãe" para 母さん entre o casal, conforme a `NT:`.
* `_JDAI_0001A`@61 e @84: "touro" para 牛, que prepara o Minotauro da @88.
* `_JDAI_0001A`@206: "Fufu, fufufu." segue o JP.
* `_JDAI_0001A`@210: "esse é o espírito" para その意気だ, forma usada em outras 4 falas dos dois discos.
* `_JDAI_0002A`@82 a @205: "skipar" para スルー, conforme a `NT:`; sustenta a piada das @101 e @104.
* `_JDAI_0002A`@232 a @236: "EU SOU APELÃÃÃÃÃO!", conforme a `NT:`.
* Aberturas e encerramentos da Yoshino (@27 a @29 e @249/@261/@274): mesmo texto nas três cenas.

## Propostas

### `_JDAI_0000A`

**L3-1108** · LEVE · `_JDAI_0000A`@74 · 桐乃

- JP: げっ……お、お父さん……！
- EN: Kirino「Geh... D-Dad...!」
- ES: 「Geh... P-Papá...!」
- Atual: Ugh... p-pai...!
- Proposta: **Ih... p-pai...!**
- Layout: 1>1 cx; 1 lin; 123
- Motivo: げっ é o susto contrariado de dar de cara com o pai. "Ugh" em PT é nojo ou dor. "Ih" é a forma fixada nos blocos 12 a 14 e já usada em cena igual: `FAYA_0033A`@44 (げっ……あ、あやせ, "Ih... A-Ayase.").

**L3-1109** · LEVE · `_JDAI_0000A`@100 · 大介

- JP: 私も多少のことは目をつぶって聞いてやる
- EN: Daisuke「I will turn a blind eye and hear you out.」
- ES: 「Haré la vista gorda y te escucharé.」
- Atual: Também vou fazer vista grossa para algumas coisas e ouvir.
- Proposta: **De minha parte, vou fazer vista grossa para algumas coisas e ouvir você.**
- Layout: 1>1 cx; 2 lin; 358 | De minha parte, vou fazer vista grossa / para algumas coisas e ouvir você.
- Motivo: O も de 私も é "eu, da minha parte". "Também vou fazer vista grossa", no começo da fala, se lê como mais uma coisa que ele vai fazer. "Ouvir" também ficou sem objeto (EN "hear you out", ES "te escucharé").

**L3-1110** · LEVE · `_JDAI_0000A`@266 · 大介

- JP: 母さん……あれか、京介と桐乃の様子はどうなんだ
- EN: Daisuke「Honey... What do you think about Kyousuke's and Kirino's relationship lately?」
- Atual: Mãe... aquilo, como estão o Kyousuke e a Kirino?
- Proposta: **Mãe... então, como estão o Kyousuke e a Kirino?**
- Layout: 1>1 cx; 1 lin; 450
- Motivo: あれか é só hesitação antes da pergunta. "Aquilo," é decalque: em PT parece o assunto de uma frase que não continua.

**L3-1111** · LEVE · `_JDAI_0000A`@267 · 佳乃

- JP: 普通ですよ。一時期より、ちょっと喋るようになったくらいかしら
- EN: Yoshino「It's normal. They do talk a bit more than they used to.」
- Atual: Normais. Só conversam um pouco mais do que numa certa época, talvez.
- Proposta: **Normais. Só andam conversando um pouco mais do que tempos atrás, talvez.**
- Layout: 1>1 cx; 2 lin; 408 | Normais. Só andam conversando um pouco / mais do que tempos atrás, talvez.
- Motivo: "Do que numa certa época" é decalque de 一時期より e deixa a dúvida de qual época. O sentido é "do que tempos atrás" (EN "than they used to"). O ようになった (mudança recente) vai em "andam conversando".

### `_JDAI_0001A`

**L3-1112** · LEVE · `_JDAI_0001A`@76 · 黒猫

- JP: 別にふざけてなどいないわ
- EN: Kuroneko「Surely I would not jest on such a matter.」
- ES: 「Seguramente yo no bromeo sobre tal asunto.」
- Atual: Não estou brincando nada.
- Proposta: **Não estou de brincadeira nenhuma.**
- Layout: 1>1 cx; 1 lin; 334
- Motivo: "Não estou brincando nada", com "nada" de reforço, é português europeu. A proposta mantém a ênfase de など e devolve a pergunta da @74 ("Está de brincadeira?"), como no JP (ふざけて nas duas).

**L3-1113** · MÉDIA · `_JDAI_0001A`@104 · 大介

- JP: ごときとは言ってくれるな。これでもお前より長く人生を渡ってきているつもりだが？
- EN: Daisuke「I could say the same to you. After all, haven't I experienced more of what life has to offer?」
- Atual: "Alguém como você", é? Acredito que já atravessei a vida por mais tempo que você.
- Proposta: **"Alguém como você", é? Pois acredito já ter vivido mais tempo do que você.**
- Layout: 1>1 cx; 2 lin; 465 | "Alguém como você", é? Pois acredito já ter vivido / mais tempo do que você.
- Motivo: "Atravessei a vida por mais tempo que você" é decalque de 長く人生を渡ってきている e não se diz em PT. "Pois" traz a réplica do これでも. O registro formal do Daisuke fica.

**L3-1114** · MÉDIA · `_JDAI_0001A`@139 · 黒猫

- JP: かつての記述では、私の勝利は約束されていた……
- EN: Kuroneko「As it was written, my victory was absolute...」
- ES: 「Como estaba escrito, mi victoria fue absoluta...」
- Atual: Na escrita antiga, a minha vitória estava garantida...
- Proposta: **Segundo o registro anterior, a minha vitória estava garantida...**
- Layout: 1>1 cx; 2 lin; 408 | Segundo o registro anterior, a minha vitória / estava garantida...
- Motivo: かつての記述 é o que o Registro do Destino (@137) dizia antes de ser distorcido (@144). "Na escrita antiga" se lê como um sistema de escrita antigo, e a ligação com o Registro se perde (EN "As it was written").

**L3-1115** · LEVE · `_JDAI_0001A`@213 · 黒猫

- JP: 夢のような戯言のようにしか聞こえないわね……
- EN: Kuroneko「That sounds like nonsense you can only hear in a dream...」
- Atual: Soa como um disparate de sonho...
- Proposta: **Isso só me soa como um disparate fantasioso...**
- Layout: 1>1 cx; 1 lin; 441
- Motivo: "Disparate de sonho" é decalque de 夢のような戯言 e, em PT, "de sonho" costuma ser elogio. O PT vigente também omite o しか ("só me soa").

**L3-1116** · LEVE · `_JDAI_0001A`@215 · 黒猫

- JP: けれど――嫌いじゃないわ
- EN: Kuroneko「But, I don't dislike it.」
- ES: 「Pero, no me desagrada.」
- Atual: Mas — não desgosto.
- Proposta: **Mas — não desgosto disso.**
- Layout: 1>1 cx; 1 lin; 265
- Motivo: "Desgostar" pede complemento, e a fala fica truncada. A Kuroneko já diz "não desgosto disso" para a mesma expressão em `AKYO_0058A`@114. O travessão fica.

**L3-1117** · MÉDIA · `_JDAI_0001A`@220 · 黒猫

- JP: その時、あなたにどのような役目が与えられるか、楽しみにしておきなさい
- EN: Kuroneko「When the time comes, look forward to whatever new role you will play.」
- Atual: Quando isso acontecer, aguarde ansioso pelo papel que lhe será dado.
- Proposta: **Aguarde com expectativa o papel que lhe será dado quando isso acontecer.**
- Layout: 1>1 cx; 2 lin; 480 | Aguarde com expectativa o papel que lhe será dado / quando isso acontecer.
- Motivo: Erro de tempo: "Quando isso acontecer, aguarde" manda esperar só depois que o Registro mudar. No JP, その時 se liga ao papel que ele vai receber, e a expectativa é desde já.

### `_JDAI_0002A`

**L3-1118** · LEVE · `_JDAI_0002A`@62 · 沙織

- JP: ひっ――
- EN: Saori「Eeek!」
- ES: 「Eeek!」
- Atual: Ih—
- Proposta: **Hii—**
- Layout: 1>1 cx; 1 lin; 60
- Motivo: É o gritinho de susto da Saori com o "Quem é você?" (EN e ES "Eeek!"). "Ih" é a forma de contrariedade (げっ). Para ひっ de susto, o projeto usa "Hii" em 7 falas (ex.: `_FAYA_0018A`@68, `_KIFK_0014A`@109). O corte fica.

**L3-1119** · MÉDIA · `_JDAI_0002A`@68 · 沙織

- JP: あの、こちらに来れば人生相談に乗っていただけると伺ってきたのですが
- EN: Saori「Um, I heard that if I were to come here, I could take part in a life consultation.」
- Atual: Hã... disseram-me que, vindo aqui, o senhor me daria conselhos sobre a vida.
- Proposta: **Hã... disseram-me que, se eu viesse aqui, o senhor me daria conselhos sobre a vida.**
- Layout: 1>1 cx; 2 lin; 465 | Hã... disseram-me que, se eu viesse aqui, o senhor / me daria conselhos sobre a vida.
- Motivo: Erro de referente: em "vindo aqui, o senhor me daria conselhos", quem vem é o Daisuke. No JP é a Saori (EN "if I were to come here").

**L3-1120** · MÉDIA · `_JDAI_0002A`@75 · 大介

- JP: 誰がオジサマだ。私のことは先生と呼べ
- EN: Daisuke「Who are you calling Uncle? Address me by Sensei.」
- ES: 「A quién llamas Tío? Dirígete a mí como Sensei.」
- Atual: Quem é titio? Chame-me de professor.
- Proposta: **Titio coisa nenhuma. Chame-me de professor.**
- Aplicado (com ajuste): **Não sou seu titio. Chame-me de professor.**
- Layout: 1>1 cx; 1 lin; 425
- Motivo: 誰がオジサマだ não é pergunta, é recusa do apelido. "Quem é titio?" se lê como se ele quisesse saber de quem ela fala. Mesma solução de `BKIR_0123T`@45 (誰が変態だ, "Pervertido coisa nenhuma."). O "titio" da @74 fica.

**L3-1121** · LEVE · `_JDAI_0002A`@117 · 沙織

- JP: 許せない……とまではいきませんが――＿悔しいですわ
- EN: Saori「"Unforgivable"... is going a bit too far, but I'm frustrated by it.」
- Atual: Não chego a não admitir... mas — ＿fico frustrada.
- Proposta: **Dizer que não admito seria demais... mas — ＿fico frustrada.**
- Layout: 1>1 cx; 2 lin; 407 | Dizer que não admito seria demais... mas — / fico frustrada.
- Motivo: "Não chego a não admitir" tem duas negações e trava a leitura. 許せない……とまではいきません é "dizer isso já seria demais" (EN "is going a bit too far"). Retoma o "não admite" da @115; reticências, travessão e quebra ficam.

**L3-1122** · MÉDIA · `_JDAI_0002A`@121 · 沙織

- JP: わたしはのぼせ上がったみなさんに、水をぶっかけるだけの存在ではありませんことよっ！
- EN: Saori「I'm not limited to just being the character that defuses heated arguments by pouring water onto people, you know?!」
- Atual: Eu não existo só para jogar um balde de água fria em todo mundo quando se empolgam demais!
- Proposta: **Eu não existo só para jogar um balde de água fria nos outros quando se empolgam demais!**
- Layout: 1>1 cx; 2 lin; 460 | Eu não existo só para jogar um balde de água fria / nos outros quando se empolgam demais!
- Motivo: Erro de concordância: "todo mundo" (singular) com "se empolgam". みなさん são os outros personagens.

**L3-1123** · MÉDIA · `_JDAI_0002A`@136 · 大介

- JP: 娘が載って──コホン、いや、愛読しているものだ
- EN: Daisuke「My daughter is featur- *cough*  I mean, I love to read them.」
- Atual: São as que a minha filha apar— cof, não, são leituras minhas.
- Proposta: **A minha filha apare— cof, não, são leituras minhas.**
- Aplicação: retirada; texto vigente mantido.
- Layout: 1>1 cx; 1 lin; 470
- Motivo: Erro de regência ("as que a minha filha aparece", sem o "em"), e o corte "apar—" cai no meio da sílaba. "Apare—" corta entre sílabas (a-pa-re-ce), como o 載って── do JP.

**L3-1124** · MÉDIA · `_JDAI_0002A`@227 · 大介

- JP: 鋼のごとき肉体と精神を感じさせ、『こいつには敵わん』と思わせるのだ
- EN: Daisuke「By having both a body and nerves of steel, others will have the impression, "No way I can beat this person".」
- Atual: Fazer sentir um corpo e um espírito de aço, e fazer pensar: "desse aí eu não ganho".
- Proposta: **Você passa a impressão de ter corpo e espírito de aço e faz o outro pensar: "desse aí eu não ganho".**
- Layout: 1>1 cx; 2 lin; 463 | Você passa a impressão de ter corpo e espírito de / aço e faz o outro pensar: "desse aí eu não ganho".
- Motivo: "Fazer sentir um corpo e um espírito de aço, e fazer pensar" é decalque de 感じさせ／思わせる, sem dizer quem sente nem quem pensa. "O outro" já é a forma da frase seguinte (@228).
