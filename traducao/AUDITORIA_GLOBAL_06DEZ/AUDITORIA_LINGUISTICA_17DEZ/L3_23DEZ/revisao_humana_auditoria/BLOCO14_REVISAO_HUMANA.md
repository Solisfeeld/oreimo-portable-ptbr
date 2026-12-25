# Auditoria `revisao_humana/` — Bloco 14 (Cenários das irmãs da Kuroneko)

- **Item de aplicação:** `RH_B14` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 14 cenas do Bloco 14 no `MAPA_L3.tsv` (`_IYAM_0000A` a `_LTAM_0003A`)
- **Falas auditadas:** **268** (4 título(s) `@1` ignorado(s) por regra; inclui `_LTAM_0000A`@138 e @164 de `L2_22dez/bloco3/SEPARADAS_REVISAO_HUMANA.tsv`).
- **Resultado:** **15 corrigidas**, **253 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 6 (`_LTAM_0000A`@122/@138, `_LTAM_0001A`@91/@349, `_LTAM_0002A`@439/@440; **185 restantes**).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Conferidas todas as falas de `traducao/disco2/revisao_humana/` e de `SEPARADAS_REVISAO_HUMANA.tsv` (`bloco14_p1`, `bloco14_p2` e `bloco14_p3`).
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B14_22DEZ/` — 6 cena(s): `_IYAM_0005A`, `_IYAM_0008E`, `_LTAM_0000A`, `_LTAM_0001A`, `_LTAM_0002A`, `_LTAM_0003A`).

## Correções aplicadas (15)

### RH-B14-01 · LEVE · `_IYAM_0005A`@153 · 京介
- **JP:** えっと……確か、俺に彼女がいるのが誤解だって言っただけ、なんだけど
- **EN:** Kyousuke「Well... I think I said something about it being a＿misunderstanding that I had a girlfriend.」
- **Antes:** Hã... se não me engano, eu só disse que era engano acharem que eu tinha namorada.
- **Depois:** Hã... se não me engano, eu só disse que era um mal-entendido acharem que eu tinha namorada.
- **Layout:** 1 cx; [2] lin; 478 u
- **Motivo:** Aplica GLOSSARIO.md §1: 誤解 = "um mal-entendido".

### RH-B14-02 · LEVE · `_IYAM_0005A`@196 · 日向
- **JP:** いいや、黙らないよ！　ルリ姉は同じ過ちを繰り返すつもり？
- **EN:** Hinata「Oh no, I won't! You think I want Ruri-nee to make＿the same mistake again?」
- **Antes:** Não, não vou ficar quieta! A Ruri-nee vai repetir o mesmo erro?
- **Depois:** Não, não vou ficar quieta! Você vai repetir o mesmo erro, Ruri-nee?
- **Layout:** 1 cx; [2] lin; 391 u
- **Motivo:** Remove decalque de 3ª pessoa falado diretamente à Ruri.

### RH-B14-03 · MÉDIA · `_IYAM_0005A`@268 · 黒猫
- **JP:** つ、
- **EN:** Kuroneko「Da-」
- **ES:** 「Da-」
- **Antes:** Na-
- **Depois:** Na—
- **Layout:** 1 cx; [1] lin; 61 u
- **Motivo:** Corrige hífen "-" por travessão "—" de interrupção conforme norma L5 / GLOSSARIO.md §1.

### RH-B14-04 · LEVE · `_IYAM_0008E`@105 · 瑠璃
- **JP:** っふふ……どう？
- **EN:** Ruri「Fufu... Well?」
- **ES:** 「Fufu... Y bien?」
- **Antes:** Hhfufu... Que tal?
- **Depois:** Fufu... Que tal?
- **Layout:** 1 cx; [1] lin; 150 u
- **Motivo:** Padroniza risada っふふ para "Fufu", conforme GLOSSARIO.md §1b.

### RH-B14-05 · LEVE · `_LTAM_0000A`@122 · narração
- **JP:** まぁ――黒猫はかわいいからな。
- **EN:** No wonder... Kuroneko is cute, after all.
- **ES:** No es de extrañar... después de todo, Kuroneko es linda.
- **Antes:** Bom—a Kuroneko é bonita, né.
- **Depois:** Bom — a Kuroneko é bonita, né.
- **Layout:** 1 cx; [1] lin; 288 u
- **Motivo:** Resolve exceção L5 V1 (reserva: grupo: G2): pausa no meio da frase com espaço dos dois lados.

### RH-B14-06 · LEVE · `_LTAM_0000A`@138 · 桐乃
- **JP:** ……ひなちゃんと、たまちゃんかぁ……じゅるっ
- **EN:** Kirino「...Hina-chan and Tama-chan, huh... *slurp*」
- **ES:** 「...Hina-chan y Tama-chan, eh... *sorbo*」
- **Antes:** ...Hina-chan e Tama-chan, hein... *slurp*
- **Depois:** ......Hina-chan e Tama-chan, hein... *slurp*
- **Layout:** 1 cx; [1] lin; 387 u
- **Motivo:** Resolve exceção L5 R2 (reserva: 303 reservadas): silêncio inicial …… → ...... .

### RH-B14-07 · LEVE · `_LTAM_0001A`@91 · 桐乃
- **JP:** はっ……つ、つい
- **EN:** Kirino「*gasp*... I-It just happened.」
- **ES:** 「*jadeo*... F-Fue sin querer.」
- **Antes:** Ah...... f-foi sem querer.
- **Depois:** Ah... f-foi sem querer.
- **Layout:** 1 cx; [1] lin; 210 u
- **Motivo:** Resolve exceção L5 R1 (reserva: G2): reticências internas …… → ... .

### RH-B14-08 · MÉDIA · `_LTAM_0001A`@106 · 桐乃
- **JP:** ……フゥ……フゥ……
- **EN:** Kirino「...Huff... huff...」
- **ES:** 「...Jadeo... jadeo...」
- **Antes:** ……Huff…… huff……
- **Depois:** ......Huff... huff...
- **Layout:** 1 cx; [1] lin; 155 u
- **Motivo:** Substitui reticências Unicode largas U+2026 proibidas no GLOSSARIO.md §1 pelo padrão L5 (...... inicial e ... interno/final).

### RH-B14-09 · LEVE · `_LTAM_0001A`@349 · 桐乃
- **JP:** 日向ちゃんって言うんだぁ……フヒヒ
- **EN:** Kirino「You're Hinata-chan, eh... Fuhihi.」
- **ES:** 「Así que tú eres Hinata-chan, eh... Fuhihi.」
- **Antes:** Então você se chama Hinata-chan...... Fuhihi.
- **Depois:** Então você se chama Hinata-chan... Fuhihi.
- **Layout:** 1 cx; [1] lin; 394 u
- **Motivo:** Resolve exceção L5 R1 (reserva: G2): reticências internas …… → ... .

### RH-B14-10 · LEVE · `_LTAM_0001A`@437 · 桐乃
- **JP:** お兄ちゃんで！
- **EN:** Kirino「Call me Onii-chan!」
- **ES:** 「Llámame Onii-chan!」
- **Antes:** De onii-chan!
- **Depois:** De Onii-chan!
- **Layout:** 1 cx; [1] lin; 138 u
- **Motivo:** Capitalização padrão de Onii-chan em GLOSSARIO.md §1/§4.

### RH-B14-11 · LEVE · `_LTAM_0002A`@401 · 京介
- **JP:** ま、まだ外明るいしなあ
- **EN:** Kyousuke「I-It's still light out.」
- **ES:** 「T-Todavía hay luz de día.」
- **Antes:** A-Ainda está claro lá fora.
- **Depois:** A-ainda está claro lá fora.
- **Layout:** 1 cx; [1] lin; 245 u
- **Motivo:** Corrige maiúscula indevida após hífen de gagueira.

### RH-B14-12 · LEVE · `_LTAM_0002A`@439 · narração
- **JP:** しかし『夫婦』という設定で『だっこしてください』という台詞が出てくるってことは……
- **EN:** But in a marriage setting, the phrase "carry me"＿comes out when...
- **Antes:** Mas, se no papel de "marido e mulher" surge a fala "me pegue no colo", isso quer dizer que......
- **Depois:** Mas, se no papel de "marido e mulher" surge a fala "me pega no colo", isso quer dizer que...
- **Layout:** 1 cx; [2] lin; 453 u
- **Motivo:** Resolve exceção L5 R1 (reserva: G3) e alinha a citação à fala real @428 ("Me pega no colo.").

### RH-B14-13 · LEVE · `_LTAM_0002A`@440 · narração
- **JP:** まさか……
- **EN:** Don't tell me...
- **ES:** No me digas...
- **Antes:** Não me diga......
- **Depois:** Não me diga...
- **Layout:** 1 cx; [1] lin; 130 u
- **Motivo:** Resolve exceção L5 R1 (reserva: G3): reticências finais …… → ... .

### RH-B14-14 · LEVE · `_LTAM_0003A`@63 · 京介
- **JP:** み、見てわかるだろう？　これは珠希ちゃんのお遊び的なアレでさ
- **EN:** Kyousuke「Y-You should be able to tell from looking. It's a＿game that Tamaki's playing.」
- **Antes:** D-dá pra ver, não dá? Isto aqui é coisa de brincadeira da Tamaki-chan.
- **Depois:** D-dá pra ver, não dá? Isso aqui é coisa de brincadeira da Tamaki-chan.
- **Layout:** 1 cx; [2] lin; 364 u
- **Motivo:** Registro coloquial do Kyousuke.

### RH-B14-15 · LEVE · `_LTAM_0003A`@317 · narração
- **JP:** このおままごとに参加した女の子のうち誰かと、俺は将来、本当に結婚することになるのだが――
- **EN:** Of the girls I played with in this game, I will marry＿one in the future, but...
- **Antes:** Aliás, com uma das garotas que participaram dessa brincadeira de casinha eu vou, no futuro, me casar de verdade—
- **Depois:** Com uma das garotas que participaram dessa brincadeira de casinha eu vou, no futuro, me casar de verdade—
- **Layout:** 1 cx; [3] lin; 446 u
- **Motivo:** Remove redundância "Aliás," logo após @316 ("A propósito."), ausente no JP.
