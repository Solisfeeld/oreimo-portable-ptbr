# L3, bloco 6, parte 4: rota Manami (`_EMAN_0019A`, `_EMAN_0020A`, `_EMAN_0021A`) — 23/12/2026

**Estado: 28 propostas (L3-461 a L3-488, 14 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (item `L3_B6_P4`, `--sem-obj`; 0 recusadas; os dois ramos de cada par aplicados juntos). BLOCO 6 ENCERRADO NO FONTE (34 + 36 + 20 + 28 = 118 unidades). OBJ em memória pendente na etapa local.**

* Lidas: 208 falas L3 (EN e ES onde o arquivo tem) + 3 títulos = 211 registros em `COBERTURA_L3_BLOCO06_P4.tsv`. Cenas: 0019A 60, 0020A 90, 0021A 58.
* **Trechos repetidos** (JP e PT iguais nos dois ramos, conferido por script): `_EMAN_0019A`@N = @N+116 (30 pares), `_EMAN_0020A`@N = @N+112 (45 pares), `_EMAN_0021A`@N = @N+104 (29 pares). Aprovar ou recusar os dois IDs do par juntos.
* Reservadas: 0. T-5: 0.
* Propostas: 28 (0 graves, 10 médias, 18 leves). `ST: rev1` e pontuação do L5 preservados.
* Separadas para revisão humana: nenhuma.
* Títulos: os 3 são iguais no `envpsp.tsv` (tokens 5557, 5561 e 5565); nenhuma proposta.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item.
* Layout: cada proposta medida com `construir.layout` (1 caixa, como o PT vigente, até 3 linhas, até 480 u; maior: 479).
* Na rodada de leitura, `ling_aplicar_17dez.py` e os testes da nuvem não foram rodados, conforme o pedido; foram rodados na aplicação.

Lidos e mantidos de propósito (o mesmo vale para a unidade repetida):

* `_EMAN_0019A`@40, @41 e @105: gênero do turista não confirmado no JP; "turista" e "ao turista" (genérico) ficam, como registra a NT da cena.
* `_EMAN_0019A`@92: "Isso dá muito mais vergonha do que eu imaginava!?", com o "!?" do JP.
* `_EMAN_0020A`@25: "Dezenas de minutos depois" para 数十分後; literal e claro, mesma forma de `_FAYA_0019A`@72.
* `_EMAN_0020A`@27: "esperan—do?" reproduz a quebra de 待ってた――ぜ？ quando ele vê a fantasia.
* `_EMAN_0020A`@54 e `_EMAN_0021A`@94: "o Kyou-chan" em 3ª pessoa carinhosa, sem mistura com "você".
* `_EMAN_0020A`@56: "Mesmo me elogiando tanto" tem sujeito oculto, mas o contexto resolve.
* `_EMAN_0020A`@70: "sei lá" para なんか, no registro do Kyousuke.
* `_EMAN_0020A`@63 e `_EMAN_0021A`@75: mesma frase nas duas cenas, glifo ① preservado.
* `_EMAN_0021A`@15: espaço depois do `......` inicial, pontuação do L5.

## Propostas

### `_EMAN_0019A`

**L3-461 e L3-462** · LEVE · `_EMAN_0019A`@69 e @185 · 麻奈実
- JP: きょうちゃん、写真ならわたしが……
- EN: Kyou-chan, if it's photos, I can...
- ES: Kyou-chan, si es para fotos, yo puedo...
- Atual: Kyou-chan, se for foto, eu...
- Proposta: **Kyou-chan, deixa que eu tiro a foto...**
- Layout: 1>1 cx; 1 lin; 346
- Motivo: 写真ならわたしが = a Manami se oferece para tirar a foto. "Se for foto, eu..." é decalque de 写真なら e não deixa claro o oferecimento, que é o que o Kyousuke recusa na @70 ("vamos tirar uma de nós dois"). As reticências finais ficam.

**L3-463 e L3-464** · LEVE · `_EMAN_0019A`@105 e @221 · narração (Kyousuke)
- JP: 俺は観光客にお礼を言って、カメラを受け取る。
- EN: I thanked the tourist and took my camera back.
- ES: Le agradecí al turista y recuperé mi cámara.
- Atual: Agradeci ao turista e peguei a câmera.
- Proposta: **Agradeci ao turista e peguei a câmera de volta.**
- Layout: 1>1 cx; 1 lin; 418
- Motivo: カメラを受け取る = receber de volta a câmera que tirou a foto dos dois (EN "took my camera back", ES "recuperé mi cámara"). "Peguei a câmera", logo depois de "agradeci ao turista", se lê como se ele tivesse ficado com a câmera do turista.

### `_EMAN_0020A`

**L3-465 e L3-466** · LEVE · `_EMAN_0020A`@49 e @161 · narração (Kyousuke)
- JP: 違和感なく町娘の衣装を着こなす麻奈実……侮れないな。
- EN: Didn't expect the costume to fit her so well, in more ways than one... There's no underestimating her.
- Atual: A Manami veste a roupa de moça do povo com toda a naturalidade... não dá pra subestimar.
- Proposta: **A Manami veste a roupa de moça do povo com toda a naturalidade... ela não é de se subestimar.**
- Layout: 1>1 cx; 2 lin; 479 | A Manami veste a roupa de moça do povo / com toda a naturalidade... ela não é de se subestimar.
- Motivo: 侮れないな fala da Manami (EN "There's no underestimating her"). "Não dá pra subestimar" fica sem objeto. As reticências ficam.

**L3-467 e L3-468** · LEVE · `_EMAN_0020A`@57 e @169 · narração (Kyousuke)
- JP: 麻奈実がそっと俺に手を差し出す。多分ポイントカードをみせてという意味なのだろう。
- EN: She says that, but she's sticking her hand out to me. Probably wants the point card.
- Atual: A Manami me estende a mão de leve. Deve ser pra eu mostrar o cartão de pontos.
- Proposta: **A Manami me estende a mão de mansinho. Deve ser pra eu mostrar o cartão de pontos.**
- Layout: 1>1 cx; 2 lin; 466 | A Manami me estende a mão de mansinho. Deve ser / pra eu mostrar o cartão de pontos.
- Motivo: そっと = discretamente. "De leve" descreve intensidade de toque, e aqui ela só estende a mão. "De mansinho" já traduz そっと em `_BKIR_0015A`@76.

**L3-469 e L3-470** · LEVE · `_EMAN_0020A`@58 e @170 · narração (Kyousuke)
- JP: ……何も出ないって、しっかり出てんじゃん。
- EN: Can't give anything? What's this, then?
- ES: Que no puedes dar nada? Y esto qué es, entonces?
- Atual: ......"Não tem nada", e tem, sim.
- Proposta: **......Diz que não tem nada, mas tem, sim.**
- Layout: 1>1 cx; 1 lin; 359
- Motivo: 何も出ないって、しっかり出てんじゃん = ela diz que não tem nada, mas tem. No PT vigente, a citação ligada por "e" fica truncada e a réplica bem-humorada não se entende de primeira. O `......` inicial fica.

**L3-471 e L3-472** · LEVE · `_EMAN_0020A`@74 e @186 · 京介
- JP: にしても……本当に似合ってるよな……
- EN: Seriously though... that really looks good on you.
- ES: Hablando en serio... eso te queda realmente bien.
- Atual: Mesmo assim... ficou bonito mesmo...
- Proposta: **Mesmo assim... ficou muito bem em você...**
- Layout: 1>1 cx; 1 lin; 402
- Motivo: 似合ってる = a roupa cai bem nela (EN "looks good on you", ES "te queda realmente bien"). "Ficou bonito" não diz em quem, e o PT vigente repete "mesmo" na mesma fala. "Mesmo assim" para にしても é padrão do projeto e fica.

**L3-473 e L3-474** · MÉDIA · `_EMAN_0020A`@81 e @193 · 京介
- JP: 悪代官がやってる定番のあれだよ
- EN: That thing the evil magistrates always do.
- ES: Eso que siempre hacen los magistrados malvados.
- Atual: Aquilo clássico que o magistrado corrupto faz.
- Proposta: **Aquilo que o magistrado corrupto sempre faz.**
- Layout: 1>1 cx; 1 lin; 430
- Motivo: Erro de sintaxe: "aquilo clássico que" junta pronome neutro e adjetivo sem ligação. 定番 = o que ele sempre faz (EN "always do", ES "siempre hacen"). O "aquilo" fica, porque liga a @76 ("fazer aquilo") à @82 ("aquilo de rodar").

**L3-475 e L3-476** · MÉDIA · `_EMAN_0020A`@87 e @199 · 麻奈実
- JP: あの、きょうちゃん？　なんでそんな残念そうな顔してるの？
- EN: Um, Kyou-chan? Why do you look so disappointed?
- ES: Oye, Kyou-chan, por qué te ves tan decepcionado?
- Atual: É, Kyou-chan? Por que essa cara de decepção?
- Proposta: **Ei, Kyou-chan? Por que essa cara de decepção?**
- Layout: 1>1 cx; 1 lin; 435
- Motivo: あの só chama a atenção dele. "É, Kyou-chan?" se lê como concordância ou como pergunta de confirmação. O projeto usa "Hã," para あの em `_EMAN_0005A`@140, mas aqui a fala anterior (@86) já abre com "Hã?".

**L3-477 e L3-478** · LEVE · `_EMAN_0020A`@89 e @201 · 京介
- JP: まあでも、あれだな。そのコスプレに限って言うなら、昔のお前のほうが似合ってたかもな
- EN: Ah, you know, speaking of this cosplay, I think the old you will be better suited for it.
- Atual: Bom, mas é o seguinte. Só nessa fantasia, talvez a você de antigamente ficasse ainda melhor.
- Proposta: **Bom, mas é o seguinte. Só nessa fantasia, talvez você ficasse ainda melhor antigamente.**
- Layout: 1>1 cx; 2 lin; 446 | Bom, mas é o seguinte. Só nessa fantasia, talvez / você ficasse ainda melhor antigamente.
- Motivo: 昔のお前 = você, antigamente. "A você de antigamente" põe artigo em "você", o mesmo problema de L3-71 e L3-157 ("a eu", "o eu de agora"), aprovadas. O Disco 1 usa "a você de agora" na amnésia da Kirino, onde o contraste entre as duas pede a construção; aqui não há isso.

**L3-479 e L3-480** · MÉDIA · `_EMAN_0020A`@91 e @203 · 京介
- JP: なんせ、あの頃の麻奈実は本当に地味だったからなぁ
- EN: I mean, you were really plain back then.
- ES: O sea, eras bien sencillita en ese entonces.
- Atual: Afinal, a Manami daquela época era sem graça de verdade.
- Proposta: **Afinal, naquela época você era sem graça de verdade, Manami.**
- Layout: 1>1 cx; 2 lin; 383 | Afinal, naquela época você era sem graça / de verdade, Manami.
- Motivo: Ele fala com a própria Manami, que reclama na @93 (EN "you were really plain", ES "eras bien sencillita"). A 3ª pessoa soa como se falasse de outra. Vocativo + "você", como em L3-172, L3-334 e L3-419, aprovadas. "Sem graça" (地味) fica.

**L3-481 e L3-482** · LEVE · `_EMAN_0020A`@92 e @204 · 京介
- JP: それこそ、周りの景色に溶け込んで判別できないくらい似合ってたぜ、きっと
- EN: I bet if that happens, you will blend into the background, no one would notice you at all.
- Atual: Ia combinar tanto que ia se misturar com a paisagem, sem dar pra distinguir, com certeza.
- Proposta: **Ia combinar tanto que você ia se misturar com a paisagem e nem ia dar pra te distinguir, com certeza.**
- Layout: 1>1 cx; 3 lin; 432 | Ia combinar tanto que você ia se misturar / com a paisagem e nem ia dar pra te distinguir, / com certeza.
- Motivo: Sem sujeito, quem se mistura com a paisagem parece ser a fantasia; é a Manami (EN "you will blend into the background"). "Sem dar pra distinguir" também fica sem objeto.

### `_EMAN_0021A`

**L3-483 e L3-484** · LEVE · `_EMAN_0021A`@30 e @134 · 麻奈実
- JP: うーん、今からだとだいぶ暗くなっちゃうから、遠出は無理かな？
- EN: Hmm, it's getting dark now, so we probably shouldn't go anywhere too far.
- Atual: Hmm, agora já vai escurecer bastante, ir longe não dá, né?
- Proposta: **Hmm, daqui a pouco já vai estar bem escuro, então ir longe não dá, né?**
- Layout: 1>1 cx; 2 lin; 476 | Hmm, daqui a pouco já vai estar bem escuro, então / ir longe não dá, né?
- Motivo: 今からだと…暗くなっちゃうから: a escuridão é o motivo de não ir longe. O PT vigente junta as duas orações só com vírgula e omite o から; "agora já vai escurecer bastante" também mistura "agora" e futuro.

**L3-485 e L3-486** · MÉDIA · `_EMAN_0021A`@38 e @142 · 京介
- JP: まあ、このままブラブラするのも悪くないと思うけどな。麻奈実は他にどこか回ってみたいところとかあるか？
- EN: Well, I feel like we can just take it easy. Is there anywhere you'd like to visit, Manami?
- Atual: Bom, acho que ficar passeando assim também não é nada mau. Tem mais algum lugar aonde a Manami queira ir?
- Proposta: **Bom, acho que ficar passeando assim também não é nada mau. Tem mais algum lugar aonde você queira ir, Manami?**
- Layout: 1>1 cx; 3 lin; 476 | Bom, acho que ficar passeando assim também / não é nada mau. Tem mais algum lugar aonde você / queira ir, Manami?
- Motivo: Pergunta feita à própria Manami, que responde na @40 (EN "anywhere you'd like to visit, Manami?"). Vocativo + "você", como em L3-172, L3-334 e L3-419, aprovadas.

**L3-487 e L3-488** · MÉDIA · `_EMAN_0021A`@98 e @202 · narração (Kyousuke)
- JP: 受け取ったカードを見ると、最後のマスまで残り一つとなっていた。
- EN: Taking the card back, I notice there's only one space left.
- Atual: Olhando o cartão que recebi, faltava só uma casa para a última.
- Proposta: **Quando olhei o cartão que recebi de volta, só faltava uma casa pra completar.**
- Layout: 1>1 cx; 2 lin; 471 | Quando olhei o cartão que recebi de volta, só faltava / uma casa pra completar.
- Motivo: 最後のマスまで残り一つ = resta uma casa (EN "only one space left"). "Faltava só uma casa para a última" deixa dúvida se restam uma ou duas. "Olhando o cartão..., faltava" também tem gerúndio sem sujeito. A @100 retoma com "encher o cartão inteiro".
