# Auditoria `revisao_humana/` — Bloco 15 (Cenários extras)

- **Item de aplicação:** `RH_B15` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 7 cenas do Bloco 15 no `MAPA_L3.tsv` (`_JDAI_0000A` a `_JDAI_0007A`)
- **Falas auditadas:** **152** (0 títulos `@1` ignorados).
- **Resultado:** **7 corrigidas**, **145 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 0 (**185 restantes**).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Conferidas todas as falas de `traducao/disco2/revisao_humana/` e de `SEPARADAS_REVISAO_HUMANA.tsv` (`bloco15_p1`, `bloco15_p2` e `bloco15_p3`).
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B15_22DEZ/` — 3 cena(s): `_JDAI_0000A`, `_JDAI_0004A`, `_JDAI_0006A`).

## Correções aplicadas (7)

### RH-B15-01 · LEVE · `_JDAI_0000A`@181 · 桐乃
- **JP:** だ、だったら、お兄ちゃんのことが好きな妹はどうやって気持ちを伝えればいいってのよ！
- **EN:** Kirino「I-In that case, how is a little sister supposed to＿convey her feelings to her beloved Onii-chan!?」
- **Antes:** E-então, como é que uma irmã que gosta do onii-chan vai mostrar o que sente!?
- **Depois:** E-então, como é que uma irmã que gosta do Onii-chan vai mostrar o que sente!?
- **Layout:** 1 cx; [2] lin; 386 u
- **Motivo:** Capitalização padrão de Onii-chan em GLOSSARIO.md §1/§4.

### RH-B15-02 · LEVE · `_JDAI_0000A`@187 · 桐乃
- **JP:** あたしが聞きたいのは、いわゆる一般的なごくフツーのブラコンの妹が、どうやったらお兄ちゃんに気持ちを知ってもらえるかって聞いてるの！
- **EN:** Kirino「What I want to know is, how a so-called typical and＿normal brocon little sister is supposed to get her＿Onii-chan to understand her feelings?」
- **Antes:** O que eu quero saber é como uma irmã brocon dita comum, normalzinha, faz o onii-chan perceber o que ela sente!
- **Depois:** O que eu quero saber é como uma irmã brocon dita comum, normalzinha, faz o Onii-chan perceber o que ela sente!
- **Layout:** 1 cx; [3] lin; 471 u
- **Motivo:** Capitalização padrão de Onii-chan em GLOSSARIO.md §1/§4.

### RH-B15-03 · LEVE · `_JDAI_0004A`@135 · あやせ
- **JP:** そもそも、浮気なんかしたら……殺しますけどね、ふふ
- **EN:** Ayase「Besides, if he was cheating on me... I would kill him.＿Hehe.」
- **Antes:** Aliás, se ele me trair... eu mato, hihi.
- **Depois:** Aliás, se ele me trair... eu mato, fufu.
- **Layout:** 1 cx; [1] lin; 340 u
- **Motivo:** GLOSSARIO.md §1b: ふふ → "fufu", consistente com @287 da mesma cena e com L3-1144/L3-1146/L3-1158.

### RH-B15-04 · MÉDIA · `_JDAI_0004A`@154 · あやせ
- **JP:** 私の好きな人が、先生のような旦那さんになってくれたら素敵だなって思います
- **EN:** Ayase「I think it would be wonderful if he would turn out＿to be a nice husband like you, Sensei.」
- **Antes:** Eu acho que seria maravilhoso se a pessoa de quem eu gosto virasse um marido como o senhor, sensei.
- **Depois:** Eu acho que seria maravilhoso se a pessoa de quem eu gosto virasse um marido como o senhor, professor.
- **Layout:** 1 cx; [3] lin; 480 u
- **Motivo:** Uniformiza 先生 com o resto da cena (@67/@69/@291) e demais _JDAI_*: "professor".

### RH-B15-05 · MÉDIA · `_JDAI_0004A`@164 · あやせ
- **JP:** 先生、恋愛が長続きするための秘訣ってあるんですか？
- **EN:** Ayase「Sensei, is there a secret formula to making love last＿as long as yours?」
- **Antes:** Sensei, existe algum segredo para um amor durar muito?
- **Depois:** Professor, existe algum segredo para um amor durar muito?
- **Layout:** 1 cx; [2] lin; 432 u
- **Motivo:** Uniformiza 先生 com @67/@69/@291 e RH-B15-04.

### RH-B15-06 · MÉDIA · `_JDAI_0006A`@72 · 瀬菜
- **JP:** エヘヘ……じゅる……そ、そう呼ばせているんですね？
- **EN:** Sena「Heheh...*slurp* S-So you want people to call you＿that, huh?」
- **Antes:** Hehe... slurp... e-então o senhor faz os outros te chamarem assim?
- **Depois:** Hehe... slurp... e-então o senhor faz os outros o chamarem assim?
- **Layout:** 1 cx; [2] lin; 332 u
- **Motivo:** Corrige mistura de tratamento ("o senhor" + "te chamarem") na mesma oração.

### RH-B15-07 · LEVE · `_JDAI_0006A`@149 · 瀬菜
- **JP:** ふ、ふふふ……ふふふふふ……こ、これは、レアシチュｋｔｋｒ！！
- **EN:** Sena「Fu-fufufu... fufufufufu... Th-This rare situation has＿come!!」
- **Antes:** Hi, hihihi... hihihihihi... i-isso é situação rara, chegou, chegou!!
- **Depois:** Fu, fufufu... fufufufufu... i-isso é situação rara, chegou, chegou!!
- **Layout:** 1 cx; [2] lin; 416 u
- **Motivo:** GLOSSARIO.md §1b: ふ、ふふふ……ふふふふふ…… → "Fu, fufufu... fufufufufu...", consistente com L3-1146 (@141) da mesma cena.
