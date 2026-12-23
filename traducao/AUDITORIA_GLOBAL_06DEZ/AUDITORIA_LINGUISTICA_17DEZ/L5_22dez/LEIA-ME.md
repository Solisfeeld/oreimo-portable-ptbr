# L5: travessões (D1 e D2) e reticências R-A (D2) — 22/12/2026

**Estado: lotes A, B e C APROVADOS pelo Mike e APLICADOS ao fonte em 22/12 (itens `L5_A`, `L5_B`, `L5_C`; 3.480 falas).** Lote D (11 falas) e os 4 títulos: aprovados e aplicados em 22/12 (item `L5_D`). Normas aprovadas em 17/12. Só muda pontuação: as letras de cada fala são idênticas antes e depois.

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
- Regressão permanente: `testes/teste_pontuacao_travessao_reticencias.py`, com as 303 exceções uma a uma em `testes/pontuacao_l5_excecoes.tsv` (texto exato e motivo).
- **Lacuna do levantamento, achada pela regressão:** 11 falas do D2 terminam em "—." (a norma diz que não vem ponto depois do travessão). Proposta: só tirar o ponto
  (`ENTRADA_L5_D_COMPLEMENTAR.tsv`). **Aprovado e aplicado em 22/12 (item `L5_D`).** Em `_GSEN_0024A`@53 e `_KIFK_0009A`@12 o "——" virou "—": o JP tem 「──」/「――」 comum, sem prolongamento.
- As reservadas são 134, e não 122: outras 12 falas reservadas do D2 têm só travessão fora da norma e não tinham entrado na contagem.

## Reticências do D1 (lotes E, F e G APROVADOS e APLICADOS em 23/12: itens `L5_E`, `L5_F`, `L5_G`; 138 falas) — `D1_RETICENCIAS/`
176 falas com "......" no meio ou no fim: 113 inequívocas (lote E; JP só com 「……」 curto, mesmo nº de pausas), 8 de revisão uma a uma (6 propostas no lote F, 2 mantidas),
55 reservadas (fora do escopo do D1, 06/11). Achado inverso, lote G: 19 falas do D1 com "..." onde o silêncio abre a fala, a frase ou ocupa a caixa inteira
(o glossário pede "......"). Simulação com o aplicador: E 113, F 6 e G 19 aceitas, 0 recusadas.

## Travessão duplo (lido uma a uma em 23/12; lotes H e I APROVADOS e APLICADOS em 23/12: itens `L5_H`, `L5_I`; 203 falas) — classificação: `TRAVESSAO_DUPLO_PARA_DECISAO.tsv`
A norma reserva "——" para o prolongamento. As 301 falas com "——" e texto, uma a uma (as 40 caixas só com traços ficam, como no JP):
- 186 inequívocas (D2 172, D1 14; lote H, `ENTRADA_L5_H.tsv`): o JP tem o travessão comum → "—";
- 18 dúvidas (D2 17, D1 1): 17 com recomendação de troca (lote I, `ENTRADA_L5_I.tsv`) e 1 com recomendação de manter;
- 12 prolongamentos e 56 com traço longo no JP (quatro ou mais): ficam;
- 29 reservadas (D2 20, D1 9): só listadas.
Substitui a contagem automática de 22/12 (198), que só olhava falas com dois traços no JP. Simulação: H e I aceitas inteiras, sem mudança no número de caixas.
`_KIFK_0022A`@95 mantida. A regressão permanente ganhou a regra V5 ("——" só com traço longo no JP ou com exceção registrada). **L5 encerrado no fonte.**

## `_GSEN_0022A`@52
Pré-aprovada pelo Mike em 22/12 (2 caixas viram 1, como no JP); entra na etapa local: `AG/ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md` §3.
