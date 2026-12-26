# CLAUDE.md — Projeto Oreimo PT-BR (PSP, 2 discos)

Tradução brasileira nova de *Ore no Imouto ga Konna ni Kawaii Wake ga Nai
Portable ga Tsuzuku Wake ga Nai*, **a partir do japonês**. Leia antes de agir:
`STATUS.md` (onde paramos), `FORMATOS.md` (formatos), `GLOSSARIO.md` (estilo).

> **26/12/2026 — T-8 v5: reticências de 18 Dicas do D1** (26 trocas `......` → `...`, mesmas quebras), aprovado. Referência vigente do T-8:
> `traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ/` (a v4 fica como histórico, intacta); o teste e o integrador do T-8 já leem a v5. Os `envpsp.tsv`
> oficiais só mudam no `--aplicar`, na etapa local.

> **26/12/2026 — Balão "página" da Lista O.R.E. (`sg_page`, D1 e D2)** refeito com as letras do original, aprovado e na `RESERVA_22NOV_aq.tsv`:
> `traducao/AUDITORIA_GLOBAL_06DEZ/SG_PAGE_LETRAS_ORIGINAIS_APROVADO_26DEZ/`. Tela Instalar mantida ("Troca concluída."). Falta conferir no PPSSPP.

> **26/12/2026 — Rodapés de comando padronizados (D1 e D2), aplicado no fonte:** escala `0,600` e margem direita `476` em todos os rodapés (101 números por
> disco em `envpsp_numeros.tsv`); `表示切替` → "Trocar"; no D2, "Voltar à fala" e, em Músicas e Cenas, "Tocar" (substitui os textos do `T-9`). Falta conferir no
> PPSSPP: lista no topo do `STATUS.md`; estrutura em `FORMATOS.md` §7.

> **26/12/2026 — Frente gráfica encerrada no fonte:** grupos gráficos **19/19 (100%)**, texturas sem defeito conhecido **585/585 (100%)**, 324 corrigidas e
> aprovadas. Último item: `bd_tmenu` D1/D2 (`traducao/AUDITORIA_GLOBAL_06DEZ/BD_TMENU_LETTERING_EN_APROVADO_26DEZ/`). Tudo está na `RESERVA_22NOV_aq.tsv`; faltam o
> manifesto `22NOV_aq`, o build e a conferência no PPSSPP (etapa local).

> **26/12/2026 — Frente de texto da lista oficial encerrada (`T-7`, `T-9`, `T-10`, `T-11` e 2 títulos da Issue #2):**
> `T-7` mantido em JP (`_AASTARTPOINT` `@8`/`@19`); `T-9` aplicado no D2 (`envpsp.tsv`: 6 tokens do rodapé do Histórico, `4194` mantido);
> `T-10` aplicado (`album.tsv`: 71/71 completos, `cp932` OK); `T-11` concluído (4 padronizações de título em par + 2.610/2.610 promovidas para
> `ST: ok`; total `ok` D2 = 2.630); Issue #2 (`_KIFK_0037A`/5921 e `_LTAM_0002A`/6105) aplicada em par. Lista oficial: **25/28 (89%) concluídos**;
> pendentes apenas itens locais (`E-1`/`P04`, `E-2`/`AG08`, `L-1`, OBJ em memória, manifesto `22NOV_aq`/build e PPSSPP).

> **22/12/2026 — PROJETO RETOMADO (modo nuvem, ramo `arquivo-completo`; pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_22DEZ_RETOMADA_NUVEM_LOTES_1_2.md`).**
> A suspensão de 17/12 está encerrada e a ordem de apagar arquivos locais não vale mais. **Etapa L1 CONCLUÍDA NO FONTE: lotes 1, 2 e 3 = 143 falas aprovadas
> e aplicadas** (119 + 24 do lote 3, aprovado em 22/12; D1 18, D2 125; ST ok só nas 18 do T-6): `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/aplicacao/LEIA-ME.md`.
> Testes sem jogo OK; **pendente na etapa local**: OBJ em memória (`traducao/AUDITORIA_GLOBAL_06DEZ/ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md`). Nenhuma ISO; entrega do D1
> intocada. **L2 ENCERRADO NO FONTE em 22/12** (1.901 falas lidas; 68 propostas aprovadas e aplicadas + envpsp 5137 do D2; total L1 + L2 = 211 falas; 269 separadas para revisão humana).
> **L5: lotes A, B e C APROVADOS e APLICADOS ao fonte em 22/12** (3.480 falas, só pontuação: D2 3.421, D1 59; regressão `testes/teste_pontuacao_travessao_reticencias.py`).
> **Lote D (11 falas) e 4 títulos do D2 (cena + envpsp) também APLICADOS em 22/12**; `_GSEN_0022A`@52 pré-aprovada, só na etapa local. **Reticências do D1 APLICADAS em 23/12** (lotes
> E, F e G, 138 falas; 55 reservadas). **Travessão duplo "——" → "—" APLICADO em 23/12** (lotes H e I, 203 falas). **L5 ENCERRADO NO FONTE**
> (3.832 falas). Na etapa local usar `AG/scripts/teste_estado_d2_indice_22dez.py`
> (`traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/L5_22dez/LEIA-ME.md`). **L3 (23 e 24/12) ENCERRADO NO FONTE**
> (15 blocos; aplicação só com aprovação por bloco): blocos 1 e 2 APROVADOS e APLICADOS ao fonte (43 + 27 unidades, 3 títulos também no envpsp do D2);
> bloco 3 (Saori) ENCERRADO NO FONTE em 23/12: partes 1 e 2 aprovadas e aplicadas (14 + 22 = 36 unidades; OBJ em memória pendente na etapa local) (`traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/L3_23DEZ/LEIA-ME.md`). Bloco 4 (Saori), parte 1 (`_DSAO_0017A` a `_DSAO_0019A`): 13 unidades APLICADAS ao fonte em 23/12 (L3-116 recusada); parte 2 (`_DSAO_0020A` a `_DSAO_0027A`): 16 unidades (L3-121 a L3-136) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_DSAO_0028A` a `_DSAO_0031A`): 12 unidades (L3-137 a L3-148) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 4 (`_DSAO_0032A` a `_DSAO_0060B`): 6 unidades (L3-149 a L3-154) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 4 ENCERRADO NO FONTE (13 + 16 + 12 + 6 = 47 unidades, L3-116 recusada; OBJ em memória pendente na etapa local); bloco 5 (Manami), parte 1 (`_EMAN_0001A` a `_EMAN_0004A`): 11 unidades (L3-155 a L3-165) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 2 (`_EMAN_0005A`, `_EMAN_0006A`): 44 unidades (L3-166 a L3-209, 22 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_EMAN_0007A` a `_EMAN_0009A`): 34 unidades (L3-337 a L3-370, 17 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 5 ENCERRADO NO FONTE (11 + 44 + 34 = 89 unidades da leitura normal, mais 18 da repescagem Opus 5.6 na parte 1; OBJ em memória pendente na etapa local); bloco 6 (Manami), parte 1 (`_EMAN_0010A` a `_EMAN_0012A`): 34 unidades (L3-371 a L3-404, 17 pares, item `L3_B6_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 2 (`_EMAN_0013A` a `_EMAN_0015T`): 36 unidades (L3-405 a L3-440, 18 pares, item `L3_B6_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_EMAN_0016A` a `_EMAN_0018T`): 20 unidades (L3-441 a L3-460, 10 pares, item `L3_B6_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 4 (`_EMAN_0019A` a `_EMAN_0021A`): 28 unidades (L3-461 a L3-488, 14 pares, item `L3_B6_P4`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 6 ENCERRADO NO FONTE (34 + 36 + 20 + 28 = 118 unidades; OBJ em memória pendente na etapa local); bloco 7 (Manami), parte 1 (`_EMAN_0022A` a `_EMAN_0024A`): 48 unidades (L3-489 a L3-536, 21 pares + 6 avulsas, item `L3_B7_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 2 (`_EMAN_0025A` a `_EMAN_0026E`): 39 unidades (L3-537 a L3-575, 19 pares + 1 avulsa, item `L3_B7_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_EMAN_0027A` e `_EMAN_0028A`): 46 unidades (L3-576 a L3-621, 23 pares, item `L3_B7_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 4 (`_EMAN_0029E` a `_EMAN_0030E`): 30 unidades (L3-622 a L3-651, 13 pares + 4 avulsas, item `L3_B7_P4`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 7 ENCERRADO NO FONTE (48 + 39 + 46 + 30 = 163 unidades; OBJ em memória pendente na etapa local); rota Manami concluída no L3 (bloco 5: 89 + bloco 6: 118 + bloco 7: 163 = 370 unidades da leitura normal, mais 18 da repescagem Opus 5.6 = 388); bloco 8 (Ayase): parte 1 (`_FAYA_0000A` a `_FAYA_0003A`): 27 unidades (L3-652 a L3-678, item `L3_B8_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 80 falas separadas para revisão humana, sem proposta (critério conservador confirmado para o resto da rota); parte 2 (`_FAYA_0004B` a `_FAYA_0010A`): 17 unidades (L3-679 a L3-695, item `L3_B8_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 128 falas separadas para revisão humana, sem proposta; parte 3 (`_FAYA_0011A` a `_FAYA_0014A`): 13 unidades (L3-696 a L3-708, item `L3_B8_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; 182 falas separadas para revisão humana, sem proposta; BLOCO 8 ENCERRADO NO FONTE (27 + 17 + 13 = 57 unidades; OBJ em memória pendente na etapa local). Bloco 9 (Ayase), parte 1 (`_FAYA_0015A` a `_FAYA_0021A`): 23 unidades (L3-709 a L3-731, item `L3_B9_P1`; L3-723 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 96 falas separadas para revisão humana, sem proposta; parte 2 (`_FAYA_0021B` a `_FAYA_0026E`): 21 unidades (L3-732 a L3-752, item `L3_B9_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 106 falas separadas para revisão humana, sem proposta; parte 3 (`_FAYA_0027A` a `_FAYA_0033E`): 15 unidades (L3-753 a L3-767, item `L3_B9_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; 162 falas separadas para revisão humana, sem proposta; BLOCO 9 ENCERRADO NO FONTE (23 + 21 + 15 = 59 unidades; OBJ em memória pendente na etapa local); rota Ayase concluída no L3 (bloco 8: 57 + bloco 9: 59 = 116 unidades); bloco 10 (Sena), parte 1 (`_GSEN_0000A` a `_GSEN_0007A`): 25 unidades (L3-768 a L3-792, item `L3_B10_P1`; L3-792 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 26 falas separadas para revisão humana, sem proposta; parte 2 (`_GSEN_0008A` a `_GSEN_0012A`): 28 unidades (L3-793 a L3-820, item `L3_B10_P2`; L3-801 e L3-805 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 26 falas separadas para revisão humana, sem proposta; parte 3 (`_GSEN_0013T` a `_GSEN_0016A`): 28 unidades (L3-821 a L3-848, item `L3_B10_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; 26 falas separadas para revisão humana, sem proposta; BLOCO 10 ENCERRADO NO FONTE (25 + 28 + 28 = 81 unidades; OBJ em memória pendente na etapa local); bloco 11 (Sena, `_GSEN_0017T` a `_GSEN_0029E`), parte 1 (`_GSEN_0017T` a `_GSEN_0022A`): 19 unidades (L3-849 a L3-867, item `L3_B11_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 79 falas separadas para revisão humana, sem proposta; parte 2 (`_GSEN_0023A` a `_GSEN_0025A`): 25 unidades (L3-868 a L3-892, a L3-871 com ajuste, item `L3_B11_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 44 falas separadas para revisão humana, sem proposta; parte 3 (`_GSEN_0027B` a `_GSEN_0029E`): 20 unidades (L3-893 a L3-912, a L3-910 com ajuste, item `L3_B11_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 61 falas separadas para revisão humana, sem proposta; BLOCO 11 ENCERRADO NO FONTE (19 + 25 + 20 = 64 unidades; OBJ em memória pendente na etapa local); rota Sena concluída no L3 (bloco 10: 81 + bloco 11: 64 = 145 unidades); bloco 12 (Kanako, `_KIFK_0000A` a `_KIFK_0016A`), parte 1 (`_KIFK_0000A` a `_KIFK_0004A`): 12 unidades (L3-913 a L3-924, item `L3_B12_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 18 falas separadas para revisão humana, sem proposta; parte 2 (`_KIFK_0005A` a `_KIFK_0009A`): 27 unidades (L3-925 a L3-951, item `L3_B12_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 28 falas separadas para revisão humana, sem proposta; parte 3 (`_KIFK_0010A` a `_KIFK_0016A`): 17 unidades (L3-952 a L3-968, item `L3_B12_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 32 falas separadas para revisão humana, sem proposta; BLOCO 12 ENCERRADO NO FONTE (12 + 27 + 17 = 56 unidades; OBJ em memória pendente na etapa local); auditoria das separadas do bloco 12 (item `RH_B12`): 13 unidades APLICADAS ao fonte em 24/12; bloco 13 (Kanako, `_KIFK_0017A` a `_KIFK_0039E`), parte 1 (`_KIFK_0017A` a `_KIFK_0024A`): 19 unidades (L3-969 a L3-987, item `L3_B13_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 33 falas separadas para revisão humana, sem proposta; parte 2 (`_KIFK_0025A` a `_KIFK_0032A`): 22 unidades (L3-988 a L3-1009, item `L3_B13_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 16 falas separadas para revisão humana, sem proposta; parte 3 (`_KIFK_0033T` a `_KIFK_0039E`): 33 unidades (L3-1010 a L3-1042, item `L3_B13_P3`; as 27 da leitura e 6 acréscimos de consistência, L3-1037 a L3-1042, em `_KIFK_0014A`, `_KIFK_0029A`, `_KIFK_0033T` e `_KIFK_0034A`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 13 falas separadas para revisão humana, sem proposta; BLOCO 13 ENCERRADO NO FONTE (19 + 22 + 33 = 74 unidades; OBJ em memória pendente na etapa local); ROTA KANAKO CONCLUÍDA NO L3 (bloco 12: 56 + bloco 13: 74 = 130 unidades); auditoria das separadas do bloco 13 (`RH_B13`): 14 unidades APLICADAS ao fonte em 24/12; bloco 14 (Cenários das irmãs da Kuroneko), parte 1 (`_IYAM_0000A` a `_IYAM_0005A`): 25 unidades (L3-1043 a L3-1067, item `L3_B14_P1`; as 23 da leitura e 2 acréscimos de consistência, L3-1066 e L3-1067, em `_CKUR_0008A` e `_KIFK_0014A`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 9 falas separadas para revisão humana, sem proposta; parte 2 (`_IYAM_0006A` a `_LTAM_0000A`): 19 unidades (L3-1068 a L3-1086, item `L3_B14_P2`; 4 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local; partes 1 e 2: 25 + 19 = 44 unidades); 10 falas separadas para revisão humana, sem proposta; parte 3 (`_LTAM_0001A` a `_LTAM_0003A`): 21 unidades (L3-1087 a L3-1107, item `L3_B14_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 28 falas separadas para revisão humana, sem proposta; BLOCO 14 ENCERRADO NO FONTE (25 + 19 + 21 = 65 unidades; OBJ em memória pendente na etapa local); bloco 15 (Cenários extras), parte 1 (`_JDAI_0000A` a `_JDAI_0002A`): 16 unidades (L3-1108 a L3-1122 e L3-1124, item `L3_B15_P1`; 1 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); L3-1123 (`_JDAI_0002A`@136) retirada; texto vigente mantido; 32 falas separadas para revisão humana, sem proposta; parte 2 (`_JDAI_0003A` e `_JDAI_0004A`): 20 unidades (L3-1125 a L3-1144, item `L3_B15_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 46 falas separadas para revisão humana, sem proposta; parte 3 (`_JDAI_0006A` e `_JDAI_0007A`): 14 unidades (L3-1145 a L3-1158, item `L3_B15_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 19 falas separadas para revisão humana, sem proposta; BLOCO 15 ENCERRADO NO FONTE (16 + 20 + 14 = 50 unidades). **L3 ENCERRADO NO FONTE em 24/12:** as cenas dos 15 blocos do `MAPA_L3.tsv` foram lidas e as unidades aprovadas estão aplicadas; nada foi validado no jogo. Das 15.338 falas do mapa, 14.022 foram lidas e avaliadas; as outras 1.316 estão em `traducao/disco2/revisao_humana/` e foram só identificadas, sem avaliação do texto. **ETAPA DE TEXTO EM NUVEM 100% CONCLUÍDA em 24/12:** auditoria independente das rodadas 84–98 (`AUD_L3_B13_B15`, 4 unidades aplicadas, -1 exceção L5) e 100% da fila `revisao_humana/` + `SEPARADAS_REVISAO_HUMANA.tsv` fechadas (`RH_B13`: 419/14, -2 exceções L5; `RH_B14`: 268/15, -6 exceções L5; `RH_B15`: 152/7; total consolidado `RH_L2` + `RH_B1` a `RH_B15`: **3.850 falas auditadas, 233 corrigidas, 0 pendentes**; 185 exceções L5 restantes). Pendentes apenas itens de etapa local: OBJ em memória, títulos/UI da Issue #2, gráficos/ISOs e eventual L4. Repescagem Opus 5.6 (2ª passada dos blocos 3, 4 e 5 parte 1): bloco 3, recorte 1 (`_DSAO_0000A` a `_DSAO_0006A`): 11 unidades (L3-210 a L3-220, item `L3_B3_R1_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 2 (`_DSAO_0007A` a `_DSAO_0012A`): 17 unidades (L3-221 a L3-237, item `L3_B3_R2_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 3 (`_DSAO_0013A` a `_DSAO_0016A`): 21 unidades (L3-238 a L3-258, item `L3_B3_R3_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); REPESCAGEM DO BLOCO 3 ENCERRADA NO FONTE (11 + 17 + 21 = 49 unidades); bloco 4, recorte 1 (`_DSAO_0017A` a `_DSAO_0019A`): 14 unidades (L3-259 a L3-272, item `L3_B4_R1_OPUS`; L3-271 reabre a L3-109) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 2 (`_DSAO_0020A` a `_DSAO_0027A`): 17 unidades (L3-273 a L3-289, item `L3_B4_R2_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 3 (`_DSAO_0028A` a `_DSAO_0031A`): 14 unidades (L3-290 a L3-303, item `L3_B4_R3_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 4 (`_DSAO_0032A` a `_DSAO_0060B`): 15 unidades (L3-304 a L3-318, item `L3_B4_R4_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); REPESCAGEM DO BLOCO 4 ENCERRADA NO FONTE (14 + 17 + 14 + 15 = 60 unidades); bloco 5, parte 1 (`_EMAN_0001A` a `_EMAN_0004A`): 18 unidades (L3-319 a L3-336, item `L3_B5_P1_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); REPESCAGEM OPUS 5.6 ENCERRADA NO FONTE (bloco 3: 49 + bloco 4: 60 + bloco 5 parte 1: 18 = 127 unidades). L4 não autorizado.

> *Histórico:* **PROJETO SUSPENSO (17/12/2026, ≈ 23h, decisão do Mike) e ARQUIVADO no GitHub privado.** Comece por `RETOMADA_COMPLETA_OREIMO.md`
> (raiz): restauração (ramo `arquivo-completo` + anexos da release `OREIMO_ARQUIVAMENTO_COMPLETO` do repositório privado
> `Solisfeeld/oreimo-portable-ptbr`), ISOs originais (hashes), patches xdelta3, ambiente, pendências exatas e próximo passo.
> Pedido: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_ARQUIVAMENTO_GITHUB_LIMPEZA.md`. Nada foi aprovado na suspensão.

## Modo nuvem (regra do Mike, 22/12/2026)

* Tudo que não exige ISO, build ou PPSSPP é feito na nuvem, com commit e push em `arquivo-completo` (Conventional Commits). Nunca subir ISO, `RES.DAT` ou
  credencial, nem tornar o repositório público.
* O que exige o jogo vai para a etapa local: commit e push do que está pronto + comandos git + mini-prompt + lista de evidências a devolver.
* Python sempre síncrono, com timeout; conferir que nenhum processo ficou ativo antes de encerrar o turno.
* Sem `RES.DAT`: `AG/scripts/testes_parciais_nuvem_22dez.py` (não substitui os testes completos).

## Estado vigente e retomada (atualizado em 06/12/2026)

* **Começar por:** `PROMPT_RETOMADA_06DEZ.md` (raiz) → `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md` (etapa atual) →
  `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ.md` →
  `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_GLOBAL_D1_D2_06DEZ.md` (estado de P01–P11 e AG01–AG11; §6 = decisões pendentes do Mike) →
  `traducao/PREPARACAO_FINAL_21NOV/REPASSE_COMPLETO_PROJETO_06DEZ.md` (mudanças desde 04/12) → `REPASSE_COMPLETO_PROJETO_04DEZ.md`
  (estrutura e ferramentas, continua válido) → topo de `INDICE_PENDENCIAS_01DEZ.md`. Os de 04/12 e anteriores são histórico.
* **Etapa D (06/12) — investigação:** nenhuma ISO, manifesto (22NOV_ap continua vigente), A3, executável ou arquivo
  vigente do D1 alterado (as exceções autorizadas da etapa E estão no item seguinte). Candidatas em pastas separadas sob `traducao/AUDITORIA_GLOBAL_06DEZ/` (lettering os_icon CAND3, P05/P10 paleta,
  P11 sg_auto_skip D1/D2, P08 e P07 textuais, AG06 Dicas). Confirmados no jogo: P04, P07 (ramo B), P08, P10 (D2, OpenGL 2×), AG06.
  Ocorrências: `AG/OCORRENCIAS_06DEZ.tsv`; cobertura: `AG/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv` (8 níveis + indicadores; o v1 fica).
* **Etapa E (06/12, noite) — checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`.** Autorizado pelo Mike e FEITO:
  (1) **importação OFICIAL A6** das 2.567 unidades do D2 — já traduzidas e auditadas nas Fases 8–14 (NÃO eram traduções faltantes; não
  retraduzir) — nos arquivos de cena, com ST rev1 e NT de procedência: autorização de importação ≠ aprovação editorial (G2/G3/G4 e a
  confirmação do Mike continuam pendentes); os oficiais reproduzem a F14 (OBJ em memória 269/269); backup
  `PF/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/`; (2) **extrator corrigido para o tipo 104** (`oreimo_script`, `tradfile`, `alinhar`,
  `construir`) + 18 falas no `_AKYO_0000A` (ST rev1, revisão do Mike pendente); D1 inalterado (OBJ idênticos); backup
  `PF/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ/`. E4/AG06 (Dicas): proposta completa, não aplicada. Nenhuma ISO gerada, nenhum build.
  (Correção: o registro anterior "build novo usaria a reserva EN" estava errado — o D2 usa `--base-jp`, sem PT → JP — e não se aplica
  mais.)
* **Etapa E, 07/12 (manhã):** E5 (transparências) classificado, com candidatas e **nada aplicado**:
  `traducao/AUDITORIA_GLOBAL_06DEZ/E5_TRANSPARENCIAS_07DEZ/LEIA-ME.md`.
  - AG16: o lote "Pegou!" e os cut-ins do D1 entregue têm os transparentes em (71,112,76), e o JP usa branco → franja escura em
    OpenGL 2× (simulação).
  - Correções propostas: D2 57, D1 84. As candidatas mexem só na paleta ou nos transparentes, e o reencode pela A3 é idêntico.
  - Recomendação técnica (ainda não é regra do Mike): em PNG novo, o RGB dos texels transparentes deve seguir o JP (branco ou a cor da arte), nunca preto ou
    cinza escuro.
  - E6: `P01_P06_borda_inferior/E6_07dez/`. E13 (plano do D1): `E13_PLANO_D1_07DEZ.md`.
  - Pacote da ISO de teste D2: `PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5.
* **Etapa E, 07/12 (tarde), autorizada:** ISO EXPERIMENTAL do D2 `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…).
  Conteúdo: oficiais + 22NOV_ap + 53 correções E5, por um manifesto experimental. Relatório: `traducao/AUDITORIA_GLOBAL_06DEZ/ISO_EXP_D2_07DEZ/LEIA-ME.md`.
  Validada e testada no jogo por amostra. As 43 da V4 estão com ST rev1. Decisões: ORN118 sem alteração; riscos "pressione start"/"Ir" como no JP.
  Conferência do Mike (19 itens + ZIP): `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ/INDICE.md`.
  07/12 (noite): a ISO base intermediária foi removida (reprodutível); AG19 (palavras longas: o EBOOT PT não quebra automaticamente) e AG20 ("ersonagen" no minijogo) estão abertos.
* **Etapa E, 07/12 (noite 2), pedido "AUTORIZAÇÕES PÓS-CONFERÊNCIA"** (checkpoint Z1–Z12):
  - AG19 aplicado oficialmente (3 quebras ＿). Regressão nova: `testes/teste_area_segura_caixas.py` + `testes/area_segura_excecoes.tsv`.
  - AG20: candidata validada no jogo do D2 (ISO `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso`); aprovação do Mike pendente.
  - USOU!! encerrado (versão atual mantida).
  - Teste novo do D2: `testes/teste_estado_d2_pos_A6.py`.
  - **ISO EXPERIMENTAL do D1** `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso` (md5 1ea0b2ba…; relatório
    `traducao/AUDITORIA_GLOBAL_06DEZ/ISO_EXP_D1_07DEZ/LEIA-ME.md`). Base intermediária `Oreimo_D1_exp_base_07dez.iso` apagada em 14/12 (G18dez; reprodutível, md5 24ca10d7).
  - Ramo A do tipo 104 visto no jogo; o ramo C exige um save real (não fabricar).
* **Etapa E, 07/12 (noite 3), pedido "CONTINUIDADE PÓS-ISO EXPERIMENTAL DO D1"** (checkpoint N3-1…N3-11):
  - Cut-ins do D1 vistos no jogo por inspeção com a pasta inteira da cena: `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/iso_inspecao_pasta_07dez.py`.
    A EXP tira a franja da entrega e não cria halo novo. Relatório: `traducao/AUDITORIA_GLOBAL_06DEZ/D1_CUTINS_JOGO_07DEZ/LEIA-ME.md`.
  - **AG21 (ALTA):** na ENTREGA do D1, a 2ª opção da janela de Record do BKIR_0107A salta para outra cena (mecanismo M7). Está correto
    na EXP. Não foi visto no jogo.
  - Verificador 14/17 explicado: `traducao/AUDITORIA_GLOBAL_06DEZ/VERIFICADOR_14_17_D1_07DEZ/LEIA-ME.md`.
  - E11 (grafo estático, 0 erro nas EXPs, finais alcançáveis): `traducao/AUDITORIA_GLOBAL_06DEZ/E11_COBERTURA_07DEZ/LEIA-ME.md`.
    Matriz v3: `traducao/AUDITORIA_GLOBAL_06DEZ/COBERTURA_JOGO_D1_D2_v3_07dez.tsv`.
  - Ramo C e Cenários extras (`_JDAI`) bloqueados: exigem save real.
  - AG19b: 3 de 4 linhas vistas no jogo sem contato. **AG22 (D2):** texto ampliado ｛N：｝ em 3 linhas passa do pé da caixa, e o construtor
    não conta a altura. Nada alterado: `traducao/AUDITORIA_GLOBAL_06DEZ/AG22_altura_escala_07dez/LEIA-ME.md`.
  - Inspeção do D2 em jogo novo pode autossalvar no cartão isolado: conferir o cartão depois de cada sessão (referência
    `testes/visuais/cartao_antes_E5_07dez.sha256`; restauração do D2 a partir de `build/checkpoints/D2_22NOV_ap_slot05_…`).
  - Conferência: ZIP v2 fixo + `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/`.
* **Etapa E, 07/12 (noite 4), mesmo pedido** (checkpoint N4-1…N4-11):
  - Ramo C: lógica esclarecida (2011 ULJS00358 `SYSTEM.DAT` elemento 166 ∈ {1,2} OU D1 NPJH50568 `SYSTEM.DAT` byte 8 ≠ 0 = CGs completas);
    continua bloqueado sem save real (`AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §9).
  - AG19b 4/4 vistas sem contato. Janela de Record do D1 (AKYO_0030A@118) vista JP/entrega/EXP em sw1x e GL 2×, sem franja nem halo.
  - E11: escolha de rota D2 (s71), Instalar D2 (s78), áudio/vídeo D2 10/10 = JP (`AG/scripts/e11_audio_video_d2_07dez.py`).
  - Conferência: acréscimo N4 no `COMPLEMENTO_N3/INDICE.md`. Nada aprovado, promovido ou publicado.
* **08/12/2026, 20h45 — PAUSA PELO LIMITE SEMANAL (pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`). Retomar por `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`** (estado exato, checkpoints, próxima ação, comandos). Pedido de rotas de 08/12 continua EM ANDAMENTO: D2 15/23 fins e D1 13/34 fins em jogo normal (todas as partidas iguais ao roteiro); 1ª fase do D1 concluída (d1_01–d1_16, inclusive AG21 reproduzido na EXP); 2ª fase parada com segurança (PARAR_LOTE) depois do d1_17; guias da internet: prioridade da próxima sessão. Nada alterado em ISO oficial, manifesto, A3 ou tradução; nada promovido ou publicado.
* **11/12/2026 (noite), em jogo normal (EXPs):** Álbum do D1 100 % (prêmio "Completo"; checkpoint `build/checkpoints/D1_ROTAS_11dez_album_completo`);
  Conexão de dados do D2 feita (s99); **os 7 `_JDAI` percorridos** (Manami só variante 1; variante 2 pendente); **ramo C do tipo 104 visto**
  (s103) → ramos A+B+C = 18/18 falas (ST rev1). Os bloqueios "ramo C/Cenários extras exigem save real" estão ENCERRADOS. Cartão inteiro:
  `build/checkpoints/D1D2_11dez_album_completo_pos_conexao/`. Detalhes: última seção do `RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`.
* **12/12/2026 (madrugada), pedido "OTIMIZAÇÃO DA VALIDAÇÃO DAS ROTAS"** (`AG/PROMPT_MIKE_12DEZ_OTIMIZACAO_ROTAS_SAVESTATES.md`, chegou
  cortado no §5):
  - **Finais em jogo normal: D1 34/34 e D2 30/30** (`ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv`).
  - O PPSSPP 1.20.4 não salva estado pela API. O método adotado é o **save do próprio jogo** no cartão isolado: árvore de ramificações e
    retomada de travamentos.
  - Ferramentas:
    - `d1_lote.sh` v6 (`inicio` novo/continuar/carregar);
    - `checkpoint.salvar`, que confere o menu e a volta pela imagem;
    - `servidor_comandos` salvar/carregar;
    - `piloto.py` (`salvar_a_cada_seg`);
    - `AG/scripts/rotas_arvore_12dez.py`.
  - Validado na árvore FAYA (s107c) e usado na GIFG (s108, 6/6 IGUAIS). Método e resultados: `ROTAS_08DEZ/OTIMIZACAO_ARVORE_SAVES_12DEZ.md`.
  - **AG21 reproduzido na ENTREGA do D1** (s110): O.R.E. 28 em `BKIR_0107A`@217 → `BKIR_0109E` imediato. A entrega só foi lida
    (md5 igual), e o cartão do D1 foi restaurado do `arv_d1_39`. Detalhes: `AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md` §4.
* **12/12 (manhã), COMPLEMENTO §5–§14 + "reta final"** (texto integral: `AG/PROMPT_MIKE_12DEZ_COMPLEMENTO_S5_S14_RETA_FINAL.md`;
  diretrizes permanentes):
  - **Saves e retomada:**
    - Os saves do próprio jogo bastam; não insistir em save states do PPSSPP se isso exigir trabalho desproporcional ou trouxer risco.
    - Cada save fica associado à ISO, à versão do emulador, à configuração e ao estado do cartão.
    - Nunca perder progresso legítimo: separar os estados de exploração dos consolidados e preservar o cartão antes de restaurar outro.
  - **Lotes:**
    - Recuperar do último save válido e conferir o estado contra o roteiro; se falhar, usar um save anterior.
    - Falha recorrente = rota bloqueada temporariamente e registrada; o lote **continua as rotas independentes** (o limite de uma rota
      não encerra o lote todo).
  - **Travamentos:** investigar na proporção do impacto, uma variável por vez, sem virar auditoria interminável.
  - **Registros:** distinguir percurso integral, percurso a partir de save legítimo, ramificação, recuperação após travamento,
    inspeção estática e regressão. Não apresentar ramificação como partida integral.
  - **Retenção:** preservar os saves de ramificação, os recentes de recuperação e os ligados a defeitos; apagar os temporários depois
    de consolidar.
  - **Eficiência (§13):** registrar só números medidos, nunca inventados.
  - **Não repetir** os 64 finais nem o AG21. Foco nas pendências reais:
    - A: as 19 falas curtas dos `_JDAI`, a Manami variante 2 e o denominador das 878 caixas;
    - B: matriz completa com as lacunas reais;
    - C: os 5 itens editoriais/gráficos apresentados ao Mike com JP/EN/PT; AG22; recursos aguardando conferência;
    - D: limpeza efetiva;
    - E: inventário de fechamento no `INDICE_PENDENCIAS_01DEZ.md`, sem documento redundante.
* **13/12 (madrugada), continuação do complemento** (detalhes: última seção do `RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`):
  - **Cadeia s120–s122 concluída:** 11/12 cob_d2, `_JDAI` variante 1 e 11/11 cob_d1. **`_JDAI` 998/998** (denominador real
    998 = 878 + 120 da variante 2; encerrado).
  - **Cobertura por fala, com 0 posição do traço fora:** D1 16.661/18.475; D2 18.252/18.681.
  - **cob_d2_01 bloqueada:** o piloto marcava as ações por (cena, bloco) e perdia a 2ª escolha na mesma janela do laço do prólogo
    (`_AKYO_0000A`@166). `piloto.py` corrigido; repetir.
  - **D1: os Records da janela são só os obtidos NA PARTIDA** (o Novo jogo começa sem nenhum). A reexecução exata dá 11/11 fins
    iguais ao jogo. Corrigidos a repetição de cobertura (contava o ramo do Record) e o planejador (D1 por heroína, exato + reexecução).
    Todo plano novo do D1 tem de partir sem Records.
  - **AG22:** as 7 caixas vistas em jogo normal, 5 cortadas e 2 rentes e legíveis (`AG22_altura_escala_07dez/LEIA-ME.md` §6);
    decisão do Mike.
* **13/12 (tarde), pedido "verificação objetiva do progresso"** (`AG/PROMPT_MIKE_13DEZ_VERIFICACAO_PROGRESSO_LOTE.md`):
  - s124–s125: 11/11 partidas registradas.
  - Repetição da cobertura corrigida: janela repetida e hipóteses do traço.
  - **Cobertura: D1 18.195/18.475** (163 alcançáveis fora), **D2 18.339/18.681** (100 alcançáveis fora).
  - **s126** (10 cob2_d2) em execução; **s127** (20 cob3_d1) encadeada.
  - Vigia de lote: esperar só a marca de fim no log; nunca `pgrep -f` com texto da própria linha de comando.
  - Detalhes: última seção do `RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`.
* **13/12 (noite) → 14/12 00h45, fechamento do dia** (relatório §10: `testes/visuais/etapaE_08dez/ENCERRAMENTO_20261214.md`):
  - 37 partidas no dia, todas no fim planejado.
  - **Fuga de emergência** (janela 0xFFFFFFFF do D1, depois de Conversa a Dois falhada): vista no jogo, 117/117 cobertas (s128).
  - **Cobertura: D1 18.399/18.475** (76 alcançáveis restantes); **D2 18.418/18.681** (12 pendentes reais).
  - Guarda: estimativa da meia-noite corrigida.
  - PARAR_LOTE mantido. Próximo passo exato (s127c, 9 partidas, só com autorização): última seção do `RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`.
* **14/12 (16h03–22h42), retomada autorizada** (`AG/PROMPT_MIKE_14DEZ_RETOMADA_S127C.md`; relatório §10 no fim de
  `testes/visuais/etapaE_08dez/ENCERRAMENTO_20261214.md`):
  - Lotes, todos no fim planejado: s127c (9 integrais), s129b (D2 parcial), s130 (1), s131 (árvore GIFG, 7 ramificações).
  - **AUDITORIA FUNCIONAL POR FALA ENCERRADA** pelos critérios de 13/12 (`COBERTURA_FALAS_12DEZ/CLASSIFICACAO_LACUNAS_13DEZ.md` §7.2):
    - **D1 18.472/18.475**;
    - **D2 18.427/18.681**, mais 251 fechadas por captura ou como código morto;
    - 6 lacunas registradas abaixo do limite.
    - Matriz v5: `AG/COBERTURA_JOGO_D1_D2_v5_12dez.tsv`.
  - Repetição com o passo 5e (partida parcial) e passagem sem escolha. Piloto com `pular_passagens`. Guarda 10/10 (A–J).
  - Limpeza G15dez: 4 ISOs de fase reconstruídas byte a byte e apagadas (5,6 GiB); **livre 30 GiB**.
  - PARAR_LOTE criado; nada recomeça sozinho.
  - **Próximo passo:** as decisões do Mike (`AG/DECISOES_MIKE_13DEZ/LEIA-ME.md`) → 22NOV_aq → builds e regressões.
* **14/12, 22h46: D-D1 decidido pelo Mike** (`AG/PROMPT_MIKE_14DEZ_DD1_RECONSTRUCAO_D1.md`): D1 reconstruído com E5+AG21+v6 como
  ISO de teste.
  - ISO `build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez.iso` (md5 1ea0b2ba), bit a bit igual à EXP do D1, testes OK.
  - Relatório e procedimento de promoção: `AG/DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`.
  - **PROMOVIDA em 14/12, às 23h17, com autorização do Mike** (`AG/PROMPT_MIKE_14DEZ_PROMOCAO_D1.md`).
    - Entrega D1 = md5 1ea0b2ba / sha256 9b67a1f8…, byte a byte igual à EXP de 07/12.
    - A anterior está preservada: `backups/disco1/Oreimo_Disco1_PTBR_ENTREGA_2026-11-01_md5-53eab298.iso`.
    - A ISO de teste foi apagada (G17dez).
    - Não aprova as outras candidatas e não autoriza publicação. O item do Internet Archive (publicado pelo Mike) continua com a 53eab298; o site e o README não têm link para a ISO.
* **15/12, 00h15: conferência definitiva dos 27 itens iniciada pelo Mike** (`AG/PROMPT_MIKE_15DEZ_CONFERENCIA_DEFINITIVA_27_ITENS.md`).
  - Pacote e índice em `AG/CONFERENCIA_MIKE_15DEZ/` (só material existente). T-11 detalhado em `T11_revisao_editorial/`.
  - **Aguardar as decisões do Mike, sem aprovar nem aplicar nada.**
* **15/12, 13h: G-1 APROVADO pelo Mike** (`AG/PROMPT_MIKE_15DEZ_G1_APROVACAO_ET_ICON.md`): E5 D1 84 (na entrega) + D2 53 e os demais recursos da
  conferência do G-1; entram no 22NOV_aq. Pendência nova do G-11: candidata da ordem QUEBRA-BLOCOS / TROCA-ROUPA no `et_icon` (e `et_icon2`)
  do D2 em `AG/G11_ET_ICON_ORDEM_15DEZ/`. **13h22: as duas APROVADAS pelo Mike** (`AG/PROMPT_MIKE_15DEZ_G11_APROVACAO_ET_ICON.md`), reservadas
  para o 22NOV_aq (`AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`); PPSSPP só na ISO de teste consolidada; nenhuma ISO agora. bd_tbg V3 do D1
  (resto do G-11) e os outros itens seguem pendentes.
* **15/12, 14h58: G-2 (NOVO, `sg_new`, D1 e D2) APROVADO e ENCERRADO** (`AG/PROMPT_MIKE_15DEZ_G2_APROVACAO_SG_NEW.md`); sem entrada nova no
  22NOV_aq: já é 1 das 84 (D1, na entrega) e 1 das 53 (D2) do G-1 (`AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`, que agora lista também as 84 do D1).
* **15/12, 15h36: G-3 NÃO aprovado (N1/N2/N4)** (`AG/PROMPT_MIKE_15DEZ_G3_NOVA_REVISAO_LETTERING.md`). CAND4 refinada da N2 em
  `AG/G3_LETTERING_CAND4_15DEZ/` (motor `lettering_os_icon_v3.py`; fase sub-pixel por letra, ? com a anatomia do JP, vazado R–? natural,
  peso da N2, E5 B), aguardando conferência; nada no manifesto, nenhuma ISO. O LEIA-ME da CAND3 tinha métricas antigas na célula 2 (TSV certos).
  16h12: ajuste fino pedido (? do USAR? 1 px à esquerda) = CAND4b em `AG/G3_LETTERING_CAND4b_15DEZ/` (só x 26–34 do USAR? muda; o resto =
  CAND4 byte a byte; o vazado R–? vira entalhe semitransparente, vazados 5 → 0). **16h18: G-3 APROVADO** na versão final (CAND4b sem o
  pixel da placa no canto superior direito do USAR?; `AG/G3_LETTERING_FINAL_15DEZ/`), reservado para o 22NOV_aq (D1 l.347, D2 l.350); sem ISO.
  **17h50: G-4 (USOU!! pequeno e grande, D1/D2) APROVADO e ENCERRADO** (`AG/PROMPT_MIKE_15DEZ_G4_APROVACAO_USOU.md`); sem entrada nova:
  já contido nas texturas finais do G-3; E5 B e pulsação de 250 ms mantidas; PPSSPP na ISO de teste consolidada.
  **18h45: G-5 não aprovado; nova candidata** (glifos do EN original, "pular & auto") em `AG/G5_INDICADORES_FONTE_EN_15DEZ/` ("&" idêntico ao original pixel a pixel; D2 md5 8f6d2e6b, D1 85c1567b). **20h06: G-5 APROVADO e ENCERRADO**
  (`AG/PROMPT_MIKE_15DEZ_G5_APROVACAO_INDICADORES.md`); texturas somente leitura, reservadas para o 22NOV_aq (D2 l.344; D1 só num novo build;
  sha256 na `RESERVA_22NOV_aq.tsv`); PPSSPP na ISO de teste consolidada; sem ISO.
  **21h44: G-6 (ORN120, D2) APROVADO** (`AG/PROMPT_MIKE_15DEZ_G6_APROVACAO_ORN120.md`): ícone 18/11 (l.540) e pequeno (l.541) sem mudança;
  cut-in = traduzido de 30/11 + E5 A (l.453; visíveis idênticos; md5 fe450e78) em `AG/G6_ORN120_FINAL_15DEZ/`; somente leitura; sem ISO.
  **22h: G-7 (ORN126)**: variação com o recuo do JP (8,7 px, x 23,4; mesmo gerador do aprovado; o "!" sai inteiro da área visível) em
  `AG/G7_ORN126_RECUO_JP_15DEZ/`. **22h13: G-7 APROVADO e ENCERRADO** (`AG/PROMPT_MIKE_15DEZ_G7_APROVACAO_ORN126.md`),
  com o "!" fora da área visível; pequeno e cut-in de 30/11 sem alteração; os 3 reservados para o 22NOV_aq, somente leitura; sem ISO.
  **22h26: derivados com o recuo do JP** (pequeno md5 d3e8f95c; cut-in + E5 A md5 a055e53e) em `AG/G7_ORN126_DERIVADOS_15DEZ/`. **22h28: derivados
  APROVADOS** (`AG/PROMPT_MIKE_15DEZ_G7_APROVACAO_DERIVADOS.md`); linhas 547/459 da reserva trocadas; G-7 definitivamente encerrado; PPSSPP no teste consolidado.
  **22h38: T-8 (Dicas)**: simulação dos 6 títulos longos do D1 rediagramada (título em 2 linhas, 0 px no pontilhado, texto igual) em
  `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/`; PENDENTE (não verificado se o jogo aceita título em 2 linhas).
  **16/12, 00h20: G-8 (ORN149 A27m4, 3 recursos) APROVADO VISUALMENTE** (`AG/PROMPT_MIKE_16DEZ_G8_APROVACAO_ORN149_T8_DIAGRAMACAO.md`); já no
  22NOV_ap (l.482/550/551), sem entrada nova; animação/áudio/comportamento no PPSSPP do teste consolidado. **T-8: diagramação APROVADA
  VISUALMENTE**; análise técnica `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/ANALISE_TECNICA_16DEZ.md` (descrição viável por texto; título em 2 linhas
  e outras telas com a mesma string não comprovados → teste no PPSSPP por gravação na RAM, sem ISO); PENDENTE até essa validação. **≈00h30: teste em memória AUTORIZADO** (`AG/PROMPT_MIKE_16DEZ_T8_AUTORIZACAO_TESTE_MEMORIA.md`), só depois das 07h00 e com a autorização de retomada. **16/12, 15h06–16h46: teste feito** (`AG/PROMPT_MIKE_16DEZ_T8_RETOMADA_TESTE_MEMORIA.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/teste_memoria_16dez/LEIA-ME.md`): descrição com `_` inicial OK; **título em 2 linhas NÃO suportado** pelo jogo (e o `_` aparece na Lista O.R.E. e na barra antes do USAR?); "2536" da folha = pág. 3 do No. 06 (título real 2534); tudo restaurado; T-8 pendente (decisão do Mike). Checkpoint novo: `build/checkpoints/T8_16dez_slot6_BKIR0058A_bloco81`. **16/12 (noite): revisão do diagnóstico** (`AG/PROMPT_MIKE_16DEZ_T8_REVISAO_DIAGNOSTICO_TITULOS.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez/LEIA-ME.md`): medidas reais da entrega → D1 5 títulos invadem (No. 06 +49 px, 08 +30, 18 +71, 46 +23, 64 +67), No. 22 não (x 290); D2 nenhum (maior x 281); a coluna `en` do `envpsp.tsv` do D1 está desalinhada dentro da lista O.R.E. (só registrado). Toda espera tem limite de tempo; conferir as tarefas do Agent Map antes de dizer "nada em andamento". **Investigação localizada** (`AG/PROMPT_MIKE_16DEZ_T8_INVESTIGACAO_TITULOS_LOCALIZADA.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/INVESTIGACAO_TITULOS_LOCALIZADA_16DEZ.md`, só estática): o layout das Dicas está no envpsp (título 55,42, escala 0,82, token 2805 D1 / 2860 D2; ícone 296,40), global; sem EBOOT/fonte/encurtar não há solução localizada; alternativas A–E apresentadas, nada executado. **Simulação da alternativa C** (`AG/PROMPT_MIKE_16DEZ_T8_SIMULACAO_ALTERNATIVA_C.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/simulacao_alternativa_C_16dez/LEIA-ME.md`): escalas 0,63–0,75 (76–91 %), 0 px na área do ícone; leitura "motor estimado" (espaçamento irregular) × "redução uniforme"; só o PPSSPP com o patch decide; T-8 pendente. **C NÃO aprovada; nova proposta** (`AG/PROMPT_MIKE_16DEZ_T8_NOVA_PROPOSTA_TITULO_2_LINHAS.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/proposta_titulo_2linhas_16dez/LEIA-ME.md`): título 0,82 em 2 linhas (28 px), descrição 0,7 deslocada 28 px só nas 9 páginas das 5 entradas, quebras naturais, texto intacto, 0 px no ícone e no rodapé; patch localizado viável em princípio (U+000A + divisão do título só na página de Dicas); próximos passos (localizar a rotina, testar a barra do Record, ISO de teste) só com autorização. **Diagramação em 2 linhas APROVADA VISUALMENTE; diagnóstico pelo depurador** (`AG/PROMPT_MIKE_16DEZ_T8_APROVACAO_2LINHAS_INVESTIGACAO_DEPURADOR.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/DIAGNOSTICO_DEPURADOR_16DEZ.md`; só RAM, tudo restaurado): título só em 0x6b9f8 (exclusivo da página de Dicas, provado no jogo); U+000A = 0 px na lista, nas Dicas e na barra do Record; folga do rodapé dos Nº 08/64 = 2 px; estratégia (desvio único + global do y da descrição; área do código ainda a provar) aguarda autorização; EBOOT e ISOs intocados. **17/12, 00h28: pedido de correção completa das Dicas D1+D2** (`AG/PROMPT_MIKE_17DEZ_T8_CORRECAO_COMPLETA_DICAS_D1_D2.md`): 165 páginas verificadas, 156 descrições (E4) + 5 títulos; área segura no EBOOT do D1 + prova só em memória autorizadas; sem ISO e sem mudança permanente; só registrado (limite de horário); próximo passo na última seção do `RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`; T-8 pendente. **17/12 (madrugada), execução autorizada sem horário** (`AG/PROMPT_MIKE_17DEZ_T8_EXECUCAO_IMEDIATA_SEM_HORARIO.md`): correção feita em ISOs de TESTE (`build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez.iso` md5 0a2dfc09, envpsp + EBOOT com desvio 0x6b9f8 → 0x21b150 em área provada; `…D2_TESTE_T8_DICAS_17dez.iso` md5 f3275816, só envpsp); 165/165 páginas no padrão (medido em capturas reais); 5 páginas com redação E4 aguardam decisão editorial; relatório e conferência em `AG/T8_CORRECAO_COMPLETA_17DEZ/`; nada promovido; T-8 pendente da conferência do Mike. **17/12 (tarde):** diagramação DEPOIS considerada satisfatória pelo Mike; as 5 redações revisadas (`AG/PROMPT_MIKE_17DEZ_T8_CINCO_PAGINAS_REDACAO.md`; `AG/T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez/LEIA-ME.md`): nova redação em D1 2533 e D2 2610/2611/2614, 2700 mantida; ISOs de teste v2 (`…_17dez_v2.iso`: D1 b676d4c6, D2 0c2d0a56; as v1 ficam); sw 1× + OpenGL 2× conferidos. **17/12: v2 APROVADA VISUALMENTE** (`AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md`) e protegida em `AG/T8_APROVADO_V2_17DEZ/` (somente leitura); barra do Record (5 palavras, 0 px) e GL 2× (9 páginas) feitos. **Revisão linguística pedida antes do encerramento** (`AG/PROMPT_MIKE_17DEZ_T8_REVISAO_LINGUISTICA_DICAS.md`): candidata v3 em `AG/T8_REVISAO_LINGUISTICA_17DEZ/` (58 strings; ISOs `…_17dez_v3.iso` D1 5b8b5a68, D2 8a5781a0); **v3 conferida: 44 das 58 APROVADAS; 14 refinadas na v4** (`AG/PROMPT_MIKE_17DEZ_T8_CONFERENCIA_V3_REFINAMENTO_14.md`; `AG/T8_REFINAMENTO_V4_17DEZ/`; ISOs `…_17dez_v4.iso` D1 9fdcd954, D2 01c879fa); **17/12: T-8 APROVADO DEFINITIVAMENTE E ENCERRADO** (`PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`): v4 = referência definitiva (165 páginas, 58 alterações, EBOOT do D1), protegida em `AG/T8_APROVADO_V4_17DEZ/` (somente leitura; procedimento de integração + `testes/teste_t8_dicas_aprovado.py`); reservado para o 22NOV_aq; nada promovido. **17/12: G-9 APROVADO** (`PROMPT_MIKE_17DEZ_G9_APROVACAO_BD_THELP01.md`): PT corrigida de 20/11 (md5 2349a899) nos dois discos, protegida em `AG/G9_BD_THELP01_APROVADO_17DEZ/` e reservada para o 22NOV_aq (2 linhas); START verificado no D2 (s02: pausa congela, Continuar retoma; "Pausar o jogo" correto); **pendente: tela Ajuda em sw 1× e GL 2× na ISO de teste consolidada do D2**. **17/12: G-10 APROVADO** (`PROMPT_MIKE_17DEZ_G10_APROVACAO_BOTOES_PAUSA_PENDENTE.md`): os 14 balões, somente leitura, reservados para o 22NOV_aq (14 linhas do D2); PPSSPP por amostra no teste consolidado. **Botões/textos do menu de pausa do minijogo (G-12/AG20): ADIADOS pelo Mike como pendência separada**, sem mistura com o G-10; escopo futuro = revisão gráfica dos três botões (Continuar, Personagens, Título). **17/12: G-11 ENCERRADO DEFINITIVAMENTE** (`PROMPT_MIKE_17DEZ_G11_APROVACAO_V4_G13_ALTERNATIVAS.md`): bd_tbg V4 dos dois discos ("a" de um andar e espaçamento do JP; D1 e47f4b13, D2 999efb95) protegidas em `AG/G11_BD_TBG_V4_APROVADO_17DEZ/` e reservadas para o 22NOV_aq (D1 linha nova; D2 l.352 no lugar da V3); V3 = histórico; sem ISO. **G-13 ADIADO** (`PROMPT_MIKE_17DEZ_G13_ADIADO_CG312A_T1.md`): B não aprovada (referência em `AG/G13_JINSEI_SOUDAN_17DEZ/`); revisão gráfica futura conjunta do cartaz CG312A ("SALA DE CONSELHOS DE VIDA" em uma linha) e do pictograma CENÁRIOS EXTRAS; kanji JP mantido temporariamente (não é aprovação). **T-1 ENCERRADO** (`PROMPT_MIKE_17DEZ_T1_APROVACAO_D_T2.md`): D aplicada no `_JDAI_0001A` @168/@169 do D2 (ST ok; registro `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`; `testes/teste_estado_d2_pos_A6.py` ganhou o elo EDIT, TUDO OK; `AG/T1_APROVADO_17DEZ/`). G-13 apresentado (`AG/G13_JINSEI_SOUDAN_17DEZ/`), aguarda A/B. **T-2 ENCERRADO** (`PROMPT_MIKE_17DEZ_T2_APROVACAO_A_T3.md`): alternativa A, só D1 3215/4545 → "Pressione um botão" no `envpsp.tsv` oficial do D1 (registro novo `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv`; `AG/T2_APROVADO_17DEZ/`; sem conflito com o T-8; só num build novo do D1). **T-3 ENCERRADO** (`PROMPT_MIKE_17DEZ_T3_APROVACAO_A_T4.md`): "Comentários de CG 2" nas 6 ocorrências; só D1 3213 e D2 3253 alterados nos `envpsp.tsv` oficiais (registro D2 de interface novo: `traducao/disco2/APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`, separado do registro de cenas que o `teste_estado_d2_pos_A6.py` usa); `AG/T3_APROVADO_17DEZ/`. **T-4 ENCERRADO** (`PROMPT_MIKE_17DEZ_T4_APROVACAO_B_T5.md`): alternativa B no D1 3214 e D2 3254 ("no Disc 2", "Bônus de conexão de dados", ordem e quebra do JP; botão □ e "Disc 2" mantidos); `AG/T4_APROVADO_17DEZ/`. **T-5 (AG22) reapresentado** (`AG/T5_AG22_CAIXAS_ALTURA_17DEZ/`, simulação calibrada em `AG/scripts/t5_simular_caixas_17dez.py`): linhas da caixa em posições fixas (base 225/246/267), o trecho ampliado cresce para baixo; casos reais = `_GSEN_0025A`@20, `_JDAI_0003A`@254/@528, `_FAYA_0030A`@130; `_GSEN_0016A`@57 igual a uma caixa normal; alternativas NÃO aprovadas pelo Mike. **T-5 NOVO CRITÉRIO** (`PROMPT_MIKE_17DEZ_T5_NOVO_CRITERIO_ESCALA_100.md`): todos os diálogos PT em 100 %, sem ampliação/redução; só diálogos (menus, Dicas, gráficos, logotipos e fontes aprovadas fora); sem dividir caixas; levantamento + comparações em `AG/T5_ESCALA_100_17DEZ/` (D1 sem escala; D2 368 falas, 575 trechos, 40–300 %; a 100 %: 0 caixa nova, 0 linha > 480, AG22 resolvido; 3 ＿ a mais que o JP); nada aplicado. **T-5 APROVADO (17/12, `PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md`): padrão definitivo = diálogo PT em 100 % nos dois discos**; 368 falas do D2 aplicadas (135 cenas; registro `APROVACOES_EDITORIAIS_D2.tsv`, 368 linhas T-5; 2 ＿ retiradas, KIFK_0015A@108 mantida pelo AG19); regressão permanente `testes/teste_dialogos_escala_100.py` (verificar.py, auditoria_pre_integracao_d2 e teste_estado_d2_pos_A6 com a regra nova); `AG/T5_APROVADO_17DEZ/` somente leitura; reserva 22NOV_aq; validação definitiva = capturas reais na ISO de teste consolidada do D2. **Auditoria linguística geral D1+D2, 1ª etapa** (`AG/AUDITORIA_LINGUISTICA_17DEZ/`): varredura de 100 % + leitura manual de 572 falas do D2 (cena `_AKYO_0000A` inteira + as 368 do T-5); 70 propostas (JP/EN/PT/proposta/justificativa; layout simulado) aguardando conferência, nada aplicado; normas do travessão e do ponto final para decisão; GLOSSARIO/FORMATOS com a regra do T-5; T-6 lido sem problema (aguarda aprovação). **17/12 (noite), confirmação do T-5 + 10 pontos** (`PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`; `AG/AUDITORIA_LINGUISTICA_17DEZ/etapa2/` + ZIP `CONFERENCIA_AUDITORIA_LINGUISTICA_ETAPA2_17dez.zip`): T-5 confirmado (KIFK_0015A@108 mantida; conferência visual na ISO consolidada); 80 propostas por gravidade (`PROPOSTAS_v2`), 60 de pontuação final (310 conferidas uma a uma), norma do travessão T1–T7 (2.429 ocorrências, 198 para conferir), achado das reticências (D2 usa "......" no meio/fim em ≈ 3.850 lugares, contra o glossário; R-A/B/C), níveis escolares (sem contradição; recomendação A), T-6 com JP/EN/PT, plano L0–L7 (≈ 31.600 falas de leitura; reservas D1 FORA 4.073 + D2 G2 655 / G3 257 dependem do Mike); teste/ferramenta históricos REVERTIDOS (6/6 hashes; adendo em `AG/T5_APROVADO_17DEZ/`); nada aplicado, nenhuma ISO; G-12/G-13 adiados.
* **PPSSPP isolado:** checkpoints `build/checkpoints/D2_22NOV_ap_slot01…05_*` (cartão com os slots 01–05); config em software 1×;
  lições de navegação em `PROMPT_RETOMADA_06DEZ.md`. **Espaço livre: ≈ 11 GiB no fim da noite 4 (10,97 GiB; os vídeos do PPSSPP isolado em `build/ppsspp/config/ppsspp/PSP/VIDEO/` ocupam 2,4 GiB e não foram apagados); ≈ 12 GiB (07/12, noite 3: as mesmas ISOs da noite 2; as 6 ISOs de inspeção do D1 apagadas após a prova de reprodutibilidade; as 2 de inspeção do `_GSEN_0024A` também apagadas, depois da mesma prova)**; uma ISO de teste D2 nova precisa de ≈ 3,5 GiB no pico
  (+ margem). Plano e registro: `traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/PLANO_OTIMIZACAO_ESPACO.md` e `ESPACO_06DEZ/EXECUCAO_07DEZ/`.
  **Dependência nova:** as raízes `build/fase1{0,1,3,4}/raiz`, `build/d1final/raiz_*` e `build/d1retomada/raiz` têm links de pasta para `build/venv`,
  `build/extraido/*` e a pasta original do Disco 2 JP — não apagar/mover os alvos; `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` serve ao `testes_a3.py` (N4).
  Camadas 3 e 4 NÃO autorizadas (só com autorização do Mike); Ollama (`ferramentas/tradutor_contextual/`) é ferramenta do projeto.
* **Manifesto gráfico vigente:** `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv` (sha256 293772fa…), A3
  `traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/` com `PADRAO = "22NOV_ap"` (04/12: 22NOV_ao com só as linhas 482/550/551 do ORN149 trocadas
  pela A27m4; testes 32/32 + 5 regressões em `testes/`: anel_continuo, faixa_branca, fundo_bordas, residuo_verde, acabamento_contorno;
  simulações D2 3/0/4 e 232/5/371/4). Próximo manifesto: 22NOV_aq. Nenhuma ISO gerada com o 22NOV_ap.
* **ORN149 PODRE — ENCERRADO (Mike, 04/12):** A27m4 aprovada definitivamente nos 3 formatos, cut-in A (B só experimental), pasta
  `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/` (ícone 4ea60f65…/cf1c4e66…, pequeno 9a4d6f67…/eaed456c…, cut-in A
  cdf09385…/6673d48b…). **Nenhuma nova intervenção gráfica no ORN149 está autorizada.** **Formalizada no 22NOV_ap** (`FORMALIZACAO_22NOV_ap.md`). J = formalizada no 22NOV_ao, substituída;
  K3.2 = aprovada e superada; A27m2 = aprovada artisticamente; A27m3 = candidata superada. Histórico e métodos: LEIA-ME/RELATORIO_TECNICO da
  pasta e `traducao/PREPARACAO_FINAL_21NOV/CONHECIMENTO_ORN149_04DEZ.md`.
  ATENÇÃO: na coluna aprovacao_visual a A3 lê "CANDIDATA|aguarda|conferir|pendente|derivado" como PENDENTE — o texto de aprovação deve substituir o antigo.
* **ISO de teste D2 (autorizada 04/12) — etapa B do `CHECKPOINT_04DEZ.md`:** `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso`
  (A3, manifesto completo 22NOV_ap + `--hud` sobre a F14; md5 0bd94f1d…) **GERADA E VALIDADA** (E1–E6 OK; `ORN149_definitivos_A27m4_04dez/ISO_TESTE_D2_22NOV_ap.md`).
  **Teste do ORN149 no PPSSPP pelo Mike: NÃO realizado** (roteiro no PROCEDIMENTO §2). `testes/verificar_recursos_finais.py` é do D1 (refs fixas);
  no D2 usar `IF/scripts/verificar_recursos_finais_D2_04dez.py` comparando com a F14 (procedimento: `ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md`). Depois:
  pequeno + cut-in do ORN120 (formalização), ORN126, bd_thelp01; 14 candidatas de degraus pontuais em balões D2 (`candidatas/d2/degraus_01dez/`).
* **Risco:** `ferramentas/tukkomi.py` corrige o contorno dos balões por padrão desde 30/11. Um build do Disco 1 precisa de
  `OREIMO_ANEL_LEGADO=1` enquanto as 119 correções do D1 não forem autorizadas.

## Limite diário de horário e reta final (regra permanente do Mike, 13/12/2026 — `AG/PROMPT_MIKE_13DEZ_RETA_FINAL_LIMITE_HORARIO.md`)

* **Encerramento diário:** preferencial 01h00, janela 00h55–01h05, **limite absoluto 01h05** (hora local). Nenhuma partida, script ou
  auditoria do projeto roda na madrugada.
  - O mecanismo é local e independe da sessão do Claude, da cota e de compactação: `AG/scripts/rotas_sessao/guarda_lotes.py`,
    iniciado pelo `lote_destacado.sh` v2.
  - **Às 00h45** cria PARAR_LOTE e nenhuma partida nova começa. Antes disso, não deixa começar partida cuja estimativa passe de 01h00.
  - **A partir de 01h00:** só interrompe a partida em andamento com o cartão sem escrita há 20 s, para não cortar um save do jogo.
    Depois copia o cartão para `build/checkpoints/ENCERRAMENTO_*` e escreve `testes/visuais/etapaE_08dez/ENCERRAMENTO_<data>.md`.
  - O inibidor de suspensão é liberado junto com a sessão do lote.
  - O `lote_destacado.sh` recusa lançar entre 00h45 e 07h00. `OREIMO_FORA_HORARIO=1` só com autorização do Mike.
* **Preservar o progresso antes do encerramento:** registrar as partidas, preservar o cartão, atualizar a retomada e anotar o
  próximo passo exato. Nunca sacrificar saves ou arquivos para cumprir o horário: planejar a parada antes.
* **Não reiniciar nada automaticamente** (de manhã ou depois) sem autorização do Mike. O guarda termina depois do encerramento.
* **Vigia:** os lotes são identificados pelo SID registrado em `testes/visuais/etapaE_08dez/lotes_registro.tsv`, nunca por
  `pgrep -f`.
  - O guarda registra em `EVENTOS_LOTES.log` todo fim de lote: com marca, sem marca, por falha, por morte ou por horário. Registra
    também SEM_PROGRESSO (20 min) e FIM_DO_DIA.
  - Fila de lotes: `FILA_LOTES.tsv`. O Claude espera nesse log de eventos.
  - Validação: `testes/teste_guarda_lotes.sh`, 9/9 cenários. O cenário I (13/12, noite) cobre o GUARDA.pid velho; a v2 dava
    "guarda ativo" com o guarda morto, e a v2.1 corrige.
* **Trabalho simultâneo:** enquanto os lotes rodam, avançar nas atividades independentes (AG22, editorial, gráfico, conferência,
  pacotes de aprovação, limpeza, preparação dos builds, índice), sem mexer em arquivos que os lotes ativos usam.
  - Nunca editar `d1_lote.sh`, `piloto.py`, `cmd.py` ou os planos em uso durante um lote.
* **Economia de tokens sem perda de qualidade** (regras de 11/12 abaixo). Limpeza contínua só do que for comprovadamente inútil
  (critérios de 11/12).
* **Critérios objetivos de encerramento da auditoria funcional (cobertura por fala).** Uma fala sai da lista de pendentes quando:
  1. foi coberta em jogo normal, pela repetição validada pelo traço; ou
  2. foi vista por captura em jogo normal (`_JDAI`); ou
  3. está classificada com prova como inalcançável a partir do Novo jogo, condicionada a save anterior, só dos Extras ou de
     depuração. A prova é estática (mapa ou condição), registrada com o motivo; isso não é gameplay.
  - Uma lacuna alcançável só vira lote novo se a estimativa for de **≥ 3 falas por partida** e não houver caminho mais barato
    (checkpoint ou ramificação).
  - O resto vira lacuna registrada com motivo. A auditoria funcional termina quando não houver lote com ganho ≥ 3.

## Método de trabalho: eficiência sem perda de rigor (regra permanente do Mike, 11/12/2026)

* **Texto integral do pedido de 11/12 (21 seções):** `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_11DEZ_RETOMADA_ECONOMIA_AUTOMACAO_LIMPEZA.md`
  (extraído do histórico original). **Resumo de compactação nunca substitui os pedidos do Mike:** depois de qualquer compactação, reler
  o pedido vigente no arquivo `PROMPT_MIKE_*` mais recente de `traducao/AUDITORIA_GLOBAL_06DEZ/` e a última seção do
  `RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md` antes de agir. Todo pedido novo do Mike é salvo integralmente num `PROMPT_MIKE_<data>_*.md`
  logo que chega. Autorizações, restrições, decisões e pendências anteriores continuam valendo salvo revogação explícita.
* **Limpeza (autorização de 11/12, §7–§15 do pedido):** inclui reavaliar as antigas camadas 3 e 4, mas cada exclusão só com os critérios
  do §8 (conteúdo não único, sem uso vigente, sem pendência, reprodução comprovada quando for o argumento); sem cópia integral dos
  descartados; protegidos do §15 (traduções, manifestos, A3, construtores, testes, recursos aprovados, candidatas pendentes, matrizes,
  edições manuais, ISOs protegidas, saves, checkpoints, guias, evidências únicas, pacotes de conferência, Ollama) nunca.
* **Nenhuma redução de qualidade, fidelidade, cobertura ou rigor dos testes** para economizar tokens, tempo ou disco. A economia vem
  só de eliminar trabalho redundante. Proibido: revisão superficial, aprovar candidata automaticamente, trocar jogo normal por
  conclusão só estática, mudar expectativa de teste para passar, compressão destrutiva de evidência.
* **Contexto:** começar pelo nível 1 (este arquivo + `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`, última
  seção) e só abrir a seção necessária dos documentos técnicos (grep/intervalo, nunca o arquivo inteiro sem motivo). Processamento
  volumoso = script local que grava o resultado completo em arquivo e devolve só o resumo (examinados / aprovados / reprovados /
  exceções / inconclusivos / caminho das evidências). Não repetir teste determinístico sem mudança nas entradas (comparar hashes).
* **Execução em lote como padrão** quando cabível: preparar o roteiro completo → validar parâmetros e estado inicial → rodar desacoplado
  (`traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/lote_destacado.sh LOG comando…`: sessão própria + inibidor da tampa só
  durante o lote) → o próprio script registra resultado, checkpoint e exceções a cada unidade → UMA notificação no fim (laço `until`
  em segundo plano; sem consultas periódicas) → intervir só diante de decisão real. Parada segura: `PARAR_LOTE`. Decisão estética ou
  editorial nunca é automatizada.
* **Scripts:** reaproveitar a ferramenta existente (ex.: `rotas_sessao/d1_plano_novo.sh` gera plano do D1 em 1 comando); parâmetros
  claros, log objetivo, retomada, backup em `PF/_HISTORICO/` antes de alterar; não criar script descartável para variação pequena.
* **Disco:** margem mínima de 3 GiB (o `d1_lote.sh` v4 para antes de uma partida abaixo disso); capturas periódicas de espera a cada
  300 s; limpeza só pelos critérios do pedido de 11/12 (conteúdo não único, sem uso em código/documento vigente, sem pendência aberta),
  em grupos, com registro (caminho, bytes, sha256, motivo, referência preservada) em
  `traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_11DEZ/REGISTRO.tsv` e conferência dos protegidos depois de cada grupo.
  Dúvida fundamentada = preservar e registrar. Arquivos pessoais fora do projeto nunca.
* **Relatório ao Mike:** só o que mudou, números, defeitos, testes, pendências, espaço e próxima ação; sem repetir o histórico.

## Documentação contínua (regra permanente do Mike, 04/12/2026)

* Toda etapa significativa é documentada **imediatamente após a conclusão**, sem esperar o fim da sessão: aprovações, correções, scripts
  alterados, candidatas, consolidações, formalizações, testes, regressões, descobertas técnicas, mudanças de manifesto ou da A3, ISOs
  geradas, pendências novas, decisões do Mike e resultados no jogo.
* STATUS.md, o checkpoint, o repasse (`REPASSE_COMPLETO_PROJETO_<data>.md`), o prompt de retomada e o topo do INDICE_PENDENCIAS acompanham
  o estado real. Backup em `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/` antes de editar.
* Operação longa = passos com checkpoint persistente (`traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_<data>.md`) registrando: concluído,
  iniciado, não executado, aprovado, dependente de aprovação, arquivos modificados e próximo comando/procedimento seguro.
* Nunca registrar como concluída uma etapa em andamento. Nunca usar caminhos do scratchpad/temporários como referência em documentos.

## Regras permanentes

1. **Nunca** modificar, mover ou sobrescrever os originais: as 4 ISOs, os CSVs
   da raiz, `extrair_oreimo_gpda.py`, os .zip, `oreimo-es-main/`. Tudo que é
   gerado vai para `build/`, `traducao/`, `testes/` (e `entrega/` para as ISOs finais).
2. Pedir autorização antes de operações destrutivas ou fora do diretório do
   projeto (ex.: configuração do PPSSPP do usuário).
3. Não declarar nada "validado" sem o teste correspondente. Testes visuais
   são feitos pelo Mike no PPSSPP: dizer exatamente qual ISO abrir e qual cena olhar.
4. **Disco 2 autorizado pelo Mike em 03/11/2026.** O Disco 1 fica intocado (`entrega/Oreimo_Disco1_PTBR.iso`, md5 **1ea0b2ba…**, promovida em 14/12 por D-D1 com autorização do Mike; a anterior, 53eab298…, está em `backups/disco1/`):
   inconsistências dele só são registradas. Disco 2 só em ISOs de teste até a aprovação; nada público (site, README, Release, Archive) sem nova autorização.
5. Não versionar nem publicar ISOs, RES.DAT ou textos do jogo (direitos autorais). Publicação pública só pela pasta separada
   montada por `ferramentas/publicacao/preparar.py` (lista explícita) e auditada por `auditar.py`; push, tag ou release só com aprovação explícita do Mike.
6. Pouco espaço em disco (~9 GB livres em 14/10/2026): cada ISO tem 1,4 GB.
   Apagar ISOs de teste antigas em `build/iso_teste/` quando forem substituídas
   (são reprodutíveis).
7. Código: Python 3 só com biblioteca padrão (Pillow/numpy disponíveis se
   necessário para imagens). Rodar Python que lê dados do jogo normalmente;
   os módulos de `oreimo-es-main` foram copiados para `ferramentas/oreimo_core/`
   (licença CC BY-NC-SA 4.0 — ver `ORIGEM.md`).

## Entrega final (decisão definitiva do Mike, 17/10/2026)

* **Produto final = ISO completa já traduzida**, não patch `.xdelta`:
  `Oreimo_Disco1_PTBR.iso` e `Oreimo_Disco2_PTBR.iso`, que abrem no PPSSPP já em PT-BR, sem
  aplicar patch nem substituir arquivos. Usar o mesmo pipeline das ISOs de teste (`construir.py`).
* A ISO só está finalizada quando não houver conteúdo traduzível pendente (diálogos, escolhas,
  menus, interface, imagens, legendas) nem problemas relevantes abertos nos testes.

## Regras de tradução

* Fonte = JP. Referências por unidade no arquivo de cena: EN, HB (HanabiWorks)
  e ES (projeto espanhol `oreimo-es-main`). Peso: JP > EN > ES > HB (ver hierarquia abaixo).
  HB e ES foram feitas a partir do EN e podem herdar os mesmos erros. Quando divergem, investigar; registrar em NT:.
* Fidelidade: não omitir nem acrescentar informação; preservar humor, ironia,
  registro, jeito de falar de cada personagem (GLOSSARIO.md §4).
* Não resolver falta de espaço cortando conteúdo: o construtor cria caixas de
  continuação automaticamente; reformular só se ficar uma palavra órfã.
* Não atribuir gênero gramatical sem base no original; registrar dúvidas com
  `ST: duvida` e `NT:` explicando.
* Toda decisão de termo recorrente vai para GLOSSARIO.md.
* **Registro (padrão definitivo do Mike, 19/10):** fiel ao JP, natural em PT-BR, coerente com cada
  personagem — nem formalidade artificial, nem memes/gírias brasileiras inventadas. Oreimo tem otakus,
  sarcasmo, humor e comentários de internet: preservar. **Nenhuma substituição global**: cada termo é
  decidido pelo JP, por quem fala, pela relação entre os personagens e pelo padrão do jogo (GLOSSARIO).
  - Risadas de internet do original (ｗ, ｗｗｗ, ｗｗｗｗ — Barrage, chats, narração/fala em tom de internet):
    "k"/"kkk"/"kkkk" são equivalentes fiéis; não trocar por "hahaha" para formalizar; não acrescentar
    risada que não exista; preservar deboche/ironia/surpresa e a intensidade.
  - "Mano", "Aniki", "waifu" etc. não são proibidos nem obrigatórios: valem quando correspondem ao JP e
    ao registro (ver GLOSSARIO §1b). Termo japonês mantido não é automaticamente mais fiel.
  - Memes brasileiros só se forem equivalentes da piada original; senão, recriar a piada em PT comum.
* **Quebra de linha (17/10; largura 480 desde 19/10):** cada linha deve levar o maior trecho natural que couber
  (limite **480 unidades** — termina antes das estrelas da caixa; o Histórico usa escala 0,75/largura 490 via
  `traducao/disco1/sistema/envpsp_numeros.tsv`, FORMATOS §6/§6b); não equilibrar linhas nem quebrar em vírgula/ponto quando ainda
  há espaço; evitar só quebras ruins (preposição/artigo no fim, expressão ou nome partido, palavra
  solta). Implementado em `quebra.py` (`Layout.lines`).

### Imagens com texto — padrão de qualidade profissional (exigência do Mike, 19/10)

O resultado tem de parecer localização oficial: quem nunca viu o JP não deve perceber a troca.
* **Antes de editar**, analisar o original JP: tipografia, peso, tamanho, espaçamento, alinhamento, cores,
  contornos, sombras, transparência, perspectiva, efeitos e a relação com o resto da arte. Preservar a
  identidade visual de Oreimo; não reinventar. Base = recursos originais extraídos da ISO JP.
* **Composição (regra importantíssima)**: decidir e registrar para cada recurso se é (1) **bilíngue
  intencional** (JP e inglês como camadas distintas → trocar SÓ o inglês pelo PT, sem tocar no JP) ou
  (2) **peça gráfica única** (JP+inglês formam um só título → recriar uma única composição PT coesa, sem
  separar em dois blocos). Ex.: 「ツーショット開始 / Two shot start」 é peça única → "Início da Conversa a Dois",
  nunca "Conversa a Dois" + "início". Se o original comunica uma ideia, o PT comunica uma ideia visual.
* **Tipografia (prioridade máxima)**: fonte visualmente compatível (não só "suporta acentos"), mesmo peso,
  contornos/sombras com direção, cor e suavidade do original, kerning e entrelinha ajustados, acentos sem
  corte; sem distorcer horizontalmente nem encolher demais para caber. Fontes livres em `ferramentas/fontes/`
  (OFL; ver LEIA-ME).
* **Fundos**: remover o texto JP de forma limpa (sem restos, sem retângulos chapados sobre gradiente/padrão);
  reconstruir com técnica adequada (OpenCV inpaint em `build/venv`, perfis de gradiente, máscaras);
  preservar os pixels originais fora da região editada.
* **Tradução**: direto do JP, mesma fidelidade dos diálogos (EN > ES como auxiliares); compactar sem omitir;
  antes de reformular, tentar composição/quebra; nada de abreviações apertadas.
* **Resolução**: manter dimensões, coordenadas (atlas recortados por coordenadas fixas), alfa e formato
  (P8 do JP); avaliar em 480×272, sem borrão/serrilhado/artefato de quantização.
* **Validação**: comparação lado a lado JP × PT na mesma escala (1:1 e ampliada) + conferência no PPSSPP;
  refazer quando parecer improvisado. Registro em `traducao/disco1/sistema/imagens_qa.tsv` (origem, JP, PT,
  composição, técnica, estado PENDENTE / EM EDIÇÃO / EM REVISÃO / APROVADO / INCONCLUSIVO). Nada é APROVADO
  só por ter sido convertido: exige revisão visual real. Tudo reproduzível por script a partir dos originais.
* Não alterar ilustrações/decoração sem texto a traduzir; não usar geração automática de imagens.
* Vídeos com texto: tratados à parte (`ferramentas/video_pmf.py`), preservando imagem, áudio e sincronia.

### Pronomes, sujeitos e referências (regra permanente — prioridade máxima)

O japonês omite sujeito, objeto e pronomes com frequência. Em PT, **quem faz cada
ação, quem sente cada emoção e a quem cada fala se refere** têm de sair do original,
nunca de um palpite.

Antes de fixar sujeito/pronome numa frase ambígua, considerar, nesta ordem (hierarquia definida pelo Mike, 19/10):
1. **o japonês original — referência principal e definitiva**: o JP da unidade, as falas anteriores e posteriores,
   quem fala e com quem, o contexto da cena (incl. ramificações/Conversa a Dois) e o **áudio JP**, quando houver;
2. **o inglês** (tradução manual — maior peso entre as auxiliares, mas removeu conteúdo e mudou a estrutura de cenas);
3. **o espanhol** (`oreimo-es-main`, referência adicional; feito a partir do EN);
4. **a HanabiWorks PT-BR** (menor confiabilidade: tradução automática e dependente do EN).
Nenhuma referência é presumida correta. Duas traduções podem concordar porque uma usou a outra: concordância não
substitui a análise do JP. Tradução própria, direto do JP; não copiar expressões do EN/ES.
**Pesquisa externa (autorizada pelo Mike, 19/10)**: internet, YouTube, wikis, fóruns JP e vídeos de gameplay como fonte
**complementar** para dúvidas concretas (linguísticas e técnicas). Só vale como evidência a cena exata (mesmo jogo,
mesma ramificação); registrar link + minuto + conclusão. Ausência de resultado não confirma nada. Referência útil:
vídeo JP sem comentários da rota Kirino (1º jogo) https://www.youtube.com/watch?v=kNEFkLcRcKs (capítulos na descrição).

Atenção especial a: ele/ela, dele/dela; eu/você/nós/eles; sujeitos e objetos
omitidos; singular × plural; gênero gramatical e concordância (inclusive
adjetivos e particípios: "cansado/cansada"); relações familiares e formas de
tratamento; referências a personagens citados antes; mudança de sujeito sem aviso
(ex.: narração de Kyousuke → ação de outra pessoa na mesma frase).

Sem evidência suficiente: usar construção natural que **preserve a ambiguidade**
(sujeito oculto, voz passiva, "a pessoa", reformulação) — nunca inventar pronome nem
atribuir ação sem confirmação. Ambiguidade realmente não resolvida: `ST: duvida` +
`NT:` com as hipóteses, e seguir em frente (não paralisa o projeto).

Revisão linguística (toda cena, antes de passar de `rev1` para `ok`):
* conferir cada ele/ela/dele/dela/o/a/lhe e cada verbo com sujeito oculto contra o JP;
* conferir concordância de gênero de adjetivos/particípios com quem fala ou é descrito;
* comparar com EN e ES nas unidades em que o PT escolheu um sujeito que o JP não diz;
* `python3 ferramentas/revisar_pronomes.py --cena <CENA>` lista as unidades suspeitas.

## Fluxo de trabalho

```bash
# (uma vez) extrair arquivos das ISOs -> build/extraido/disco1_{jp,en}/
python3 ferramentas/isofs.py extrair "<ISO>" /PSP_GAME/INSDIR/RES.DAT build/extraido/disco1_en/RES.DAT
python3 ferramentas/isofs.py extrair "<ISO>" /PSP_GAME/USRDIR/first.dat build/extraido/disco1_en/first.dat
# (idem para disco1_jp; ver STATUS.md)

python3 ferramentas/alinhar.py                 # (re)gera traducao/disco1/cenas/*.txt sem perder PT
python3 ferramentas/espanhol.py                # acrescenta as referências ES:
#   -> editar as linhas PT:/NT:/ST: dos arquivos de cena
python3 ferramentas/construir.py --saida build/iso_teste/<nome>.iso   # cenas com PT + envpsp PT (padrão)
python3 testes/teste_roundtrip_disco1.py       # regressão do pipeline (35 verificações)
python3 testes/verificar_recursos_finais.py <iso>   # texturas, áudio, ids de voz, saltos e manifesto dos aprovados
```

### Testes visuais automáticos (PPSSPP isolado, sem janela, sem som)

```bash
ISO=$(realpath build/iso_teste/<iso>.iso)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/<execução> --iso "$ISO" --cenas AKYO_0000A AKYO_0010A --novo-jogo
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/<execução>/caixas 4
```
* Nunca usar a config pessoal do PPSSPP; o lançador redefine XDG_* dentro do sandbox e
  aborta (código 99) se a config pessoal mudar.
* "OK" do oráculo não dispensa revisão visual das capturas (folha de contato).
* **Checkpoints** (save do jogo no memory stick isolado, `build/checkpoints/<NOME>/`):
  `--checkpoint NOME` começa do save (sem refazer o prólogo); `--salvar-checkpoint NOME` salva ao
  terminar. Criar: `cenarios/teste_checkpoint.py --ate-caixa N`. O checkpoint guarda o md5 do OBJ da
  cena; se a tradução mudar o nº de caixas, o roteiro confere o oráculo e marca INCONCLUSIVO se não
  bater. Nunca apagar checkpoints sem verificar se ainda servem.
* Depois de cada lote: `python3 ferramentas/verificar.py` e `python3 ferramentas/sincronizar_envpsp.py`
  (copia títulos de cena e termos O.R.E. para o envpsp.tsv).
* Divisão de caixas: `python3 ferramentas/auditar_caixas.py` e `python3 testes/teste_quebra.py`
  depois de cada lote traduzido; reformular fielmente as falas `REFORMULAR?` quando possível.
* **ISO de inspeção** (só teste, nunca no patch): `construir.py --inspecao CENA --dir-saida build/saida_inspecao
  --saida build/iso_teste/Oreimo_D1_inspecao_<X>.iso` põe o OBJ de CENA no lugar de AKYO_0000A; depois
  `teste_cena.py --cenas AKYO_0000A --novo-jogo` percorre essa cena (rotas sem jogar o caminho todo).
* Rodapés/margens da interface: `cenarios/teste_rodapes.py --checkpoint NOME`.
* Áudio, sincronia de voz e animações = teste manual do Mike.
* Rodar testes longos com `run_in_background` (o shell mata processos com `&`). **Um teste do PPSSPP por vez**:
  esperar a notificação do anterior antes de lançar outro (o lançador tem trava `flock` e aborta com código 98).

### Arquivos de cena (`traducao/discoN/cenas/<CENA>.txt`)

* `@N` = índice do bloco no OBJ **japonês** (chave estável). Não editar
  cabeçalhos nem JP/EN/HB (são regenerados).
* `PT:` só o texto, **sem nome e sem 「」**. `＿` força quebra de linha;
  `¶` força nova caixa. Sem marcadores, a quebra é automática (480 unidades, 3 linhas por caixa).
* **Imagens com texto** (balões de réplica, menus, cut-ins, minigame, aviso de ficção): textos em
  `traducao/disco1/sistema/tukkomi.tsv` e `ferramentas/imagens_texto.py`; entram no build automaticamente
  (`construir.py`, `--sem-imagens` desliga). Ver FORMATOS §8.
* **Gravação de vídeo+áudio de uma cena** (conferência do Mike): `ferramentas/iso_gravacao_jp.py CENA <iso>`
  (JP original; `--base build/saida_X` para PT) + `OREIMO_GRAVAR=1 rodar_ppsspp.sh ... gravar_cena.py
  --replica-em <blocos 1400> --ate-bloco N`. Réplica da Conversa a Dois = **□**.
* `ST:` estado: `rev1` (1ª versão), `duvida`, `ok` (revisada).

## Estrutura

```
ferramentas/   isofs.py (ISO), oreimo_script.py (RES.DAT/OBJ), alinhar.py,
               tradfile.py (formato de cena), construir.py (build), oreimo_core/ (vendorizado)
traducao/      nomes.tsv, disco1/cenas/*.txt, disco1/alinhamento.csv
testes/        teste_roundtrip_disco1.py
build/         extraido/ (arquivos das ISOs), saida/, iso_teste/   (descartável)
entrega/       ISOs finais: Oreimo_Disco1_PTBR.iso, Oreimo_Disco2_PTBR.iso (nunca versionar/publicar)
docs/          material de apoio
```
