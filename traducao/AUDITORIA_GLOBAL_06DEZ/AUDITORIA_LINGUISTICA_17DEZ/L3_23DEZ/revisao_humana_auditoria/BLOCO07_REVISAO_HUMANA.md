# Auditoria `revisao_humana/` — Bloco 7 (Manami; blocos 5 e 6 conferidos com 0 falas)

- **Item de aplicação:** `RH_B7` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 11 cenas do Bloco 7 no `MAPA_L3.tsv` (`_EMAN_0022A` a `_EMAN_0030E`; somente `_EMAN_0027A` possui unidades em `revisao_humana/` e `SEPARADAS_REVISAO_HUMANA.tsv`). Blocos 5 (`_EMAN_0001A` a `_EMAN_0009A`, incluindo repescagem `bloco05_p1`) e 6 (`_EMAN_0010A` a `_EMAN_0021A`) conferidos com **0** falas em `revisao_humana/` e **0** em `SEPARADAS_REVISAO_HUMANA.tsv`.
- **Falas auditadas:** **14** (0 títulos `@1` ignorados).
- **Resultado:** **4 corrigidas**, **10 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 2 (`_EMAN_0027A`@81 e @222).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado.
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_B7_22DEZ/`).

## Correções aplicadas (4)

### RH-B7-01 · LEVE · `_EMAN_0027A`@74 · 麻奈実
- **JP:** そういえば、その頃にきょうちゃんに裸見られたような……
- **EN:** Manami「Now that you mention it, you saw me naked back＿then...」
- **Antes:** Agora que você falou disso, acho que o Kyou-chan me viu nua naquela época...
- **Depois:** Por falar nisso, acho que o Kyou-chan me viu nua naquela época...
- **Layout:** 1 cx; [2] lin; 457 u
- **Motivo:** Evita misturar "você" e "o Kyou-chan" na mesma frase na fala da Manami (JP そういえば sem pronome) e alinha o trecho repetido com @215 (mesmo id=8733).

### RH-B7-02 · LEVE · `_EMAN_0027A`@81 · 麻奈実
- **JP:** きょうちゃんのえっち……
- **EN:** Manami「Kyou-chan, you're such a perv...」
- **ES:** 「Kyou-chan, eres un pervertido...」
- **Antes:** Kyou-chan, seu pervertido......
- **Depois:** Kyou-chan, seu pervertido...
- **Layout:** 1 cx; [1] lin; 266 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; exceção de reserva G3 resolvida). Par com @222.

### RH-B7-03 · LEVE · `_EMAN_0027A`@215 · 麻奈実
- **JP:** そういえば、その頃にきょうちゃんに裸見られたような……
- **EN:** Manami「Now that you mention it, you saw me naked back＿then...」
- **Antes:** Agora que você falou... acho que naquela época o Kyou-chan me viu nua...
- **Depois:** Por falar nisso, acho que o Kyou-chan me viu nua naquela época...
- **Layout:** 1 cx; [2] lin; 457 u
- **Motivo:** Evita misturar "você" e "o Kyou-chan", remove reticências internas ausentes no JP e alinha o trecho repetido com @74 (mesmo id=8733).

### RH-B7-04 · LEVE · `_EMAN_0027A`@222 · 麻奈実
- **JP:** きょうちゃんのえっち……
- **EN:** Manami「Kyou-chan, you're such a perv...」
- **ES:** 「Kyou-chan, eres un pervertido...」
- **Antes:** Kyou-chan, seu pervertido......
- **Depois:** Kyou-chan, seu pervertido...
- **Layout:** 1 cx; [1] lin; 266 u
- **Motivo:** Norma L5 R1 ('......' final -> '...'; exceção de reserva G3 resolvida). Par com @81.
