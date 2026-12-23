# Auditoria `revisao_humana/` — Bloco 3 (Saori)

- **Item de aplicação:** `RH_B3` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 17 cenas do Bloco 3 no MAPA_L3.tsv (_DSAO_0000A a _DSAO_0016A)
- **Falas auditadas:** **94** (1 título(s) `@1` ignorado(s) por regra).
- **Resultado:** **5 corrigidas**, **89 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 3.
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado.
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B3_22DEZ/`).

## Correções aplicadas (5)

### RH-B3-01 · MEDIA · `_DSAO_0008A`@117 · 沙織
- **JP:** せ、拙者の水着姿にっ……期待していたのでしょう？
- **EN:** Saori「T-Thou were looking forward to thy swimsuit, right?」
- **ES:** 「T-Tú estabas esperando con ansias＿mi traje de baño, cierto?」
- **Antes:** v-você estava esperando ansioso pra ver esta humilde pessoa de maiô, não estava?
- **Depois:** v-você estava esperando ansioso para ver esta humilde pessoa de maiô, não estava?
- **Layout:** 1 cx; [2] lin; 392 u
- **Motivo:** Registro da Saori (ORQUESTRACAO.md §5 / GLOSSARIO.md §4): usar 'para' em vez de 'pra'.

### RH-B3-02 · LEVE · `_DSAO_0008A`@153 · 京介
- **JP:** ……おまえって、某不二子とスリーサイズが同じなんだっけ？
- **EN:** Kyousuke「...Do you have the same measurements as a certain＿Fujiko?」
- **Antes:** ...Você tem as mesmas medidas de certa Fujiko, não tem?
- **Depois:** ......Você tem as mesmas medidas de uma certa Fujiko, não tem?
- **Layout:** 1 cx; [2] lin; 436 u
- **Motivo:** Norma L5 R2 ('...' inicial -> '......'; exceção de reserva resolvida) + 'de uma certa Fujiko' (harmonia com _DSAO_0031A@82).

### RH-B3-03 · LEVE · `_DSAO_0008A`@167 · narração
- **JP:** これを見てまず――
- **EN:** If you're presented with such a view-
- **ES:** Si te presentan semejante vista--
- **Antes:** Ao ver isso, a primeira coisa——
- **Depois:** Ao ver isso, a primeira coisa—
- **Layout:** 1 cx; [1] lin; 268 u
- **Motivo:** Norma L5 V5 ('——' final sem traço longo no JP -> '—'; exceção de reserva resolvida).

### RH-B3-04 · LEVE · `_DSAO_0009A`@82 · narração
- **JP:** ……沙織……あんなところに、三つのほくろがあったんだな。
- **EN:** ...Saori... had three moles there.
- **ES:** ...Saori... tenía tres lunares ahí.
- **Antes:** ...A Saori... tinha três pintinhas naquele lugar.
- **Depois:** ......A Saori... tinha três pintinhas naquele lugar.
- **Layout:** 1 cx; [1] lin; 416 u
- **Motivo:** Norma L5 R2 ('...' inicial -> '......'; exceção de reserva resolvida).

### RH-B3-05 · MEDIA · `_DSAO_0012A`@153 · narração
- **JP:** よく似た特徴ってのは、この前見ちまった胸のほくろのことを言ってるのか。
- **EN:** The resembling feature is the moles on her chest＿which I got a glance at before.
- **Antes:** Com 'características semelhantes', ela deve estar falando daquelas pintas no peito que eu vi outro dia.
- **Depois:** Com "característica parecida", ela deve estar falando daquelas pintas no peito que eu vi outro dia.
- **Layout:** 1 cx; [2] lin; 461 u
- **Motivo:** GLOSSARIO.md §1: aspas duplas em citação externa (não simples) + singular 'característica parecida' ecoando @126 e o JP よく似た特徴.
