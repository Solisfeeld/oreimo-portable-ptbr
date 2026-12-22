# L5: travessões (D1 e D2) e reticências R-A (D2) — 22/12/2026

**Estado: lotes A, B e C APROVADOS pelo Mike e APLICADOS ao fonte em 22/12 (itens `L5_A`, `L5_B`, `L5_C`; 3.480 falas).** O lote D abaixo aguarda aprovação. Normas aprovadas em 17/12. Só muda pontuação: as letras de cada fala são idênticas antes e depois.

| Lote | Conteúdo | Falas D2 | Falas D1 | Como foi conferido |
|---|---|---|---|---|
| A | reticências em que o JP só tem 「……」 curto | 2.911 | 0 | regra automática + amostra aleatória de 40 lida contra o JP |
| B | reticências sem correspondência direta no JP, ou com 「…………」 | 135 | 0 | uma a uma |
| C | travessões (39 trocas de reticências incluídas nas mesmas falas) | 375 | 59 | uma a uma |
| **Total** | | **3.421** | **59** | |

Arquivos: `PROPOSTAS_L5.tsv` (tudo, com JP), `ENTRADA_L5_A/B/C.tsv` (para o aplicador), `RESERVADAS_NAO_PROPOSTAS.tsv`, `EXCECOES_PARA_DECISAO.tsv`, `MANTIDAS.tsv`.

## Regras (coluna `regra`)
- `RA`/`RA_INDIV`: "......" → "..." dentro da frase e no fim; `INICIO`: "..." → "......" no silêncio que abre a fala. 「…………」 no JP mantém "......".
- `P`: pausa → " — ". `T3`: palavra cortada ou correção → "palavra— continuação". `RET`: retomada colada no início. `SENT`: retomada depois de frase, " ——X" → " —X".
- `DOT`: "—." → "—". `BOX`: "─" → "—". `FIM`: espaço antes do travessão final. `MAN_TRAV`: redigida à mão.
- `QUEBRA`: quebra de linha fixada (＿) porque, sem ela, a linha passaria de 480 unidades (26 falas).

## Fora da aplicação
- 122 falas reservadas: D2 90 (G2, G3 e 303 reservadas), D1 32 (fora do escopo, 06/11).
- 4 títulos com reticências (`_BKIR_0022A`, `_CKUR_0022A`, `_EMAN_0009A`, `_FAYA_0023A`): mudam também o envpsp (registros).
- `_GSEN_0022A`@52: com o texto mais curto, a fala passa de 2 caixas para 1 (como no JP); o aplicador recusa mudança no número de caixas.
- `_BKIR_0035A`@116 (frase entre "————"): mantida, é a moldura do JP.
- **Achado no D1:** 176 falas têm "......" no meio ou no fim fora do glossário (113 em `MGIM_0000`, 29 em `LAKA_0000`). A R-A mandava uniformizar só o D2; nada proposto.

Simulação com o aplicador: 3.480 aceitas, 0 recusadas (mesmo número de caixas, até 3 linhas, até 480 unidades).
## Depois da aplicação
- Regressão permanente: `testes/teste_pontuacao_travessao_reticencias.py`, com as 207 exceções uma a uma em `testes/pontuacao_l5_excecoes.tsv` (texto exato e motivo).
- **Lacuna do levantamento, achada pela regressão:** 11 falas do D2 terminam em "—." (a norma diz que não vem ponto depois do travessão). Proposta: só tirar o ponto
  (`ENTRADA_L5_D_COMPLEMENTAR.tsv`). Não estavam nos lotes aprovados; **nada aplicado**.
- As reservadas são 134, e não 122: outras 12 falas reservadas do D2 têm só travessão fora da norma e não tinham entrado na contagem.
