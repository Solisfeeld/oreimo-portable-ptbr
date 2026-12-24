# Auditoria `revisao_humana/` — Bloco 12 (Kanako)

- **Item de aplicação:** `RH_B12` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 17 cenas do Bloco 12 no `MAPA_L3.tsv` (`_KIFK_0000A` a `_KIFK_0016A`)
- **Falas auditadas:** **507** (3 título(s) `@1` ignorado(s) por regra).
- **Resultado:** **13 corrigidas**, **494 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 2 (194 restantes).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Conferidas todas as falas de `traducao/disco2/revisao_humana/` e de `SEPARADAS_REVISAO_HUMANA.tsv` (`bloco12_p1`, `bloco12_p2` e `bloco12_p3`).
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B12_22DEZ/` — 8 cena(s): `_KIFK_0002A`, `_KIFK_0003A`, `_KIFK_0004A`, `_KIFK_0005A`, `_KIFK_0006T`, `_KIFK_0007A`, `_KIFK_0008A`, `_KIFK_0009A`).

## Correções aplicadas (13)

### RH-B12-01 · LEVE · `_KIFK_0002A`@73 · 京介
- **JP:** だから、俺と加奈子が付き合うようになったのは、あやせのおかげかもな
- **EN:** Kyousuke「That's why it's all thanks to Ayase that we're dating!」
- **ES:** 「Por eso es que estamos saliendo gracias a Ayase!」
- **Antes:** Então, talvez seja graças à Ayase que eu e a Kanako começamos a namorar.
- **Depois:** Então, talvez seja graças a você que eu e a Kanako começamos a namorar.
- **Layout:** 1 cx; [2] lin; 465 u
- **Motivo:** Remove decalque de 3ª pessoa ("graças à Ayase") falado diretamente para a própria Ayase; em PT-BR natural usa-se "graças a você" (ecoando "G-g-graças... a mim...?" na @75).

### RH-B12-02 · LEVE · `_KIFK_0002A`@76 · 京介
- **JP:** おう。さながらあやせは俺たちのキューピッドってところだ
- **EN:** Kyousuke「Yeah. It's as if Ayase was our Cupid.」
- **ES:** 「Sí. Es como si Ayase fuera nuestro Cupido.」
- **Antes:** É. A Ayase é tipo o nosso cupido.
- **Depois:** É. Você é tipo o nosso cupido.
- **Layout:** 1 cx; [1] lin; 289 u
- **Motivo:** Mesmo ajuste da RH-B12-01: remove 3ª pessoa ("A Ayase") falada diretamente à Ayase.

### RH-B12-03 · LEVE · `_KIFK_0003A`@84 · 加奈子
- **JP:** 昨日もさー、特別大サービスでサンオイルぬらせてやったのによー
- **EN:** Kanako「Like yesterday, I offered to let you oil me...」
- **ES:** 「Como ayer, ofrecí dejarte ponerme aceite...」
- **Antes:** Ontem também, pô, te fiz o maior favor deixando você passar óleo bronzeador em mim, e mesmo assim......
- **Depois:** Ontem também, pô, te fiz o maior favor deixando você passar óleo bronzeador em mim, e mesmo assim...
- **Layout:** 1 cx; [3] lin; 459 u
- **Motivo:** Resolve exceção L5 R1 (`reserva: G3`): reticências finais reduzidas de "......" para "...".

### RH-B12-04 · MÉDIA · `_KIFK_0003A`@86 · 加奈子
- **JP:** 超めんどくさそうにぬってたし。ちっともドキドキしてなかったじゃん
- **EN:** Kanako「It looked like a total bother to you!  And you didn't＿even get excited...」
- **Antes:** Você passou o óleo com uma cara de quem estava com um saco enorme. Nem sentiu o coração disparar...
- **Depois:** Você passou o óleo com a maior cara de má vontade. Nem sentiu o coração disparar...
- **Layout:** 1 cx; [2] lin; 413 u
- **Motivo:** Corrige expressão inadequada/ambígua ("estava com um saco enorme") para 超めんどくさそうに (EN "looked like a total bother"); mantém o registro coloquial da Kanako.

### RH-B12-05 · LEVE · `_KIFK_0003A`@138 · 加奈子
- **JP:** でも、その……心の準備が……
- **EN:** Kanako「But, that's... my heart's not ready...」
- **ES:** 「Pero, eso es... mi corazón no está listo...」
- **Antes:** Mas, é que...... ainda não tô preparada......
- **Depois:** Mas, é que... ainda não tô preparada...
- **Layout:** 1 cx; [1] lin; 359 u
- **Motivo:** Resolve exceção L5 R1 (`reserva: G3`): reticências internas e finais ajustadas para "...".

### RH-B12-06 · LEVE · `_KIFK_0004A`@34 · narração
- **JP:** 俺が顔を向けると、加奈子は目を瞑って俺を見上げ……
- **EN:** As I turned to face her, Kanako looked up at me＿with her eyes closed and...
- **Antes:** Quando virei o rosto, a Kanako me olhou de baixo, de olhos fechados, e...
- **Depois:** Quando me virei, a Kanako ergueu o rosto pra mim, de olhos fechados, e...
- **Layout:** 1 cx; [2] lin; 462 u
- **Motivo:** Corrige "me olhou de baixo, de olhos fechados" (contradição literal de olhar com olhos fechados); 俺を見上げ = erguer o rosto na direção dele.

### RH-B12-07 · LEVE · `_KIFK_0005A`@156 · きらら
- **JP:** ほぁ～……おにぃちゃんが、加奈子ちゃんの彼氏さんなんですかぁ？
- **EN:** Kirara「Whoa~... Is Onii-chan Kanako-chan's boyfriend?」
- **ES:** 「Whoa~... Onii-chan es el novio de Kanako-chan?」
- **Antes:** Ohh~... o onii-chan é o namorado da Kanako-chan?
- **Depois:** Oh~... o Onii-chan é o namorado da Kanako-chan?
- **Layout:** 1 cx; [1] lin; 470 u
- **Motivo:** Uniformiza capitalização de "Onii-chan" com o restante da mesma cena (_KIFK_0005A@133, @158 e @226).

### RH-B12-08 · MÉDIA · `_KIFK_0006T`@36 · 加奈子
- **JP:** ……加奈子より、姉貴の方が好みなのかよ
- **EN:** Kanako「Seems like Aneki suits your taste more than I do.」
- **ES:** 「Parece que la Aneki se adapta a tu gusto más que yo.」
- **Antes:** ......Você prefere a Aneki em vez da Kanako, é?
- **Depois:** ......Você prefere a minha irmã em vez da Kanako, é?
- **Layout:** 1 cx; [1] lin; 477 u
- **Motivo:** Aplica GLOSSARIO.md §4 para 姉貴 da Kanako: "Aneki" só como vocativo, "a minha irmã" em 3ª pessoa (como em _KIFK_0005A@98, _KIFK_0006T@25 e _KIFK_0017A@250).

### RH-B12-09 · LEVE · `_KIFK_0007A`@110 · 彼方
- **JP:** きょーすけく～ん！　見てたよーん♪
- **EN:** Kanata「Kyou-suke-kuuuun! I saw thaaaat~♪」
- **ES:** 「Kyou-suke-kuuuun! Vi esooo~♪」
- **Antes:** Kyou-suke-kuuun! Eu vi, hein~♪
- **Depois:** Kyousuke-kuuun! Eu vi, hein~♪
- **Layout:** 1 cx; [1] lin; 298 u
- **Motivo:** Remove hífen decalcado do EN ("Kyou-suke-kuuun!"), uniformizando com Kyousuke-kun em _KIFK_0007A@177 e _KIFK_0008A@120.

### RH-B12-10 · LEVE · `_KIFK_0007A`@171 · 彼方
- **JP:** きょーすけくん！　見てたよ！
- **EN:** Kanata「Kyou-suke-kun! I saw that!」
- **ES:** 「Kyou-suke-kun! Vi eso!」
- **Antes:** Kyou-suke-kun! Eu vi, hein!
- **Depois:** Kyousuke-kun! Eu vi, hein!
- **Layout:** 1 cx; [1] lin; 249 u
- **Motivo:** Remove hífen decalcado do EN ("Kyou-suke-kun!"), uniformizando com @177 da mesma cena.

### RH-B12-11 · LEVE · `_KIFK_0008A`@22 · 加奈子
- **JP:** あん？　ウチって……おまえん家のこと？
- **EN:** Kanako「Huh? "My place..." as in your home?」
- **ES:** 「Eh? "Mi casa..." como en tu hogar?」
- **Antes:** Hã? Lá em casa... na sua casa?
- **Depois:** Hã? "Lá em casa"... na sua casa?
- **Layout:** 1 cx; [1] lin; 298 u
- **Motivo:** Aspas em "Lá em casa" para marcar a citação direta da fala @21 do Kyousuke, evitando leitura como a casa da própria Kanako.

### RH-B12-12 · LEVE · `_KIFK_0008A`@130 · narração
- **JP:** 俺が加奈子の両親に会う日も、いつか来るのだろうか。
- **EN:** I wonder if the day when I meet Kanako's parents＿will come someday.
- **Antes:** Será que um dia vai chegar também o dia de eu conhecer os pais da Kanako?
- **Depois:** Será que um dia também vai chegar a hora de eu conhecer os pais da Kanako?
- **Layout:** 1 cx; [2] lin; 436 u
- **Motivo:** Remove repetição "um dia ... o dia" preservando いつか ("um dia") e も ("também").

### RH-B12-13 · MÉDIA · `_KIFK_0009A`@53 · 京介
- **JP:** いま、家の外まで来てもらってるんだ
- **EN:** Kyousuke「I had her come all the way, she's outside the house＿right now.」
- **Antes:** ela já tá aqui fora da casa.
- **Depois:** ela já tá lá fora, em frente de casa.
- **Layout:** 1 cx; [1] lin; 321 u
- **Motivo:** Corrige dêixis espacial ("aqui fora da casa" punha o Kyousuke do lado de fora, mas ele está à mesa dentro de casa com a família; sinalizado na conferência do L3).
