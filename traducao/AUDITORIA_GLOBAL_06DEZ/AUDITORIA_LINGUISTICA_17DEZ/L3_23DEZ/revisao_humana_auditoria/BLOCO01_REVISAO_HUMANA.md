# Auditoria `revisao_humana/` — Bloco 1 (rota Kirino, final)

- **Item de aplicação:** `RH_B1` (via `ling_aplicar_17dez.py --sem-obj`)
- **Cenas do bloco no `MAPA_L3.tsv`:** 12 (`_BKIR_0006A`, `_BKIR_0026A` a `_BKIR_0040B`)
- **Escopo auditado:** **241 falas** listadas em `traducao/disco2/revisao_humana/`, `L3_23DEZ/bloco01/SEPARADAS_REVISAO_HUMANA.tsv` e `traducao/disco2/humana/reservadas.tsv` (1 título `@1` ignorado por regra).
- **Resultado:** **7 corrigidas**, **234 mantidas**, **0 recusadas**.
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado.
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B1_22DEZ/`).

## Correções aplicadas (7)

### RH-B1-01 · MEDIA · `_BKIR_0006A`@78 · 桐乃
- **JP:** 最近血が繋がってないと発覚した妹の前で、エッチなゲームの義妹ルートをハダカでプレイしてたって白状してんだよ？
- **EN:** Kirino「You confess to playing the step-sister route of an＿H-game while nude, in front of your sister, who you＿recently found out isn't related to you by blood?」
- **Antes:** Na frente da irmã que acabou de descobrir que não é de sangue, você confessa que jogava pelado a rota da irmã de criação de um jogo erótico?
- **Depois:** Na frente da irmã que há pouco se soube não ser de sangue, você tá confessando que jogava pelado a rota da irmã de criação de um jogo erótico?
- **Layout:** 1 cx; [3] lin; 472 u
- **Motivo:** Remove ambiguidade de sujeito em 'que acabou de descobrir que não é de sangue' (発覚した = veio à tona / se soube) e recupera o progressivo de 白状してんだよ ('você tá confessando').

### RH-B1-02 · LEVE · `_BKIR_0026A`@163 · 桐乃
- **JP:** な、なに……
- **EN:** Kirino「W-What...」
- **ES:** 「Q-Qué...」
- **Antes:** O-o que...
- **Depois:** O-o quê...
- **Layout:** 1 cx; [1] lin; 107 u
- **Motivo:** Erro ortográfico objetivo: 'quê' tônico antes de reticências leva acento circunflexo.

### RH-B1-03 · LEVE · `_BKIR_0026A`@186 · 桐乃
- **JP:** ……っ……ぷぁ
- **EN:** Kirino「......Puah.」
- **ES:** 「......Puah.」
- **Antes:** ......Mm...Puah.
- **Depois:** ......Mm... Puah.
- **Layout:** 1 cx; [1] lin; 152 u
- **Motivo:** Falta espaço após as reticências internas entre duas interjeições (……っ……ぷぁ).

### RH-B1-04 · MEDIA · `_BKIR_0027A`@204 · 桐乃
- **JP:** ――面白いじゃん。何年経とうと、あんたには絶対負けないから
- **EN:** Kirino「...How interesting. No matter how many years pass, I＿definitely won't lose to you.」
- **Antes:** —Gostei. Pode passar quantos anos for, eu não vou perder pra você de jeito nenhum.
- **Depois:** —Gostei. Podem passar quantos anos forem, eu não vou perder pra você de jeito nenhum.
- **Layout:** 1 cx; [2] lin; 445 u
- **Motivo:** Erro objetivo de concordância verbal no PT vigente ('Pode passar quantos anos for' -> plural).

### RH-B1-05 · MEDIA · `_BKIR_0029A`@313 · 桐乃
- **JP:** きりりん大勝利――！！　くひひひひ、ずっ……とその顔が見たかった！！
- **EN:** Kirino「It's Kiririn's overwhelming victory! Kuhihihihi, I've＿al~ways wanted to see that expression!!」
- **Antes:** Vitória esmagadora da Kiririn—!! Kuhihihihi, faz mui... to tempo que eu queria ver essa cara!!
- **Depois:** Vitória esmagadora da Kiririn—!! Kuhihihihi, faz muito... muito tempo que eu queria ver essa cara!!
- **Layout:** 1 cx; [2] lin; 463 u
- **Motivo:** Corrige corte indevido com espaço no meio da palavra 'muito' ('faz mui... to tempo'), mantendo a ênfase de ずっ……と.

### RH-B1-06 · LEVE · `_BKIR_0029A`@539 · 麻奈実
- **JP:** わたしが認めなかったら、桐乃ちゃんと付き合えないね
- **EN:** Manami「If I don't approve it, you can no longer date＿Kirino-chan.」
- **Antes:** Então, se eu não aprovar, você não vai poder namorar a Kirino-chan, né.
- **Depois:** Se eu não aprovar, você não vai poder namorar a Kirino-chan, né.
- **Layout:** 1 cx; [2] lin; 440 u
- **Motivo:** Remove repetição de 'Então,' que não existe no JP e duplica a fala imediatamente anterior (@537 'Então... fufu.').

### RH-B1-07 · MEDIA · `_BKIR_0040B`@43 · きりりん
- **JP:** あたしたちは絶対に別れないんだぞっていう『覚悟』が足りなかったと思うんだなぁ～
- **EN:** Kiririn「I think your "resolution" for us to never be＿separated from each other wasn't enough~.」
- **Antes:** Acho que faltou a "determinação" de que a gente nunca vai terminar~
- **Depois:** Acho que faltou a "determinação" de "a gente nunca vai terminar"~
- **Layout:** 1 cx; [2] lin; 422 u
- **Motivo:** Fala da fada Kiririn citando os protagonistas (っていう『覚悟』): sem aspas, 'a gente' soa como se a própria fada estivesse namorando o jogador.
