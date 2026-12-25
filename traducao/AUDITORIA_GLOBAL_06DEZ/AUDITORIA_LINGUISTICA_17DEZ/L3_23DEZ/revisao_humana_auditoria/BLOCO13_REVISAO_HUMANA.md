# Auditoria `revisao_humana/` — Bloco 13 (Kanako)

- **Item de aplicação:** `RH_B13` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 24 cenas do Bloco 13 no `MAPA_L3.tsv` (`_KIFK_0017A` a `_KIFK_0039E`)
- **Falas auditadas:** **419** (6 título(s) `@1` ignorado(s) por regra).
- **Resultado:** **14 corrigidas**, **405 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 2 (`_KIFK_0023A`@70 e @71; **191 restantes**).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Conferidas todas as falas de `traducao/disco2/revisao_humana/` e de `SEPARADAS_REVISAO_HUMANA.tsv` (`bloco13_p1`, `bloco13_p2` e `bloco13_p3`).
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B13_22DEZ/` — 8 cena(s): `_KIFK_0017A`, `_KIFK_0022A`, `_KIFK_0023A`, `_KIFK_0027A`, `_KIFK_0029A`, `_KIFK_0030T`, `_KIFK_0031A`, `_KIFK_0032A`).

## Correções aplicadas (14)

### RH-B13-01 · LEVE · `_KIFK_0017A`@282 · 京介
- **JP:** ｛150：うめーっ！　なにコレ！｝
- **EN:** Kyousuke「｛150：Delicious! What IS this?!｝」
- **ES:** 「｛150：Delicioso! Qué ES esto?!｝」
- **Antes:** Que delícia! O que é isto!
- **Depois:** Que delícia! O que é isso!
- **Layout:** 1 cx; [1] lin; 243 u
- **Motivo:** Registro coloquial do Kyousuke para なにコレ！ ("isso" em vez de "isto").

### RH-B13-02 · LEVE · `_KIFK_0022A`@108 · 大介
- **JP:** この大馬鹿者！！　親になにを聞いとるんだおまえは！！
- **EN:** Daisuke「You complete moron!! What do you think you're＿asking your parent!?」
- **Antes:** Seu grande idiota!! O que é que você está perguntando pro seu pai!!
- **Depois:** Seu grande idiota!! O que você está perguntando para o seu pai?!
- **Layout:** 1 cx; [2] lin; 455 u
- **Motivo:** Registro formal do Daisuke: "para o" em vez de "pro" e pontuação interrogativo-exclamativa alinhada à @48 da mesma cena.

### RH-B13-03 · MÉDIA · `_KIFK_0022A`@120 · 大介
- **JP:** ……俺がおまえと同じ年の頃。当時母さんは、俺の後輩でな
- **EN:** Daisuke「...When I was the same age as you, your mother＿was my kouhai.」
- **Antes:** ......Quando eu tinha a sua idade. Na época, a sua mãe era minha kouhai.
- **Depois:** ......Quando eu tinha a sua idade. Na época, a sua mãe era minha caloura.
- **Layout:** 1 cx; [2] lin; 403 u
- **Motivo:** Aplica GLOSSARIO.md §2: 後輩 = "caloura/calouro".

### RH-B13-04 · LEVE · `_KIFK_0023A`@70 · narração
- **JP:** 加奈子が喋るたびに吐息が唇に触れて――
- **EN:** Every time Kanako talks, the breath from her lips＿touches me...
- **Antes:** Cada vez que Kanako falava, sua respiração tocava meus lábios——
- **Depois:** Cada vez que Kanako falava, sua respiração tocava meus lábios—
- **Layout:** 1 cx; [2] lin; 448 u
- **Motivo:** Resolve exceção L5 V5 (reserva: fora do escopo): JP traz apenas um travessão ――.

### RH-B13-05 · LEVE · `_KIFK_0023A`@71 · narração
- **JP:** ――さっきの感触を思い出して。
- **EN:** ...Just remembering that feeling from earlier.
- **ES:** ...Solo con recordar esa sensación de antes.
- **Antes:** ——e me fazia lembrar da sensação de instantes antes.
- **Depois:** —e me fazia lembrar da sensação de instantes antes.
- **Layout:** 1 cx; [1] lin; 466 u
- **Motivo:** Resolve exceção L5 V5 (reserva: fora do escopo): JP traz apenas um travessão ――.

### RH-B13-06 · MÉDIA · `_KIFK_0027A`@29 · 京介
- **JP:** ……というか、顔が近――
- **EN:** Kyousuke「...Wait, why are you getting this clo-」
- **ES:** 「...Espera, por qué te acercas tant-」
- **Antes:** ......Aliás, seu rosto tá perto dem—
- **Depois:** ......Aliás, seu rosto tá perto de—
- **Layout:** 1 cx; [1] lin; 307 u
- **Motivo:** Corrige corte inválido no meio de sílaba ("de-m|ais" -> "de|mais").

### RH-B13-07 · LEVE · `_KIFK_0027A`@44 · 加奈子
- **JP:** 可愛いなぁ、京介は①
- **EN:** Kanako「You're so adorable, Kyousuke①」
- **ES:** 「Eres tan adorable, Kyousuke①」
- **Antes:** Que fofo o Kyousuke①
- **Depois:** Como você é fofo, Kyousuke①
- **Layout:** 1 cx; [1] lin; 290 u
- **Motivo:** Remove decalque de 3ª pessoa falado diretamente ao Kyousuke; preserva glifo ①.

### RH-B13-08 · MÉDIA · `_KIFK_0027A`@47 · 加奈子
- **JP:** なに？　負け惜しみは見苦し
- **EN:** Kanako「What? Don't be such a sore loser.」
- **ES:** 「Qué? No seas tan mal perdedor.」
- **Antes:** Que foi? Perdedor que reclama é feio, vi—
- **Depois:** Que foi? Perdedor que reclama é ridí—
- **Layout:** 1 cx; [1] lin; 361 u
- **Motivo:** Corrige corte inválido no meio do monossílabo "viu" para corte silábico válido "ri-dí|cu-lo", fiel a 見苦し[い].

### RH-B13-09 · MÉDIA · `_KIFK_0029A`@88 · 京介
- **JP:** あいつら、俺と加奈子が付き合うことに反対してる
- **EN:** Kyousuke「Those girls are all opposed to Kanako and I dating.」
- **ES:** 「Esas chicas están todas en contra de que Kanako y yo＿salgamos.」
- **Antes:** Aqueles lá são contra eu e a Kanako namorarmos.
- **Depois:** Aquelas lá são contra eu e a Kanako namorarmos.
- **Layout:** 1 cx; [1] lin; 461 u
- **Motivo:** Corrige gênero: refere-se à Ayase e à Kuroneko, confirmado pela @90 ("Conversei com elas") e EN ("Those girls").

### RH-B13-10 · LEVE · `_KIFK_0030T`@56 · 加奈子
- **JP:** コレなに？
- **EN:** Kanako「What's this?」
- **ES:** 「Qué es esto?」
- **Antes:** Que é isto?
- **Depois:** Que é isso?
- **Layout:** 1 cx; [1] lin; 120 u
- **Motivo:** Registro coloquial da Kanako para コレなに？.

### RH-B13-11 · LEVE · `_KIFK_0030T`@72 · 加奈子
- **JP:** これってよー、エロいゲームだろ？
- **EN:** Kanako「Seriously though, isn't this an ero game?」
- **ES:** 「En serio, no es esto un juego ero?」
- **Antes:** Isto aqui é jogo erótico, né?
- **Depois:** Isso aqui é jogo erótico, né?
- **Layout:** 1 cx; [1] lin; 270 u
- **Motivo:** Registro coloquial da Kanako.

### RH-B13-12 · LEVE · `_KIFK_0030T`@83 · 加奈子
- **JP:** これってよー、エロいゲームだろ？
- **EN:** Kanako「Seriously though, isn't this an ero game?」
- **ES:** 「En serio, no es esto un juego ero?」
- **Antes:** Isto aqui é jogo erótico, né?
- **Depois:** Isso aqui é jogo erótico, né?
- **Layout:** 1 cx; [1] lin; 270 u
- **Motivo:** Mesma fala repetida da @72.

### RH-B13-13 · LEVE · `_KIFK_0031A`@86 · 加奈子
- **JP:** ｛125：おめー、妹いんだろーが｝
- **EN:** Kanako「｛125：You... have a little sister, yet...｝」
- **ES:** 「｛125：Tú... tienes una hermanita, y sin embargo...｝」
- **Antes:** Você tem irmã, pô
- **Depois:** Você tem irmã, pô!
- **Layout:** 1 cx; [1] lin; 186 u
- **Motivo:** Restaura pontuação final antes da @87 em maiúscula.

### RH-B13-14 · LEVE · `_KIFK_0032A`@31 · 麻奈実
- **JP:** わたしが、加奈子ちゃんを、どこに出しても恥ずかしくないお嫁さんにしてあげる
- **EN:** Manami「I'll make you an excellent bride, befitting of anyone＿you marry.」
- **Antes:** Eu vou fazer da Kanako-chan uma noiva que não faz feio em lugar nenhum.
- **Depois:** Eu vou fazer de você uma noiva que não faz feio em lugar nenhum, Kanako-chan.
- **Layout:** 1 cx; [2] lin; 447 u
- **Motivo:** Remove 3ª pessoa falada diretamente à própria Kanako, alinhando à @30 e ao EN ("I'll make you...").
