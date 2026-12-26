# L3, bloco 8, parte 3: rota Ayase (`_FAYA_0011A` a `_FAYA_0014A`) — 23/12/2026

**Estado: 13 propostas (L3-696 a L3-708) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B8_P3`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** Bloco 8 encerrado no fonte: 27 + 17 + 13 = 57 unidades.

* Cobertura: 272 falas L3 + 4 títulos = 276 registros. Cenas: 0011A 107, 0012A 58, 0013T 44, 0014A 63. O `COBERTURA_L3_BLOCO08_P3.tsv` tem 281 linhas: os 276 registros e mais 5 linhas "EXCLUÍDA" (as T-5).
* **Alcance real da leitura:** das 272 falas, 171 estão no `revisao_humana/` e foram só identificadas e separadas pelo script, sem avaliação do texto (na cobertura, linhas "SEPARADA"). As outras 101 foram lidas contra JP, EN e ES (onde há): 0011A 59, 0012A 38, 0013T 1, 0014A 3.
* Reservadas (MAPA_L3): 0.
* T-5 (5), intocadas: `_FAYA_0011A` @85, @204; `_FAYA_0012A` @34, @53; `_FAYA_0014A` @67.
* `revisao_humana/` (177 linhas), todas separadas e sem proposta: 171 falas L3, 3 T-5 (`_FAYA_0011A`@85 e @204, `_FAYA_0014A`@67) e 3 títulos (`_FAYA_0011A`, `_FAYA_0013T`, `_FAYA_0014A`).
* Separadas por critério desta leitura, sem proposta (11): `_FAYA_0012A` @71, @75, @82, @92, @99, @100, @106; `_FAYA_0013T` @97; `_FAYA_0014A` @99, @101, @102. Nenhuma tem erro objetivo.
* Propostas: 13 (0 graves, 5 médias, 8 leves): 0011A 6, 0012A 7, 0013T 0, 0014A 0. `ST: rev1` preservado.
* Pontuação: reticências, travessões e sinal final iguais aos vigentes em todas.
* Títulos: os 4 são iguais no `envpsp.tsv` (tokens 5665, 5669, 5673 e 5677); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 458).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, porque ela não alterava cenas; foram rodados na aplicação.

Lidos e mantidos de propósito:

* `_FAYA_0011A`@54: "só me resta seguir, quietinho", sem objeto; a narração anterior está separada e não foi avaliada.
* `_FAYA_0011A`@110: "D-deixo com você." para ま、任せるよ; o ま、 pode ser gaguejo (EN e ES leem assim) ou "bom,".
* `_FAYA_0011A`@153: "olhava a loja em volta" para キョロキョロと, um pouco solto, mas claro.
* `_FAYA_0011A`@221: "Onii-san..., muito obrigada!" repete a vírgula do JP (……、); é pontuação do L5.
* `_FAYA_0012A`@60: "Tome, chá." para はい、お茶です, seco, mas claro.

## Propostas

### `_FAYA_0011A`

**L3-696** · LEVE · `_FAYA_0011A`@160 · あやせ

- JP: これなんかどうですか？　それともこっちの方が……
- EN: Ayase「What do you think of this? Or maybe this one...」
- ES: 「Qué te parece esto? O tal vez este...」
- Atual: Que tal esta? Ou será que esta...
- Proposta: **Que tal esta? Ou será que é melhor esta aqui...**
- Layout: 1>1 cx; 1 lin; 431
- Motivo: こっちの方が compara as duas roupas ("esta aqui é melhor"). O PT vigente repete "esta" sem dizer qual é a diferença e perde a comparação. A frase continua em aberto.

**L3-697** · MÉDIA · `_FAYA_0011A`@282 · narração (Kyousuke)

- JP: 次にやって来たのは、俺の目にすらひと目で趣味がいいとわかるようなカフェだった。
- EN: The next place we arrived at was a cafe, which in my eyes seemed like quite a classy place.
- Atual: Depois, viemos a um café que até eu percebia à primeira vista que era de bom gosto.
- Proposta: **Depois, viemos a um café de tão bom gosto que até eu percebi à primeira vista.**
- Layout: 1>1 cx; 2 lin; 395 | Depois, viemos a um café de tão bom gosto / que até eu percebi à primeira vista.
- Motivo: "Um café que até eu percebia à primeira vista que era de bom gosto" encadeia dois "que", e a oração trava. 俺の目にすら…わかるような = a ponto de até ele perceber.

**L3-698** · MÉDIA · `_FAYA_0011A`@288 · あやせ

- JP: ここのお店、前から気になっていたんです
- EN: Ayase「I've been curious about this cafe for a while now.」
- ES: 「Tenía curiosidad por este café desde hace un tiempo.」
- Atual: Faz tempo que eu tinha curiosidade sobre este lugar.
- Proposta: **Fazia tempo que eu tinha curiosidade sobre este lugar.**
- Layout: 1>1 cx; 2 lin; 350 | Fazia tempo que eu tinha curiosidade / sobre este lugar.
- Motivo: Erro de tempo verbal: "Faz tempo que eu tinha" mistura presente e imperfeito. 前から気になっていた = já vinha de antes.

**L3-699** · LEVE · `_FAYA_0011A`@289 · narração (Kyousuke)

- JP: あやせは案内された席に付きながら、俺にそう説明してくれた。
- EN: Ayase explained as she guided me towards our seats.
- Atual: Sentando na mesa indicada, a Ayase me explicou.
- Proposta: **Foi o que a Ayase me explicou enquanto se sentava no lugar indicado.**
- Layout: 1>1 cx; 2 lin; 458 | Foi o que a Ayase me explicou enquanto se sentava / no lugar indicado.
- Motivo: A narração retoma a fala da @288 (そう説明してくれた). "Me explicou", sem objeto, fica incompleto, e 席 é o lugar, não a mesa. "Foi o que ela me explicou" já é a forma de FAYA_0003A@498.

**L3-700** · LEVE · `_FAYA_0011A`@300 · あやせ

- JP: ここのおすすめは、チーズケーキらしいですよ？
- EN: Ayase「It seems this cafe is famous for their cheesecake.」
- ES: 「Parece que este café es famoso por su cheesecake.」
- Atual: Parece que a especialidade daqui é a torta de queijo.
- Proposta: **Parece que a especialidade daqui é o cheesecake.**
- Layout: 1>1 cx; 1 lin; 454
- Motivo: Em PT-BR a sobremesa se chama "cheesecake"; "torta de queijo" se lê como torta salgada. O projeto já usa "cheesecake" para チーズケーキ em KIFK_0000A@272, a única outra ocorrência.

**L3-701** · LEVE · `_FAYA_0011A`@306 · narração (Kyousuke)

- JP: どうやら、今日はあやせに目一杯、振り回される一日になりそうだ。
- EN: Looks like I'll be enjoying this day with Ayase to the fullest.
- Atual: Pelo jeito, hoje vai ser um dia de ser arrastado pela Ayase de um lado pro outro.
- Proposta: **Pelo jeito, hoje eu vou passar o dia inteiro sendo arrastado pela Ayase de um lado pro outro.**
- Layout: 1>1 cx; 2 lin; 435 | Pelo jeito, hoje eu vou passar o dia inteiro sendo / arrastado pela Ayase de um lado pro outro.
- Motivo: "Vai ser um dia de ser arrastado" é decalque de 振り回される一日 e repete "ser". O PT vigente também omite 目一杯 (ao máximo), que "o dia inteiro" recupera.

### `_FAYA_0012A`

**L3-702** · LEVE · `_FAYA_0012A`@30 · あやせ

- JP: それはですね……
- EN: Ayase「Oh, that...」
- ES: 「Ah, eso...」
- Atual: É que...
- Proposta: **Quanto a isso...**
- Layout: 1>1 cx; 1 lin; 156
- Motivo: É a resposta a "e o almoço?" (@28), logo antes de ela mostrar a cesta, orgulhosa. "É que..." anuncia uma desculpa. それはですね introduz a explicação (EN "Oh, that...", ES "Ah, eso...").

**L3-703** · LEVE · `_FAYA_0012A`@35 · narração (Kyousuke)

- JP: バスケットの中には、綺麗に盛られたサンドイッチと、何種類かのおかずが詰まっていた。
- EN: Inside the basket were tidily packed sandwiches and various side dishes.
- Atual: Dentro da cesta, sanduíches arrumados com capricho e vários tipos de acompanhamento.
- Proposta: **Dentro da cesta havia sanduíches arrumados com capricho e vários tipos de acompanhamento.**
- Layout: 1>1 cx; 2 lin; 443 | Dentro da cesta havia sanduíches arrumados / com capricho e vários tipos de acompanhamento.
- Motivo: A frase do JP é completa (詰まっていた); o PT vigente fica sem verbo. Mesmo critério de L3-164, aprovada.

**L3-704** · MÉDIA · `_FAYA_0012A`@38 · 京介

- JP: じゃあ、いただきます
- EN: Kyousuke「Okay, I'm digging in!」
- ES: 「Bien, a comer!」
- Atual: Então, com licença.
- Proposta: **Então, itadakimasu.**
- Layout: 1>1 cx; 1 lin; 190
- Motivo: いただきます é a fórmula dita antes de comer. "Com licença", em resposta a "Pode comer.", se lê como pedido para se retirar. O Disco 1 mantém "itadakimasu" nas duas falas que encontrei com a fórmula (EMAN_0030A@204 e EMAN_0090E@37).

**L3-705** · LEVE · `_FAYA_0012A`@41 · 京介

- JP: これ、もしかしてお前が？
- EN: Kyousuke「Did... Did you make these?」
- ES: 「Los... hiciste tú?」
- Atual: Isto aqui, será que foi você?
- Proposta: **Isto aqui, por acaso foi você que fez?**
- Layout: 1>1 cx; 1 lin; 349
- Motivo: "Será que foi você?" deixa a pergunta sem o que ela fez e soa como acusação. O JP omite o verbo, mas EN e ES ("hiciste") confirmam. もしかして = "por acaso".

**L3-706** · MÉDIA · `_FAYA_0012A`@47 · あやせ

- JP: 勿論です。まあ、ちょっとはお母さんに手伝って もらっちゃいましたけど
- EN: Ayase「Of course. Well, I did receive a bit of my mother's help though.」
- Atual: Claro. Bom, a minha mãe me ajudou um pouquinho, mas.
- Proposta: **Claro. Bom, se bem que a minha mãe me ajudou um pouquinho.**
- Layout: 1>1 cx; 2 lin; 449 | Claro. Bom, se bem que a minha mãe me ajudou / um pouquinho.
- Motivo: O PT vigente fecha com ", mas." solto, sem complemento (mesmo achado de L3-102, L3-133 e L3-143, aprovadas). "Se bem que" mantém a ressalva do けど. O ponto final fica.

**L3-707** · MÉDIA · `_FAYA_0012A`@61 · narração (Kyousuke)

- JP: 俺は慌てて、あやせがくれた水筒のお茶で喉に詰まった唐揚げを流し込む。
- EN: As I was choking, I took the thermos with tea from Ayase and drank from it to clear my throat of fried food.
- Atual: Às pressas, desci o frango frito que entalou com o chá da garrafinha que a Ayase me deu.
- Proposta: **Às pressas, tomei o chá da garrafinha que a Ayase me deu, pra fazer descer o frango frito entalado na garganta.**
- Layout: 1>1 cx; 3 lin; 446 | Às pressas, tomei o chá da garrafinha que a Ayase / me deu, pra fazer descer o frango frito entalado / na garganta.
- Motivo: "O frango frito que entalou com o chá" se lê como se o chá tivesse causado o engasgo. No JP, o chá empurra o frango que entalou na garganta (喉に詰まった), detalhe que o PT vigente omite.

**L3-708** · LEVE · `_FAYA_0012A`@128 · narração (Kyousuke)

- JP: あやせは嬉しそうに言うと、手早く後片付けを始める。
- EN: Ayase happily responded as she started putting everything away.
- Atual: A Ayase disse, contente, e começou a arrumar tudo depressa.
- Proposta: **A Ayase disse isso, contente, e começou a arrumar tudo depressa.**
- Layout: 1>1 cx; 2 lin; 449 | A Ayase disse isso, contente, e começou a arrumar / tudo depressa.
- Motivo: "A Ayase disse, contente, e começou" deixa "disse" sem objeto; a narração retoma a fala da @125.
