# L3, bloco 12, parte 1: rota Kanako (`_KIFK_0000A` a `_KIFK_0004A`) — 24/12/2026

**Estado: 12 propostas (L3-913 a L3-924) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B12_P1`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.**

* Cobertura: 333 falas L3 (MAPA_L3) + 5 títulos = 338 registros. Cenas: 0000A 62, 0001T 72, 0002A 75, 0003A 83, 0004A 41. O `COBERTURA_L3_BLOCO12_P1.tsv` tem 349 linhas: os 338 registros e mais 11 "EXCLUÍDA" (10 reservadas e 1 T-5, sem sobreposição). Não há avisos de interface. Bate com o pedido.
* **Alcance real da leitura:** das 333 falas, 177 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 156 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das 10 reservadas e da T-5 também não foi exibido.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 10, mas os arquivos `traducao/disco2/revisao_humana/_KIFK_0000A` a `_KIFK_0004A.tsv` listam 188 unidades (21 + 57 + 35 + 53 + 22): as 10 reservadas, o título `_KIFK_0001T`@1 e 177 falas L3 importadas na A6, sem aprovação humana registrada. Nenhuma recebeu proposta.
* Reservadas (MAPA_L3), intocadas (10): `_KIFK_0002A` @137, @149; `_KIFK_0003A` @84, @86, @88, @123, @134, @136, @138; `_KIFK_0004A` @57.
* T-5, intocada (1): `_KIFK_0002A` @104.
* Separadas por critério desta leitura, sem proposta (18):
  * falas curtas de reação, vizinhas do `revisao_humana/`: `_KIFK_0000A` @58; `_KIFK_0001T` @127, @153, @160, @167, @180; `_KIFK_0002A` @79, @80, @82, @162; `_KIFK_0003A` @62; `_KIFK_0004A` @58;
  * contato físico ou tom de namoro com personagem menor de idade, ou fala vizinha: `_KIFK_0003A` @214; `_KIFK_0004A` @96, @97, @103, @104, @136.
* Propostas: 12 (0 graves, 6 médias, 6 leves): 0000A 2, 0001T 2, 0002A 3, 0003A 4, 0004A 1. `ST: rev1` preservado.
* Pontuação: reticências iniciais, travessões e sinal final iguais aos vigentes em todas (conferido por script).
* Títulos: os 5 são iguais no `envpsp.tsv` (tokens 5773, 5777, 5781, 5785, 5789); nenhuma proposta. O `_KIFK_0001T`@1 está no `revisao_humana/` e foi só comparado por script.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 476). O medidor reproduziu 20 dos 20 valores registrados na parte 3 do bloco 11.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **L3-917 + L3-919 ("Ih"):** mesma interjeição, na mesma cena; aprovadas juntas. `_KIFK_0009A`@156 e `_KIFK_0025A`@61, fora deste escopo, também usam "Eca" para げ; só registrado.
* **L3-915 (`_KIFK_0001T`@63):** a pergunta a que a Ayase responde está no `revisao_humana/` e não foi lida; a proposta se apoiou no EN e na @64. Aprovada: na decisão editorial, o contexto foi conferido contra a @60 ("......Quer saber?").

## Separadas com possível correção (decisão humana)

Intocadas nesta aplicação; ficam para a auditoria `RH_B12`.

* `_KIFK_0003A`@214: 肩を組んで é um com o braço no ombro do outro; "de braço dado" descreve outra pose.
* `_KIFK_0004A`@103: "hoje" fica solto no fim da frase.

## Lidos e mantidos de propósito

* `_KIFK_0000A`@19: o PT não traz o 心配になる ("a ponto de preocupar"), mas o exagero e o sentido ficam.
* `_KIFK_0000A`@137: "seu!" para てめ～っ, insulto cortado, como em `BKIR_0015A`@151 ("Sua...!").
* `_KIFK_0000A`@141 a @143 e `_KIFK_0002A`@109: "a fulana" para ヤツ, conforme a `NT:` da cena.
* `_KIFK_0002A`@41: "O quê?" para なんです？, forma usada no projeto (`_FAYA_0024A`@82).
* `_KIFK_0002A`@47: "Não lê o clima" para 空気読まねー, como em `_IYAM_0006A`@154.
* `_KIFK_0003A`@75: "Apaga! Essa foto!" mantém a inversão do JP.
* `_KIFK_0003A`@182 e `_KIFK_0004A`@88: "Mesmo assim" (にしても) e "Pensando bem" (そういや), padrões do projeto.
* `_KIFK_0003A`@213: "no desespero" para やけくそ, como em `GIFG_0016A`@149.

## Propostas

### `_KIFK_0000A`

**L3-913** · MÉDIA · `_KIFK_0000A`@112 · narração (Kyousuke)

- JP: ふざけんなよ、あのクソガキ。
- EN: Stop fooling around, that brat.
- ES: Deja de tomarle el pelo, esa mocosa.
- Atual: Não brinca, aquela pirralha.
- Proposta: **Tá de brincadeira, aquela pirralha.**
- Layout: 1>1 cx; 1 lin; 300
- Motivo: ふざけんなよ é a irritação dele com o atraso. "Não brinca" em PT exprime surpresa ("não acredito!") ou é uma ordem, e não se liga a "aquela pirralha". O projeto já trata a expressão como bronca em `BKIR_0033T`@195 ("Para de brincadeira").

**L3-914** · MÉDIA · `_KIFK_0000A`@162 · 京介

- JP: あ、ああああ、あやせ！？　どうしてここに！？
- EN: Kyousuke「A... A-A-A-A-Ayase?! Why are you here?!」
- ES: 「A... A-A-A-A-Ayase?! Por qué estás aquí?!」
- Atual: A, a-a-a-Ayase!? Como você tá aqui!?
- Proposta: **A, a-a-a-Ayase!? Por que você tá aqui!?**
- Layout: 1>1 cx; 1 lin; 365
- Motivo: どうしてここに = por que ela está ali (EN "Why are you here?!", ES "Por qué estás aquí?!"). "Como você tá aqui!?" não é a pergunta que se faz em PT. "Por que você tá aqui" é a forma do projeto para a mesma frase (`_FAYA_0019A`@162, `_EMAN_0030E`@81). O gaguejo fica.

### `_KIFK_0001T`

**L3-915** · LEVE · `_KIFK_0001T`@63 · あやせ

- JP: ううん、別に
- EN: Ayase「No, not really.」
- ES: 「No, en realidad no.」
- Atual: Não, nem.
- Proposta: **Não, não muito.**
- Layout: 1>1 cx; 1 lin; 162
- Motivo: ううん、別に = nega sem dar importância (EN "No, not really"), e a Kanako reclama da falta de interesse na @64. "Não, nem." fica truncado, e a gíria destoa do registro educado da Ayase.

**L3-916** · MÉDIA · `_KIFK_0001T`@74 · あやせ

- JP: え？　何か言いましたか来栖さん？　なになに？　宿題はもう手伝わなくていい？
- EN: Ayase「Eh? What are you talking about, Kurusu-san? What's the matter? You no longer need help with your homework?」
- Atual: Hã? Disse alguma coisa, Kurusu-san? O quê, o quê? Não precisa mais ajudar com a lição de casa?
- Proposta: **Hã? Disse alguma coisa, Kurusu-san? O quê, o quê? Não precisa mais que eu te ajude com a lição de casa?**
- Layout: 1>1 cx; 3 lin; 476 | Hã? Disse alguma coisa, Kurusu-san? O quê, o quê? / Não precisa mais que eu te ajude com a lição / de casa?
- Motivo: Falta o sujeito: "Não precisa mais ajudar" se lê como se a Kanako é que ajudasse. Quem ajuda é a Ayase (EN "You no longer need help with your homework?"), e é essa a ameaça que faz a Kanako ceder na @75.

### `_KIFK_0002A`

**L3-917** · MÉDIA · `_KIFK_0002A`@97 · 京介

- JP: ……げ
- EN: Kyousuke「...Geh.」
- ES: 「...Geh.」
- Atual: ......Eca.
- Proposta: **......Ih.**
- Layout: 1>1 cx; 1 lin; 70
- Motivo: げ é o susto de quem percebe algo ruim, aqui ao ver o que a Ayase atirou (uma lupa, @126). "Eca" é nojo, sentido que a cena não tem. O projeto usa "Ih" para げっ em `FAYA_0002A`@53 e `FAYA_0120E`@21. Par com a L3-919.

**L3-918** · LEVE · `_KIFK_0002A`@113 · 加奈子

- JP: え？　マジで！？　いつの間に！
- EN: Kanako「Eh? Seriously? Since when!」
- ES: 「Eh? En serio? Desde cuando!」
- Atual: Hã? Sério!? Quando!
- Proposta: **Hã? Sério!? Quando foi isso!**
- Layout: 1>1 cx; 1 lin; 268
- Motivo: いつの間に = quando foi que aconteceu, sem ela notar. "Quando!" sozinho fica truncado. O sinal final não muda.

**L3-919** · MÉDIA · `_KIFK_0002A`@118 · 加奈子

- JP: ……げ
- EN: Kanako「...Geh.」
- ES: 「...Geh.」
- Atual: ......Eca.
- Proposta: **......Ih.**
- Layout: 1>1 cx; 1 lin; 70
- Motivo: Mesma interjeição da @97, agora da Kanako ao ver a lupa; ela empalidece de medo na @119, não de nojo. Par com a L3-917.

### `_KIFK_0003A`

**L3-920** · MÉDIA · `_KIFK_0003A`@76 · 京介

- JP: さっきからなに怒ってんのおまえ？　何が気に入らないわけ？
- EN: Kyousuke「Why have you been so angry?  What are you upset about?」
- Atual: O que é que você tá brava faz um tempão? O que não te agrada?
- Proposta: **Por que é que você tá brava esse tempo todo? O que não te agrada?**
- Layout: 1>1 cx; 2 lin; 433 | Por que é que você tá brava esse tempo todo? / O que não te agrada?
- Motivo: Erro de sintaxe: "O que é que você tá brava" não existe em PT; なに怒ってんの pergunta o motivo (EN "Why have you been so angry?"). O projeto usa "Por que você tá brava?" em `GIFG_0033T`@57. "Esse tempo todo" traz o さっきから.

**L3-921** · LEVE · `_KIFK_0003A`@189 · narração (Kyousuke)

- JP: 初めてこいつのライブを観たとき、意外とアイドルの才能があるのかも――なんて思ったもんだけど。
- EN: The first time I saw her live performance I had thought she could be an exceptionally gifted idol.
- Atual: Quando vi o show dela pela primeira vez, pensei que talvez ela tivesse talento pra idol, inesperadamente.
- Proposta: **Quando vi o show dela pela primeira vez, pensei que, por incrível que pareça, ela talvez tivesse talento pra idol.**
- Layout: 1>1 cx; 3 lin; 474 | Quando vi o show dela pela primeira vez, pensei que, / por incrível que pareça, / ela talvez tivesse talento pra idol.
- Motivo: "Inesperadamente", solto no fim, é decalque de 意外と e parece qualificar o pensamento. O sentido é "ao contrário do que se esperaria". "Por incrível que pareça" já é usado em `_JDAI_0006A`@123.

**L3-922** · LEVE · `_KIFK_0003A`@190 · narração (Kyousuke)

- JP: 俺の見る目は、確かだったな。
- EN: In my eyes that was certain.
- ES: A mis ojos eso era seguro.
- Atual: O meu olho tava certo.
- Proposta: **Eu tinha bom olho mesmo.**
- Layout: 1>1 cx; 1 lin; 240
- Motivo: 見る目 = capacidade de avaliar pessoas, e em PT a expressão é "ter bom olho". "O meu olho tava certo" é decalque.

**L3-923** · LEVE · `_KIFK_0003A`@193 · 加奈子

- JP: デュエットしよっぜー♪
- EN: Kanako「Let's do a duetー♪」
- ES: 「Hagamos un dúetoー♪」
- Atual: Vamos fazer dueto♪
- Proposta: **Vamos fazer um dueto♪**
- Layout: 1>1 cx; 1 lin; 236
- Motivo: Falta o artigo: em PT se faz "um dueto" (EN "a duet", ES "un dúeto"). O ♪ fica.

### `_KIFK_0004A`

**L3-924** · LEVE · `_KIFK_0004A`@27 · 加奈子

- JP: おう！
- EN: Kanako「Yeah!」
- ES: 「Sí!」
- Atual: Isso!
- Proposta: **Tô!**
- Layout: 1>1 cx; 1 lin; 46
- Motivo: Responde a "Satisfeita?" (@21). "Isso!" confirma uma afirmação, não responde a essa pergunta. Em `_KIFK_0003A`@196, "Isso!" para おう！ está certo, porque lá ela confirma o que ele disse.
