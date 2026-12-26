# Etapa L1: aplicação dos lotes 1, 2 e 3 (22/12/2026, modo nuvem)

Autorização: `AG/PROMPT_MIKE_17DEZ_DECISOES_ETAPA2_LINGUISTICA.md` (aprovação) e `AG/PROMPT_MIKE_22DEZ_RETOMADA_NUVEM_LOTES_1_2.md` (aplicação).

**Estado: aprovado editorialmente e aplicado ao fonte. NÃO integrado a ISO, NÃO visto no PPSSPP, NÃO entregue.**

| Item | Falas | D1 | D2 | ST |
|---|---|---|---|---|
| `L1_PROPOSTAS` (as 50 aprovadas) | 50 | 15 | 35 | sem mudança (D1 ok, D2 rev1) |
| `T6` (18 falas do tipo 104; "do jogo anterior" em @240/@261) | 18 | 0 | 18 | rev1 → **ok** |
| `L1_PONTUACAO` (pontuação final) | 51 | 1 | 50 | sem mudança |
| **Lotes 1 e 2** | **119** | 16 | 103 | |
| `L1_LOTE3` (reavaliações; aprovado em 22/12) | 24 | 2 | 22 | sem mudança |
| **Total** | **143** | 18 | 125 | |

- Entradas: `entradas_22dez/*.tsv` e `../lote3_22dez/ENTRADA_LOTE3.tsv`. Resultado por item: `<ITEM>/APLICADAS.tsv` (antes, depois e layout), `RECUSADAS.tsv` (nenhuma), `RESULTADO.json`.
- Registros: `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv` e `traducao/disco1/APROVACOES_EDITORIAIS_D1_CENAS.tsv` (novo).
- Backups: `PF/_HISTORICO/LING_<ITEM>_22DEZ/`.
- T-6 @263 conferida e mantida: "o anterior" fica claro porque a @261, do mesmo ramo, já diz "do jogo anterior".

## Ajuste às normas aprovadas no mesmo dia (R-A e travessão)
- Dentro da frase e em fala suspensa no fim, 「……」 = "...". Foi conferido fala a fala contra o JP: 2 das 50 propostas (L20b, L22f) e as falas de
  pontuação com reticências.
- **Silêncio que abre a frase seguinte, depois de "." "!" "?" (JP 「。……」), fica "......"**, como no D1 (medido em 22/12: 54 casos com
  "......" contra 2 com "..."). Por isso L22l/L22m ficaram como propostas. A mesma regra vale para o L5.
- `_EMAN_0007A`@94/@231: a retomada "— Hã?" passou a "—Hã?" (norma T2).

## Fora da aplicação
- `_CKUR_0007A`@125 (「……い、今は、その」): a caixa seguinte, também da Kuroneko, abre com "......"; a reticência final duplicaria a pausa.
  Foi para o lote 3, que a manteve sem mudança.
- `FAYA_0035A`@288 (L25): "meio esquisita" mantida por decisão do Mike.
- 13 propostas e 4 de pontuação reservadas: não aplicadas.

## Verificação
- Na nuvem, OK: `AG/scripts/testes_parciais_nuvem_22dez.py`, `teste_quebra.py` (73.916/73.916), `teste_area_segura_caixas.py` (37.166/37.166),
  `verificar.py` D1 e D2 (0 problemas). Nenhuma caixa a mais; só linhas PT/NT/ST mudaram.
- **PENDENTE na etapa local** (precisa do RES.DAT): OBJ em memória = `testes/teste_estado_d2_pos_A6.py` completo e
  `testes/teste_dialogos_escala_100.py` completo
  (roteiro: `AG/ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md`); depois, amostra no PPSSPP na ISO de teste consolidada.
- `testes/teste_estado_d2_pos_A6.py`: o elo EDIT passou a aceitar fala 104 (o registro da E2B não traz NT) exigindo que a NT anterior seja
  igual à do backup, cujo sha256 está na cadeia. Nenhuma verificação foi retirada.

## L2, blocos 1 e 2 (aprovados pelo Mike em 22/12; item `L2_B12`)
- 50 falas em 17 cenas `_BKIR` do D2, ST sem mudança. Entrada: `entradas_22dez/L2_BLOCOS_1_2.tsv`; backup: `PF/_HISTORICO/LING_L2_B12_22DEZ/`.
- L2-44 (título de `_BKIR_0016A`): também o envpsp 5137 do D2 (sha256 c3df9080… → fea481a1…; registro `APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`; backup `PF/_HISTORICO/L2_44_ENVPSP_D2_22DEZ/`).
- L2-41 (`_BKIR_0014A`@214): mantido "o senhor", como manda a condição do Mike. Na mesma cena a Ayase usa "o senhor" em 9 falas onde o JP omite o sujeito
  (@85, @147, @154, @171, @221, @242, @253, @282, @293; na @221 ela diz o nome e segue com "o senhor") e "Onii-san" onde o JP diz お兄さん.
- Total aplicado ao fonte: 143 (L1) + 50 (L2) = **193 falas**. Testes da nuvem OK (parciais, quebra 73.916/73.916, área segura 37.166/37.166, `verificar.py` D1/D2 com 0 problemas).

## L2, bloco 3 (aprovado pelo Mike em 22/12; item `L2_B3`)
- 18 falas em 7 cenas `_BKIR` do D2 (L2-51 a L2-68), ST sem mudança. Entrada: `entradas_22dez/L2_BLOCO_3.tsv`; backup: `PF/_HISTORICO/LING_L2_B3_22DEZ/`.
- **L2 encerrado no fonte: 68 falas. Total L1 + L2 = 211 falas.** Testes da nuvem OK; falta a etapa local (OBJ em memória).

## L5, lotes A, B e C (aprovados pelo Mike em 22/12; itens `L5_A`, `L5_B`, `L5_C`)
- 3.480 falas, só pontuação, ST sem mudança: D2 3.421 (A 2.911, B 135, C 375) e D1 59 (C). Entradas: `entradas_22dez/L5_*.tsv`; backups: `PF/_HISTORICO/LING_L5_*_22DEZ/`.
- Regras, exceções e pendências: `../L5_22dez/LEIA-ME.md`. Testes da nuvem OK, com a regressão nova; falta a etapa local (OBJ em memória).

## L5, lote D e 4 títulos (aprovados pelo Mike em 22/12; item `L5_D`)
- 15 unidades do D2 (11 falas sem o ponto depois do travessão; 4 títulos com "..."), ST sem mudança. Os 4 títulos também no `envpsp.tsv` do D2 (tokens 5161, 5317, 5517,
  5721; registro `APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`; backup `PF/_HISTORICO/L5_D_TITULOS_ENVPSP_D2_22DEZ/`).
- `_GSEN_0022A`@52: só pré-aprovada; aplicar na etapa local.

## L5, lotes E, F e G (aprovados pelo Mike em 23/12; itens `L5_E`, `L5_F`, `L5_G`)
- 138 falas do D1 (113 + 6 + 19), só reticências, ST sem mudança; 0 recusadas; backups `PF/_HISTORICO/LING_L5_{E,F,G}_22DEZ/` (o aplicador grava a data fixa de 22/12).
- Lote G conferido no contexto antes de gravar: nenhuma das 7 falas continua a frase da caixa anterior.
- O teste permanente cobre agora as reticências e os títulos dos dois discos.

## L5, lotes H e I (aprovados pelo Mike em 23/12; itens `L5_H`, `L5_I`)
- Travessão duplo → "—": 203 falas (186 + 17; D2 188, D1 15), só o traço (e a quebra ＿ em 2 falas), ST sem mudança; 0 recusadas; backups `PF/_HISTORICO/LING_L5_{H,I}_22DEZ/` (data fixa do aplicador).
- `_KIFK_0022A`@95, as 56 falas com traço longo no JP, os 12 prolongamentos e as 29 reservadas ficaram como estavam.

## L3, bloco 1 (aprovado pelo Mike em 23/12; item `L3_B1`)
- 43 unidades do D2 (41 falas e 2 títulos), ST sem mudança; 0 recusadas; backup `PF/_HISTORICO/LING_L3_B1_22DEZ/` (data fixa do aplicador).
- Os 2 títulos também no `envpsp.tsv` do D2 (tokens 5193 e 5197; registro `APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`; backup `PF/_HISTORICO/L3_B1_TITULOS_ENVPSP_D2_23DEZ/`).
- Testes da nuvem OK; OBJ em memória pendente na etapa local.

## L3, bloco 2 (aprovado pelo Mike em 23/12; item `L3_B2`)
- 27 unidades do D2 (26 falas e 1 título), ST sem mudança; 0 recusadas; backup `PF/_HISTORICO/LING_L3_B2_22DEZ/` (data fixa do aplicador).
- O título também no `envpsp.tsv` do D2 (token 5265; registro `APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`; backup `PF/_HISTORICO/L3_B2_TITULO_ENVPSP_D2_23DEZ/`).
- Testes da nuvem OK; OBJ em memória pendente na etapa local.

## L3, bloco 3, parte 1 (aprovado pelo Mike em 23/12; item `L3_B3_P1`)
- 14 falas do D2 em 7 cenas `_DSAO` (L3-71 a L3-84), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B3_P1_22DEZ/` (data fixa do aplicador). Entrada: `entradas_22dez/L3_B3_P1.tsv`.
- Ajustes aprovados: L3-73 "quando lembro que"; L3-77 "para"; L3-84 termina em "...". Nenhum título; `envpsp.tsv` intocado. OBJ em memória pendente na etapa local.
- Testes da nuvem OK (parciais, quebra 73.916/73.916, área segura 37.166/37.166, pontuação, `verificar.py` D1/D2 com 0 problemas).

## L3, bloco 3, parte 2 (aprovado pelo Mike em 23/12; item `L3_B3_P2`)
- 22 falas do D2 em 5 cenas `_DSAO` (L3-85 a L3-106), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B3_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B3_P2.tsv`.
- Ajustes aprovados: L3-90 "Nós nos dávamos" (1 cx, larg. 396); L3-101 "Ora, ora — que coisa boa de se ouvir." (1 cx, larg. 353); L3-102 fecho "Eu, particularmente, não tenho muito interesse.". Nenhum título; `envpsp.tsv` intocado. Bloco 3 encerrado no fonte (36 unidades). OBJ em memória pendente na etapa local.

## L3, bloco 4, parte 1 (aprovado pelo Mike em 23/12; item `L3_B4_P1`)
- 13 falas do D2 em 3 cenas `_DSAO` (L3-107 a L3-115 e L3-117 a L3-120), ST sem mudança (`rev1`); 1 recusada pelo mantenedor (L3-116, `_DSAO_0018A`@262, mantido "Cuida—"); aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B4_P1.tsv`.
- Ajustes aprovados: L3-107 "será que você..."; L3-111 "Por outro lado, até que dá para dizer que ela é prática e agradável."; L3-109 com `①` preservado. Nenhum título; `envpsp.tsv` intocado. OBJ em memória pendente na etapa local.

## L3, bloco 4, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B4_P2`)
- 16 falas do D2 em 7 cenas `_DSAO` (L3-121 a L3-136), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B4_P2.tsv`.
- Layout: L3-121 1 cx, larg. 478; L3-131 1 cx, larg. 472 com aspas preservadas; L3-132 mantém `......` e `...`. Nenhum título; `envpsp.tsv` intocado. T-5 de `_DSAO_0027A` (@178, @183) intocadas. OBJ em memória pendente na etapa local; partes 3 e 4 pendentes.

## L3, bloco 4, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B4_P3`)
- 12 falas do D2 em 4 cenas `_DSAO` (L3-137 a L3-148), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B4_P3.tsv`.
- Ajuste expresso: L3-148 "Poderia continuar... de onde paramos da outra vez?" (1 cx, larg. 476). L3-140/L3-142 (par casado, travessões do L5) e L3-143 (`......` e ponto final) preservados. 16 reservadas de `_DSAO_0031A` e T-5 (`_DSAO_0029A`@114, `_DSAO_0030A`@119) intocadas. Nenhum título; `envpsp.tsv` intocado. OBJ em memória pendente na etapa local; parte 4 pendente.

## L3, bloco 4, parte 4 (aprovado por autonomia editorial em 23/12; item `L3_B4_P4`)
- 6 falas do D2 em 3 cenas `_DSAO` (L3-149 a L3-154), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_P4_22DEZ/`. Entrada: `entradas_22dez/L3_B4_P4.tsv`.
- Layout: todas em 1 cx; L3-149 larg. 332; L3-154 larg. 450 com aspas e `......` preservados. Nenhum título; `envpsp.tsv` e os 5 `aviso` intocados. BLOCO 4 ENCERRADO NO FONTE (47 aplicadas, 1 recusada L3-116). OBJ em memória pendente na etapa local; bloco 5 (Manami) a ler.

## L3, bloco 5, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B5_P1`)
- 11 falas do D2 em 4 cenas `_EMAN` (L3-155 a L3-165), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B5_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B5_P1.tsv`.
- Layout: todas em 1 cx; L3-160 3 linhas, larg. 455, " — " com espaços; par L3-162/L3-163 (larg. 290 e 218) com `......` inicial preservado. Nenhum título; `envpsp.tsv` intocado. 8 falas T-5 (`_EMAN_0001A`@82; `_EMAN_0003A`@63, @132, @141, @157, @202; `_EMAN_0004A`@86, @162) intocadas. OBJ em memória pendente na etapa local; partes 2 e 3 do bloco 5 pendentes.

## L3, bloco 5, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B5_P2`)
- 44 falas do D2 em 2 cenas (`_EMAN_0005A` 28, `_EMAN_0006A` 16; L3-166 a L3-209, 22 pares em ramos repetidos), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B5_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B5_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-184/L3-185 1 linha, larg. 396, aspas preservadas; L3-190/L3-191 com `—` final preservado; L3-208/L3-209 2 linhas, larg. 475. Nenhum título; `envpsp.tsv` intocado. OBJ em memória pendente na etapa local; parte 3 do bloco 5 pendente.

## L3, repescagem Opus 5.6, bloco 3, recorte 1 (aprovado por autonomia editorial em 23/12; item `L3_B3_R1_OPUS`)
- 11 falas do D2 em 5 cenas (`_DSAO_0000A` 2, `_DSAO_0001A` 1, `_DSAO_0003T` 4, `_DSAO_0005A` 2, `_DSAO_0006A` 2; L3-210 a L3-220), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B3_R1_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B3_R1_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-210 2 linhas, larg. 478; L3-216 1 linha, larg. 477. Nenhum título; `envpsp.tsv` intocado. As 11 unidades de `L3_B3_P1` nestas cenas, as 27 falas separadas e as 2 falas T-5 (`_DSAO_0004A`@139, `_DSAO_0005A`@66) intocadas. OBJ em memória pendente na etapa local; demais recortes da repescagem pendentes.

## L3, repescagem Opus 5.6, bloco 3, recorte 2 (aprovado por autonomia editorial em 23/12; item `L3_B3_R2_OPUS`)
- 17 falas do D2 em 5 cenas (`_DSAO_0007A` 3, `_DSAO_0008A` 6, `_DSAO_0009A` 1, `_DSAO_0010A` 4, `_DSAO_0012A` 3; L3-221 a L3-237), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B3_R2_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B3_R2_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-227, L3-228 e L3-236 2 linhas, larg. 477, 479 e 478. Nenhum título; `envpsp.tsv` intocado. As 13 unidades de `L3_B3_P1`/`L3_B3_P2` nestas cenas, as 47 falas separadas, as 14 falas + 1 título reservados e as 8 falas T-5 intocadas. OBJ em memória pendente na etapa local; demais recortes da repescagem pendentes.

## L3, repescagem Opus 5.6, bloco 3, recorte 3 (aprovado por autonomia editorial em 23/12; item `L3_B3_R3_OPUS`)
- 21 falas do D2 em 4 cenas (`_DSAO_0013A` 1, `_DSAO_0014A` 5, `_DSAO_0015A` 13, `_DSAO_0016A` 2; L3-238 a L3-258), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B3_R3_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B3_R3_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-242 3 linhas, larg. 477; L3-257 2 linhas, larg. 473; L3-255 1 linha, larg. 469. L3-253 troca a vírgula por `...` (norma R-A, aprovada); `♪` (L3-247) e `①` (L3-258) preservados. Nenhum título; `envpsp.tsv` intocado. As 12 unidades de `L3_B3_P2` nestas cenas e as 2 falas T-5 (`_DSAO_0014A`@152, @154) intocadas. REPESCAGEM DO BLOCO 3 ENCERRADA NO FONTE (11 + 17 + 21 = 49 unidades). OBJ em memória pendente na etapa local; demais recortes da repescagem (blocos 4 e 5 parte 1) pendentes.

## L3, repescagem Opus 5.6, bloco 4, recorte 1 (aprovado por autonomia editorial em 23/12; item `L3_B4_R1_OPUS`)
- 14 falas do D2 em 3 cenas (`_DSAO_0017A` 6, `_DSAO_0018A` 4, `_DSAO_0019A` 4; L3-259 a L3-272), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_R1_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B4_R1_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-259 3 linhas, larg. 463; L3-262 1 linha, larg. 467; L3-263 2 linhas, larg. 454; L3-265 1 linha, larg. 452. L3-271 (`_DSAO_0019A`@124) reabre a L3-109, com aprovação expressa ("mana" → "Onee-chan", `GLOSSARIO.md` §4); `①` preservado. Nenhum título; `envpsp.tsv` intocado. As outras 12 unidades de `L3_B4_P1`, a L3-116 recusada (`_DSAO_0018A`@262), as 6 falas separadas, as 3 reservadas e as 3 falas T-5 intocadas. OBJ em memória pendente na etapa local; demais recortes da repescagem (resto do bloco 4 e bloco 5 parte 1) pendentes.

## L3, repescagem Opus 5.6, bloco 4, recorte 2 (aprovado por autonomia editorial em 23/12; item `L3_B4_R2_OPUS`)
- 17 falas do D2 em 5 cenas (`_DSAO_0020A` 7, `_DSAO_0023A` 1, `_DSAO_0025T` 6, `_DSAO_0026A` 1, `_DSAO_0027A` 2; L3-273 a L3-289), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_R2_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B4_R2_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-282 1 linha, larg. 462; L3-276 2 linhas, larg. 459; L3-285 2 linhas, larg. 451. Pares aplicados juntos: L3-276 + L3-278, L3-282 + L3-283, L3-286 + L3-287. `①` (L3-274) e travessão do L5 (L3-288) preservados. Nenhum título; `envpsp.tsv` intocado. As 16 unidades de `L3_B4_P2` e as 2 falas T-5 (`_DSAO_0027A`@178, @183) intocadas. OBJ em memória pendente na etapa local; demais recortes da repescagem (`_DSAO_0028A` em diante do bloco 4 e bloco 5 parte 1) pendentes.

## L3, repescagem Opus 5.6, bloco 4, recorte 3 (aprovado por autonomia editorial em 23/12; item `L3_B4_R3_OPUS`)
- 14 falas do D2 em 3 cenas (`_DSAO_0029A` 5, `_DSAO_0030A` 4, `_DSAO_0031A` 5; L3-290 a L3-303), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_R3_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B4_R3_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-299 2 linhas, larg. 462; L3-303 2 linhas, larg. 455; L3-291 2 linhas, larg. 445; L3-298 2 linhas, larg. 444. Par aplicado junto: L3-300 + L3-301 (mesmo texto nos dois ramos do quiz). Aspas e `——` (L3-291), `......Acho.` (L3-296) e travessão do L5 (L3-298) preservados. Nenhum título; `envpsp.tsv` intocado. As 12 unidades de `L3_B4_P3`, as 16 reservadas de `_DSAO_0031A` (inclusive @223, também T-5) e as T-5 `_DSAO_0029A`@114 e `_DSAO_0030A`@119 intocadas. OBJ em memória pendente na etapa local; demais recortes da repescagem (`_DSAO_0032A` em diante do bloco 4 e bloco 5 parte 1) pendentes.

## L3, repescagem Opus 5.6, bloco 4, recorte 4 (aprovado por autonomia editorial em 23/12; item `L3_B4_R4_OPUS`)
- 15 falas do D2 em 3 cenas (`_DSAO_0032A` 8, `_DSAO_0033A` 4, `_DSAO_0034A` 3; L3-304 a L3-318), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B4_R4_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B4_R4_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-314 1 linha, larg. 472; L3-315 2 linhas, larg. 467; L3-317 2 linhas, larg. 463; L3-310 2 linhas, larg. 451; L3-311 1 linha, larg. 450. Aprovação expressa: L3-310 (JP acima do EN) e L3-315. Travessões do L5 (L3-307, L3-308, L3-316, L3-317) e `......` inicial (L3-314) preservados. `_DSAO_0060B` sem alteração. Nenhum título; `envpsp.tsv` intocado. As 6 unidades de `L3_B4_P4` intocadas. OBJ em memória pendente na etapa local.
- **Repescagem do bloco 4 ENCERRADA NO FONTE: 14 + 17 + 14 + 15 = 60 unidades** (`L3_B4_R1_OPUS` a `L3_B4_R4_OPUS`). Pendente na repescagem: bloco 5 parte 1.

## L3, repescagem Opus 5.6, bloco 5, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B5_P1_OPUS`)
- 18 falas do D2 em 4 cenas (`_EMAN_0001A` 5, `_EMAN_0002T` 3, `_EMAN_0003A` 5, `_EMAN_0004A` 5; L3-319 a L3-336), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B5_P1_OPUS_22DEZ/`. Entrada: `entradas_22dez/L3_B5_P1_OPUS.tsv` (sem escape de aspas).
- Layout: todas em 1 cx; L3-322 3 linhas, larg. 479; L3-331 2 linhas, larg. 479; L3-326 2 linhas, larg. 466; L3-323 2 linhas, larg. 465; L3-330 1 linha, larg. 465. Vocativo + 2ª pessoa: L3-321, L3-326, L3-327, L3-334, L3-335. L3-336: a NT anterior fica e a marca da aprovação vem depois. Pontuação do L5 preservada. Nenhum título; `envpsp.tsv` intocado. As 11 unidades de `L3_B5_P1` (inclusive a L3-159) e as 8 T-5 intocadas. OBJ em memória pendente na etapa local.
- **Repescagem Opus 5.6 ENCERRADA NO FONTE: bloco 3 (49) + bloco 4 (60) + bloco 5 parte 1 (18) = 127 unidades** (`L3_B3_R1_OPUS` a `L3_B3_R3_OPUS`, `L3_B4_R1_OPUS` a `L3_B4_R4_OPUS`, `L3_B5_P1_OPUS`).

## L3, bloco 5, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B5_P3`)
- 34 falas do D2 em 3 cenas (`_EMAN_0007A` 12, `_EMAN_0008T` 12, `_EMAN_0009A` 10; L3-337 a L3-370, 17 pares em ramos repetidos), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B5_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B5_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-343/L3-344 larg. 476; L3-347/L3-348 larg. 470; L3-367/L3-368 larg. 469; L3-351/L3-352 larg. 460. Pontuação do L5 preservada. Nenhum título; `envpsp.tsv` intocado. As 4 T-5 (`_EMAN_0007A`@94/@231, `_EMAN_0008T`@38/@194) intocadas. OBJ em memória pendente na etapa local.
- **Bloco 5 ENCERRADO NO FONTE: 11 + 44 + 34 = 89 unidades da leitura normal** (`L3_B5_P1` a `L3_B5_P3`), mais 18 da repescagem Opus 5.6 na parte 1 (`L3_B5_P1_OPUS`).

## L3, bloco 6, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B6_P1`)
- 34 falas do D2 em 2 cenas (`_EMAN_0010A` 14, `_EMAN_0011A` 20; L3-371 a L3-404, 17 pares em ramos repetidos; `_EMAN_0012A` sem proposta), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B6_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B6_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-399/L3-400 larg. 478; L3-397/L3-398 larg. 469; L3-403/L3-404 larg. 465; L3-383/L3-384 larg. 462. Pontuação do L5 preservada, inclusive o espaço depois do `......` inicial de L3-393/L3-394 e L3-397/L3-398. Títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 6, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B6_P2`)
- 36 falas do D2 em 3 cenas (`_EMAN_0013A` 10, `_EMAN_0014A` 2, `_EMAN_0015T` 24; L3-405 a L3-440, 18 pares em ramos repetidos), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B6_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B6_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-407/L3-408 larg. 476; L3-423/L3-424 larg. 470; L3-431/L3-432 larg. 466; L3-409/L3-410 larg. 465. Pontuação do L5 preservada. As 8 T-5 (`_EMAN_0014A`@17/@59, `_EMAN_0015T`@43/@80/@84/@224/@261/@265), os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 6, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B6_P3`)
- 20 falas do D2 em 3 cenas (`_EMAN_0016A` 12, `_EMAN_0017A` 6, `_EMAN_0018T` 2; L3-441 a L3-460, 10 pares em ramos repetidos), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B6_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B6_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-451/L3-452 larg. 467; L3-443/L3-444 larg. 464; L3-459/L3-460 larg. 464; L3-455/L3-456 larg. 458. Pontuação do L5 preservada. As 4 T-5 (`_EMAN_0016A`@73/@180/@264/@371), os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 6, parte 4 (aprovado por autonomia editorial em 23/12; item `L3_B6_P4`): BLOCO 6 ENCERRADO NO FONTE
- 28 falas do D2 em 3 cenas (`_EMAN_0019A` 4, `_EMAN_0020A` 18, `_EMAN_0021A` 6; L3-461 a L3-488, 14 pares em ramos repetidos), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B6_P4_22DEZ/`. Entrada: `entradas_22dez/L3_B6_P4.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-465/L3-466 larg. 479; L3-483/L3-484 e L3-485/L3-486 larg. 476; L3-487/L3-488 larg. 471; L3-467/L3-468 larg. 466. Pontuação do L5 preservada. Os títulos, as linhas com ① (`_EMAN_0020A`@63, `_EMAN_0021A`@75) e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- Bloco 6: 34 (parte 1) + 36 (parte 2) + 20 (parte 3) + 28 (parte 4) = 118 unidades.

## L3, bloco 7, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B7_P1`)
- 48 falas do D2 em 3 cenas (`_EMAN_0022A` 16, `_EMAN_0023T` 26, `_EMAN_0024A` 6; L3-489 a L3-536, 21 pares em ramos repetidos + 6 avulsas), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B7_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B7_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-531 larg. 478; L3-493/L3-494 larg. 477; L3-491/L3-492 larg. 475; L3-511/L3-512 larg. 469; L3-501/L3-502 larg. 466; L3-533 larg. 465; L3-534 larg. 462. Pontuação do L5 preservada. Os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 7, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B7_P2`)
- 39 falas do D2 em 3 cenas (`_EMAN_0025A` 34, `_EMAN_0026B` 1, `_EMAN_0026E` 4; L3-537 a L3-575, 19 pares em ramos repetidos + 1 avulsa), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B7_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B7_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-574/L3-575 larg. 461; L3-541/L3-542 larg. 459; L3-571 larg. 458; L3-561/L3-562 larg. 457; L3-572/L3-573 larg. 455. Pontuação do L5 preservada. As 4 falas T-5 (`_EMAN_0025A`@66/@373, `_EMAN_0026E`@62/@145), os 2 avisos de interface (`_EMAN_0026B`@104/@106), os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 7, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B7_P3`)
- 46 falas do D2 em 2 cenas (`_EMAN_0027A` 24, `_EMAN_0028A` 22; L3-576 a L3-621, 23 pares em ramos repetidos), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B7_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B7_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-598/L3-599 larg. 478; L3-592/L3-593 larg. 473; L3-580/L3-581 larg. 467; L3-582/L3-583 larg. 465; L3-596/L3-597 larg. 460. Pontuação do L5 preservada; sinal final "!" -> "!?" só em L3-594/L3-595, com aprovação expressa. As 14 reservadas de `_EMAN_0027A` (@74 a @77, @81 a @83, @215 a @218, @222 a @224), os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 7, parte 4 (aprovado por autonomia editorial em 23/12; item `L3_B7_P4`)
- 30 falas do D2 em 2 cenas (`_EMAN_0029E` 4, `_EMAN_0030E` 26; L3-622 a L3-651, 13 pares em ramos repetidos + 4 avulsas), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B7_P4_22DEZ/`. Entrada: `entradas_22dez/L3_B7_P4.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-646/L3-647 larg. 478; L3-623 larg. 475; L3-638/L3-639 larg. 464; L3-650/L3-651 larg. 463; L3-628/L3-629 larg. 461. Pontuação do L5 preservada. As 4 falas T-5 (`_EMAN_0030E`@192/@219/@505/@532), os 5 avisos de interface (`_EMAN_0029E`@108/@110/@114, `_EMAN_0030B`@98/@100), a cena `_EMAN_0030B`, os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- **Bloco 7 encerrado no fonte:** 48 + 39 + 46 + 30 = 163 unidades. Rota Manami concluída no L3 (bloco 5: 89 + bloco 6: 118 + bloco 7: 163 = 370 unidades da leitura normal, mais 18 da repescagem Opus 5.6 = 388).

## L3, bloco 8, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B8_P1`)
- 27 falas do D2 em 4 cenas (`_FAYA_0000A` 13, `_FAYA_0001A` 7, `_FAYA_0002A` 5, `_FAYA_0003A` 2; L3-652 a L3-678; L3-674/L3-675 são par), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B8_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B8_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-660 larg. 477; L3-671 larg. 469; L3-673 larg. 461; L3-654 e L3-665 larg. 459; L3-669 larg. 458; L3-659 larg. 454; L3-668 larg. 452. Pontuação do L5 preservada. As 2 reservadas (`_FAYA_0000A`@215, `_FAYA_0002A`@121), as 5 falas T-5 (`_FAYA_0001A`@102/@111/@199, `_FAYA_0002A`@64/@159), as 80 falas separadas para revisão humana, os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 8, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B8_P2`)
- 17 falas do D2 em 7 cenas (`_FAYA_0004B` 1, `_FAYA_0004E` 2, `_FAYA_0005T` 4, `_FAYA_0007A` 6, `_FAYA_0008B` 2, `_FAYA_0008E` 1, `_FAYA_0010A` 1; L3-679 a L3-695; L3-683/L3-685 são par), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B8_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B8_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-693 larg. 475; L3-690 larg. 469; L3-695 larg. 462; L3-681 larg. 455; L3-689 larg. 454. Pontuação do L5 preservada. As 31 reservadas, as 7 falas T-5, as 103 linhas de `revisao_humana/`, as 60 separadas na leitura, os avisos de interface (`_FAYA_0004B` e `_FAYA_0008B`, @115/@117), as cenas `_FAYA_0006G` e `_FAYA_0009T`, os 9 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- Fora do escopo, para alinhar quando as cenas forem lidas: `_BKIR_0040B`@27, `_FAYA_0026B`@25 e `_IYAM_0007B`@31 (mesma frase da L3-692 ou variante).

## L3, bloco 8, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B8_P3`)
- 13 falas do D2 em 2 cenas (`_FAYA_0011A` 6, `_FAYA_0012A` 7; L3-696 a L3-708), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B8_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B8_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-699 larg. 458; L3-700 larg. 454; L3-706 e L3-708 larg. 449; L3-707 larg. 446 (3 linhas). Pontuação do L5 preservada. As 5 falas T-5 (`_FAYA_0011A`@85/@204, `_FAYA_0012A`@34/@53, `_FAYA_0014A`@67), as 177 linhas de `revisao_humana/`, as 11 separadas na leitura, as cenas `_FAYA_0013T` e `_FAYA_0014A`, os 4 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- **Bloco 8 encerrado no fonte:** 27 + 17 + 13 = 57 unidades (parte 1: L3-652 a L3-678; parte 2: L3-679 a L3-695; parte 3: L3-696 a L3-708).

## L3, bloco 9, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B9_P1`)
- 23 falas do D2 em 7 cenas (`_FAYA_0015A` 6, `_FAYA_0016A` 1, `_FAYA_0017T` 2, `_FAYA_0018A` 1, `_FAYA_0019A` 8, `_FAYA_0020B` 3, `_FAYA_0021A` 2; L3-709 a L3-731; L3-710/L3-721 e L3-724/L3-726 decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B9_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B9_P1.tsv` (sem escape de aspas).
- **Ajuste expresso:** L3-723 (`_FAYA_0019A`@71) aplicada como "Então~, o empresário atual é inútil demais~" (1 cx, larg. 408), no lugar de "quem me empresaria agora".
- Layout: todas em 1 cx, até 3 linhas; L3-727 larg. 477; L3-712 larg. 476; L3-717 larg. 472; L3-720 larg. 463; L3-716 larg. 462; L3-722 larg. 459; L3-729 larg. 442 (3 linhas). Pontuação do L5 preservada; só a L3-719 troca o "?" interno por ".", como aprovado. As 2 reservadas (`_FAYA_0019A`@18/@19), as 10 falas T-5, as 65 linhas de `revisao_humana/`, as 35 separadas na leitura, a cena `_FAYA_0020E`, os avisos de interface (`_FAYA_0020B`@125/@127), os 8 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 9, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B9_P2`)
- 21 falas do D2 em 7 cenas (`_FAYA_0021B` 2, `_FAYA_0022A` 3, `_FAYA_0023A` 4, `_FAYA_0024A` 8, `_FAYA_0025T` 1, `_FAYA_0026B` 2, `_FAYA_0026E` 1; L3-732 a L3-752, sem ajuste), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B9_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B9_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-746 larg. 480 (no limite); L3-743 larg. 479 (3 linhas); L3-739 larg. 478; L3-740 larg. 464 (3 linhas); L3-751 larg. 462. Pontuação do L5 preservada. As 22 reservadas, as 16 falas T-5 (3 nas duas listas), as 118 linhas de `revisao_humana/`, as 20 separadas na leitura, os avisos de interface (`_FAYA_0026B`@115/@117), os 7 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 9, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B9_P3`; encerra o bloco 9)
- 15 falas do D2 em 5 cenas (`_FAYA_0028A` 2, `_FAYA_0029A` 4, `_FAYA_0031B` 2, `_FAYA_0031E` 2, `_FAYA_0033E` 5; L3-753 a L3-767, sem ajuste), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B9_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B9_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-753 larg. 470; L3-765 larg. 457 (3 linhas). Pontuação: só a L3-757 muda o sinal final ("." para "...") e a L3-764 muda pontuação interna, como aprovado. As 103 reservadas, as 6 falas T-5 (2 nas duas listas), as 227 linhas de `revisao_humana/`, as 43 separadas na leitura, os avisos de interface (`_FAYA_0031B`@105/@107, `_FAYA_0033E`@141/@143/@147), os 8 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- Bloco 9: 23 + 21 + 15 = 59 unidades. Rota Ayase (blocos 8 e 9): 57 + 59 = 116 unidades.

## L3, bloco 10, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B10_P1`)
- 25 falas do D2 em 7 cenas (`_GSEN_0001T` 2, `_GSEN_0002A` 7, `_GSEN_0003A` 2, `_GSEN_0004A` 1, `_GSEN_0005T` 3, `_GSEN_0006A` 2, `_GSEN_0007A` 8; L3-768 a L3-792; L3-785/L3-786 e L3-787/L3-788 decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B10_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B10_P1.tsv` (sem escape de aspas).
- **Ajuste expresso:** L3-792 (`_GSEN_0007A`@165) aplicada como "—Ah! É isso, só agora eu fui perceber, hein?" (1 cx, larg. 388), no lugar de "como é que só agora eu percebi?".
- Layout: todas em 1 cx, menos a L3-791, que já ocupava 2 e continua em 2; até 3 linhas por caixa; L3-786 larg. 477 (3 linhas); L3-769 e L3-789 larg. 475; L3-770 larg. 472; L3-778 larg. 464 (3 linhas); L3-781 larg. 462; L3-776 larg. 461 (3 linhas); L3-783 larg. 460 (3 linhas). Pontuação: só a L3-771 muda o sinal final ("?" para "!?") e a L3-776 muda pontuação interna, como aprovado. As 99 reservadas, as 12 falas T-5 (8 nas duas listas), as 100 linhas de `revisao_humana/`, as 26 separadas por critério na leitura, a cena `_GSEN_0000A`, os 8 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- Norma para o resto da rota: a Sena chama o irmão de "Onii-chan" quando fala com ele; em 3ª pessoa, para os outros, "o meu irmão".

## L3, bloco 10, parte 2 (aprovado por autonomia editorial em 23/12; item `L3_B10_P2`)
- 28 falas do D2 em 5 cenas (`_GSEN_0008A` 7, `_GSEN_0009T` 8, `_GSEN_0010A` 5, `_GSEN_0011A` 6, `_GSEN_0012A` 2; L3-793 a L3-820; L3-795/L3-796, L3-804/L3-809 e L3-805/L3-806 decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B10_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B10_P2.tsv` (sem escape de aspas).
- **Ajustes expressos:** L3-801 (`_GSEN_0009T`@57) aplicada como "É... sim. Eu mesma quero fazer tudo o que der." (1 cx, larg. 432); L3-805 (`_GSEN_0009T`@139) aplicada como "Makabe-senpai, você tem o papel importante de modelo, oras." (1 cx, 2 linhas, larg. 422).
- Layout: todas em 1 cx, menos a L3-794, que já ocupava 2 e continua em 2; até 3 linhas por caixa; L3-800 larg. 480 (no limite); L3-798 larg. 479; L3-807 larg. 477; L3-820 larg. 464; L3-816 larg. 463; L3-793 larg. 462 (3 linhas). Pontuação: só a L3-795 muda o sinal final (entra o ponto no lugar de ", mas"), como aprovado. As 27 falas de `revisao_humana/`, as 17 falas T-5 (5 nas duas listas), as 26 separadas por critério na leitura, os 5 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 10, parte 3 (aprovado por autonomia editorial em 23/12; item `L3_B10_P3`; encerra o bloco 10)
- 28 falas do D2 em 3 cenas (`_GSEN_0013T` 8, `_GSEN_0015A` 4, `_GSEN_0016A` 16; L3-821 a L3-848, sem ajuste; L3-833/L3-834/L3-835/L3-840/L3-843/L3-845, "mano" para "Onii-chan", decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B10_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B10_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-846 larg. 480 (no limite); L3-830 larg. 474 (3 linhas); L3-836 larg. 472; L3-837 larg. 468 (3 linhas); L3-845 larg. 464. Pontuação: só a L3-842 muda o sinal final (entra o ponto no lugar de ", mas"), como aprovado. As 18 reservadas (as mesmas do `revisao_humana/`), as 18 falas T-5 (3 nas duas listas), as 26 separadas por critério na leitura, a cena `_GSEN_0014G`, os 4 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- Bloco 10: 25 + 28 + 28 = 81 unidades.

## L3, bloco 11, parte 1 (aprovado por autonomia editorial em 23/12; item `L3_B11_P1`)
- 19 falas do D2 em 6 cenas (`_GSEN_0017T` 6, `_GSEN_0018A` 6, `_GSEN_0019A` 1, `_GSEN_0020T` 2, `_GSEN_0021G` 3, `_GSEN_0022A` 1; L3-849 a L3-867, sem ajuste; L3-850/L3-851 e L3-855/L3-856 decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B11_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B11_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-861 larg. 480 (no limite, 3 linhas); L3-865 larg. 475 (3 linhas); L3-858 larg. 467; L3-851 larg. 464 (3 linhas). Pontuação: em L3-861 e L3-862 sai o ", mas" solto, como aprovado; o ponto final fica. As 14 reservadas (as mesmas do `revisao_humana/`), as 6 falas T-5 (2 nas duas listas), as 79 separadas por critério na leitura, os 6 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 11, parte 2 (aprovado por autonomia editorial em 24/12; item `L3_B11_P2`)
- 25 falas do D2 em 3 cenas (`_GSEN_0023A` 5, `_GSEN_0024A` 9, `_GSEN_0025A` 11; L3-868 a L3-892; a L3-871 com ajuste: "Quem diria... era a pessoa errada."; L3-875, L3-879 e L3-885 a L3-892, "mano"/"maninho" para "Onii-chan", decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B11_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B11_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas, menos a L3-872, que mantém as 2 cx de antes; L3-873 larg. 480 (no limite, 1 linha); L3-889 larg. 465; L3-880 larg. 459 (3 linhas); L3-888 larg. 455 (3 linhas); L3-871 larg. 315. Pontuação: sinal final, reticências e travessões iguais aos de antes. As 19 reservadas, as 21 linhas do `revisao_humana/`, as 45 falas T-5, as 44 separadas por critério na leitura, os 3 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 11, parte 3 (aprovado por autonomia editorial em 24/12; item `L3_B11_P3`; encerra o bloco 11 e a rota Sena)
- 20 falas do D2 em 2 cenas (`_GSEN_0027E` 8, `_GSEN_0029E` 12; L3-893 a L3-912; a L3-910 com ajuste: "Envolvi com cuidado as costas pequenas à minha frente e a trouxe pra perto."; L3-902 a L3-905, "história de namorados", decididas em conjunto), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B11_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B11_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas, menos L3-895, L3-904 e L3-905, que mantêm as 2 cx de antes; L3-901 e L3-911 larg. 475 (3 linhas); L3-894 larg. 466 (3 linhas); L3-893 larg. 463 (3 linhas); L3-904 larg. 462; L3-902 larg. 458; L3-905 larg. 455; L3-910 larg. 362. Pontuação: sinal final, reticências e travessões iguais aos de antes. As 8 reservadas (as mesmas do `revisao_humana/`), a T-5 `_GSEN_0027E`@80, as 61 separadas por critério na leitura, os 4 títulos, os 5 avisos de interface e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- **BLOCO 11 ENCERRADO NO FONTE:** 19 + 25 + 20 = 64 unidades; rota Sena concluída no L3 (bloco 10: 81 + bloco 11: 64 = 145 unidades).

## L3, bloco 12, parte 1 (aprovado por autonomia editorial em 24/12; item `L3_B12_P1`)
- 12 falas do D2 em 5 cenas (`_KIFK_0000A` 2, `_KIFK_0001T` 2, `_KIFK_0002A` 3, `_KIFK_0003A` 4, `_KIFK_0004A` 1; L3-913 a L3-924, sem ajuste; L3-917 e L3-919, "......Ih.", decididas juntas), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B12_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B12_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-916 larg. 476 (3 linhas); L3-921 larg. 474 (3 linhas); L3-920 larg. 433 (2 linhas). Pontuação: sinal final, reticências e travessões iguais aos de antes. As 10 reservadas, a T-5 `_KIFK_0002A`@104, as 188 linhas do `revisao_humana/`, as 18 separadas por critério na leitura, os 5 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 12, parte 2 (aprovado por autonomia editorial em 24/12; item `L3_B12_P2`)
- 27 falas do D2 em 4 cenas (`_KIFK_0005A` 9, `_KIFK_0006T` 3, `_KIFK_0008A` 4, `_KIFK_0009A` 11; `_KIFK_0007A` sem proposta; L3-925 a L3-951, sem ajuste; L3-927 e L3-929, "um mal-entendido", decididas juntas), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B12_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B12_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-938 larg. 465; L3-928 larg. 464; L3-931 larg. 456; L3-949 larg. 451. Pontuação: sinal final, reticências e travessões iguais aos de antes; só a L3-947 muda pontuação interna ("!" para "!?", com motivo registrado). As 3 reservadas, as 6 T-5, as 137 linhas do `revisao_humana/`, as 28 separadas por critério na leitura, os 5 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 12, parte 3 (aprovado por autonomia editorial em 24/12; item `L3_B12_P3`; encerra o bloco 12)
- 17 falas do D2 em 6 cenas (`_KIFK_0010A` 2, `_KIFK_0011A` 3, `_KIFK_0012A` 4, `_KIFK_0014A` 2, `_KIFK_0015A` 3, `_KIFK_0016A` 3; `_KIFK_0013A` sem proposta; L3-952 a L3-968, sem ajuste; a L3-964 repete entre aspas o texto da L3-938, já aplicada), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B12_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B12_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-967 larg. 480; L3-955 larg. 474; L3-960 larg. 473; L3-964 larg. 472. Pontuação: sinal final, reticências, travessões e aspas iguais aos de antes. As 5 T-5, as 107 linhas do `revisao_humana/`, as 32 separadas por critério na leitura, os 7 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- **BLOCO 12 ENCERRADO NO FONTE:** 12 + 27 + 17 = 56 unidades. Auditoria das separadas (`RH_B12`) pendente.

## L3, bloco 13, parte 1 (aprovado por autonomia editorial em 24/12; item `L3_B13_P1`)
- 19 falas do D2 em 5 cenas (`_KIFK_0017A` 6, `_KIFK_0019T` 6, `_KIFK_0020A` 1, `_KIFK_0021A` 1, `_KIFK_0024A` 5; `_KIFK_0018A`, `_KIFK_0022A` e `_KIFK_0023A` sem proposta; L3-969 a L3-987, sem ajuste; L3-979 e L3-980, "cara", decididas juntas), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B13_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B13_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-977 larg. 466; L3-972 larg. 454; L3-979 larg. 437; L3-983 larg. 408. Pontuação: sinal final, reticências, travessões e aspas iguais aos de antes. As 45 reservadas, as 11 T-5, as 137 linhas do `revisao_humana/`, as 33 separadas por critério na leitura, os 8 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 13, parte 2 (aprovado por autonomia editorial em 24/12; item `L3_B13_P2`)
- 22 falas do D2 em 7 cenas (`_KIFK_0025A` 3, `_KIFK_0027A` 4, `_KIFK_0028T` 1, `_KIFK_0029A` 2, `_KIFK_0030T` 1, `_KIFK_0031A` 1, `_KIFK_0032A` 10; `_KIFK_0026A` sem proposta; L3-988 a L3-1009, sem ajuste; L3-993 + L3-997 e L3-1000 + L3-1001 decididas juntas), ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B13_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B13_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-1001 larg. 469; L3-990 larg. 462; L3-993 larg. 453; L3-997 larg. 453. Pontuação: só a L3-999 muda o sinal final ("." para "?") e a L3-996 tira um ponto interno, como aprovado; reticências, travessões e aspas iguais aos de antes. As 100 reservadas, as 15 T-5, as 155 linhas do `revisao_humana/`, as 16 separadas por critério na leitura, os 8 títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.

## L3, bloco 13, parte 3 (aprovado por autonomia editorial em 24/12; item `L3_B13_P3`; encerra o bloco 13)
- 33 falas do D2 em 9 cenas (`_KIFK_0014A` 2, `_KIFK_0029A` 1, `_KIFK_0033T` 7, `_KIFK_0034A` 7, `_KIFK_0035A` 1, `_KIFK_0036A` 2, `_KIFK_0037A` 4, `_KIFK_0038E` 3, `_KIFK_0039E` 6; `_KIFK_0038B` sem proposta): L3-1010 a L3-1036, sem ajuste, e 6 acréscimos de consistência, L3-1037 a L3-1042 (闇天使 = "anjo das trevas" em 5 falas; 兄貴 da Kirino = "Aniki" em `_KIFK_0029A`@239). ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B13_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B13_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-1033 larg. 475; L3-1031 larg. 470; L3-1015 larg. 465; L3-1017 larg. 459. Pontuação: sinal final, reticências, travessões e aspas iguais aos de antes. As linhas do `revisao_humana/`, as T-5, as separadas por critério na leitura, os títulos, os avisos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local.
- **BLOCO 13 ENCERRADO NO FONTE:** 19 + 22 + 33 = 74 unidades. **Rota Kanako concluída no L3:** bloco 12 (56) + bloco 13 (74) = 130 unidades. Auditoria das separadas (`RH_B13`) pendente.

## L3, bloco 14, parte 1 (aprovado por autonomia editorial em 24/12; item `L3_B14_P1`)
- 25 falas do D2 em 8 cenas (`_CKUR_0008A` 1, `_IYAM_0000A` 6, `_IYAM_0001A` 3, `_IYAM_0002A` 8, `_IYAM_0003T` 1, `_IYAM_0004A` 1, `_IYAM_0005A` 4, `_KIFK_0014A` 1): L3-1043 a L3-1065, sem ajuste, e 2 acréscimos de consistência, L3-1066 (`_CKUR_0008A`@156, com L3-1049 + L3-1050) e L3-1067 (`_KIFK_0014A`@49, ククク = "Kukuku", com L3-1044). ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B14_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B14_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-1043 larg. 473; L3-1056 larg. 472; L3-1054 larg. 468; L3-1055 e L3-1065 larg. 464. Pontuação: sinal final, reticências, travessões e aspas iguais aos de antes. As linhas do `revisao_humana/`, as T-5, as separadas por critério na leitura, os títulos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local. Auditoria das separadas (`RH_B14`) pendente.

## L3, bloco 14, parte 2 (aprovado por autonomia editorial em 24/12; item `L3_B14_P2`)
- 19 falas do D2 em 4 cenas (`_IYAM_0006A` 5, `_IYAM_0007E` 2, `_IYAM_0008E` 9, `_LTAM_0000A` 3; `_IYAM_0007B` sem proposta): L3-1068 a L3-1086, 15 como propostas e 4 com ajuste (L3-1070 + L3-1071, "é grave"; L3-1076 + L3-1077, "o meu eu de..."). ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B14_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B14_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-1085 larg. 480; L3-1072 larg. 476; L3-1077 larg. 472; L3-1081 larg. 440. Pontuação: sinal final, reticências, travessões e número de aspas iguais aos de antes. As linhas do `revisao_humana/`, as T-5, as separadas por critério na leitura, os títulos, os avisos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local. Auditoria das separadas (`RH_B14`) pendente.
- **Bloco 14 até aqui:** 25 + 19 = 44 unidades; parte 3 (`_LTAM_0001A` a `_LTAM_0003A`) a ler.

## L3, bloco 14, parte 3 (aprovado por autonomia editorial em 24/12; item `L3_B14_P3`; encerra o bloco 14)
- 21 falas do D2 em 3 cenas (`_LTAM_0001A` 9, `_LTAM_0002A` 4, `_LTAM_0003A` 8): L3-1087 a L3-1107, sem ajuste. ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B14_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B14_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-1095 larg. 462; L3-1101 larg. 457; L3-1099 larg. 447; L3-1089 larg. 435. Pontuação: sinal final, reticências, travessões e aspas iguais aos de antes. As linhas do `revisao_humana/`, as T-5, as separadas por critério na leitura, os títulos, os avisos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local. Auditoria das separadas (`RH_B14`) pendente.
- **BLOCO 14 ENCERRADO NO FONTE:** 25 + 19 + 21 = 65 unidades. Título `_LTAM_0002A`@1 (token 6105) registrado na Issue #2, sem edição.

## L3, bloco 15, parte 1 (aprovado por autonomia editorial em 24/12; item `L3_B15_P1`)
- 16 falas do D2 em 3 cenas (`_JDAI_0000A` 4, `_JDAI_0001A` 6, `_JDAI_0002A` 6): L3-1108 a L3-1122 e L3-1124, a L3-1120 com ajuste ("Não sou seu titio. Chame-me de professor."). ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B15_P1_22DEZ/`. Entrada: `entradas_22dez/L3_B15_P1.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-1117 larg. 480 (no limite); L3-1113 e L3-1119 larg. 465; L3-1120 larg. 400. Pontuação: sinal final, reticências, travessões, aspas e ＿ iguais aos de antes. As linhas do `revisao_humana/`, as T-5, as separadas por critério na leitura, os títulos, os avisos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local. Auditoria das separadas (`RH_B15`) pendente.
- L3-1123 (`_JDAI_0002A`@136) retirada; texto vigente mantido (com ela, o teste de pontuação acusava 1 falha V2).

## L3, bloco 15, parte 2 (aprovado por autonomia editorial em 24/12; item `L3_B15_P2`)
- 20 falas do D2 em 2 cenas (`_JDAI_0003A` 10, em 5 pares; `_JDAI_0004A` 10): L3-1125 a L3-1144, sem ajuste. ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B15_P2_22DEZ/`. Entrada: `entradas_22dez/L3_B15_P2.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 3 linhas; L3-1139 larg. 472; L3-1140 larg. 454; L3-1133 e L3-1134 larg. 453; L3-1136 larg. 441. Pontuação: sinal final, reticências, travessões, aspas e ＿ iguais aos de antes. As linhas do `revisao_humana/`, as T-5, as separadas por critério na leitura, os títulos, os avisos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local. Auditoria das separadas (`RH_B15`) pendente.
- **Bloco 15 até a parte 2:** 16 + 20 = 36 unidades.

## L3, bloco 15, parte 3 (aprovado por autonomia editorial em 24/12; item `L3_B15_P3`)
- 14 falas do D2 em 2 cenas (`_JDAI_0006A` 3, `_JDAI_0007A` 11): L3-1145 a L3-1158, sem ajuste. ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_L3_B15_P3_22DEZ/`. Entrada: `entradas_22dez/L3_B15_P3.tsv` (sem escape de aspas).
- Layout: todas em 1 cx, até 2 linhas; L3-1156 larg. 450; L3-1154 larg. 448; L3-1152 larg. 443; L3-1150 larg. 440. Pontuação: sinal final, número de reticências e de travessões e aspas iguais aos de antes. A linha do `revisao_humana/`, as T-5, as 19 separadas por critério na leitura, os títulos, os avisos e `envpsp.tsv` intocados. OBJ em memória pendente na etapa local. Auditoria das separadas (`RH_B15`) pendente.
- **BLOCO 15 ENCERRADO NO FONTE:** 16 + 20 + 14 = 50 unidades.
- **L3 ENCERRADO NO FONTE em 24/12:** as cenas dos 15 blocos do `MAPA_L3.tsv` foram lidas e as unidades aprovadas estão aplicadas; nada foi validado no jogo. Das 15.338 falas do mapa, 14.022 foram lidas e avaliadas; as outras 1.316 estão em `traducao/disco2/revisao_humana/` e foram só identificadas, sem avaliação do texto. Pendentes: OBJ em memória (etapa local), revisão humana (auditorias `RH_B13`, `RH_B14` e `RH_B15` e as separadas anteriores) e os títulos da Issue #2.

## Auditoria independente L3, blocos 13 (partes 2 e 3), 14 e 15 (24/12; item `AUD_L3_B13_B15`)
- 4 falas do D2 em 3 cenas (`_KIFK_0038E` 1, `_IYAM_0004A` 1, `_JDAI_0002A` 2): `AUD-L3-01` (`L3-1029`), `AUD-L3-02` (`L3-1061`, 闇の眷属 = "da estirpe das trevas"), `AUD-L3-03` (`L3-1119`, registro da Saori + "conselhos de vida") e `AUD-L3-04` (resolve a retida `L3-1123` em `_JDAI_0002A`@136 sem corte no meio de sílaba). ST sem mudança (`rev1`); 0 recusadas; aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_AUD_L3_B13_B15_22DEZ/`. Entrada: `entradas_22dez/AUD_L3_B13_B15.tsv` (sem escape de aspas).
- Exceções L5: **1 removida** de `testes/pontuacao_l5_excecoes.tsv` (`_JDAI_0002A`@136, V2; **193 restantes**).
- Layout: todas em 1 cx, até 2 linhas (`_JDAI_0002A`@68 larg. 463; `_IYAM_0004A`@19 larg. 448; `_KIFK_0038E`@22 larg. 360; `_JDAI_0002A`@136 larg. 358). OBJ em memória pendente na etapa local.

## Auditoria `revisao_humana/`, bloco 13 (24/12; item `RH_B13`)
- 14 falas do D2 em 8 cenas (`_KIFK_0017A` 1, `_KIFK_0022A` 2, `_KIFK_0023A` 2, `_KIFK_0027A` 3, `_KIFK_0029A` 1, `_KIFK_0030T` 3, `_KIFK_0031A` 1, `_KIFK_0032A` 1): **419 falas auditadas** (`405` mantidas, `0` recusadas; 6 títulos `@1` ignorados). ST sem mudança (`rev1`); aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_RH_B13_22DEZ/`. Entrada: `entradas_22dez/RH_B13.tsv`.
- Exceções L5: **2 removidas** (`_KIFK_0023A`@70 e @71, V5; **191 restantes**). Relatório: `L3_23DEZ/revisao_humana_auditoria/BLOCO13_REVISAO_HUMANA.md` + `COBERTURA_RH_BLOCO13.tsv`. OBJ em memória pendente na etapa local.

## Auditoria `revisao_humana/`, bloco 14 (24/12; item `RH_B14`)
- 15 falas do D2 em 6 cenas (`_IYAM_0005A` 3, `_IYAM_0008E` 1, `_LTAM_0000A` 2, `_LTAM_0001A` 4, `_LTAM_0002A` 3, `_LTAM_0003A` 2): **268 falas auditadas** (`253` mantidas, `0` recusadas; 4 títulos `@1` ignorados; inclui `_LTAM_0000A`@138/@164 de `L2_22dez/bloco3/SEPARADAS_REVISAO_HUMANA.tsv`). ST sem mudança (`rev1`); aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_RH_B14_22DEZ/`. Entrada: `entradas_22dez/RH_B14.tsv`.
- Exceções L5: **6 removidas** (`_LTAM_0000A`@122/@138, `_LTAM_0001A`@91/@349, `_LTAM_0002A`@439/@440; **185 restantes**). Relatório: `L3_23DEZ/revisao_humana_auditoria/BLOCO14_REVISAO_HUMANA.md` + `COBERTURA_RH_BLOCO14.tsv`. OBJ em memória pendente na etapa local.

## Auditoria `revisao_humana/`, bloco 15 (24/12; item `RH_B15`; encerra 100% da etapa de texto em nuvem)
- 7 falas do D2 em 3 cenas (`_JDAI_0000A` 2, `_JDAI_0004A` 3, `_JDAI_0006A` 2): **152 falas auditadas** (`145` mantidas, `0` recusadas; 0 títulos `@1`). ST sem mudança (`rev1`); aplicação `--sem-obj`; backup `PF/_HISTORICO/LING_RH_B15_22DEZ/`. Entrada: `entradas_22dez/RH_B15.tsv`.
- Exceções L5: **0 removidas** (**185 restantes**). Relatório: `L3_23DEZ/revisao_humana_auditoria/BLOCO15_REVISAO_HUMANA.md` + `COBERTURA_RH_BLOCO15.tsv`. OBJ em memória pendente na etapa local.
- **ETAPA DE TEXTO EM NUVEM 100% CONCLUÍDA (24/12):** `MAPA_L3.tsv` (15/15 blocos), auditoria independente das Rodadas 84–98 (`AUD_L3_B13_B15`, 4 unid.) e 100% da fila `revisao_humana/` + `SEPARADAS_REVISAO_HUMANA.tsv` (`RH_L2` + `RH_B1` a `RH_B15`: 3850 falas auditadas, 233 corrigidas, 0 pendentes). Pendente apenas etapa local (OBJ em memória, títulos/UI da Issue #2, gráficos/ISOs e eventual L4).
