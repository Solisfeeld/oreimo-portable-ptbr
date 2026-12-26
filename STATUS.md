# STATUS — Oreimo PT-BR

> **26/12/2026 — Reticências de 18 Dicas do D1 padronizadas (T-8 v5, aprovado pelo Mike):**
> - 26 trocas de `......` para `...` no meio e no fim das frases; nenhuma palavra e nenhuma quebra de linha mudou. Referência vigente do T-8: `traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ/`; a `T8_APROVADO_V4_17DEZ/` fica intacta, como histórico. D2, layout e patch do EBOOT são os da v4.
> - `testes/teste_t8_dicas_aprovado.py` e `t8_integrar_build_17dez.py` leem a v5. Os `envpsp.tsv` oficiais não mudaram: os textos entram com `--aplicar`, na etapa local.
> - Registro: item `T-8 v5` em `APROVACOES_EDITORIAIS_D1.tsv`. Backup: `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T8_V5_RETICENCIAS_DICAS_D1_26DEZ/`.
> - Falta na etapa local: `--aplicar`, patch do EBOOT do D1, build, o teste do T-8 com a ISO e o PPSSPP.

> **26/12/2026 — Balão "página" da Lista O.R.E. (`sg_page`, D1 e D2) refeito com as letras do "page" original e aprovado pelo Mike:**
> - `traducao/AUDITORIA_GLOBAL_06DEZ/SG_PAGE_LETRAS_ORIGINAIS_APROVADO_26DEZ/`. `RESERVA_22NOV_aq.tsv`: 2 linhas novas (327 de dados). O manifesto `22NOV_ap` não mudou e nenhuma ISO foi gerada.
> - Tela Instalar: "Troca concluída." e "Pressione um botão" mantidos por decisão do Mike (não reabrir). As Dicas do D1 com "......" foram resolvidas no mesmo dia (T-8 v5, acima).
> - Falta ver no PPSSPP, nos dois discos, na Lista O.R.E.

> **26/12/2026 — Rodapés de comando padronizados nos dois discos (aprovado pelo Mike e aplicado no fonte; falta ver no jogo):**
> - Padrão único: escala `0,600` nos 78 comandos e margem direita `476` nos 23 tokens de x, por disco (101 números em cada `envpsp_numeros.tsv`; antes, `0,70` e `470`). Cores, `y`, alinhamento e largura do Histórico não mudaram.
> - Textos: `表示切替` → "Trocar" (D1 6, D2 6); D2 `バックジャンプ` → "Voltar à fala" (2) e `再生` → "Tocar" em Músicas e Cenas (7). No Histórico, `再生` continua "Ouvir". Isto substitui os textos do `T-9`.
> - `testes/teste_t8_dicas_aprovado.py` espera os valores novos só nos 3 números do rodapé da Lista O.R.E. de cada disco. A pasta aprovada do T-8 não mudou; o `envpsp.dat` do próximo build não terá mais o sha256 dela, e isso é esperado.
> - Registro: item `RODAPES` em `APROVACOES_EDITORIAIS_D1.tsv` e `APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`. Backup: `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/RODAPES_D1_D2_26DEZ/`. Estrutura dos tokens: `FORMATOS.md` §7.
> - **Conferir no PPSSPP (etapa local):**
>   1. telas que ainda não têm captura do rodapé: Carregar rápido, Fluxograma, Músicas, Cenas, Cenários extras, CG aberta com 2 e com 5 comandos e Histórico do D1;
>   2. alinhamento vertical do texto com os ícones, que não mudam de tamanho (a simulação indica o texto cerca de 1,7 px mais alto);
>   3. leitura do texto na escala `0,600`;
>   4. desempenho: em 23/10, as escalas `0,75` e `0,78` no texto do Histórico derrubaram o PPSSPP para cerca de 0,7% da velocidade (`FORMATOS.md` §6b). O rodapé é outro texto e já usava `0,70`, mas `0,600` nunca foi testada: rolar o Histórico para baixo e abrir cada tela;
>   5. com a ISO: `testes/teste_t8_dicas_aprovado.py 1|2 <ISO>` e `ferramentas/ppsspp/cenarios/teste_rodapes.py`.

> **26/12/2026 — Frente gráfica encerrada no fonte: grupos gráficos 19/19 (100%), texturas sem defeito conhecido 585/585 (100%):**
> - Último item: `bd_tmenu` (Iniciar / Ajuda / Sair do minijogo, D1 e D2), aprovado com o fundo 100% transparente e as letras do EN: `traducao/AUDITORIA_GLOBAL_06DEZ/BD_TMENU_LETTERING_EN_APROVADO_26DEZ/`.
> - 324 texturas corrigidas e aprovadas. `RESERVA_22NOV_aq.tsv`: 325 linhas de dados, sem duplicata. O manifesto `22NOV_ap` não mudou e nenhuma ISO foi gerada.
> - Falta na etapa local: montar o `22NOV_aq`, gerar o build e ver no PPSSPP o que está na reserva. `P04`, `AG08` e `L-1` continuam pendentes.

> **26/12/2026 — Frente de texto da lista oficial encerrada (`T-7`, `T-9`, `T-10`, `T-11` e 2 títulos da Issue #2):**
> - `T-7`: encerrado sem alteração (2 falas de depuração em `_AASTARTPOINT` mantidas em JP, igual ao EN).
> - `T-9`: 6 tokens do rodapé do Histórico D2 em `envpsp.tsv` (`4198`/`4249` → `"Ir à fala"`; `4205`/`4227`/`4256`/`4271` → `"Trocar exibição"`; `4194` mantido `"Voltar para esta fala?"`). Textos substituídos no mesmo dia pelo padrão dos rodapés: "Voltar à fala" e "Trocar".
> - `T-10`: 13 títulos do Álbum D2 preenchidos em `traducao/disco2/sistema/album.tsv` (71/71 completos, `cp932` e largura validados).
> - `T-11`: 4 padronizações de título em par (`_CKUR_0018A`/5297, `_GSEN_0000A`/5937, `_GSEN_0014G`/5993, `_GSEN_0021G`/6021) e 2.610/2.610 unidades promovidas para `ST: ok` (`ok` no D2: 2.630).
> - Issue #2: 2 títulos atualizados em par (`_KIFK_0037A`/5921 → `"Até o dia em que nos virmos de novo"`; `_LTAM_0002A`/6105 → `"Se dando bem com a Tamaki"`).
> - Lista oficial: **25/28 (89%) concluídos** (`D-D1`, `G-1..G-13`, `T-1..T-11`). Pendentes apenas itens locais (`E-1`/`P04`, `E-2`/`AG08`, `L-1`, OBJ em memória, manifesto `22NOV_aq`/build e PPSSPP).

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
> bloco 3 (Saori): parte 1 (`_DSAO_0000A` a `_DSAO_0008A`, 14 unidades) APROVADA e APLICADA ao fonte em 23/12, parte 2 (`_DSAO_0009A` a `_DSAO_0016A`, 22 unidades) APROVADA e APLICADA ao fonte em 23/12; bloco 3 ENCERRADO NO FONTE (36 unidades; OBJ em memória pendente na etapa local) (`traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/L3_23DEZ/LEIA-ME.md`). Bloco 4 (Saori), parte 1 (`_DSAO_0017A` a `_DSAO_0019A`): 13 unidades APLICADAS ao fonte em 23/12 (L3-116 recusada); parte 2 (`_DSAO_0020A` a `_DSAO_0027A`): 16 unidades (L3-121 a L3-136) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_DSAO_0028A` a `_DSAO_0031A`): 12 unidades (L3-137 a L3-148) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 4 (`_DSAO_0032A` a `_DSAO_0060B`): 6 unidades (L3-149 a L3-154) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 4 ENCERRADO NO FONTE (13 + 16 + 12 + 6 = 47 unidades, L3-116 recusada; OBJ em memória pendente na etapa local); bloco 5 (Manami), parte 1 (`_EMAN_0001A` a `_EMAN_0004A`): 11 unidades (L3-155 a L3-165) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 2 (`_EMAN_0005A`, `_EMAN_0006A`): 44 unidades (L3-166 a L3-209, 22 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_EMAN_0007A` a `_EMAN_0009A`): 34 unidades (L3-337 a L3-370, 17 pares) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 5 ENCERRADO NO FONTE (11 + 44 + 34 = 89 unidades da leitura normal, mais 18 da repescagem Opus 5.6 na parte 1; OBJ em memória pendente na etapa local); bloco 6 (Manami), parte 1 (`_EMAN_0010A` a `_EMAN_0012A`): 34 unidades (L3-371 a L3-404, 17 pares, item `L3_B6_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 2 (`_EMAN_0013A` a `_EMAN_0015T`): 36 unidades (L3-405 a L3-440, 18 pares, item `L3_B6_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_EMAN_0016A` a `_EMAN_0018T`): 20 unidades (L3-441 a L3-460, 10 pares, item `L3_B6_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 4 (`_EMAN_0019A` a `_EMAN_0021A`): 28 unidades (L3-461 a L3-488, 14 pares, item `L3_B6_P4`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 6 ENCERRADO NO FONTE (34 + 36 + 20 + 28 = 118 unidades; OBJ em memória pendente na etapa local); bloco 7 (Manami), parte 1 (`_EMAN_0022A` a `_EMAN_0024A`): 48 unidades (L3-489 a L3-536, 21 pares + 6 avulsas, item `L3_B7_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 2 (`_EMAN_0025A` a `_EMAN_0026E`): 39 unidades (L3-537 a L3-575, 19 pares + 1 avulsa, item `L3_B7_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 3 (`_EMAN_0027A` e `_EMAN_0028A`): 46 unidades (L3-576 a L3-621, 23 pares, item `L3_B7_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); parte 4 (`_EMAN_0029E` a `_EMAN_0030E`): 30 unidades (L3-622 a L3-651, 13 pares + 4 avulsas, item `L3_B7_P4`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; BLOCO 7 ENCERRADO NO FONTE (48 + 39 + 46 + 30 = 163 unidades; OBJ em memória pendente na etapa local); rota Manami concluída no L3 (bloco 5: 89 + bloco 6: 118 + bloco 7: 163 = 370 unidades da leitura normal, mais 18 da repescagem Opus 5.6 = 388); bloco 8 (Ayase): parte 1 (`_FAYA_0000A` a `_FAYA_0003A`): 27 unidades (L3-652 a L3-678, item `L3_B8_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 80 falas separadas para revisão humana, sem proposta (critério conservador confirmado para o resto da rota); parte 2 (`_FAYA_0004B` a `_FAYA_0010A`): 17 unidades (L3-679 a L3-695, item `L3_B8_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 128 falas separadas para revisão humana, sem proposta; parte 3 (`_FAYA_0011A` a `_FAYA_0014A`): 13 unidades (L3-696 a L3-708, item `L3_B8_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; 182 falas separadas para revisão humana, sem proposta; BLOCO 8 ENCERRADO NO FONTE (27 + 17 + 13 = 57 unidades; OBJ em memória pendente na etapa local). Bloco 9 (Ayase), parte 1 (`_FAYA_0015A` a `_FAYA_0021A`): 23 unidades (L3-709 a L3-731, item `L3_B9_P1`; L3-723 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 96 falas separadas para revisão humana, sem proposta; parte 2 (`_FAYA_0021B` a `_FAYA_0026E`): 21 unidades (L3-732 a L3-752, item `L3_B9_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 106 falas separadas para revisão humana, sem proposta; parte 3 (`_FAYA_0027A` a `_FAYA_0033E`): 15 unidades (L3-753 a L3-767, item `L3_B9_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; 162 falas separadas para revisão humana, sem proposta; BLOCO 9 ENCERRADO NO FONTE (23 + 21 + 15 = 59 unidades; OBJ em memória pendente na etapa local); rota Ayase concluída no L3 (bloco 8: 57 + bloco 9: 59 = 116 unidades); bloco 10 (Sena), parte 1 (`_GSEN_0000A` a `_GSEN_0007A`): 25 unidades (L3-768 a L3-792, item `L3_B10_P1`; L3-792 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 26 falas separadas para revisão humana, sem proposta; parte 2 (`_GSEN_0008A` a `_GSEN_0012A`): 28 unidades (L3-793 a L3-820, item `L3_B10_P2`; L3-801 e L3-805 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 26 falas separadas para revisão humana, sem proposta; parte 3 (`_GSEN_0013T` a `_GSEN_0016A`): 28 unidades (L3-821 a L3-848, item `L3_B10_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12; 26 falas separadas para revisão humana, sem proposta; BLOCO 10 ENCERRADO NO FONTE (25 + 28 + 28 = 81 unidades; OBJ em memória pendente na etapa local); bloco 11 (Sena, `_GSEN_0017T` a `_GSEN_0029E`), parte 1 (`_GSEN_0017T` a `_GSEN_0022A`): 19 unidades (L3-849 a L3-867, item `L3_B11_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); 79 falas separadas para revisão humana, sem proposta; parte 2 (`_GSEN_0023A` a `_GSEN_0025A`): 25 unidades (L3-868 a L3-892, a L3-871 com ajuste, item `L3_B11_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 44 falas separadas para revisão humana, sem proposta; parte 3 (`_GSEN_0027B` a `_GSEN_0029E`): 20 unidades (L3-893 a L3-912, a L3-910 com ajuste, item `L3_B11_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 61 falas separadas para revisão humana, sem proposta; BLOCO 11 ENCERRADO NO FONTE (19 + 25 + 20 = 64 unidades; OBJ em memória pendente na etapa local); rota Sena concluída no L3 (bloco 10: 81 + bloco 11: 64 = 145 unidades); bloco 12 (Kanako, `_KIFK_0000A` a `_KIFK_0016A`), parte 1 (`_KIFK_0000A` a `_KIFK_0004A`): 12 unidades (L3-913 a L3-924, item `L3_B12_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 18 falas separadas para revisão humana, sem proposta; parte 2 (`_KIFK_0005A` a `_KIFK_0009A`): 27 unidades (L3-925 a L3-951, item `L3_B12_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 28 falas separadas para revisão humana, sem proposta; parte 3 (`_KIFK_0010A` a `_KIFK_0016A`): 17 unidades (L3-952 a L3-968, item `L3_B12_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 32 falas separadas para revisão humana, sem proposta; BLOCO 12 ENCERRADO NO FONTE (12 + 27 + 17 = 56 unidades; OBJ em memória pendente na etapa local); auditoria das separadas do bloco 12 (item `RH_B12`): 13 unidades APLICADAS ao fonte em 24/12; bloco 13 (Kanako, `_KIFK_0017A` a `_KIFK_0039E`), parte 1 (`_KIFK_0017A` a `_KIFK_0024A`): 19 unidades (L3-969 a L3-987, item `L3_B13_P1`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 33 falas separadas para revisão humana, sem proposta; parte 2 (`_KIFK_0025A` a `_KIFK_0032A`): 22 unidades (L3-988 a L3-1009, item `L3_B13_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 16 falas separadas para revisão humana, sem proposta; parte 3 (`_KIFK_0033T` a `_KIFK_0039E`): 33 unidades (L3-1010 a L3-1042, item `L3_B13_P3`; as 27 da leitura e 6 acréscimos de consistência, L3-1037 a L3-1042, em `_KIFK_0014A`, `_KIFK_0029A`, `_KIFK_0033T` e `_KIFK_0034A`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 13 falas separadas para revisão humana, sem proposta; BLOCO 13 ENCERRADO NO FONTE (19 + 22 + 33 = 74 unidades; OBJ em memória pendente na etapa local); ROTA KANAKO CONCLUÍDA NO L3 (bloco 12: 56 + bloco 13: 74 = 130 unidades); auditoria das separadas do bloco 13 (`RH_B13`): 14 unidades APLICADAS ao fonte em 24/12; bloco 14 (Cenários das irmãs da Kuroneko), parte 1 (`_IYAM_0000A` a `_IYAM_0005A`): 25 unidades (L3-1043 a L3-1067, item `L3_B14_P1`; as 23 da leitura e 2 acréscimos de consistência, L3-1066 e L3-1067, em `_CKUR_0008A` e `_KIFK_0014A`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 9 falas separadas para revisão humana, sem proposta; parte 2 (`_IYAM_0006A` a `_LTAM_0000A`): 19 unidades (L3-1068 a L3-1086, item `L3_B14_P2`; 4 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local; partes 1 e 2: 25 + 19 = 44 unidades); 10 falas separadas para revisão humana, sem proposta; parte 3 (`_LTAM_0001A` a `_LTAM_0003A`): 21 unidades (L3-1087 a L3-1107, item `L3_B14_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12; 28 falas separadas para revisão humana, sem proposta; BLOCO 14 ENCERRADO NO FONTE (25 + 19 + 21 = 65 unidades; OBJ em memória pendente na etapa local); bloco 15 (Cenários extras), parte 1 (`_JDAI_0000A` a `_JDAI_0002A`): 16 unidades (L3-1108 a L3-1122 e L3-1124, item `L3_B15_P1`; 1 com ajuste) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); L3-1123 (`_JDAI_0002A`@136) retirada; texto vigente mantido; 32 falas separadas para revisão humana, sem proposta; parte 2 (`_JDAI_0003A` e `_JDAI_0004A`): 20 unidades (L3-1125 a L3-1144, item `L3_B15_P2`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 46 falas separadas para revisão humana, sem proposta; parte 3 (`_JDAI_0006A` e `_JDAI_0007A`): 14 unidades (L3-1145 a L3-1158, item `L3_B15_P3`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 24/12 (OBJ em memória pendente na etapa local); 19 falas separadas para revisão humana, sem proposta; BLOCO 15 ENCERRADO NO FONTE (16 + 20 + 14 = 50 unidades). **L3 ENCERRADO NO FONTE em 24/12:** as cenas dos 15 blocos do `MAPA_L3.tsv` foram lidas e as unidades aprovadas estão aplicadas; nada foi validado no jogo. Das 15.338 falas do mapa, 14.022 foram lidas e avaliadas; as outras 1.316 estão em `traducao/disco2/revisao_humana/` e foram só identificadas, sem avaliação do texto. **ETAPA DE TEXTO EM NUVEM 100% CONCLUÍDA em 24/12:** auditoria independente das rodadas 84–98 (`AUD_L3_B13_B15`, 4 unidades aplicadas, -1 exceção L5) e 100% da fila `revisao_humana/` + `SEPARADAS_REVISAO_HUMANA.tsv` fechadas (`RH_B13`: 419/14, -2 exceções L5; `RH_B14`: 268/15, -6 exceções L5; `RH_B15`: 152/7; total consolidado `RH_L2` + `RH_B1` a `RH_B15`: **3.850 falas auditadas, 233 corrigidas, 0 pendentes**; 185 exceções L5 restantes). Pendentes apenas itens de etapa local: OBJ em memória, títulos/UI da Issue #2, gráficos/ISOs e eventual L4. Repescagem Opus 5.6 (2ª passada dos blocos 3, 4 e 5 parte 1): bloco 3, recorte 1 (`_DSAO_0000A` a `_DSAO_0006A`): 11 unidades (L3-210 a L3-220, item `L3_B3_R1_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 2 (`_DSAO_0007A` a `_DSAO_0012A`): 17 unidades (L3-221 a L3-237, item `L3_B3_R2_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 3 (`_DSAO_0013A` a `_DSAO_0016A`): 21 unidades (L3-238 a L3-258, item `L3_B3_R3_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); REPESCAGEM DO BLOCO 3 ENCERRADA NO FONTE (11 + 17 + 21 = 49 unidades); bloco 4, recorte 1 (`_DSAO_0017A` a `_DSAO_0019A`): 14 unidades (L3-259 a L3-272, item `L3_B4_R1_OPUS`; L3-271 reabre a L3-109) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 2 (`_DSAO_0020A` a `_DSAO_0027A`): 17 unidades (L3-273 a L3-289, item `L3_B4_R2_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 3 (`_DSAO_0028A` a `_DSAO_0031A`): 14 unidades (L3-290 a L3-303, item `L3_B4_R3_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); recorte 4 (`_DSAO_0032A` a `_DSAO_0060B`): 15 unidades (L3-304 a L3-318, item `L3_B4_R4_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); REPESCAGEM DO BLOCO 4 ENCERRADA NO FONTE (14 + 17 + 14 + 15 = 60 unidades); bloco 5, parte 1 (`_EMAN_0001A` a `_EMAN_0004A`): 18 unidades (L3-319 a L3-336, item `L3_B5_P1_OPUS`) APROVADAS (autonomia editorial) e APLICADAS ao fonte em 23/12 (OBJ em memória pendente na etapa local); REPESCAGEM OPUS 5.6 ENCERRADA NO FONTE (bloco 3: 49 + bloco 4: 60 + bloco 5 parte 1: 18 = 127 unidades). L4 não autorizado.

> *Histórico:* **PROJETO SUSPENSO (17/12/2026, ≈ 23h, decisão do Mike) e ARQUIVADO no GitHub privado.** Comece por `RETOMADA_COMPLETA_OREIMO.md`
> (raiz): restauração (ramo `arquivo-completo` + anexos da release `OREIMO_ARQUIVAMENTO_COMPLETO` do repositório privado
> `Solisfeeld/oreimo-portable-ptbr`), ISOs originais (hashes), patches xdelta3, ambiente, pendências exatas e próximo passo.
> Pedido: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_ARQUIVAMENTO_GITHUB_LIMPEZA.md`. Nada foi aprovado na suspensão.


> **17/12/2026 (noite) — auditoria linguística, etapa 2 (10 pontos do Mike):** T-5 confirmado (KIFK_0015A@108 mantida; conferência visual na ISO consolidada); 80 propostas por gravidade (`PROPOSTAS_v2`), 60 de pontuação final (310 conferidas uma a uma), norma do travessão T1–T7 (2.429 ocorrências, 198 para conferir), achado das reticências (D2 usa "......" no meio/fim em ≈ 3.850 lugares, contra o glossário; R-A/B/C), níveis escolares (sem contradição; recomendação A), T-6 com JP/EN/PT, plano L0–L7 (≈ 31.600 falas de leitura; reservas D1 FORA 4.073 + D2 G2 655 / G3 257 dependem do Mike); teste/ferramenta históricos REVERTIDOS (6/6 hashes; adendo em `AG/T5_APROVADO_17DEZ/`); nada aplicado, nenhuma ISO; G-12/G-13 adiados. Pasta: `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/etapa2/LEIA-ME.md`.

> **14/12/2026, 23h17 — DISCO 1 PROMOVIDO (D-D1, autorizado pelo Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_14DEZ_DD1_RECONSTRUCAO_D1.md` e `…_PROMOCAO_D1.md`).**
> - Nova `entrega/Oreimo_Disco1_PTBR.iso`: 1.696.772.096 bytes, md5 1ea0b2ba2f9c3f636a0a50b812b26380, sha256 9b67a1f8851ae2fad5532aaabd50a267b5bdb985a25896ae2dd7c09dd7a25871.
>   - Composição: E5 + AG21 + v6 (construtor com anel legado + A3 22NOV_ap + E5 + `--hud`).
>   - Reconstruída do zero e byte a byte igual à EXP do D1 de 07/12, onde estão todas as provas no jogo: 34/34 finais e 18.472/18.475 falas.
> - Entrega anterior (53eab298) preservada em `backups/disco1/Oreimo_Disco1_PTBR_ENTREGA_2026-11-01_md5-53eab298.iso` (md5, sha256 e cmp conferidos).
> - Relatório: `traducao/AUDITORIA_GLOBAL_06DEZ/DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`.
> - A promoção não aprova as demais candidatas e não autoriza publicação: o item do Internet Archive continua com a 53eab298.
> - Também em 14/12: **auditoria funcional por fala encerrada** (D1 18.472/18.475; D2 18.427/18.681 + 251 fechadas por captura ou código morto).

> **08/12/2026, 20h45 — PAUSA PELO LIMITE SEMANAL (pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`). Retomar por `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`** (estado exato, checkpoints, próxima ação, comandos). Pedido de rotas de 08/12 continua EM ANDAMENTO: D2 15/23 fins e D1 13/34 fins em jogo normal (todas as partidas iguais ao roteiro); 1ª fase do D1 concluída (d1_01–d1_16, inclusive AG21 reproduzido na EXP); 2ª fase parada com segurança (PARAR_LOTE) depois do d1_17; guias da internet: prioridade da próxima sessão. Nada alterado em ISO oficial, manifesto, A3 ou tradução; nada promovido ou publicado.

> **08/12/2026 — rotas, finais e desbloqueáveis (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_ROTAS_FINAIS_DESBLOQUEAVEIS.txt`; checkpoint R1…R9; EM ANDAMENTO):** nada promovido, aprovado ou publicado; nenhuma ISO, cena, manifesto, A3, EBOOT ou entrega alterado. **Mapa de rotas** dos dois discos com a semântica das variáveis lida no EBOOT (`traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/LEIA-ME.md`): D2 268 cenas, 23 fins (10 bons, 13 teatros), roteiro mínimo para cada fim; D1 299 cenas, 34 fins, **roteiro conferido por reexecução exata para os 34** (22 na 1ª partida, 12 com progresso). **Jogo normal** com o piloto novo (`ferramentas/ppsspp/piloto.py`) no D2 EXP: registro em `ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv`, checkpoints `build/checkpoints/D2_ROTAS_08dez_0*`. **AG21** resolvido na análise: a 1ª entrada é inerte (contagem 0), a 2ª é a ativa; na entrega ela salta ao `BKIR_0109E` (`AG21_BKIR_0107A_08DEZ/`). **AG22** resumido para decisão (o EN tem os mesmos casos, exceto o `_GSEN_0025A`@20). **Texto 4623**: contexto documentado (`TEXTO_4623_08DEZ/`). **Ramo C/_JDAI**: exige o "CG completo" do D1 (`ROTAS_D1_PLANO_CG.txt`). **Andamento (manhã de 08/12):** D2 — **os 10 finais bons alcançados em jogo normal** (o da Tamaki exigiu obter o Record 46 na rota Kanako com as 2 réplicas do `_KIFK_0006T` e então um Novo jogo) + 5 finais ruins; checkpoint `D2_ROTAS_08dez_09_pos_LTAM_0003A`. D1 — save antigo do D1 guardado (`build/checkpoints/D1_CARTAO_ANTES_ROTAS_08dez/`) e retirado do cartão isolado; sistema limpo, Opções "Pular" = Tudo; `BKIR_0160E` e `EMAN_0070E` feitos (80/80 e 52/52 cenas do roteiro); lote das outras 24 partidas do D1 (1ª e 2ª fase, com a reprodução do AG21 na EXP) EM ANDAMENTO (`AG/scripts/rotas_sessao/d1_lote.sh`, sessões `testes/visuais/etapaE_08dez/s89r*`). Piloto corrigido (vídeo, título do D1); o PPSSPP isolado travou 4 vezes no dia (o lote reabre o emulador e repete a partida).

> **07/12/2026, noite 4 — continuação do mesmo pedido (checkpoint N4-1…N4-11):** nada promovido, aprovado ou publicado; nenhuma ISO oficial, cena, manifesto, A3 ou EBOOT alterado. **Ramo C (tipo 104), lógica esclarecida** por depuração só de leitura (s68/s69/s69b): a 1ª consulta lê `SYSTEM.DAT` do ULJS00358 (jogo de 2011) e a 2ª, `SYSTEM.DAT` do NPJH50568 (D1 Tsuzuku); o valor 2 sai se o elemento 166 do 2011 for 1 ou 2 ou se o byte 8 do D1 for ≠ 0 (basta um); "completo" = CGs de evento completas, a mesma condição do Bônus que libera os `_JDAI`; o teste continua BLOQUEADO (sem save real) — `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §9. **AG19b 4/4**: `_GSEN_0003A`@72 vista no jogo (s70, O.R.E. 47 usado, x≈415 < 429) — `AG19_linhas_largas_07dez/LEIA-ME.md` §11. **Janela de Record do D1** (AKYO_0030A bloco 118; JP × entrega × EXP; sw1x s72–s74 e OpenGL 2× s75–s77): funciona nas 3; sem franja nem halo; a diferença entrega × EXP no `os_icon` é o v6 aprovado em 17/11, não o E5 — `D1_CUTINS_JOGO_07DEZ/LEIA-ME.md` §5. **E11:** escolha de rota do D2 em execução normal (s71), encadeamento `_GSEN` (s70), Instalar do D2 (s78), vídeos e HCA do D2 10/10 iguais ao JP (`AG/scripts/e11_audio_video_d2_07dez.py`); matriz v3 com a coluna N4. AG21: duas entradas para o O.R.E. 28; a condição da 2ª não foi identificada; não visto no jogo. AG20: a ISO de teste existe (`build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso`). Evidências do AG19 no ZIP v2 (item 17). Conferência: acréscimo N4 em `CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/INDICE.md` (ZIP v2 intacto). ISOs de inspeção da noite 4 apagadas depois da prova de reprodutibilidade; cartão 12/12; config sw1x; ≈ 11 GiB livres (10,97 GiB medidos no fim; os vídeos de gravação do PPSSPP isolado, `build/ppsspp/config/ppsspp/PSP/VIDEO/`, ocupam 2,4 GiB e foram mantidos como evidência).

> **07/12/2026, noite 3 — continuidade pós-ISO EXP do D1 (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_CONTINUIDADE_POS_ISO_EXP_D1.txt`; checkpoint N3-1…N3-11):** nada promovido, aprovado ou publicado; nenhuma ISO oficial alterada. **Cut-ins do D1 no jogo** (ISOs de inspeção com a pasta inteira da cena, script `AG/scripts/iso_inspecao_pasta_07dez.py`; JP × entrega × EXP; sw1x e OpenGL 2×): a EXP tira a franja escura da entrega no Pegou! (1,81 % → 0,51 %, JP 0,27 %) e no Início da Conversa a Dois (0 px mais escuros), sem halo claro novo; relatório `traducao/AUDITORIA_GLOBAL_06DEZ/D1_CUTINS_JOGO_07DEZ/LEIA-ME.md`. **Achado AG21 (ALTA): na ENTREGA do D1, a 2ª opção da janela de Record do BKIR_0107A salta para outra cena**; está correto na EXP; não foi visto no jogo (`VERIFICADOR_14_17_D1_07DEZ/LEIA-ME.md`, que explica também o 14/17: G1/M1 = invocação e retrato antigos, G3 = HUD aprovado, C1 = AG21). **E11:** grafo estático, D1 EXP e D2 EXP com 0 erro de salto/opção e todos os finais alcançáveis (30/30 e 17/17); `_JDAI_*` = Cenários extras do D2, bloqueados por exigirem save do D1 (`E11_COBERTURA_07DEZ/LEIA-ME.md`; matriz `COBERTURA_JOGO_D1_D2_v3_07dez.tsv`). AG20: no D1 o minijogo não está no Extras, igual ao JP. Ramo C: bloqueado (sem save real). AG19b: 3 de 4 linhas vistas no jogo sem contato (`_GSEN_0024A`@329 vista com a pasta inteira, x≈412; o erro do emulador era da inspeção só-OBJ); `_GSEN_0003A`@72 está no ramo de Record (O.R.E. 47), inconclusiva. **Achado AG22 (D2): texto ampliado ｛N：｝ em 3 linhas passa do pé da caixa; `_GSEN_0025A` bloco 20 cortado no jogo, mais 6 por medida/rente; nada alterado (`AG22_altura_escala_07dez/LEIA-ME.md`).** O cartão isolado foi restaurado (12/12) depois de o jogo autossalvar na s64. Próxima construção do D2: `PROXIMA_CONSTRUCAO_D2_07DEZ.md`. Conferência: pasta complementar `CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/` (v2 intocado).

> **07/12/2026, noite 2 — autorizações pós-conferência (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_AUTORIZACOES_POS_CONFERENCIA.txt`; checkpoint Z1–Z12):** **AG19 aplicado oficialmente**: só as 3 quebras ＿ (`_KIFK_0015A`@108, `_BKIR_0018A`@111, `_FAYA_0006G`@73), conferidas no jogo; EBOOT e quebrador intactos. Teste novo `testes/teste_area_segura_caixas.py`, com as exceções em `testes/area_segura_excecoes.tsv`. Achado AG19b: 4 linhas marginais de 485–489 u, em conferência no jogo. **AG20** (bd_pmenu "Personagens"): a causa é a palavra v3 (95 px) ser maior que a mancha vazada (~80 px). A candidata só alonga a mancha. No jogo do D2, a vigente mostra "ersonagens" e a candidata mostra a palavra inteira. ISO de teste `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso`; aprovação do Mike pendente. **USOU!!** encerrado: a versão atual fica. **Teste novo do D2 pós-A6** (`testes/teste_estado_d2_pos_A6.py`): TUDO OK, com 12/12 negativos detectados; o teste histórico foi preservado. **ISO EXPERIMENTAL do D1** `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso` (md5 1ea0b2ba…): construtor + A3 com 22NOV_ap + 84 E5 + HUD V13. Todas as diferenças em relação à entrega estão explicadas; regressões OK; é reprodutível; a entrega está intacta. No jogo: sw1x e OpenGL 2× (JP × entrega × EXP), sem franja nova; os cut-ins do D1 ainda não foram vistos. **Ramo A do tipo 104** visto no jogo (6/6), com o cartão isolado restaurado 12/12; o ramo C exige um save real de jogo completo (nada fabricado). Indicadores por etapa: `traducao/AUDITORIA_GLOBAL_06DEZ/INDICADORES_D1_D2_07DEZ.md`. Conferência: arquivos `N2_*` + ZIP v2. Nada promovido nem aprovado automaticamente.

> **07/12/2026, noite — continuidade pós-ISO experimental (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_CONTINUIDADE_POS_ISO_EXP.txt`; checkpoint Y1–Y10):** a ISO experimental do D2 (md5 0f8c3adc…) é preservada como referência e não é promovida. 57 → 53: ficaram fora ORN118 ×2 e CUT_ORN120/126 (`traducao/AUDITORIA_GLOBAL_06DEZ/ISO_EXP_D2_07DEZ/CORRESPONDENCIA_57_53.tsv`). **Conferência completa:** `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ/INDICE.md` (19 itens, folhas padronizadas JP/EN/PT/candidata em 1:1 e ampliadas, capturas reais) e o ZIP `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ.zip`. USOU!!: a diferença de acabamento existe, mas é estrutural; a correção descaracterizaria a edição do Mike, então fica a versão atual (`E7_USOU_07DEZ/acabamento_07dez/`). AG19: a quebra automática do EBOOT PT está desligada e o construtor não parte palavra maior que a linha. Só 3 casos (todos no D2); `_KIFK_0015A`@108 cortado no jogo; candidatas com ＿ testadas no jogo e completas; não aplicadas. As 5 falhas do `teste_auditoria_d2` têm uma causa só: expectativas anteriores à integração (2.610 = 43 V4 + 2.567 A6, mais as 4 trocas da F13). Sem regressão (`TESTE_AUDITORIA_D2_DIAG_07DEZ/`). ISO base intermediária removida (reprodutível byte a byte; autorizado). Escopo da ISO experimental do D1: `CANDIDATAS_D1_07DEZ/LEIA-ME.md` §4. E11: minijogo, Álbum, Opções e Conexão de dados percorridos. Achado novo AG20: "ersonagen" cortado na pausa do minijogo (bd_pmenu v3). Indicadores com numerador/denominador em `INDICADORES_D1_D2_07DEZ.md`.

> **17/12/2026 — T-2 ENCERRADO (alternativa A)**: só os tokens 3215 e 4545 do D1, "Aperte um botão." → "Pressione um botão", no `envpsp.tsv` oficial do D1 (registro `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv`; protegido em `traducao/AUDITORIA_GLOBAL_06DEZ/T2_APROVADO_17DEZ/`; sem conflito com o T-8; só num build novo do D1). **T-3 ENCERRADO (alternativa A)**: "Comentários de CG 2" nas 6 ocorrências, só D1 3213 e D2 3253 alterados (`traducao/AUDITORIA_GLOBAL_06DEZ/T3_APROVADO_17DEZ/`). **T-4 ENCERRADO (alternativa B)**: D1 3214 e D2 3254 (`traducao/AUDITORIA_GLOBAL_06DEZ/T4_APROVADO_17DEZ/`). **T-5 APROVADO: diálogos PT em 100 %** (368 falas do D2 aplicadas; `traducao/AUDITORIA_GLOBAL_06DEZ/T5_APROVADO_17DEZ/`; capturas reais pendentes na ISO de teste consolidada). Auditoria linguística D1+D2, 1ª etapa: 70 propostas aguardando conferência (`traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/`); nada aplicado.
>
> **17/12/2026 — G-11 ENCERRADO DEFINITIVAMENTE**: bd_tbg V4 dos dois discos aprovadas ("a" de um andar e espaçamento do JP; D1 e47f4b13, D2 999efb95), protegidas em `traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V4_APROVADO_17DEZ/` e reservadas para o 22NOV_aq; V3 = histórico; sem ISO. G-13 ADIADO (B não aprovada): revisão futura conjunta com o cartaz CG312A em uma linha; kanji JP mantido temporariamente. G-12 adiado. T-1 ENCERRADO: `_JDAI_0001A` @168 "…esta guerra＿não pode ser revelada." / @169 "A quem?" aplicados no D2 (ST ok, registro de aprovação, regressão TUDO OK). G-13 apresentado, aguardando A/B. **G-12:** revisão gráfica futura dos três botões da pausa do minijogo (Continuar, Personagens, Título), adiada.
>
> **17/12/2026 — T-8 (Dicas O.R.E.) APROVADO DEFINITIVAMENTE E ENCERRADO** (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`): a v4 (165 páginas, 58 alterações linguísticas, patch localizado do EBOOT do D1) é a referência protegida em `traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V4_17DEZ/` (procedimento de integração + regressão `testes/teste_t8_dicas_aprovado.py`), reservada para o 22NOV_aq; nada promovido. Estado vigente detalhado: `CLAUDE.md` e a última seção de `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`. G-9 (bd_thelp01) APROVADO em 17/12: PT corrigida de 20/11, protegida em `traducao/AUDITORIA_GLOBAL_06DEZ/G9_BD_THELP01_APROVADO_17DEZ/`; pendente a tela Ajuda na ISO de teste consolidada do D2. G-10 (14 balões do D2) APROVADO em 17/12. Botões do menu de pausa do minijogo (G-12/AG20): adiados como pendência separada.

> **07/12/2026, tarde — execução autorizada pelo Mike (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_EXECUCAO_INTEGRACAO.txt`; checkpoint X1–X10):** ISO EXPERIMENTAL do D2 gerada e validada: `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…). Ela traz as cenas oficiais (A6 + 18 falas do tipo 104) e o 22NOV_ap, mais 53 correções de transparência do E5 (manifesto experimental separado; A3 e 22NOV_ap intactos). Contra a 22NOV_ap só mudam o lote E5, os 18 blocos 104 e um nó do Fluxograma que estava em JP (AG18, agora PT). Regressões OK: A3 32/32, 5 gráficas, roundtrip 35/35, quebra. **No jogo** (OpenGL 2× em vídeo, JP × 22NOV_ap × EXP): a franja escura some no USOU!!, NOVO, Extras, Lista/Dicas e cut-ins "Pegou!", com 0 px mais escuros; software 1× idêntico. O tipo 104 aparece em PT na cena e no Histórico (ramo B). As 43 sem ST foram regularizadas como rev1 + NT (não é aprovação). E7: USOU!! vigente mantido, só a correção de transparência. D1: 84 candidatas de transparência prontas (simulação da A3 OK); reconstrução não autorizada. Decisões registradas: ORN118 sem alteração, ORN149 preservado, riscos "pressione start"/"Ir" como no JP. Pasta de conferência do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ/LEIA-ME.md`. Cobertura real: `traducao/AUDITORIA_GLOBAL_06DEZ/COBERTURA_SESSOES_07DEZ.md`.

> **07/12/2026, manhã — E5 (transparências) CONCLUÍDO como classificação + candidatas; E6, E12 e E13 iniciados/registrados (checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`):** nenhuma ISO, manifesto, A3 ou arquivo oficial alterado. E5 (`traducao/AUDITORIA_GLOBAL_06DEZ/E5_TRANSPARENCIAS_07DEZ/LEIA-ME.md`): simulação bilinear 2× calibrada pelo P10, fundos claros e escuros; varredura de todas as 573 texturas PT ≠ JP; 209 classificadas. Achado AG16: o lote final "Pegou!" (30/11) tem transparentes (71,112,76), o JP tem branco → franja escura em OpenGL 2× (só simulação). Ação CORRIGIR proposta: D2 57 (46 cut-ins, os_icon P10, sg_new P05, bd_pmenu, et_icon ×2, CUT_PCUT03, ícones), D1 84 (só plano). Candidatas A/B só de paleta/transparentes: nenhum pixel visível muda; reencode pela A3 idêntico (0 falhas). ORN149 protegido (sem candidata). E6 (`traducao/AUDITORIA_GLOBAL_06DEZ/P01_P06_borda_inferior/E6_07dez/LEIA-ME.md`): o lixo da linha 40 = restos do al_bg.gim.gz no heap (AG17); nenhuma solução totalmente segura; candidata parcial de remap (alfa 90 → 13). E12: 14 degraus sem problema de transparência; CUT_ORN120/126 entram no AG16. E13: `traducao/AUDITORIA_GLOBAL_06DEZ/E13_PLANO_D1_07DEZ.md`. Pacote único de candidatas para a ISO de teste D2: `traducao/AUDITORIA_GLOBAL_06DEZ/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5 (build NÃO executado).
> **07/12/2026, 01h — camadas 1 e 2 do plano de espaço EXECUTADAS (autorização do Mike, `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt`; checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`, C8–C9):** 16,10 GiB recuperados, livre 4,85 → 20,95 GiB; registro item a item (caminho, tamanho, hash, cópia preservada) em `traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_07DEZ/` (RELATORIO_EXECUCAO_CAMADAS_1_2.md + REGISTRO.tsv). Camada 1: 4 `build/saida_*` sem folha GPDA única + 685 `__pycache__` (11 `saida_*` com gráficos/OBJ únicos de outubro MANTIDOS, 2,09 GiB não realizados). Camada 2: 1 ISO idêntica à entrega D1, 1 WAV duplicado; venvs, `extraido/*` e pastas "Japan Disc 2" das 7 raízes de fase trocados por links simbólicos de pasta para a cópia preservada (sem hard links). Validação: 9/9 ISOs protegidas, backups C0/A6/E2B íntegros, manifesto 22NOV_ap/A3/envpsp D1 inalterados, OBJ em memória = F14 (exceto os 18 blocos 104 do _AKYO_0000A), A3 32/32, 5 regressões e teste_quebra OK; nenhum build. Camadas 3 e 4 NÃO autorizadas; Ollama (`ferramentas/tradutor_contextual/`) é ferramenta do projeto e foi preservado. Novas dependências: `build/venv`, `build/extraido/*` e a pasta original do Disco 2 JP alimentam as raízes; `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` é usada pelo `testes_a3.py` (N4). Também: 43 unidades com PT sem ST = "43 da V4" (integradas em 08/11; estado correto ≈ rev1, NÃO ok; proposta ST rev1 + NT não aplicada — `traducao/AUDITORIA_GLOBAL_06DEZ/INVESTIGACAO_43_SEM_ST_07DEZ.md`); ORN149: teste técnico já feito (sw1x + OpenGL 2×), falta só a avaliação visual do Mike + animação/áudio (`traducao/AUDITORIA_GLOBAL_06DEZ/ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md`). Próximo: E5 (transparências).
> **07/12/2026, 00h — continuidade pós-A6 + auditoria de espaço (checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`, passos C1–C7):** nenhuma ISO gerada, nenhum build, nada apagado/movido/ligado/compactado. Prontos para o Mike: conferência textual (`traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md`: 18 falas 104, 2 de depuração, 13 títulos do Álbum, Dicas = 13 mudanças de redação + 1 quebra manual, 6 títulos longos do D1); estados de cobertura em separado (`AG/ESTADOS_COBERTURA_SEPARADOS_06DEZ.md`); indicadores D1/D2 por contagem (`AG/INDICADORES_D1_D2_07DEZ.md`); plano da ISO de teste D2 pós-A6, build NÃO executado (`AG/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md`); AG15 decidido (PARAM.SFO em JP = decisão de localização). **Auditoria de armazenamento** (`traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/PLANO_OTIMIZACAO_ESPACO.md`): projeto 108,7 GiB, livre 4,40 GiB, 39 ISOs = 54,3 GiB, duplicatas exatas 28,1 GiB; camadas sem dupla contagem 1 = 2,95 · 2 = 15,23 · 3 ≈ 5,7 · 4 = 49,73 GiB — aguardam autorização camada a camada. Próximo: E5.
> **06/12/2026, noite — etapa E (checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`):** por autorização do Mike ("COMPLEMENTO — AUTORIZAÇÃO DA IMPORTAÇÃO TEXTUAL", `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_06DEZ_AUTORIZACAO_IMPORTACAO.txt`): (1) **importação OFICIAL A6 executada** — as 2.567 unidades do D2 (já traduzidas, consolidadas e auditadas nas Fases 8–14; NÃO eram traduções faltantes) estão nos arquivos de cena oficiais com ST rev1 e NT de procedência/grupo; autorização de importação ≠ aprovação editorial (G1 1.628 revisadas pela IA na F13, G2 665 só verificação objetiva, G3 260 reservadas a revisão humana, G4 14 aguardam o Mike); 18.986/18.986 com PT, 0 sobrescritas indevidas, 24 trocas previstas (patch 7 + 17 editoriais F13), OBJ em memória 269/269 = F14 = 22NOV_ap (`traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md`; backup `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/`); (2) **extrator corrigido para o tipo 104** nas ferramentas oficiais + as 18 falas no `_AKYO_0000A` (ST rev1, revisão do Mike pendente); D1 com OBJ idênticos; D2 muda só os 18 blocos (`traducao/AUDITORIA_GLOBAL_06DEZ/P07_falas_tipo104/integracao_oficial_06dez/LEIA-ME.md`); (3) E4/AG06 (Dicas O.R.E.): proposta completa, 157 páginas no perfil do ícone, NÃO aplicada (`traducao/AUDITORIA_GLOBAL_06DEZ/AG06_dicas_sobre_icone/revisao_E4/LEIA-ME.md`); (4) busca de textos ignorados: nada novo além do AG15 (título do PARAM.SFO em JP: decisão). Matriz de cobertura v2 (8 níveis + indicadores): `traducao/AUDITORIA_GLOBAL_06DEZ/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv`. Nenhuma ISO gerada ou alterada, nenhum build. Correção de registro: "build novo usaria a reserva EN" estava errado (o D2 usa --base-jp: sem PT → JP) e não se aplica mais.
> **06/12/2026, noite (etapa D CONCLUÍDA quanto à investigação — NADA FORMALIZADO):** nenhuma ISO, manifesto (22NOV_ap vigente), A3, executável ou arquivo vigente do D1 alterado. Estado de P01–P11 e AG01–AG11 + decisões pendentes do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_GLOBAL_D1_D2_06DEZ.md` (§6). Confirmados no jogo: P04, P07 (ramo B), P08, P10 (D2, OpenGL 2× sobre fundo claro), AG06 (Dicas da Lista O.R.E. invadem o ícone 128 em todas as páginas; o JP não). P09 sem defeito técnico (pulsação do código, geometria = JP); P11 AA/integração OK. Lettering os_icon: candidatas CAND3 N1/N2/N4 (ESCOLHER + USAR?, D1 e D2) em `AG/P03_P02_lettering_os_icon/candidatas_v21_06dez/`. Matriz de cobertura `AG/COBERTURA_JOGO_D1_D2.tsv`; AG11 = 2.567 unidades D2 vazias nas cenas (PT só via F14). Retomada: `PROMPT_RETOMADA_06DEZ.md`. Espaço livre 3,5 GB.
> **06/12/2026 (etapa D — 11 problemas do Mike + complemento + auditoria; EM ANDAMENTO, NADA FORMALIZADO):** pasta `traducao/AUDITORIA_GLOBAL_06DEZ/` (ocorrências em `OCORRENCIAS_06DEZ.tsv`, checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ.md`). Nenhuma ISO, manifesto (22NOV_ap continua vigente) ou A3 alterado. Comprovados: P01 (motor, existe no JP), P04 (EBOOT, D1+D2, visto no jogo), P07 (blocos tipo 104), P08 (D2 sem a correção "Trocar exibição" do D1; proposta 4 tokens), P11 (bases 1 px fora do EN no D2 e no D1 entregue; candidatas D1/D2). ORN149 visto no PPSSPP isolado em software 1× nos 3 formatos = A27m4 e também em OpenGL 2× por vídeo (falta a conferência do Mike). P06 confirmado = P01 (existe no JP); P05 compatível com a causa no jogo; P10 inconclusivo (fundo preto). Complemento: os_icon do D1 entregue = acabamento antigo (o d1_v6 vigente já é limpo; falta build do D1 autorizado); candidatas de lettering ESCOLHA/ESCOLHER/USAR? D1+D2 com meios-tons do JP. Pendentes: P10 em fundo claro, P09, P07 no jogo, Dicas O.R.E. sobre o ícone 128 (AG06), auditoria global e matriz de cobertura.
> **04/12/2026 (ISO de teste D2 22NOV_ap — CONCLUÍDA):** ISO de teste D2 GERADA e validada (04/12, autorização do Mike): `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (1.705.205.760 bytes; md5 0bd94f1dc7af0ccd9188523ae30e639b; sha256 a7e03d510409fdec897e9a9704b532838e0d377d053e38e3aeb6a396310a02f7); A3 manifesto completo 22NOV_ap + --hud sobre a F14 (F14 inalterada, md5 363bddc7…): 232 entram / 5 fora / 371 RES.DAT / 4 first.dat, = simulação; ORN149 nos 4 destinos = PNGs A27m4 (0 px); validação E1–E6 OK; nenhum OBJ alterado. Resumo `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/ISO_TESTE_D2_22NOV_ap.md`. **PPSSPP NÃO realizado** — roteiro `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md` §2. Próximo: teste do Mike.
> **04/12/2026 (Record ORN149 PODRE — ícone (matriz A27m4), pequeno 64×48 e cut-in A aprovado):** Record ORN149 PODRE — ícone (matriz A27m4), pequeno 64×48 e cut-in A APROVADO DEFINITIVO (cut-in A; B só experimental); manifesto **22NOV_ap** (sha256 293772fa…); A3 padrão, testes 32/32 + 5 regressões OK (91 balões), simulações OK (isolada 3/4; D2 --hud 232). PPSSPP não realizado (procedimento pronto). Próximo: ISO de teste D2 (A3 --aplicar sobre a F14) + teste do ORN149 no PPSSPP pelo Mike — aguardam autorização; depois pequeno + cut-in do ORN120, ORN126, bd_thelp01, 14 degraus. Progresso: D1 99,7 % / 99,7 %; D2 97,6 % / 98,4 %; total 98,8 % / 99,2 %.
> **03/12/2026 (Record ORN149 PODRE — ícone (matriz J), pequeno 64×48 e cut-in A aprovado):** Record ORN149 PODRE — ícone (matriz J), pequeno 64×48 e cut-in A APROVADO DEFINITIVO (cut-in A; B só experimental); manifesto **22NOV_ao** (sha256 fbe8a97b…); A3 padrão, testes 32/32 + 5 regressões OK (91 balões), simulações OK (isolada 3/4; D2 --hud 232). PPSSPP não realizado (procedimento pronto). Próximo: ISO de teste D2 (A3 --aplicar sobre a F14) + teste do ORN149 no PPSSPP pelo Mike — aguardam autorização; depois pequeno + cut-in do ORN120, ORN126, bd_thelp01, 14 degraus. Progresso: D1 99,7 % / 99,7 %; D2 97,6 % / 98,4 %; total 98,8 % / 99,2 %.
> **02/12/2026 (Records ORN102 (leve −6%) e ORN103 (moderada −25%) — ícone, pequeno e cut-in (22NOV_am → 22NOV_an: texto de aprovação no padrão) aprovado):** Records ORN102 (leve −6%) e ORN103 (moderada −25%) — ícone, pequeno e cut-in (22NOV_am → 22NOV_an: texto de aprovação no padrão) APROVADO; manifesto **22NOV_an** (sha256 6767f39f…); A3 padrão, testes 32/32 + 5 regressões OK (91 balões), simulação OK. ORN149 PODRE — lettering reconstruído do zero sobre a arte limpa do Mike (só o ícone) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 96,8 % / 98,4 %; total 98,5 % / 99,2 %.
> **01/12/2026 (KIFK_0028TD final + KIFK_0030TA aprovado):** KIFK_0028TD final + KIFK_0030TA APROVADO; manifesto **22NOV_al** (sha256 b4ac11bc…); A3 padrão, testes 32/32 + 5 regressões OK (91 balões), simulação OK. 14 candidatas de degraus pontuais (D2) e 8 derivados dos Records em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 95,2 % / 98,4 %; total 97,8 % / 99,2 %.
> **01/12/2026 (Acabamento final D2 (88 balões) + GSEN_0005TA final aprovado):** Acabamento final D2 (88 balões) + GSEN_0005TA final APROVADO; manifesto **22NOV_ak** (sha256 739d33c3…); A3 padrão, testes 32/32 + 5 regressões OK, simulação OK. KIFK_0030TA (reservado D2, último) e KIFK_0028TD (candidata de acabamento) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 94,8 % / 98,4 %; total 97,7 % / 99,2 %.
> **01/12/2026 (GSEN_0001TC V4 aprovado):** GSEN_0001TC V4 APROVADO; manifesto **22NOV_aj** (sha256 31658ea3…); A3 padrão, testes 32/32 + regressões (anel, faixa, fundo) OK, simulação OK. GSEN_0005TA (reservado D2: contorno 30/11 + anel contínuo + faixa) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 94,4 % / 98,4 %; total 97,5 % / 99,2 %.
> **01/12/2026 (FAYA_0005TC V2 aprovado):** FAYA_0005TC V2 APROVADO; manifesto **22NOV_ai** (sha256 13b3bc04…); A3 padrão, testes 32/32 + regressões (anel, faixa, fundo) OK, simulação OK. GSEN_0001TC (reservado D2: contorno 30/11 + faixa + degradê do fundo) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 94,0 % / 98,4 %; total 97,3 % / 99,2 %.
> **01/12/2026 (CKUR_0020TC V3 aprovado):** CKUR_0020TC V3 APROVADO; manifesto **22NOV_ah** (sha256 7d8a61d0…); A3 padrão, testes 32/32 + regressões (anel, faixa, fundo) OK, simulação OK. FAYA_0005TC (reservado D2: contorno 30/11 + faixa) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 93,6 % / 98,4 %; total 97,2 % / 99,2 %.
> **01/12/2026 (Degradê do fundo (56 balões D2) + CKUR_0020TB V3 aprovado):** Degradê do fundo (56 balões D2) + CKUR_0020TB V3 APROVADO; manifesto **22NOV_ag** (sha256 5ab1ee7a…); A3 padrão, testes 32/32 + teste_anel_continuo, teste_faixa_branca, teste_fundo_bordas OK, simulação OK. CKUR_0020TC (reservado D2: faixa + degradê do fundo) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 93,2 % / 98,4 %; total 97,0 % / 99,2 %.
> **01/12/2026 (CKUR_0016TC V3 aprovado):** CKUR_0016TC V3 APROVADO; manifesto **22NOV_af** (sha256 83a08cd6…); A3 padrão, testes 32/32 + teste_anel_continuo OK + teste_faixa_branca OK, simulação OK. CKUR_0020TB (reservado D2: faixa corrigida) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 92,8 % / 98,4 %; total 96,8 % / 99,2 %.
> **01/12/2026 (Faixa branca corrigida (81 balões D2 aprovados) aprovado):** Faixa branca corrigida (81 balões D2 aprovados) APROVADO; manifesto **22NOV_ae** (sha256 c7214470…); A3 padrão, testes 32/32 + teste_anel_continuo OK + teste_faixa_branca OK, simulação OK. CKUR_0016TC (reservado D2: anel contínuo + faixa corrigida) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 92,4 % / 98,4 %; total 96,7 % / 99,2 %.
> **01/12/2026 (CKUR_0016TB V2 (acabamento branco) aprovado):** CKUR_0016TB V2 (acabamento branco) APROVADO; manifesto **22NOV_ad** (sha256 4f20b831…); A3 padrão, testes 32/32 + teste_anel_continuo OK + teste_faixa_branca OK, simulação OK. Faixa branca D2 (81 aprovados + 7 reservados, candidatas) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 92,4 % / 98,4 %; total 96,7 % / 99,2 %.
> **01/12/2026 (CKUR_0016TA V2 + anel contínuo em 9 balões D2 aprovados aprovado):** CKUR_0016TA V2 + anel contínuo em 9 balões D2 aprovados APROVADO; manifesto **22NOV_ac** (sha256 dcd1618a…); A3 padrão, testes 32/32 + teste_anel_continuo 4/4, simulação OK. CKUR_0016TB (balão reservado D2) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 92,0 % / 98,4 %; total 96,5 % / 99,2 %.
> **01/12/2026 (Glifo Á (FONTE.PGF, agudo 2 px; D1 e D2) aprovado):** Glifo Á (FONTE.PGF, agudo 2 px; D1 e D2) APROVADO; manifesto **22NOV_ab** (sha256 9a2f4e44…); A3 padrão, testes 32/32, simulação OK. CKUR_0016TA (balão reservado D2, contorno corrigido) em avaliação. Progresso: D1 99,7 % / 99,7 %; D2 91,6 % / 98,4 %; total 96,3 % / 99,2 %.
> **01/12/2026 — ENCERRAMENTO DA SESSÃO:** manifesto vigente **22NOV_aa** (sha256 2ae654e2…); A3 sincronizada, testes 32/32; nenhuma ISO alterada. Letreiros de missão ENCERRADOS (D1 V3b, D2 V2). Progresso gráfico: D1 99,4 % / 99,7 %; D2 91,2 % / 98,4 %; total 96,0 % / 99,2 %. **Retomar pelo glifo Á da FONTE.PGF (NÃO aprovado)** — ver `PROMPT_RETOMADA_01DEZ.md`, `traducao/PREPARACAO_FINAL_21NOV/REPASSE_IA_01DEZ.md` e `INDICE_PENDENCIAS_01DEZ.md`.
> **01/12/2026 (Letreiros de missão (D1 V3b, D2 V2) aprovado):** Letreiros de missão (D1 V3b, D2 V2) APROVADO; manifesto **22NOV_aa** (sha256 2ae654e2…); A3 padrão, testes 32/32, simulação OK. glifo Á (FONTE.PGF, D1 e D2) em avaliação. Progresso: D1 99,4 % / 99,7 %; D2 91,2 % / 98,4 %; total 96,0 % / 99,2 %.
> **01/12/2026 (bd_tbg (D2, subtítulo V3) aprovado):** bd_tbg (D2, subtítulo V3) APROVADO; manifesto **22NOV_z** (sha256 f049b264…); A3 padrão, testes 32/32, simulação OK. bd_mstart/mclear/mlost/mcomp (D1 e D2) em avaliação. Progresso: D1 98,3 % / 99,7 %; D2 89,6 % / 98,4 %; total 94,6 % / 99,2 %.
> **01/12/2026 (fl_info (D2, sem halo; tipografia atual) aprovado):** fl_info (D2, sem halo; tipografia atual) APROVADO; manifesto **22NOV_y** (sha256 13a0a4dd…); A3 padrão, testes 32/32, simulação OK. bd_tbg (D2) em avaliação. Progresso: D1 98,3 % / 99,7 %; D2 89,2 % / 98,4 %; total 94,5 % / 99,2 %.
> **01/12/2026 (fl_info2 (D2, sem halo) aprovado):** fl_info2 (D2, sem halo) APROVADO; manifesto **22NOV_x** (sha256 718cba08…); A3 padrão, testes 32/32, simulação OK. fl_info (D2, halo) em avaliação. Progresso: D1 98,3 % / 99,7 %; D2 88,8 % / 98,4 %; total 94,3 % / 99,2 %.
> **30/11/2026 (tt_cesa (D1 e D2) aprovado):** tt_cesa (D1 e D2) APROVADO; manifesto **22NOV_w** (sha256 6f25a89f…); A3 padrão, testes 32/32, simulação OK. fl_info2 (D2, halo) em avaliação. Progresso: D1 98,3 % / 99,7 %; D2 88,4 % / 98,4 %; total 94,1 % / 99,2 %.
> **30/11/2026 (KIFK_0028TD + contorno dos balões D2 aprovado):** KIFK_0028TD + contorno dos balões D2 APROVADO; manifesto **22NOV_v** (sha256 a0cbffb0…); A3 padrão, testes 32/32, simulação OK. tt_cesa (D1 e D2) em avaliação. Progresso: D1 98,0 % / 99,7 %; D2 88,0 % / 98,4 %; total 93,8 % / 99,2 %.
> **30/11/2026 (CG201C ('Gya—' do Mike) aprovado):** CG201C ('Gya—' do Mike) APROVADO; manifesto **22NOV_u** (sha256 eedd7ee5…); A3 padrão, testes 32/32 (2ª rodada; a 1ª deu 31/32 pelo teste N9 desatualizado, corrigido), simulação OK. KIFK_0028TD em avaliação. Progresso: D1 98,0 % / 99,7 %; D2 87,6 % / 98,4 %; total 93,6 % / 99,2 %.
> **30/11/2026 (ORN155 aprovado):** ORN155 APROVADO (3 formatos); manifesto **22NOV_t** (sha256 bc4586c5…); A3 padrão t, testes 32/32, simulação OK. CG201C em avaliação. Progresso: D1 98,0 % / 99,7 %; D2 87,3 % / 98,4 %; total 93,5 % / 99,2 %.
> **30/11/2026 (ORN146 aprovado):** ORN146 APROVADO (3 formatos); manifesto **22NOV_s** (sha256 fcaa44cf…); A3 padrão s, testes 32/32, simulação OK. ORN155 em avaliação. Progresso: D1 98,0 % / 99,7 %; D2 86,1 % / 98,4 %; total 93,0 % / 99,2 %.
> **30/11/2026 (ORN124 aprovado):** ORN124 APROVADO (3 formatos); manifesto **22NOV_r** (sha256 0bce1fc4…; o 22NOV_q não deve ser usado — texto lido como pendência); A3 padrão r, testes 32/32, simulação OK. ORN146 em avaliação. Progresso: D1 98,0/99,7; D2 84,9/98,4; total 92,5/99,2.
> **30/11/2026 (ORN123 + base do olho do 'e'):** ORN123 APROVADO; base simétrica do olho do 'e' propagada a todos os 'Pegou!' (D1 56 + D2 54 arquivos corrigidos; nova etapa `pegou_e_olho_base_30nov.py`); manifesto **22NOV_p** (sha256 01002ab6…); A3 padrão p, testes 32/32, simulações OK; ISOs intactas. ORN124 em avaliação. Progresso: D1 98,0/99,7; D2 83,7/98,4; total 92,0/99,2.
> **30/11/2026 (selos V5b aprovados):** selos sg_title_disc V5b APROVADOS (D1, D2); manifesto **22NOV_o** (sha256 60a34a71…); A3 padrão o, testes 32/32, simulações OK; ISOs intactas. Record ORN123 em avaliação (`traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/RECORD_ORN123_JP_EN_PT_30nov.png`). Progresso: D1 98,0/99,7; D2 82,5/98,4; total 91,5/99,2.
> **30/11/2026 (PIC1 V2 aprovado):** PIC1 'Disco' V2 APROVADO nos 6 destinos; manifesto **22NOV_n** (sha256 81c542f4…); A3 padrão n, testes 32/32, simulações D1/D2 OK; ISOs intactas. Selos V5b em avaliação (`traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/SELO_V5b_JP_EN_PT_D{1,2}_30nov.png`). Progresso: D1 97,7/99,7; D2 82,1/98,4; total 91,1/99,2.
> **30/11/2026 (SIM/NÃO ENCERRADO):** CUT_ORN100/101 aprovados; manifesto **22NOV_m** (sha256 52f3a907…) com os 6 recursos (ORN100/101 grande e pequeno + cut-ins); A3 padrão m, testes 32/32; simulação D2 6 → 8 entradas OK; nenhuma ISO gravada. Pendências: `traducao/PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_FINAIS_30NOV_b.zip`. Progresso: D1 96,8/99,7; D2 80,9/98,4; total 90,1/99,2 (% feito/% pronto).
> **30/11/2026 (SIM/NÃO definitivos):** composição final APROVADA — ORN100 grande/pequeno = SIM V4; ORN101 grande = NÃO F; ORN101 pequeno = NÃO I (registrados). CUT_ORN100/101 mantidos, aguardam a última avaliação; folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/RECORDS_SIMNAO_JP_EN_PT_final_30nov.png`. Manifesto 22NOV_m só após a aprovação dos cut-ins.
> **30/11/2026 (til I):** H = referência principal; I = H com reforço discreto da cobertura nos mesmos pixels do til (9 px; mesma largura/posição; separação do Ã mantida) → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN101_main_NAO_I_til.png`; folha `NAO_pequeno_til_H_x_I_30nov.png`. Aguarda avaliação.
> **30/11/2026 (til H):** til do NÃO pequeno 1 px à direita e onda refinada sobre a G (11 px, só o til) → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN101_main_NAO_H_til.png`; folha `NAO_pequeno_til_H_30nov.png`. Aguarda avaliação.
> **30/11/2026 (til do NÃO pequeno):** proposta G só para o til do 64×48 (onda de 5 px redesenhada pixel a pixel, separada do ápice do Ã; 15 px; resto idêntico ao NÃO F) → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN101_main_NAO_G_til.png`; folha `NAO_pequeno_til_G_30nov.png`. NÃO F segue aprovado até a decisão.
> **30/11/2026 (SIM/NÃO aprovados; CUT_ORN100/101 preparados):** SIM V4 e NÃO F APROVADOS definitivamente (registrados; não integrados). CUT_ORN100/101 = ícone aprovado + 'Pegou!' definitivo pela cadeia do lote final (camadas idênticas; retoques aprovados; tons do GET!) em `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/simnao_cutins_c_30nov/u_miolo/e_olho/simetrico/final/D2/`; folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/RECORDS_SIMNAO_JP_EN_PT_30nov.png`. Cut-ins aguardam avaliação; manifesto 22NOV_l inalterado.
> **30/11/2026 (NÃO F):** retoque ultralocal sobre a D — restos do 'O' do EN na borda de cima da faixa removidos acima do O e do til (128: 5 px; 64×48: 6 px); resto idêntico à D → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN101_*_NAO_F.png`; folhas `NAO_F_*_30nov.png`. Aguarda avaliação.
> **30/11/2026 (NÃO E):** D + retoque local: branco sobre a borda semitransparente da faixa restaurado (128: 4 px; 64×48: 3 px) e til mais leve (2,9 px no 128; vão 1,24 px) → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN101_*_NAO_E.png`; folhas `NAO_E_*_30nov.png`. Aguarda avaliação.
> **30/11/2026 (NÃO D):** mesmo desenho da C com acabamento refeito (faixa limpa de vestígios do EN; lettering desenhado de uma vez; til 3,2 px separado 1 px do Ã; 64×48 desenhado na própria escala) → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN101_*_NAO_D.png`; folhas `NAO_D_*_30nov.png`. Aguarda avaliação.
> **30/11/2026 (SIM aprovado; NÃO C):** SIM V4 APROVADO definitivamente (128 e 64×48; registrado; não integrado). NÃO C = B com o Ã 1 px mais baixo (margens: til 1 → 2 px; pés do A 5 → 2 px abaixo da margem do EN) e resíduos brancos do EN removidos (128: 4 px; 64×48: 7 px); N e O idênticos. Folhas `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/NAO_C_128x128_30nov.png` e `NAO_C_64x48_30nov.png`. Aguarda aprovação.
> **30/11/2026 (NÃO A × B):** A = fiel ao Figma; B = mesmo lettering em bloco no centro do NO (−3, +2): til sai da borda semitransparente (margem 0 → 1 px), mas pé do A e base do O ficam a 1–1,4 px da borda de baixo. Folhas `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/FOLHA1_YES_SIMv4_30nov.png` e `FOLHA2_NO_Figma_NAO_A_B_30nov.png`. Aguarda escolha.
> **30/11/2026 (conferência final SIM/NÃO):** SIM V4 mantido; NÃO (desenho do Figma) sem diferença visualmente comprovada em relação à captura (o til do Figma também assenta na borda da faixa) → nenhuma candidata nova. Folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/SIMNAO_CONSOLIDADA_SIMv4_NAOfigma_30nov.png`. Aguarda aprovação; depois, CUT_ORN100/101 com o 'Pegou!' do 22NOV_l.
> **30/11/2026 (SIM — perna do M):** sobre a versão escolhida (I −2 px, centralizada), só a perna direita do M aberta na inclinação do M do Figma (+0,145 → −0,061; base 14,5 → 18,2 px); 106 px, todos na perna; I centralizado e margens 3,0/3,0 → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN100_*_SIM_v4_M_perna.png`. Captura do Figma recuperada em `IF/referencias_mike/ref_SIMNAO_figma_captura_29nov.png`. Aguarda avaliação; nada integrado.
> **30/11/2026 (SIM escolhido):** SIM v3 com o I −2 px (escolha do Mike), palavra inteira centralizada sobre a faixa pelo YES (+2, −1; letras idênticas, só transladadas; margens 2,8/3,6 px) → `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/ORN100_*_SIM_v3_I-2px_centrado.png`; aguarda avaliação. Nada integrado.
> **30/11/2026 ('Pegou!' quieto; SIM/NÃO v3):** tentativas nos miolos do 'Pegou!' DESCARTADAS — vale o aprovado do manifesto 22NOV_l. NÃO refeito idêntico ao Figma (esqueletos ajustados à captura do Mike, erro médio 0,045) e SIM v3 (S e M da v2; I 1 ou 2 px mais baixo e centralizado pela aproximação mais próxima, 9,7/9,7 px) em `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_v3_30nov/` (ZIP `SIMNAO_v3_30nov.zip`); aguarda avaliação. Nada integrado; manifesto inalterado.
> **30/11/2026 (miolos do 'Pegou!' — proposta 2):** 1ª limpeza dos miolos de P, g, o REJEITADA pelo Mike (sólida/pesada; preservada). Proposta 2 delicada sobre o aprovado 22NOV_l: só os furos de P, g, o — contorno branco nítido + sombra do modelo aprovado (máx. 0,75, cor do GET!) no lugar dos restos do 'Get!' que apareciam pela fresta; 10 amostras D1/D2, GIM 0 px; ZIP `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov/miolos_pgo_v2_30nov/PEGOU_miolos_pgo_proposta2_30nov.zip`. SIM/NÃO suspenso (candidatas preservadas). Manifesto 22NOV_l inalterado; nada em lote.
> **30/11/2026 (ajustes pedidos pelo Mike antes da aprovação final):** SIM/NÃO redesenhados com o lettering do EN (modelo validado sobre o próprio EN; SIM v1 preservada + v2 com o espaçamento do YES; NÃO v1) em `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_en_30nov/`, folhas `IF/folhas/SIMNAO_EN_*_30nov_b.png` e `SIM_espacamento_YES_v1_v2_*_30nov_b.png`; miolos de P, g, o do 'Pegou!' limpos com a regra aprovada do 'u'/'e' (sombra do GET!) em 10 amostras dos 2 discos (`traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov/miolos_pgo_30nov/`). Tudo candidato: nada aprovado, manifesto 22NOV_l inalterado, nenhuma ISO/build.
> **30/11/2026 (pendências gráficas apresentadas):** encerramento do 'Pegou!' confirmado pelo Mike (22NOV_l preservado). Comparações existentes enviadas em 7 grupos + 8 derivados + 2 decisões (ORN126, bd_thelp01); nada reconstruído nem alterado. Derivados de ORN102/103/120/149 conferidos sem defeito (pequenos idênticos à regeração registrada, paleta dentro da base; cut-ins mudam só na zona do 'Pegou!'; desvio de quantização ≤ o do JP): `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/conferencia_derivados_102_103_120_149_30nov.txt`. Aguarda as decisões do Mike. Progresso: D1 96,8/99,7; D2 78,5/96,0; total 89,1/98,2.
> **30/11/2026 ('Pegou!' ENCERRADO):** lote final APROVADO pelo Mike nas 117 texturas (D1 63 + D2 54; arquivos 0444 em `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov/u_miolo/e_olho/simetrico/final/`); não modificar mais o lettering. Manifesto vigente **22NOV_l** (sha256 827b374a…): 108 linhas aprovadas, 9 Records com o arquivo final e o estado do ícone, CUT_ORN100/101 corrigidos para PENDENTES (o k os marcava como aprovados por engano), CUT_ORN47 intocado. A3 padrão l, 32/32; simulações D1 63→129 e D2 54→108 entradas = 237, sem duplicatas; nenhuma ISO gravada (ENT md5 53eab298… intacto). Registro `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/REGISTRO_APROVACAO_PEGOU_LOTE_FINAL_30nov.tsv`. Pendências vigentes: `traducao/PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_FINAIS_30NOV.zip` (por disco e situação; Records com o 'Pegou!' definitivo; 4 PNGs do SIM/NÃO especificados). Progresso: D1 96,8/99,7; D2 78,5/96,0; total 89,1/98,2 (% feito/% pronto).
> **30/11/2026 ('Pegou!' — LOTE FINAL):** matriz aprovada pelo Mike (polida + 'e' +1 px + miolo do 'u' + olho do 'e' + topo simétrico) aplicada nas 117 texturas (D1 63 + D2 54; CUT_ORN47 e 100/101 preservados) em `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov/u_miolo/e_olho/simetrico/final/`; conferência 117/117 (GIM 0 px; alertas do D1 explicados: sombra do P deslocada e limite da medida); folhas de contato D1/D2; ZIP `PEGOU_lote_final_30nov.zip`. Manifesto 22NOV_k até a aprovação visual do lote. Progresso: D1 78,7/99,7; D2 60,6/96,0; total 71,1/98,2 (% feito/% pronto). Pendências: `traducao/PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_30NOV_c.zip`.
> **30/11/2026 ('Pegou!' — topo do olho simétrico):** 1 px por textura (à esquerda do cinza superior do miolo do olho do 'e') igualado ao RGBA do vizinho; nada mais muda. Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/e_largo_30nov/u_miolo/e_olho/simetrico/PEGOU_e_olho_simetrico_30nov.png`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — olho do 'e'):** miolo do 'u' aprovado pelo Mike; mesmo princípio no olho do 'e': miolo de 2×3 px com contorno parcial → sombra do GET! da mesma textura (3 px) + borda meio-tom (2 px), só cores neutras; 5 px por textura; geometria intacta. Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/e_largo_30nov/u_miolo/e_olho/PEGOU_e_olho_30nov.png`, ZIP `PEGOU_e_olho_30nov.zip`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — miolo do 'u'):** 'u' alargado NÃO escolhido (histórico). Base = 'e' +1 px; só a coluna central embaçada do vão do 'u' (17 px) recebe a sombra do GET! da mesma textura, com ponta suave; geometria, contorno das hastes, posições e espaços intactos. Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/e_largo_30nov/u_miolo/PEGOU_u_miolo_30nov.png`, ZIP `PEGOU_u_miolo_30nov.zip`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — 'u' aberto 1 px):** miolo do 'u' esticado 1 px no mestre (mesma lógica do 'e'); 'u' 18 → 19 px, altura igual; P, e, g, o idênticos no lugar; '!' idêntico 1 px à direita; espaços o–u 1 e u–! 3 preservados; corte da sombra na borda direita (voltava pela esquerda). Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/eu_largo_30nov/PEGOU_u_aberto_30nov.png`, ZIP `PEGOU_u_aberto_30nov.zip`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — 'e' +1 px):** decisão do Mike: volta à polida anterior ao Γ (Γ e 'e' do zero = histórico, não usar) e só o 'e' 1 px mais largo (faixa do olho esticada no mestre; hastes, altura e linha de base iguais; g/o/u/! idênticos no lugar; P idêntico 1 px à esquerda; espaços P–e 2 e e–g 1 preservados). Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/e_largo_30nov/PEGOU_e_largo_30nov.png`, ZIP `PEGOU_e_largo_30nov.zip`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — novo 'e'):** 'e' redesenhado do zero no mestre de alta resolução com a estrutura do 'e' do GET! (olho, barra, fenda aberta, bolso inferior, terminal); silhueta do 'o' da mesma fonte; posição travada; miolos com a sombra do GET!; só as colunas do 'e' mudam; P, g, o, u, ! intactos. Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/e_novo_30nov/PEGOU_e_novo_30nov_c.png`, ZIP `PEGOU_e_novo_30nov.zip`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — avaliação geral):** GET! × candidata atual medidos (contorno, sombra, degradê, faixa, pontos soltos): equivalentes; diferenças restantes vêm do desenho aprovado (6 letras em 118 px, traço 8 px) e só mudariam engrossando/redesenhando — proibido. Nenhuma alternativa superior; a candidata atual (polida + Γ) continua a melhor. Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_avaliacao_get_x_atual_30nov.png`. Lote suspenso.
> **30/11/2026 ('Pegou!' — perninha em Γ):** 2ª candidata da perninha do 'e': Γ do GET! (braço de 5 px + perninha de 3 px + ponta suave) com os tons do GET! JP de cada textura (D2 cinza, D1 preto translúcido), 12 px por textura, só pixels sem letra. Folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_perninha_gama_30nov.png`; ZIP `PEGOU_perninha_gama_30nov.zip`. Lote suspenso; nada integrado.
> **30/11/2026 ('Pegou!' — perninha do 'e'):** pedido do Mike; furo nítido de 1 px × 4 linhas na fenda vertical da abertura inferior do 'e' (já prevista no mestre, mas borrada), como o 'Γ' do GET!; só 7 px por textura; D1 = D2. Amostras e folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_perninha_e_30nov.png` (ZIP `PEGOU_perninha_e_30nov.zip`). Lote `final_b` SUSPENSO até a decisão (não promovido).
> **30/11/2026 ('Pegou!' — lote aplicado):** conferências da matriz polida OK (alfa só na borda e igual ao do GET!; geometria D1=D2; nada fora da borda; PNG→GIM→PNG sem diferença). Lote aplicado nas 117 texturas (D1 63 + D2 45 + 9 Records; CUT_ORN47 e 100/101 preservados) em `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_polida_30nov/final_b/`; 117/117 na conferência; folhas de contato D1/D2 e ZIP `PEGOU_lote_polida_30nov.zip`. NÃO promovido (manifesto 22NOV_k). Progresso: D1 78,7/99,7; D2 60,6/96,0; total 71,1/98,2 (% feito/% pronto).
> **30/11/2026 ('Pegou!' — polimento final):** revisão pixel a pixel da matriz 'faixa': borda passa a ser decidida só pela geometria (antes pela cor do aprovado → hastes irregulares e 179 px diferentes entre D1 e D2) com rampa que nunca passa da cobertura (preenchimento não cresce); topo do P aplainado (+0,35 px). Regiões idênticas D1×D2; 0 px cheios alterados; resíduo 6–31 → 0,6–3,4. Folhas `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_polida_comparacao_30nov_b.png` e `PEGOU_polida_glifos_30nov_b.png`; ZIP `PEGOU_polida_30nov.zip`. Aguarda aprovação antes do lote (117 texturas).
> **30/11/2026 ('Pegou!' — matriz corrigida):** a candidata `area` foi REJEITADA (voltou a expandir o preenchimento laranja na faixa — PRÁTICA PROIBIDA). Nova matriz `faixa`: máscara do preenchimento congelada (0 px alterados), faixa = transição do GET! JP (≤ 0,38), sem requantização; amostras D2 113/146 e D1 05/10/40; folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_matriz_faixa_30nov.png`. Aguarda aprovação ANTES do lote (117 texturas: D1 63 + D2 45 + 9 Records; 237 entradas). Vídeos: mantidos originais (decisão do Mike). Progresso: D1 78,7/81,6; D2 60,6/78,1; total 71,1/80,1 (% feito/% pronto). ZIP `traducao/PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_30NOV_b.zip`.
> **30/11/2026 (encerramento dos Extras):** et_bg D1, et_bg D2 e et_bg2 D2 APROVADOS definitivamente (série `*_acabamentoEN_halo_sombra_aa_30nov.png`); manifesto **22NOV_k** (sha256 17725985…), A3 sincronizada (testes 32/32; simulações D1/D2 OK; nenhuma ISO gravada). ZIP atualizado `traducao/PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_30NOV.zip`. Restam: 'Pegou!' (matriz por área aguarda aprovação → lote D1 63 + D2 45), CUT_ORN100/101 e ORN100/101 (PNGs do Figma), 46 aprovações visuais, 8 formalizações, 10 decisões; nenhuma tradução faltando. Progresso gráfico: D1 78,1 % / 81,0 %; D2 59,4 % / 76,9 %; total 70,2 % / 79,3 % (feito / pronto).
> **30/11/2026:** 'Pegou!' — a correção de 29/11 foi REJEITADA (trocava o compositor do D2 e escurecia a sombra); nova candidata por COMPOSIÇÃO POR ÁREA (pixels cheios e máscara da letra = aprovado; só a borda letra/contorno muda; sem resíduo do fundo), testada em D2 113/146 e D1 05/10/40 — folha `traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_composicao_area_30nov.png`; aplicação em lote (D1 63 + D2 56 texturas) só após aprovação. et_bg/et_bg2: V3 do acabamento REJEITADA pelo Mike; série v4 (transferência pixel a pixel do EN, zero pixels fora do lettering) DESCARTADA por ficar pior que a versão anterior à V3 (folha `IF/folhas/ETBG_acabamento_EN_v4e_30nov.png`); vale a versão anterior à V3, aguardando a avaliação do Mike. Nova orientação (30/11: meios-tons em até 1 px em volta das letras): tentativa única por vizinhança → candidatas `IF/candidatas/{d1,d2}/et_bg_acabamentoEN_halo_30nov.png` e `IF/candidatas/d2/et_bg2_acabamentoEN_halo_30nov.png` (0 pixels fora do núcleo + anel), folha `IF/folhas/ETBG_acabamento_EN_halo_30nov.png`. Mike aprovou o acabamento, faltava a sombra do EN → candidatas `*_acabamentoEN_halo_sombra_30nov.png` (sombra creme (+1,+1), 1 px, só 610 px por recurso mudam), folha `IF/folhas/ETBG_acabamento_EN_halo_sombra_30nov.png`; conferência da sombra × EN (30/11): cor, deslocamento (+1,+1) e extensão 1 px batem. Refinamento final autorizado (antisserrilhado à direita das pontas, 54 px por recurso) → candidatas `*_acabamentoEN_halo_sombra_aa_30nov.png`, folha `IF/folhas/ETBG_acabamento_EN_halo_sombra_aa_30nov.png`, ZIP `IF/folhas/ETBG_extras_final_30nov.zip`; aguardam avaliação. SIM/NÃO: faltam os PNG 128×128 do Figma. Progresso com os reabertos: D1 77,8 % / 81,0 %; D2 58,6 % / 76,9 %; total 69,7 % / 79,3 %.
> **29/11/2026 (17ª rodada):** 9 balões reservados do D2 compostos com os textos do Mike pela cadeia aprovada dos balões PT do D2 (`traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/baloes_reservados_29nov/final/`; folha `.../folhas/BALOES_RESERVADOS_D2_29nov.png`); aguardam aprovação. GSEN_0001TC 454 px (JP 428; maior aprovado 409) apresentado. Nenhuma tradução faltante. Progresso: D1 96,3 % / 99,1 %; D2 76,5 % / 94,8 %; total 88,0 % / 97,3 %.
> **29/11/2026 (16ª rodada):** CUIDADO! encerrado nos dois discos (a futura ISO do D1 precisa da sobreposição da A3/22NOV_j: o construir.py ainda gera o CUIDADO! antigo). et_bg do D2 corrigido no padrão de 20/11 → candidata `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/et_bg_D2_padrao20nov_29nov.png` (aguarda aprovação). 9 balões: propostas + folha em `traducao/PREPARACAO_FINAL_21NOV/PAINEL_PENDENCIAS_29NOV/` (aguardam escolha). SIM/NÃO: aguardam os PNGs do Figma. Progresso: D1 96,3 % / 99,1 %; D2 76,5 % / 91,2 %; total 88,0 % / 95,8 %.
> **29/11/2026 (15ª rodada):** 'CUIDADO!' V13 APROVADA DEFINITIVAMENTE (ORN199 D2; md5 1f3f6391…, sha256 d5c9b528…) e padronizada no D1 ORN99 (mesmo arquivo; JP idêntico). Manifesto vigente = **22NOV_j** (sha256 ddf10323…); A3 padrão j, 32/32, nenhuma ISO gravada. Progresso: D1 96,3 % feito / 99,1 % pronto; D2 76,5 % / 90,8 %; total 88,0 % / 95,7 %. Faltam (tradução/correção real): 9 balões do D2, et_bg do D2, CUT_ORN100/101 (dependem dos PNGs do SIM/NÃO).
> **29/11/2026 (14ª rodada):** ORN199 D2 — candidata v13 = V12 centralizada (bloco do lettering −1 px; centróide 23,62 × eixo do triângulo 24,0; nada mais alterado); folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v13_centralizada_29nov.png`; aguarda a aprovação definitiva do Mike.
> **29/11/2026 (13ª rodada):** ORN199 D2 — candidata v12 = v11b + os 2 px do pé direito do 'A' do WARNING! (encostando no D como no R do original; 2 px alterados); folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v12_A_pe_29nov.png`; aguarda o Mike.
> **29/11/2026 (12ª rodada):** ORN199 D2 — candidata v11b = V10 com o 'A' pontiagudo do 'WARNING!' original (pixels próprios; bloco D-O-! +1 px, letras intactas; palavra 35 px); folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v11b_A_JP_29nov.png`; aguarda o Mike.
> **29/11/2026 (11ª rodada):** ORN199 D2 — candidata v10 = V9 com ajuste local do lado direito do 'A' (9 px; resto intacto); folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v10_A_29nov.png`; V9 mantida no histórico; aguarda o Mike.
> **29/11/2026 (10ª rodada):** ORN199 D2 — V8b REJEITADA; candidata v9 = letras da V4 intactas + 1 coluna de contorno compartilhada entre letras (acabamento da V7), palavra 34 px centrada; folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v9_espaco_compartilhado_29nov.png`; aguarda o Mike.
> **29/11/2026 (9ª rodada):** ORN199 D2 — candidata v8b: glifos da V4 com a altura real do 'WARNING!' (topo na linha 40) e contorno verde composto sobre a palavra com 1 px compartilhado entre letras; palavra 33 px (WARNING! 42). Folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v8b_altura_contorno_29nov.png`; aguarda o Mike.
> **29/11/2026 (8ª rodada):** ORN199 D2 — V4 = referência escolhida; V5 rejeitada; espaçamento testado (v6/v6b) e não aplicado (só 2 px livres; quebra o ritmo); candidata v7 = letras/espaçamento da V4 + contorno no nível do JP, folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v7_contorno_29nov.png`; aguarda o Mike.
> **29/11/2026 (7ª rodada):** ORN199 D2 — V4 REJEITADA (afinou as letras); candidata v5 = V2 com preto mais definido e contorno verde compacto como o do JP (glifos da V2 intactos), folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v5_contorno_29nov.png`; aguarda o Mike. Nada integrado.
> **29/11/2026 (6ª rodada):** ORN199 D2 — candidata v4 (retoque de peso do 'CUIDADO!' sobre a V2; hastes de 1 px como o 'WARNING!'; fora do texto = JP), folha `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN199_CUIDADO_v4_peso_29nov.png`; aguarda o Mike. Possível padronizar o D1 ORN99 com o mesmo arquivo (exigiria ISO nova do D1; não feito).
> **29/11/2026 (5ª rodada):** o Mike REJEITOU o reuso direto do D1 ORN99 no D2 ORN199 (borda verde aparentava mais grossa: D1 requantizado + vão sob a moldura preenchido). ORN199 D2 passa a exigir correção própria com base no JP do D2: candidata v2 `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png` (só o texto trocado; triângulo/moldura/vão = JP), folha `.../folhas/ORN199_CUIDADO_v2_base_D2_29nov.png`, aguarda aprovação. Manifesto vigente = 22NOV_i (22NOV_h não usar); A3 padrão i, 32/32. D2 76,1 % feito / 90,8 % pronto; total 87,8 % / 95,6 %.
> **29/11/2026 (4ª rodada):** manifesto vigente = **22NOV_h** (= g + D2 ORN199 WARNING → 'CUIDADO!' reusado do D1 ORN99, GIM byte a byte igual ao aprovado; A3 padrão h, 32/32, nenhuma ISO gravada). Cartão 槇島沙織 = mantido original (definitivo). ORN100/101 SIM/NÃO = aguardam os PNGs do Figma do Mike (antigas 'Sim/Não' rejeitadas; CUT_ORN100/101 a recompor depois). 9 balões: propostas em `traducao/PREPARACAO_FINAL_21NOV/PAINEL_PENDENCIAS_29NOV/BALOES_RESERVADOS_PROPOSTAS_29nov.tsv` (aguardam escolha). Vídeos: o EN não traduziu nem legendou (pmf idênticos) → decisão do Mike. Progresso: D1 96,2 % feito / 99,1 % pronto; D2 76,5 % / 90,8 %; total 87,9 % / 95,6 %. Ver "★★★★★★" do handoff.
> **29/11/2026 (3ª rodada) — RECLASSIFICAÇÃO:** ORN100/101 (SIM/NÃO) APROVADOS pelo Mike (PNGs do Figma ainda não estão no projeto); mantidos por decisão: bd_item1, START/SELECT, BG90A, CUT_PCUT06–10, círculo 'Disc'. ORN199 = WARNING (reusar o 'CUIDADO!' aprovado do D1, pixel a pixel a mesma base) + cartão 槇島沙織 (EN não traduziu → decisão). CUT_ORN100/101 precisam ser recompostos com o SIM/NÃO. 9 balões reservados = tradução nova (falta o texto do balão). Progresso: D1 96,2 % feito / 99,1 % pronto; D2 77,3 % / 92,0 %; total 88,3 % / 96,1 %. Ver "★★★★★" do handoff e `traducao/PREPARACAO_FINAL_21NOV/PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md`.
> **29/11/2026 (2ª rodada) — CONTINUIDADE:** manifesto vigente = **22NOV_g** (= f + et_bg D1 com o estado corrigido para APROVADO, autorizado pelo Mike; imagem/hashes iguais); A3 padrão 22NOV_g, testes 32/32, nenhuma ISO gravada. Os 7 arquivos da lista de 22/11 estão resolvidos quanto à tradução. Classificação corrigida das pendências + painéis: `traducao/PREPARACAO_FINAL_21NOV/PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md`. Ler a seção "★★★★ CONTINUIDADE" do handoff.
> **29/11/2026 — RETOMADA (nova conta):** contexto recuperado dos registros; ler a seção "★★★ RETOMADA — 29/11" de `traducao/PREPARACAO_FINAL_21NOV/HANDOFF_COMPLETO_22NOV.md`. Progresso gráfico: D1 95,4 % feito / 98,3 % pronto; D2 72,9 % / 87,3 %. Aguardam o Mike: PIC1 V2 e selos V5b (folha nova `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/SELOS_Disco_V5b_avaliacao_29nov.png`).
> **22/11/2026 (5ª rodada) — DECISÃO DEFINITIVA:** ícones pequenos 144×80 mantêm o círculo "Disc 1/2" ORIGINAL (aprovado; `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_ICONES_DISC_EN_ORIGINAL/`); **manifesto vigente = 22NOV_f** (A3 sincronizada: padrão 22NOV_f, testes 32/32, simulação dos ícones D1/D2 OK, nenhuma ISO gravada); tradução do círculo pequeno encerrada; PIC1 V2 e selos V5b seguem candidatos. Ler a seção "★★ DECISÃO DEFINITIVA" do handoff.
> **22/11/2026 (4ª rodada, EMERGÊNCIA — limite semanal) — REPASSE:** ler primeiro a seção "★ ESTADO DE EMERGÊNCIA" do handoff abaixo. Círculos "Disco" dos ícones pequenos: V3 e V1UF REJEITADAS; V1U = referência; última tentativa = retoque horizontal (V1UH) ou manter "Disc" em inglês (autorizado pelo Mike); ZIP de pendências em `traducao/PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip`. o estado mais recente da etapa gráfica (aprovações de 22/11, manifesto vigente 22NOV_e, A3 32/32, pendências e andamento) está em `traducao/PREPARACAO_FINAL_21NOV/HANDOFF_COMPLETO_22NOV.md` (completo; o resumo anterior é `REPASSE_IA_22NOV.md`) e `traducao/PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv`. Leia esses dois antes de continuar.

Última atualização: 21/11/2026 — **CG301A–CG311A encerradas; C-0 feito; manifesto das CG30x atualizado; preparação final dos dois discos, nada integrado** (seção "19–21/11", logo abaixo). Antes: 17/11/2026 (2) — **pré-integração dos dois discos preparada, nada integrado** (seção final). Antes, 17/11: etapa gráfica (escolhas do Mike registradas) e retomada da tradução. Atualização anterior: 03/11/2026 — **Disco 2 iniciado** (autorização do Mike; seção final). Disco 1 intocado e reproduzível byte a byte. Atualização anterior: 01/11/2026 — **Disco 1 encerrado: ISO definitiva = base japonesa com a FTT-NewRodin Pro DB** (seção final). Disco 2 não iniciado. Atualização anterior: 31/10/2026 — **Disco 1 finalizado** (seção final), com a conferência manual do Mike feita e as correções dela validadas; repositório público preparado, sem commits; commit e push são do Mike.

## 19–21/11 — CG301A–CG311A concluídas; preparação final dos dois discos (NADA integrado, nenhuma ISO criada)

* **Família CG301A–CG311A ENCERRADA (Mike, 21/11).** As 11 versões vigentes são APROVADAS, somente leitura e registradas em
  `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_pt_CG30x/REGISTRO_APROVACOES_CG30x.tsv`. O estado consolidado (versão, md5 e
  ajustes de cada uma) está em `IMAGENS_FINAIS_AUDITORIA_17NOV/CG301A-CG311A_ESTADO_21nov.md`. As versões anteriores estão em
  `candidatas/_HISTORICO_CG30x/`.
  - **CG301A**: "⚠ História Alternativa".
    * Glifos: os ingleses exatos (A, i, t, r, e, n), mais H1, S2, A2 e ó V1 (corpo do o inglês + acento da referência) e l/v da
      referência PT do Mike.
    * Espaçamento: t-ó 2, ó-r 3, v-a 1 (VA-1); A-l e i-v mantidos.
    * 5 ajustes ópticos verticais intencionais (t, ó, t, e, t: +1 px acima).
    * Reprodução byte a byte: `IMAGENS_FINAIS_AUDITORIA_17NOV/CG301A_APROVACAO_21nov.md`. Registro por glifo:
      `candidatas/_pt_CG30x/CG301A_glifos_aprovados/REGISTRO_GLIFOS_CG301A.tsv`.
  - **Capitalização**:
    * CG302A–CG311A: "Mudança de Perspectiva".
    * CG302A: "História Alternativa" (V1, escolha visual).
    * Mantidos: "Visão do/da …" e "um interlúdio" (minúsculas, como "an intermission").
  - **Ajustes de kerning** de 21/11 (auditoria retrospectiva) e fundos refeitos (CG303A v2, CG311A v2) incorporados. Detalhes no
    documento de estado.
  - **CG301A e CG306A** não têm referência de exibição no jogo (nenhum bloco as usa e não estão no Álbum); foram incluídas por completude.
* **Integridade (21/11):** as 11 conferem em md5/sha256, somente leitura, 512×272, alfa = JP, ≤ 256 cores, ciclo GIM 0 px, entrada
  no RES.DAT (`image_event/CG3xxA.gim`, formato 5) e 0 px alterados fora das faixas de texto
  (`AUDITORIA_INTEGRIDADE_CG301A-CG311A_21nov.tsv`).
* **Manifesto de integração atualizado:** `MANIFESTO_IMAGENS_FINAIS_21NOV.tsv` (546 linhas). Em relação ao de 18/11: as 9 linhas
  CG30x da Fase 14 foram trocadas pelas aprovadas e CG301A/CG306A foram acrescentadas; nada mais muda. O de 18/11 ficou intacto, com
  cópia no histórico. Conferência individual em `VALIDACAO_CG30x_MANIFESTO_21NOV.tsv` (11/11 OK).
* **C-0 (21/11):** `backups/C0_21nov/` (somente leitura, ≈1,1 GB).
  - Pacotes: traducao, ferramentas, scripts de testes, documentos, raiz da F14 e raiz da candidata D1, com sha256 por arquivo.
  - Restauração de teste: 0 falhas em 28.520 arquivos.
  - sha256 de 33 ISOs (não copiadas).
  - `verificar_pre_integracao.py --completo`: OK, exceto as 5 ferramentas alteradas com autorização em 17/11 (iguais aos hashes
    registrados) e em 18/11 (`construir.py`).
* **Correção ao relatório de 17/11:** A2 (patch dos Records), A5 (motivos das 2.610) e o mecanismo da A8 (o `fluxograma.py` lê
  `fluxograma_extra.tsv`) **já foram aplicados em 17/11** (`CORRECOES_MECANISMOS_17NOV/`). Pendentes de fato: A1, A3, A6, A7, A10 e
  a cópia do `fluxograma_extra.tsv`.
* **Planejamento:** `traducao/PREPARACAO_FINAL_21NOV/`.
  - `RELATORIO_PREPARACAO_FINAL_21NOV.md`: as oito decisões explicadas, os números do D2, o plano do D1 v2 e a ordem recomendada.
  - `IMAGENS_PENDENTES_21NOV.tsv`: 19 itens, 40 arquivos, com índice das folhas.
  - `PLANO_TESTES_21NOV.tsv`.
* **Levantamento geral:** `traducao/RELATORIO_LEVANTAMENTO_GERAL_21NOV.md`.
* **A8 CONCLUÍDA (decisão do Mike, 22/11; não mexer mais no mecanismo):** `traducao/disco2/sistema/fluxograma_extra.tsv` copiado (sha256 e6161396…, 1 linha "O apartamento da
  Kanata."). O fluxograma do D2 passa de 34 para 33 strings sem PT; as 33 restantes dependem dos títulos da F14 que ainda não foram
  integrados.
* **A3, ferramenta de sobreposição (21/11):** `traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/`.
  - Feita isolada e **não aplicada**; nenhuma ISO foi gravada.
  - Testes: 15/15.
  - Simulação do D2 (F14): OK.
  - Simulação do D1 (entrega): para no destino do ICON0.
  - Decisões técnicas pendentes: ICON0 (INSDIR × raiz), PIC1 (2 lugares), 4 cut-ins "derivados", bd_thelp01 sem linha no manifesto e
    D2 et_bg de 17/11.
* **A6:** `INVENTARIO_A6_2567.tsv` (sem texto). Nada importado.
* **22/11 — auditoria gráfica completa dos 2 discos:** `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/RELATORIO_AUDITORIA_GRAFICA_22NOV.md`.
  - Escopo: D1 1.751 recursos / 13.676 ocorrências; D2 2.790 / 13.829; 0 não examinados.
  - A enumeração de 17/11 pulava os sprites (contêineres image_charactor) e os PNG dos dados salvos no first.dat.
  - Achados novos: D1 CG201A ("Changing Perspective"), "Disc 1/2", ícones dos dados salvos e INSDIR/ICON0 do D2, vídeos OP/ED.
  - Lista consolidada: `traducao/PREPARACAO_FINAL_21NOV/PENDENCIAS_GRAFICAS_22NOV.tsv` (35 itens).
* **22/11 (2ª rodada):**
  - Inventário definitivo por arquivo: `PREPARACAO_FINAL_21NOV/PENDENCIAS_GRAFICAS_22NOV_POR_ARQUIVO.tsv` (34 itens, 91 arquivos, 7 para
    traduzir do zero).
  - **D1 CG201A: correção — É EXIBIDA** (bloco 212 no início de 7 cenas de abertura de rota). A comparação com a CG302A foi apresentada
    e a reconstrução aguarda autorização (`IMAGENS_FINAIS_AUDITORIA_17NOV/CG201A_D1_COMPARACAO_22nov.md`).
* **22/11 (3ª rodada) — CG201A do D1, candidata única** (não aprovada, não promovida): `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/CG201A_D1_CANDIDATA_22nov.md`.
  - Tipografia da CG302A V1 reaproveitada sem redesenho; fundo do D1 (0 cores novas); K do D1 0,501/0,496.
  - 8 destinos identificados, nenhum substituído.
  - CG301A/CG306A: confirmado que não há referência de exibição.
* **22/11 (4ª rodada):**
  - **CG201A do D1 APROVADA** (md5 3579feee…), registrada e protegida; manifesto `MANIFESTO_IMAGENS_FINAIS_22NOV_b.tsv` (+ CG201A, 8
    destinos); A3: 21/21.
  - Candidatas dos ícones do sistema (DADOS DE SALVAMENTO / DADOS DE INSTALAÇÃO) e do selo "Disco" (V1, aguarda decisão: não cabe no
    corpo original).
  - Pendências em 3 blocos: `PREPARACAO_FINAL_21NOV/PENDENCIAS_EM_BLOCOS_22NOV.tsv` (A pronto 54, B decisão 35, C reconstrução 7 —
    arquivos/destinos).
* **Manifesto 22/11** (`MANIFESTO_IMAGENS_FINAIS_22NOV.tsv`, sha256 40889531…): ICON0 do D1 → INSDIR; PIC1 nos 2 destinos. O de 21/11 está
  intacto.
* **A3:** 20/20 testes; simulação OK nos 2 discos com o manifesto 22/11. Gravação e recuperação reais ainda não testadas (exigem ISO
  descartável e autorização).
* **Decisões do Mike (22/11):** A7 mantém "Eu sou uma garota séria......" (importação não executada); A8 concluída
  (`PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv`).

## 18/11 — auditoria JP×EN×PT: candidatas finais (isoladas; NADA integrado)

Pasta: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/` — candidatas, scripts, folhas, `VALIDACAO_TECNICA.tsv` (47/47 OK),
`MANIFESTO_IMAGENS_FINAIS_18NOV.tsv` (544 linhas = 506 de base + 9 cut-ins trocados + 38 novas), `DECISOES_IMAGENS.tsv`, `SHA256SUMS`.
* **PODRE (D2 Record 149): APROVADO — ARTE EDITADA MANUALMENTE PELO MIKE** (usar exatamente esta arte). Conversão só técnica
  (`podre_arte_mike_v2.py`); ícone pequeno e cut-in derivados; transparentes guardam vermelho (221,0,0) como o EN. Tentativas
  anteriores: `candidatas/_HISTORICO_PODRE_substituidas/` (só histórico).
* RAZÃO/INSTINTO (120): aprovado (camadas + ajuste de 5 px no raio). Gya— (CG201C): lettering do Mike copiado.
  126: "Garotas otaku, unidas!" (posição/recuo e nome no texto do jogo: decisões pendentes).
* **102/103 (ALUNA DO FUNDAMENTAL / ALUNA DO ENSINO MÉDIO): APROVADOS DEFINITIVAMENTE (Mike, 18/11)** — marca d'água
  FUNDA / MENTAL e ENSINO / MÉDIO com 2 px de margem, vão de 1 px entre letras e distância entre as linhas −2 px (12,5 px),
  mesmo tamanho nos dois; estrutura do EN (`aluna_en.py`, `aluna_espacamento.py`, `aluna_entrelinha.py` variante A);
  ícone 128, pequeno (base EN) e cut-in com o Pegou! final prontos e validados. Sem novos ajustes artísticos. Rodadas intermediárias em `candidatas/d2/records/aluna_en/`; substituídas em `candidatas/_HISTORICO_ALUNA_substituidas/`.
* Aguardam avaliação: 123/124/146 (cópias EN), 155, CG30x, KIFK_0028TD, et_bg/et_bg2, fl_info2, créditos
  (tt_cesa, PIC1), ICON0.
* **Mecanismo de integração pronto (18/11; desligado por padrão, nada integrado):** `construir.py --first-png CHAVE=PNG`
  (textura dentro do first.dat, ex. logo/tt_cesa.gim) e `--raiz-iso CAMINHO=ARQ` (ICON0/PIC1) — `ferramentas/first_raiz.py`;
  teste offline `testes/teste_first_raiz.py` 36/36 (só a entrada trocada muda, seekmap idêntico, ciclo GIM 0, nos 2 discos e
  nas bases JP/EN); regressão `teste_roundtrip_disco1.py` 35/35 (sem as opções o construtor não muda).

## Decisões técnicas tomadas

1. **Base do patch = ISO inglesa v1** (EBOOT com suporte a texto ocidental, `font.pgf`)
   **+ scripts com a estrutura do OBJ japonês** e texto PT-BR (o EN cortou ~36 falas
   em BKIR_0125A e reestruturou 45 cenas).
2. Reconstrução com módulos do projeto espanhol corrigidos para identidade byte a byte.
3. Caixas de continuação (bloco 100 id 0xFFFF) com remapeamento de índices 702/1301/1400.
4. **Largura de linha 480 unidades** (desde 19/10; antes 446). Termina antes das estrelas da caixa; o
   Histórico passou a escala 0,75/largura 490 (`envpsp_numeros.tsv`) e não corta palavras (FORMATOS §6/§6b).
5. `envpsp.dat` PT = estrutura JP + strings PT (reserva: EN quando alinhado 1:1). Tokenizador
   com ressincronização (seção de interface desalinhada) — FORMATOS.md §7.

## Fases

| fase | estado |
|---|---|
| 1 Auditoria | ✅ (FORMATOS.md) — envpsp.dat (inclusive interface), first.dat, gráficos de UI mapeados; EBOOT EN = ~PSP criptografado (modo 9), não analisado |
| 2 Extração/alinhamento | ✅ Disco 1: 18.852 unidades; referências EN, HB e **ES** (99,4% com ES) |
| 3 Reinserção | ✅ RES.DAT/first.dat (35/35 testes, validado no jogo); ✅ envpsp.dat com estrutura JP **validado no jogo** (teste 5: Backlog, menu de sistema e Lista O.R.E. corretos) |
| 4 Fontes/interface | 🟡 acentos, largura e Backlog validados; pendentes: tradução das strings de interface do envpsp (menu, opções, Backlog, galeria, cenários), imagens com texto (sg_systex, s2_t00x, tukkomi, título), vídeos GEB com legenda EN embutida, Barrage |
| 5 Tradução Disco 1 | 🟡 ****Disco 1 inteiro: 299/299 cenas com PT** (rotas + extras)** (de 299 / 18.852); envpsp: interface (~300 strings), títulos das cenas traduzidas (bloco 700 + "Rota X · …"), 41 palavras-chave O.R.E. |
| 6 Revisão/testes | 🟡 **revisão linguística do Disco 1 completa: 299/299 cenas `ok`** (2 unidades `duvida`); automação visual funcionando; ISO teste13 (19/10) com toda a revisão — testes em andamento (ver abaixo) |
| 7 ISO final PT-BR Disco 1 — reconstrução, revisão e validação | ✅ tecnicamente concluída em 30/10 (entrega = `entrega/Oreimo_Disco1_PTBR.iso`, ISO completa, sem xdelta — decisão do Mike em 17/10); conferência manual do Mike pendente |
| 8 Disco 2 (tradução + ISO final `entrega/Oreimo_Disco2_PTBR.iso`) | — (intacto até o Disco 1 ser validado) |

Progresso por rota (cenas com PT completo / total): AKYO 51/51 · BKIR 53/53 · **CKUR 53/53** ·
**DSAO 41/41** · **EMAN 38/38** · **FAYA 29/29** · **GIFG 25/25** · **extras (HKYM, IYAN, JROC, KIFK, LAKA, MGIM) 9/9**.

## Divisão das falas em caixas — correção (relato do Mike, 14/10)

**Problema:** AKYO_0000A @85 aparecia como caixa 1 "...é melhor cair na estrada na mesma"
+ caixa 2 "hora." (também visto em `testes/visuais/t5_backlog2/00_dialogo.png`). Causa: o
algoritmo antigo enchia linhas gulosamente e, se uma frase passava de 3 linhas, jogava o
excedente numa caixa de continuação, sem olhar sintaxe nem equilíbrio.

**Correção:** `ferramentas/quebra.py` (usado por `construir.py`):
* nº mínimo de caixas; ponto de divisão escolhido por programação dinâmica com custos por
  tipo de fronteira (fim de frase < travessão < ; : < vírgula < antes de conjunção < meio
  de oração), penalidade forte para caixa terminando em preposição/artigo/contração/clítico
  ou "não", para divisão dentro de expressão fixa ("na mesma hora", "de qualquer maneira",
  "por causa de"…) e para caixa curta (1–2 palavras ou < meia linha); equilíbrio entre caixas;
* linhas dentro da caixa também por DP: evita última linha com uma palavra, linha terminando
  em preposição e quebra dentro de nomes ("Sugawara no Michizane"); pode usar 1 linha a mais
  (até 3) quando isso evita quebra ruim;
* larguras reais da fonte (fontmap), limite 446 (Backlog).

**Auditoria** (`ferramentas/auditar_caixas.py` → `traducao/disco1/auditoria_caixas.tsv`;
`testes/teste_quebra.py`, 11.160 verificações OK) sobre as 2.786 falas traduzidas:
* antes (algoritmo antigo): 20 falas em 2+ caixas, várias com a 2ª caixa minúscula;
* depois: CURTA 0 · PREP 0 · EXPR 0 · ORFA 0;
* 20 falas excediam o limite por só 1 linha → **12 reformuladas fielmente ao JP** para caber
  em 1 caixa (AKYO_0000A @34 @85; 0030A @255; 0035A @17 @52; 0039A @184; 0040A @28;
  0045A @195 @219; 0047A @125; 0051A @192 @349 — texto anterior guardado em NT:);
* 8 continuam em 2 caixas, divididas em fronteira natural e equilibradas (0000A @139 @219;
  0030A @33 @106 @177; 0039A @337; 0045A @301; 0048A @125) — encurtar perderia nuance do JP
  (ex.: a repetição tripla de 妹の na fala do pai).
* **Validação visual no PPSSPP** (`testes/visuais/t5_quebra`, teste5 reconstruída): AKYO_0000A
  **61/61** e AKYO_0010A **60/60** confirmadas pelo oráculo, 0 divergências, 0 linhas fora do limite
  → APROVADO. Revisão das capturas: @85 agora em 1 caixa com "na mesma hora." junto (b085);
  @34 em 1 caixa; @219 em 2 caixas divididas no fim da frase (b220/b221); continuação do pai
  equilibrada (b140). A captura b139 saiu antes do fim da digitação (pausas "..." da fala
  gaguejada enganam o detector de estabilidade) → INCONCLUSIVA por limitação da automação.

## Revisão linguística — pronomes, sujeitos e gênero (instrução do Mike, 14/10)

* Regra permanente incorporada ao CLAUDE.md (ordem de consulta JP → contexto → EN → ES → HB → áudio).
* `ferramentas/espanhol.py` acrescenta `ES:` (projeto espanhol) a cada unidade.
* `ferramentas/revisar_pronomes.py` lista suspeitas: P3 (pronome de 3ª pessoa sem referente
  explícito no JP), GEN (gênero diverge do EN/ES), PL (plural diverge), CONC (concordância de
  1ª pessoa com o gênero do locutor; narração = Kyousuke).
* Revisão das 51 cenas AKYO (≈190 sinais conferidos no contexto). Corrigidos:
  - AKYO_0066A @206 — Kirino fala **com** Kuroneko ("Olha ela falando assim" → "Olha só você…");
  - AKYO_0010A @35 — grupo misto ("vocês tão reunidas" → "tá todo mundo reunido");
  - AKYO_0039A @337 — concordância feminina (Kirino e Kuroneko: "uma da outra");
  - AKYO_0054A @33 — gênero sem base no JP ("lá elas" → "a dupla de lá").
  Demais sinais confirmados pelo contexto (referente já estabelecido na cena).

## Rota da Kirino (BKIR) — notas

* Traduzida integralmente do JP, inclusive a **variante de BKIR_0125A que o EN removeu**
  (@579–@657, 36 unidades sem EN/ES) e os 4 finais (0109E, 0140E, 0150E, 0160E).
* Erros do EN evitados e registrados em NT: (ex.) 0002G @87 (いいわけ), 0023A @27, 0025T @115,
  0028G título (sujeito), 0033T @96, 0070A @48 @55, 0071G @32, 0090A @120, 0125A @245.
* Dúvida para o Mike: BKIR_0070A — 凶介 (trocadilho com 凶 "azar") nas falas da Saori no chat
  (`ST: duvida`).
* Conferências por lote: pronomes/gênero (`revisar_pronomes.py`), divisão de caixas
  (`auditar_caixas.py`; falas que excediam 1 linha foram reformuladas fielmente quando possível),
  O.R.E. (`verificar.py`: 30 termos, 0 problemas).

## Rota da Kuroneko (CKUR) — notas

* Traduzida integralmente do JP (53 cenas, 2.694 unidades), inclusive os 4 finais (0190E sonho
  realizado, 0195E pesadelo, 0200E bizarrice, 0210E cunhadinha).
* Decisões registradas em NT: 修羅場 = "sufoco" no geral e "inferno do prazo" em CKUR_0180A (trocadilho
  com 修羅 no @94); 義妹（いもうと） = "cunhadinha" em CKUR_0210E, com o fecho "Não tem como minha
  cunhadinha ser tão fofa assim"; vocabulário chuuni da Kuroneko (maldição, pacto, familiar).
* Erros do EN evitados (ex.): 0178A @34; 0180A @97 @133 @154; 0195E @10 @75; 0200E @10 @102 @163 @167;
  0210E @95 @120.
* Conferências: pronomes/gênero e concordância (0 pendências nas últimas cenas), O.R.E. (41 termos,
  0 problemas), `teste_quebra.py` 31.208/31.208 OK; `auditar_caixas.py` sobre 7.798 falas: CURTA/PREP/
  EXPR 0, 25 falas em 2 caixas divididas em fim de frase (encurtar perderia conteúdo).

## Rota da Saori (DSAO) — notas

* Traduzida integralmente do JP (41 cenas, 3.114 unidades), com os 5 finais (0090E noivado com o
  Kyousuke, 0100E Saori deixa de ser otaku, 0102E/0105E "game over", 0110E casamento).
* Registro: modo samurai (拙者 = "esta humilde pessoa", 京介氏 = "Kyousuke-shi") × modo dama sem óculos/
  ao telefone (わたくし, 京介さん = "Kyousuke-san"); títulos でござる em tom arcaico ("Do…", "deveras").
* Ferramenta nova `ferramentas/reaproveitar.py`: preenche falas idênticas (mesmo JP e locutor) já
  traduzidas — mantém consistentes os trechos repetidos entre ramos. Conferência extra: nenhuma fala com
  mesmo JP e PT diferente dentro das cenas DSAO.
* Erros do EN evitados (ex.): 0005A @212; 0023A @40; 0039A @76; 0040A @100; 0058T @38; 0067A @105 @115
  @118; 0072T @203 @306 @354 @387 @392; 0080T @299 @411; 0087A @347.
* Conferências: pronomes/gênero (casos ambíguos neutralizados, ex. 0067A @86 "uma pessoa"), O.R.E.
  (51 termos, 0 problemas; 子供の不幸 da lista ≠ 子どもの不幸 do diálogo, preenchido à mão),
  `teste_quebra.py` 43.444/43.444 OK.

## Rota da Manami (EMAN) — notas

* Traduzida integralmente do JP (38 cenas, 2.388 unidades), com os 3 finais (0070E fogos, 0080E
  intercâmbio da Kirino, 0090E "seremos três").
* Tom: Manami gentil ("Kyou-chan", "uhum", "poxa～"); Rock chama Kyousuke de "mano" e a Manami de "mana".
* Pronomes: o conselheiro anônimo da Manami (EMAN_0058A, revelado depois como a Ayase) ficou neutro
  ("uma pessoa", "quem deu o conselho"); "その子" do pai (DSAO) idem.
* Erros do EN evitados (ex.): 0009A @410 @422; 0013T @170; 0020A @119; 0035A @138; 0046A @61;
  0058A (vários); 0062A @96; 0066A @215; 0080E @188 @207.
* Conferências: O.R.E. 57 termos, 0 problemas; `teste_quebra.py` 52.820/52.820 OK.

## Rota da Ayase (FAYA) — notas

* Traduzida integralmente do JP (29 cenas, 2.190 unidades), com NORMAL END, BAD END e HAPPY END (este
  narrado pela Ayase: concordância feminina na narração).
* Registro: Ayase educada e cortante com o "Onii-san" ("Morra", "vou chamar a polícia"); Kanako
  rude; Kuroneko como "Yamineko" (anjo da vingança) no arco da Comiket.
* Termos novos: "Eu adoro você", "Jogos eróticos", "Deixa comigo", "Comiket de verão" (O.R.E.);
  "Capitã" Saori Bajeena (大尉), maid "Hoshino Kirara", café "Pretty Garden", "Lovely MaiMai Paradise".
* Erros do EN evitados (ex.): 0004A @163; 0013A @201; 0042A @187 @188; 0045A @120.
* Conferências: O.R.E. 62 termos, 0 problemas; `teste_quebra.py` 61.428/61.428 OK.

## Rota "if" da Kirino malvada (GIFG) — notas

* Traduzida integralmente do JP (25 cenas, 1.013 unidades). Título: "if · A Kirino malvada" (ｉｆ・極悪桐乃編).
* Kirino tirana (chantagem com os pais, "pena de morte", "Kirino-sama" irônico); seis finais ruins
  (0009E, 0013E, 0015E, 0018E, 0035E, 0039E) e o final da Kirino (0050E).
* Gênero de Unabara (gamer famoso, 0016A) não é dito no JP → PT neutro.
* Termos novos: otokonoko (男の娘), otaku de araque (にわか), fotógrafos amadores (カメコ),
  peregrinação aos lugares sagrados (聖地巡礼), "now" (なう, Twitter).
* Erros do EN evitados (ex.): 0014A @33; 0016A @15; 0030A @89; 0035E @80; 0037A @122; 0038T @90.
* Conferências: verificar.py 0 problemas; `teste_quebra.py` 65.324/65.324 OK.

## Extras "if" e Rota Kanako (HKYM, IYAN, JROC, KIFK, LAKA, MGIM) — notas

* Traduzidos integralmente do JP (9 cenas). Títulos: "if · Um certo mistério em Kyoto" (HKYM),
  "if · Yuri proibido" (IYAN), "if · Um Rock bem rock" (JROC), "Rota Kanako" (KIFK, 4 cenas),
  "if · A amizade do Akagi" (LAKA), "if · As circunstâncias de irmão e irmã" (MGIM).
* O.R.E. novas: 【Explorar a pousada】 (旅館を探検, LAKA) e "Face oculta" (裏の顔, MGIM; envpsp 2722,
  mesmo termo de AKYO_0025A). Mensagens de herança no formato padrão ("Initial start").
* Pronomes: o remetente dos e-mails de ameaça (IYAN) nunca tem gênero no JP → "a pessoa"/sujeito oculto;
  母さんの兄弟方 (MGIM) não diz se é irmão ou irmã da mãe → "um dos irmãos da sua mãe".
* Kanako fala de si na 3ª pessoa ("a Kanako"); Rock usa "mano/mana"; Sena (irmã do Akagi) = fujoshi.
* Conferências: verificar.py 0 problemas (63 termos O.R.E.); `teste_quebra.py` 73.916/73.916 OK.

## Interface (envpsp.dat)

* Strings de interface traduzidas (menu de sistema, Opções, Backlog→"Histórico", galeria, confirmações,
  instalação, nomes de cenários): ~300 ocorrências; nomes de músicas e IDs/caminhos intocados.
* `ferramentas/sincronizar_envpsp.py` copia para o envpsp.tsv os títulos das cenas (bloco 700 e os
  títulos "Rota X · …" da região por cena) e as palavras-chave O.R.E. (`ore_termos.tsv`) — rodar depois
  de cada lote (`verificar.py` antes). Hoje: 106 títulos BKIR/CKUR + 11 termos CKUR.
* **Teste no jogo (t6_interface, teste6, via checkpoint): APROVADO na revisão visual** — menu de
  sistema (6 itens + descrições), Opções (3 telas de rolagem), lista de saves, "Sobrescrever os dados
  salvos? Sim / Não", Histórico e Lista O.R.E.: tudo em PT, sem corte nem sobreposição, acentos OK.
  Ajustes depois do teste: "(Lembrança)" → " (lembrança)" (sufixo colado ao nome do cenário: faltava
  espaço) e "tips" (botão ○ da Lista O.R.E.) → "Dicas". Conferir na próxima ISO.
* **Falta**: onde aparecem os títulos "Rota X · …" (fluxograma? save?) e se os mais longos (até 78
  caracteres; EN ~65) cabem; descrições da Lista O.R.E.; comentários do TwoShot Barrage.
* **16/10 — envpsp completado (aguarda teste visual)**: 81 descrições da Lista O.R.E. (quebra automática
  ≤560 px, ≤7 linhas; o EN chega a ~600 px), 2.050 comentários do TwoShot Barrage (399 únicos, internetês
  BR: ｗ → k), ~120 mensagens de sistema (dados salvos, transferência/conexão de dados do jogo anterior,
  player de músicas, lista de cenas, "Céu"/"Porto"). Separadores `_`/`＿` mantidos na posição do JP
  (algumas strings são concatenadas com números: " KB livres ou mais"). Não traduzidos de propósito:
  marcadores de desenvolvimento (command1/hoge/fuga), nome do jogo e dados de instalação (tokens 1, 4540–4546).
  **INCONCLUSIVO até teste**: largura do painel de descrição da Lista O.R.E. e das caixas de sistema.

### Rodapé do Histórico (ajuste visual de 16/10, pedido do Mike)
* Estrutura (envpsp 4143–4233): cada comando = rótulo + cor/contorno + escala 0,70 + índice do ícone;
  **não há posições x** — o jogo alinha o rodapé à direita e soma as larguras dos rótulos. JP: 270
  unidades; EN: 367; PT antes: 355.
* Medição (teste_rodapes.py, quadro a quadro): o rodapé não tem animação (estável desde 0,3 s); margem
  direita 15 px (igual ao EN); à esquerda o ícone □ ficava em x≈144, encostado na borda inclinada da
  faixa verde (o EN original fica em x≈137, pior). A captura com o rodapé "ocupando a faixa inteira" veio
  da execução t9 sem checkpoint, dessincronizada (as teclas caíram na tela de título) — não é o estado normal.
* Função real conferida no jogo: □ volta à fala; △ cicla exibição (texto oculto → interface oculta → normal);
  ○ toca a voz; × fecha. Mudança mínima que preserva o sentido: 表示切替 "Alternar exibição" →
  **"Trocar exibição"** (4 ocorrências). Os outros rótulos não têm forma mais curta de mesmo sentido.
* Resultado (t9_rodapes2 → t10_rodapes, `historico_estavel.png`): □ passou de x≈144 para x≈154, inteiro
  dentro da faixa verde (~10 px da borda inclinada); margem direita 15 px; ícones e ações corretos.
  Outros rodapés (menu de sistema ○Confirmar ×Voltar, saves □Ordenar…, Lista O.R.E. ○Dicas ×Voltar)
  começam em x≥260 — sem problema.

## Auditoria de registro — risadas e gírias (17–19/10, pedidos do Mike)

* Exemplo apontado: **KIFK_0000A @254**. JP `《淑女：レディ》ｗｗｗｗ` (narração do Kyousuke zombando da
  palavra que a Kanako usou em @252); EN `"Lady," lol.`; ES `"Señorita", jaja.`. A risada **existe** no JP
  (ｗｗｗｗ, tom de internet) → "kkkk" mantido. A expressão inteira também foi revista: a Kanako diz o
  estrangeirismo レディ (lady) para se fazer de fina → PT agora `"Lady" kkkk` (e "uma lady" em @252).
* Cenas (299): só 3 "kkk", todas com ｗ no JP (KIFK_0000A @254, DSAO_0040A @227, DSAO_0045A @34) — mantidas.
* TwoShot Barrage: uma troca em massa (kkk→haha, mano→Aniki) chegou a ser feita em 17/10 e foi **desfeita**;
  em 19/10 revisão por contexto: risadas ｗ = kkk (mantidas); 兄貴 em chamado = "Aniki", 兄貴 descritivo =
  "irmão" (padrão do diálogo: ~50 "irmão" descritivos, "Aniki" como tratamento); 俺の嫁 = "waifu";
  ズコー = "Caí da cadeira"; 京介△ = "Kyousuke é demais". Decisões em GLOSSARIO §1b; regra em CLAUDE.md.

## Quebra de linha — aproveitamento da largura (17/10, pedido do Mike)

* Causa: em `quebra.py`, a DP das linhas usava folga ao quadrado (equilíbrio) + custo de fronteira que
  favorecia vírgula/ponto → quebrava cedo ("Cabelo tingido de castanho-claro," | "piercings…").
* Correção (`Layout.lines`): folga linear com peso maior nas linhas de cima (enche de cima para baixo),
  pontuação só desempate; penalidades mantidas só para quebras ruins (preposição/artigo/contração no fim,
  expressão fixa ou nome partido, palavra solta abrindo frase nova, última linha com 1 palavra, leve para
  conjunção no fim). Nº mínimo de linhas; linha extra só se o mínimo for impossível.
* Resultado no Disco 1: 3.664 de 18.475 unidades mudaram; largura média das linhas não finais
  332 → 385 unidades (limite 446). Testes: `teste_quebra.py` 73.916/73.916, auditoria igual à anterior
  (0 órfãs, 0 preposição no fim, 83 unidades com várias caixas — sem caixa nova).
  Exemplo 2: "Cabelo tingido de castanho-claro, piercings | nas duas orelhas. Nas unhas compridas, |
  um esmalte reluzente." Exemplo 1 ("O nome da minha irmã é Kousaka Kirino.") não muda: "É uma estudante"
  não cabe na 1ª linha dentro de 446.
* **Limite de 446**: a caixa de diálogo aceita 512 unidades (o EN vai até 513), mas o **Backlog re-quebra no
  meio da palavra acima de ~446–456** (FORMATOS §6) — é isso que deixa ~50 px livres à direita na caixa.
  Para usar a caixa inteira é preciso alterar a largura do Backlog no EBOOT (o EBOOT EN é módulo ~PSP
  criptografado: obter o ELF decifrado pelo PPSSPP, achar a constante, gravar o ELF na ISO — o PPSSPP aceita
  ELF puro). **Próxima investigação.**
* **Experimento reprovado (19/10)**: envpsp token 4129 (0.80, vizinho dos rótulos do Backlog) trocado por
  0.70 + build com largura 512 (`construir.py --largura 512`). Teste `exp_backlog` (teste_backlog, 8 páginas):
  a fonte do Histórico **não mudou de tamanho** e as linhas acima de ~446 voltaram a ser re-quebradas no meio
  da palavra ("mel|hor", "li|nda", "estudant|e"). Conclusão: 4129 não é a escala do texto do Backlog;
  limite 446 mantido. Tabela movida para `build/experimentos/envpsp_numeros_4129_0.70_REPROVADO.tsv` (o
  mecanismo `envpsp_numeros.tsv` continua no envpsp.py, inativo sem o arquivo); ISO do experimento apagada.
* Corrigido no mesmo teste: `inicializacao.iniciar_novo_jogo` não reconhecia o título quando o personagem
  sorteado era outro (comparava a tela inteira) → passou a aceitar também a região do menu (como
  `chegar_ao_titulo`). Validado: exp_backlog chegou ao título e à 1ª fala.

## Retomada após o desligamento (19/10)

* Verificado: 299 cenas íntegras (parse OK, 0 unidades sem PT, verificar.py 0 problemas), envpsp.tsv íntegro
  (3.512 linhas), teste12 reconstruída e relida pelo construir.py. Nada corrompido.
* Ferramentas de revisão recriadas no projeto (o scratchpad foi limpo): `ferramentas/dump_revisao.py`,
  `ferramentas/aplicar_pt.py`, `ferramentas/marcar_revisado.py`.
* t12_cp (teste12, checkpoint AKYO_0000A_b060) **INCONCLUSIVO**: travou após 3 caixas — o checkpoint é de
  build antiga e a nova quebra de linha mudou a estrutura de caixas do AKYO_0000A. As mesmas cenas passaram
  partindo de partida nova na teste11 (t11_prologo: 61/61 + 60/60). Próximo: recriar o checkpoint.
* Dump do EBOOT decifrado pelo PPSSPP (`DumpDecryptedEboots` na config isolada) não gerou arquivo.

## Revisão linguística rev1 → ok (CLAUDE.md)

* **AKYO (rota comum): 51/51 cenas revisadas — 2.837 unidades ok** (19/10). Correções típicas: sujeito/objeto
  que o JP omite e o PT tinha fixado ("Deixei ela de mau humor", "nos mostrou", "me encarava", "passamos",
  "que ela queria"); um erro de referência (AKYO_0035A @294: as pilotos eram a dupla adversária);
  "trapaceiro safado" → "seu trapaceiro". Cada correção tem NT "Revisão: …".
* **BKIR (rota Kirino): 53/53 cenas revisadas** (19/10); 1 unidade em `duvida` (BKIR_0083T @89, ……ねえ:
  negação × vocativo) + a dúvida antiga do 凶介 (BKIR_0070A @33). ~25 correções: pessoa/sujeito
  ("a gente deu" → sem sujeito; "vocês" → singular onde o JP tem あんた), callbacks perdidos (BKIR_0103T @48
  'idiotice' retomado em @60/@65), "otaku nojenta" → "hobby nojento de otaku", 筋金入り→鉄筋入り,
  あいつらから聞く前のあたし (= 'a eu de antes, pelo que elas contaram').
* **CKUR (rota Kuroneko): 53/53** (19/10). ~12 correções: pessoa da narração (あいつ = 3ª pessoa),
  'não deve ter ficado' (sentido invertido), 仮にも/仮に, "Claro que tenho" → "Tem, sim", Tamaki
  おねぇちゃん → "Onee-chan" (GLOSSARIO §4).
* **DSAO (rota Saori): 41/41** (19/10). 11 correções: registro da Saori ('desta humilde pessoa'),
  玉の輿 ('golpe do baú' pejorativo → 'tirar a sorte grande no casamento'), 啖呵 sem sujeito, 'filha sua'
  → 'um filho seu' (ambiguidade do JP), frase agramatical em DSAO_0087A @143.
* **EMAN (rota Manami): 38/38** (19/10). ~20 correções: 大人しく sem sujeito (não 'quietinha'), どうぞ como
  quem serve comida ('fique à vontade', sustenta a piada do repeteco), 良い雰囲気 = clima romântico,
  ううん em resposta a イヤか？ ('não, quero sim'), 言葉 como núcleo (EMAN_0080E @208), naturalidade
  ('ido pro espaço', 'clichê clichê', 'caliente', 'sua!' solto).
* **FAYA (rota Ayase): 29/29** (19/10). ~30 correções: 違うわ do 'Yamineko' (= 'não sou', não 'errado'),
  桐乃には内緒 ('não conte para a Kirino', não 'segredo da Kirino'), ありえなくない？ (sentido invertido),
  自分の理解できない (= a própria Ayase), あなたの妹と同じくらい (ambiguidade preservada), 二次創作 ≠ fanfic,
  相談しない = não pedir conselho, わたしもです após negativa ('nem para mim').
* **GIFG (if · Kirino malvada): 25/25** (19/10). ~10 correções: 何するか、わかんない (ameaça),
  あることないこと ('até o que não aconteceu'), gênero de スタイリスト/店員 (masculino genérico),
  'otokonoko'/fotos sem inventar sujeito, ふふふ = 'fufufu'.
* **Extras (HKYM, IYAN, JROC, KIFK, LAKA, MGIM): 9/9** (19/10). ~10 correções: ふふふ = 'fufufu', 'valeu por
  tudo' (fala dos dois irmãos, sem concordância), 自意識過剰 ('paranoia', não 'mania de grandeza'),
  寂しい = 'sozinho', はあ como suspiro ('Haa').
* **Disco 1: 299/299 cenas revisadas (`ok`)**. Pendentes `duvida`: BKIR_0083T @89 (……ねえ) e BKIR_0070A @33 (凶介).
  Pós-revisão (19/10): verificar.py 0 problemas; sincronizar_envpsp 0 conflitos; auditar_caixas 83 falas com
  continuação (76 REFORMULAR? = continuação sem palavra órfã, 1 MEIO em AKYO_0030A @177); teste_quebra
  73.916/73.916 OK; roundtrip 35/35 OK. ISO `build/iso_teste/Oreimo_D1_PTBR_teste13.iso` construída
  (teste10/11/12 apagadas).
* **t13_prologo** (teste13, novo jogo, AKYO_0000A + AKYO_0010A): 121/121 caixas confirmadas pelo oráculo, 0 inconclusivas;
  folha de contato revisada — todo texto dentro das margens, sem caracteres inválidos.
* Depois da teste13: AKYO_0030A @177 reformulada para não quebrar a frase entre caixas (auditoria: 0 MEIO). Entra na próxima ISO.

## Checkpoints (save do jogo) — FUNCIONANDO

* `ferramentas/ppsspp/checkpoint.py` + `cenarios/teste_checkpoint.py`; integrado ao `teste_cena.py`
  (`--checkpoint`, `--salvar-checkpoint`). Memory stick isolado em `build/ppsspp/`; cópias em
  `build/checkpoints/<NOME>/` com `checkpoint.json` (cena, bloco, ISO, md5 do OBJ da cena).
* Validação: t5_checkpoint (save no bloco 60 do prólogo → arquivos gravados) e t5_checkpoint2
  (restaurar → título → Continue → Load) → **APROVADO**: oráculo de volta ao bloco 60, tela
  conferida (mesma fala).
* Problema encontrado e resolvido: com save existente o título muda (tela "push start button",
  personagem sorteado) → reconhecimento do menu passou a usar só a região dos botões.
* Checkpoints existentes: `AKYO_0000A_b060` (prólogo, caixa 20) e **`AKYO_0010A_fim`** (bloco 173, última
  caixa antes da Conversa a Dois AKYO_0020T; salvo na teste6).
* Correção: o save do fim do teste agora é feito ainda na última caixa da cena (depois dela vem a
  Conversa a Dois, onde o menu de sistema não salvou).
* t5_cp_cenas / t6_cp: partindo do checkpoint, AKYO_0000A 41/41 (da caixa 20 em diante) e AKYO_0010A
  60/60 confirmadas pelo oráculo → APROVADO nas duas ISOs.

## Automação de testes visuais (PPSSPP)

`ferramentas/ppsspp/rodar_ppsspp.sh <ISO> <roteiro.py> <saída> [args]` — flatpak sem rede,
config/saves isolados em `build/ppsspp/`, sem janela e sem som; trava de hash da config pessoal.

Roteiros (`ferramentas/ppsspp/cenarios/`):
* `teste_cena.py` — caixa a caixa com ○, oráculo (índice do bloco em 0x08B0D1E8) antes de cada captura.
* `teste_backlog.py` — avança pelo oráculo, abre o Backlog e captura; testa START/□/R/L.
* `explorar_menu.py` — captura o efeito de cada botão.

### Resultados

| execução | ISO | resultado |
|---|---|---|
| prologo_t3_completo | teste3 | AKYO_0000A 59/60 confirmadas, 0 divergências |
| t4_cena2 | teste4 | **AKYO_0010A 60/60 confirmadas pelo oráculo, 0 divergências**; transição detectada (6,9 s). AKYO_0020T (Conversa a Dois): 3/70 — **INCONCLUSIVO (limitação da automação)**: a cena roda em modo automático e tem ramificações por réplica (blocos 1400); o laço caixa a caixa não se aplica. Precisa de roteiro próprio. |
| menu1 | teste4 | △ Backlog, L Lista O.R.E., SELECT modo pular, × oculta caixa |
| t5_backlog | teste5 (1ª versão) | ✅ Backlog sem quebra no meio de palavra (446); ❌ rótulos do Backlog em japonês → causa: tokenizador do envpsp; corrigido |
| t5_quebra | teste5 (divisão nova) | ✅ AKYO_0000A 61/61, AKYO_0010A 60/60, 0 divergências; transição OK |
| t5_backlog2 | teste5 (reconstruída) | ✅ rótulos em inglês de novo; ✅ Backlog com falas e nomes OK; ✅ **START = menu de sistema** (Save/Load/Q.Save/Q.Load/Options/Title) com nome de cenário e música; ✅ Lista O.R.E. abre |
| t7_interface / t7_cp | teste7 | ✅ interface PT e AKYO_0000A/0010A pelo oráculo (ver ISOs de teste) |
| t8_interface / t8_cp | teste8 | ✅ mesmas verificações da t7 (299 cenas na ISO) |
| t9_*, t10_* | teste9/10 | ✅ interface (com checkpoint), cenas pelo oráculo, rodapés antes/depois |
| insp_KIFK | inspeção KIFK | ✅ KIFK_0000A 132/132; glifos especiais OK |
| t6_interface | teste6 (checkpoint AKYO_0000A_b060) | ✅ interface PT: menu de sistema, Opções, saves, confirmação, Histórico, Lista O.R.E. — revisão visual OK; 2 ajustes de texto (ver Interface) |

### Ainda exige teste manual (Mike)

* Áudio: vozes (inclusive na caixa de continuação do pai, AKYO_0000A @139; e "○ Playback" no
  Backlog), sincronia voz/caixa, música de fundo (bgm.awb realocado dentro da ISO).
* Conversa a Dois (AKYO_0020T etc.): mecânica de réplica com tempo.
* Animações/transições.

## ISOs de teste

* teste3 apagada em 14/10 (substituída pela teste5, validada no prólogo).
* teste4 apagada em 14/10 (a teste5 passou nas mesmas cenas).
* teste5 apagada em 16/10 (a teste6 passou nas mesmas cenas).
* teste6 apagada em 16/10 (a teste7 passou nas mesmas cenas e na interface).
* teste7 apagada em 16/10 (a teste8 passou nas mesmas cenas e na interface: t8_cp AKYO_0000A 41/41
  a partir do checkpoint, AKYO_0010A 60/60, 0 divergências; t8_interface igual à t7).
* teste8 apagada em 16/10 (a teste9 passou: t9_cp 41/41 + 60/60, t9_interface com checkpoint).
* teste9 apagada em 16/10 (a teste10 passou nas mesmas verificações). Era: teste8 + envpsp completo (descrições O.R.E., Barrage,
  mensagens de dados salvos, player de músicas, lista de cenas): PT=2913 strings, EN=598, JP=0.
  Validada: t9_cp, t9_interface (com checkpoint).
* `build/iso_teste/Oreimo_D1_PTBR_teste10.iso` — teste9 + "Trocar exibição" + KIFK_0000A @254. **Referência atual — para o Mike testar: abrir esta.**
  Validada: t10_cp (AKYO_0000A 41/41 do checkpoint, AKYO_0010A 60/60, 0 divergências), t10_interface,
  t10_rodapes.
* `build/iso_teste/Oreimo_D1_inspecao_KIFK.iso` — **ISO de inspeção** (`construir.py --inspecao KIFK_0000A`):
  "Initial start" cai direto em KIFK_0000A. insp_KIFK: 132/132 caixas pelo oráculo; ①(coração), ♪, ～, ☆ OK.

## Próximos passos

1. Teste 7 (AKYO+BKIR+CKUR): conferir " (lembrança)", "Dicas" e uma amostra das rotas Kirino/Kuroneko.
2. Roteiro de teste da Conversa a Dois (observação sem apertar / réplica dentro da janela 1400).
3. Tradução: descrições da Lista O.R.E. (envpsp ~2602–2730); revisão rev1→ok; teste8 (todas as rotas) — testes visuais por rota.
4. Fase 4: imagens com texto, vídeos GEB, Barrage.

## Observações

* `/home/mike/Oreimo_Hanabi_Referencia.iso` não existe; referência HanabiWorks = `Hanabi_textos.csv`.
* Espaço em disco: ~54 GB livres em 16/10 (cada ISO 1,4 GB).
* Incidente antigo (corrigido): na 1ª sondagem o PPSSPP regravou a config pessoal (só a lista de
  recentes; revertido). Desde então: XDG redefinido dentro do sandbox + trava de hash.


## Histórico (Backlog) e largura das caixas — investigação de 19/10 (ver FORMATOS §6b)

* Causa do corte de palavras: config do texto do Histórico no envpsp (tokens JP 4010–4022): escala **0.8**
  (4012, maior que a da caixa, 0.75) e largura de quebra **470** (4017), lidas para `seg1+0x17B90` (RAM
  0x08A9CEE8, confirmado por dump de RAM na tela de título). O EN não alterou nada disso.
* Experimentos REPROVADOS (registrados em `build/experimentos/`): 4129 0.8→0.7 (era o rótulo); 4234–4237
  470→560 (era a largura do **rodapé** — no teste o rodapé "◎Ouvir ⊗Voltar" ficou cortado).
* Experimento **APROVADO no Histórico** (`exp_hist075`, ISO `Oreimo_D1_exp_hist075_490_L480.iso`, AKYO_0000A
  caixa 40, 8 páginas): 4012 0.8→0.75 e 4017 470→490 (`traducao/disco1/sistema/envpsp_numeros.tsv`) + texto
  quebrado a **480**: nenhuma palavra cortada ("anime infantil", "garota linda", "o melhor é" inteiros); fonte do
  Histórico do mesmo tamanho da caixa; linhas terminam antes da borda do painel. Partes de entrada na borda
  inferior da área rolável = recorte normal da rolagem, não quebra.
* `quebra.py`: nova penalidade para quebra dentro de aspas curtas ("God | Eater Burst", "Garotas Otaku, |
  Juntem-se!"). teste_quebra 73.916/73.916 OK.
* Pendentes: validar a caixa principal a 480 (teste do prólogo), Histórico em mais cenas, Histórico da ISO EN
  original (comparação), e o problema conhecido do patch EN "o jogo pode travar ao abrir/rolar o Histórico"
  (página GameBrew do patch Rinjinbu) — incluir teste de rolagem longa.
* BKIR_0083T @89: mantido "......Não." com fundamentação (ramo sem réplica, uso de ねえ, gramática, áudio JP
  extraído em `build/audio_conferencia/`). **Conferência manual pedida ao Mike**: ouvir
  `BKIR_0083T_089_kyousuke_nee.wav` (e @52 "なあ" para comparação). Vídeo da rota: link na NT.


## 19/10 (noite) — largura 480, Histórico, gravação @89, imagens e vídeos

### Caixas e Histórico — APROVADO
* `construir.MAX_WIDTH = 480`; teste_quebra 73.916/73.916; auditoria: 50 falas em 2+ caixas (eram 82).
* **t15_prologo** (teste15, jogo novo): AKYO_0000A 61/61, AKYO_0010A 60/60 pelo oráculo, 0 divergências →
  APROVADO; checkpoint novo `AKYO_0010A_fim_t15`. Revisão visual das 30 falas com linhas > 446 (exp480_prologo):
  nenhuma encosta nas estrelas.
* **ISO EN original, Histórico** (`testes/visuais/backlog_EN_original`): o EN tem o MESMO defeito (corta
  "awesom|e?", "Akihabar|a!!"…) — documentado em FORMATOS §6. A nossa correção (0,75/490) não tem.
* Pendente: rolagem longa do Histórico (travamento conhecido do patch EN) e Histórico em mais cenas.

### BKIR_0083T @89 — gravação para o Mike (decisão PENDENTE da conferência dele)
* `testes/gravacao/BKIR_0083T_089_JP/` — ISO JP original, vídeo + áudio contínuos, ramo exato (réplica em @33,
  réplica perdida em @67); LEIA-ME com a ordem dos acontecimentos; @89 em 00:44,5. `ST: duvida` até ele ouvir.
* Achado: depois de @89/@93 o roteiro salta para @146 「そんなこと、本物の桐乃なら言わねえって言ったんだよ！」 —
  o 「って言ったんだよ」 retoma o 「……ねえ」 (= 言わねえ). Reforça "......Não." (registrado na NT).
* Réplica da Conversa a Dois = **□** (não ○). Ferramentas: `iso_gravacao_jp.py`, `gravar_cena.py`, `OREIMO_GRAVAR=1`.

### Imagens com texto (padrão profissional do Mike — CLAUDE.md "Imagens com texto")
* Inventário completo: `ferramentas/imagens.py` → `build/imagens/inventario.tsv` (13.649 GIMs).
* Registro de QA: `traducao/disco1/sistema/imagens_qa.tsv` (19 linhas: recurso, origem, JP, PT, composição,
  técnica, estado). Comparações JP × PT (1× e 2×, fundo escuro e claro): `build/imagens/comparacao/`.
* Refeito do zero em 19/10 com motor de letreiros em camadas (`arte_texto.py`) + OpenCV (`build/venv`) + fontes
  OFL (`ferramentas/fontes/`): cut-ins 「ツーショット開始」 → **peça única** "Início da Conversa a Dois" (o exemplo do
  Mike), estrela preservada; menu do título com tamanho único e "Conexão de dados" proporcional; balões de
  réplica com a silhueta de cada balão JP (eram todos o mesmo molde), gótica Black e contorno medidos no JP;
  carimbos do Kyousuke, avisos, extras, minigame, aviso de ficção.
* Título comparado nos MESMOS estados (menu aberto, item a item) JP × EN × PT: `testes/visuais/titulo_{JP,EN,PT16}`.
  O recorte de cada item foi medido com uma ISO diagnóstica (células coloridas).
* No PPSSPP: corte do cut-in à direita detectado e corrigido (limite x=484 da textura). Estados ainda
  EM REVISÃO até a conferência in-game de cada recurso (minigame e carimbos: falta achar onde aparecem).

### Vídeos GEB (OIP_GEB01/02) — EM EDIÇÃO
* O EN gravou legenda inglesa na imagem. `ferramentas/video_pmf.py`: vídeo JP + legenda PT (videos.tsv; tempos
  medidos na legenda EN) → H.264 Main@2.1 com a MESMA estrutura de GOP do JP; áudio ATRAC3+ JP copiado;
  multiplexação PSMF própria (tabela de navegação 0xBF e mapa EP refeitos). Entra no build (`--sem-videos`).
* Falta: reprodução no PPSSPP (gravação de AKYO_0010A em andamento) e conferir no áudio quem diz as 2 falas
  do GEB02.

### Conferências no PPSSPP (19/10, fim do dia)
* **Menu do título** (teste16): APROVADO — rótulos com tamanho único, "Conexão de dados" proporcional
  (`testes/visuais/ref_titulo16/quadros/0043.0.png`). A referência de reconhecimento do menu da automação
  (`ferramentas/ppsspp/referencias/titulo_pt.png`) tem de ser refeita sempre que a imagem do menu mudar
  (`cenarios/ref_titulo.py`) — uma execução falhou por isso (INCONCLUSIVO da automação, não da ISO).
* **Cut-in "Início da Conversa a Dois"**: APROVADO (inteiro na tela). **Balão "Quem sofre são elas!"**: OK.
  Vídeo PT atualizado: `testes/gravacao/BKIR_0083T_089_PT/BKIR_0083T_089_PT_limpo.mp4`.
* **Vídeo OIP_GEB01 PT**: APROVADO na reprodução (35,7 s até o fim, sem travar; legendas PT com as mesmas
  durações do EN). Atenção: `iso_gravacao_jp.py --base` agora inclui os PMF PT (antes copiava os do EN).
  OIP_GEB02: mesmo pipeline; reprodução ainda não conferida (cena BKIR_0130G).
* ISO de teste atual: **`build/iso_teste/Oreimo_D1_PTBR_teste16.iso`** (imagens PT, vídeos PT, 480/Histórico).

### Próximos passos (ordem)
1. Conferir no PPSSPP: GEB02 (BKIR_0130G), um cut-in "Fim"/"Fuga de emergência", carimbos s2 e minigame (achar
   onde aparecem), extras/fluxograma, aviso CG200A.
2. Histórico: rolagem longa (travamento do patch EN) e mais cenas.
3. Inspeções de rotas/finais/Conversa a Dois (ISOs de inspeção) e regressão completa.
4. Testes manuais do Mike (vozes, música, sincronia, @89).
5. `entrega/Oreimo_Disco1_PTBR.iso` + relatório final. Disco 2 só com autorização.

## 20/10 (madrugada) — respostas do Mike às 3 conferências

* **BKIR_0083T @89**: adotado **"......Ei..."** (decisão provisória do Mike: repreensão/incredulidade). Contradição
  registrada na NT e no GLOSSARIO: no ramo gravado, @93 「聞こえないんですケド？」 → @146 「…って言ったんだよ！」
  retoma algo que ele teria dito (leitura ねえ = 言わねえ). `ST: duvida` (em revisão). Cópia anterior:
  `build/BKIR_0083T_antes_ei.txt`.
* **Legendas dos vídeos revistas contra o áudio JP** (transcrição automática Whisper medium em `build/venv`; a
  conferência auditiva continua com o Mike): GEB01 "Com licença!" → "Ô, peraí!" (ちょっとー), "Por que elas não
  vêm me salvar?" → "N-ninguém vem me salvar?!" (誰も助けてくんねーのかよ — o "elas" era do EN), "Obrigado!" →
  "Valeu!" (サンキュー), "Beleza, vamos ajudar!" → "Beleza! Vou dar uma força!" (助太刀するぜ); GEB02 "Volta logo de
  uma vez!" (早く帰ってこいっつーの) e "Voltei!" (ただいまー — dita quando aparece 「kiririnがリスポーンしました」).
* **Falantes do GEB02**: 1ª fala = Kirino (tique っつーの, voz aguda F0 ≈ 380–440 Hz, jogando sozinha — HUD
  "kiririn"); 2ª = provável Kirino (coincide com o renascimento da personagem dela), mas F0 ≈ 230 Hz ambíguo →
  INCONCLUSIVO até o Mike ouvir.
* **MP4 para o Mike** (`testes/gravacao/videos_GEB/`): `OIP_GEB0{1,2}_PT_legendado_audioJP.mp4` (direto do PMF da
  ISO) e `OIP_GEB0{1,2}_PPSSPP_ingame.mp4` (reprodução real no PPSSPP, com o que vem depois). Ferramentas:
  `video_pmf.py mp4`, `conferir_legendas.py`, `cortar_gravacao.py`.
* **Conferência automática na reprodução real**: 8/8 legendas presentes; áudio JP íntegro (correlação 0,89/1,00);
  defasagem áudio−vídeo +0,045/+0,033 s (o PMF prevê −0,055) — dentro da tolerância; ouvido = Mike.
* ISO de teste atual: **`build/iso_teste/Oreimo_D1_PTBR_teste17.iso`**.
* Em andamento (lote `build/inspecoes.sh`, log `build/inspecoes.log`): finais de cada rota (BKIR_0160E, CKUR_0210E,
  DSAO_0110E, EMAN_0090E, FAYA_0120E, GIFG_0050E, IYAN_0000E, KIFK_0003E), Conversa a Dois de cada rota (sem
  réplica) e estresse do Histórico (`teste_historico_estresse.py`).

## 23/10 — fidelidade visual dos gráficos (pedido do Mike; NENHUM texto alterado)

* **Menu do título**: rotação de cada rótulo medida no JP (eixo principal dos pixels da palavra JP:
  Continuar −2,1°, Novo jogo +2,1°, Instalar +10,9°, Extras −4,6°, Opções +2,1°, Conexão de dados +1,0°) e
  acabamento por estado medido pixel a pixel (normal: preto + contorno branco 2 px + brilho branco suave;
  selecionado: branco no pincel; verde (141,195,86); desativado: cinza 192 + contorno branco + brilho).
  **PPSSPP (teste18)**: 6 itens selecionados um a um — OK (`testes/visuais/titulo_PT18c`). Verde/desativado: só fora do jogo.
* **Cut-ins**: degradê amostrado linha a linha na palavra JP (10 paradas; laranja→vermelho em "Início da Conversa
  a Dois"), contorno branco 3 px e sombra ↘ medidos. **PPSSPP**: "Início…" OK (`testes/visuais/cutin18`).
  "Fim…"/"Fuga…": aprovados fora do jogo.
* **Carimbos s2**: degradê e contorno amostrados do JP, borda amarelo-clara, sem halo; limpeza da borda corrigida.
* **Minigame bd_tmenu**: rotações do JP (+1,2°/+3,9°/−3,0°). bd_pmenu, avisos, extras, fluxograma: medidos — já
  retos/sólidos no JP (sem correção necessária).
* Motor `arte_texto.py`: `rotacao`, degradê com N paradas (repetido por linha).
* **Automação**: a tela "push start button" (personagem piscando) fazia `iniciar_novo_jogo` esgotar o prazo
  (IYAN_0000E e AKYO_0020T INCONCLUSIVOS). Corrigido: reconhecimento pela faixa verde de copyright
  (`barra_titulo`, ≈0,57 no título × 0,0 na abertura); 3/3 inicializações OK em teste.
* Inspeções de finais (teste17): BKIR_0160E 98/103 e KIFK_0003E 135/140 (5 inconclusivas cada = caixas em volta
  dos créditos OIP_ED.pmf — a automação perde a sincronia; texto confere nas capturas), CKUR_0210E 50/50,
  DSAO_0110E 43/43, EMAN_0090E 47/47, FAYA_0120E 61/61, GIFG_0050E 6/6 — 0 divergências. Créditos (OIP_ED.pmf)
  = rolagem original JP de nomes da equipe, mantida (o EN também manteve).
* Pendente: IYAN_0000E e as 6 Conversas a Dois (lote interrompido pela falha de inicialização) e o estresse do Histórico.
* ISO de teste atual: **`build/iso_teste/Oreimo_D1_PTBR_teste18.iso`**.

## 23/10 (cont.) — menu sem sombra e estrela dos cut-ins (pedidos do Mike; nenhum texto alterado)

* **Causa da "sombra escura" no menu**: bug do motor `arte_texto.py` — cada camada era combinada com
  `Image.composite` contra um transparente PRETO, então pixels semitransparentes (brilho, borda suavizada) viravam
  cinza. Corrigido (`_camada`: cor sólida + alfa da máscara) — vale para todas as imagens do motor.
* **Contorno do menu medido no JP** (perfil a partir da borda da letra): branco nítido ~1,5 px (d1 a≈250, d2 a≈140,
  d3 ≈0) — o "brilho" que eu tinha posto não existe no original. PT agora: contorno 1 px sólido + anel externo
  suave (d1 248, d2 142). Rotações e posições mantidas. Estados: normal, selecionado, verde, desativado.
* **Estrela dos cut-ins** (só a estrela; texto, degradê e posição intactos): era um polígono redesenhado (bordas
  duras, ângulo levemente diferente, sem sombra). Agora é RESTAURADA a partir dos próprios pixels do JP: a parte
  coberta pelo letreiro antigo é preenchida com a parte visível girada em 72° em torno do centro ajustado
  (erro médio de alfa 1,3–1,7), em passadas; interior pelo modelo de cor do corpo; borda branca e cantos
  originais; sombra ↘ refeita. `ferramentas/estrela_cutin.py`. Comparação JP × antes × depois (3×):
  `build/imagens/estrela/comparacao_JP_antes_depois_3x.png`.
* ISO: **`build/iso_teste/Oreimo_D1_PTBR_teste19.iso`**. Validação no PPSSPP (menu nos 6 itens + cut-in) na fila,
  depois do lote de Conversas a Dois.
* **Menu no PPSSPP (teste19)**: APROVADO — 6 itens selecionados um a um (`testes/visuais/titulo_PT19`), sem a sombra
  escura, contorno branco nítido, rotações do JP. Verde/desativado: só fora do jogo.

### Histórico — achados do teste de estresse (teste18)
* **Palavra cortada**: "numa escol|a aqui do bairro" (AKYO_0000A, linha de 478 u). Com 490 o jogo ainda re-quebra: ele
  soma ~0,25–0,45 u por caractere à tabela de larguras (medido: 468 u/49 car. coube, 478 u/50 car. não). Largura do
  Histórico (envpsp 4017) **490 → 520** (pior linha PT = 507 pela regra; visualmente nada muda — as linhas PT terminam
  em x≈425, antes da barra de rolagem, x=455). ISO **teste20** (`build/saida20`). Revalidação na fila.
* **Lentidão grave depois de "○ Ouvir" no Histórico**: subir 40 entradas levou 8 s; depois de ○ no topo, descer 120
  levou 13 min e no ciclo seguinte a lista parou de rolar. Pode ser o travamento conhecido do patch EN. Diagnóstico
  (`cenarios/diag_historico.py`, velocidade da emulação antes/depois de cada ação) na fila para as ISOs **JP, EN e PT**
  na mesma sequência — só depois disso se classifica como defeito da tradução ou comportamento do jogo/emulador.

### Conversa a Dois — rotas COM réplica (teste19, `gravar_cena.py --replica-em <todas as janelas 1400>`)
* CKUR_0175T (10 □): até @368 "Os outros não importam!…" → fim da cena; DSAO_0080T (9 □): até @439 "Kyousuke-shi..." →
  fim; EMAN_0056T: até a última fala @223; FAYA_0043T: até @181; GIFG_0038T: réplica em @35 → @57 → 702 para o fim
  (ramo curto do próprio roteiro JP). **APROVADO pelo oráculo** (ramos conforme o OBJ JP).
* Sem réplica (lote anterior): CKUR_0175T e DSAO_0080T caem no **Bad End** ("Que pena... Bad End.") e o jogo volta
  ao início — comportamento do jogo. AKYO_0020T, EMAN_0056T completos.

## 23/10 — "push start button" e textos de navegação (pedido do Mike)
* **sg_start** (tela de título antes do menu, aparece quando há saves): o JP já usa inglês "■push start button" (minúsculas,
  geométrica fina, preta, inclinada 15,9°, sem contorno/sombra). Tradução escolhida: **"■pressione start"** — mesma
  função, cabe sem encolher, mantém o estilo minúsculo (START = nome do botão do PSP, em minúsculas como o "start"
  original). Fonte URW Gothic Demi (geométrica tipo Avant Garde; a Book quebra em tamanho pequeno no Pillow).
* **sg_auto_skip** (aba da caixa de diálogo): "■modo pular / ■modo auto / ■pular e auto". **sg_new**: "NOVO".
* Pendentes de contexto: sg_hint_good/bad ("Good!!/BAD!"), sg_go ("Go"), sg_page ("page").
* Mantidos de propósito: marcas d'água decorativas (Backlog/Save/Option), logotipo, copyright, créditos (OIP_ED).
* ISO **teste21** (`build/saida21`, com Histórico 520). Testes no PPSSPP (com e sem saves) na fila.
* **sg_new "NOVO"** (pedido do Mike: proporção): o "NEW" original é fonte de pixels desenhada à mão (6 px de altura,
  traço 1 px). "NOVO" refeito no mesmo grade — N copiado do original, O e V no mesmo estilo; mesma altura, cor e nitidez
  (antes: 5 px e borrado). Comparação 8×: `testes/visuais/comparacao_23out/NEW_x_NOVO_8x.png`. PPSSPP: falta achar onde
  aparece (exploração dos Extras na fila).
* **Estrela do cut-in no PPSSPP (teste19)**: APROVADO (`testes/visuais/cutin19`) — forma, borda branca e cantos do JP,
  sem serrilhado; texto e degradê inalterados. "Fim…"/"Fuga…": só fora do jogo.
* **IYAN_0000E** (teste19): 469/516 caixas capturadas em sequência, sem lacunas até o bloco 1343; as 47 finais ficaram
  de fora pelo limite de tempo (3000 s) — automação. Folha de contato sem anomalias. Repetição com 6000 s na fila.

## 23/10 — palavras cortadas no Histórico: causa medida (pedido do Mike)
* Causa: o motor do Histórico re-quebra as linhas ao abrir, medindo os glifos mais largos que a nossa tabela (até +4,3%,
  depende das letras — não é um valor fixo por caractere). 490 não bastava. Detalhes e limiares em FORMATOS §6c.
* Correção: largura do Histórico 520 (envpsp 4017), só o Histórico; caixas normais intactas (480).
* Regressão nova: `detectar_quebra_historico.py` (capturas reais × linhas esperadas), validada na varredura.
* Na fila (teste21): Histórico do prólogo inteiro + BKIR_0015A e EMAN_0064T (cenas com as linhas mais longas do disco),
  com o detector. **Só será marcado resolvido depois dessas capturas.**
* "■pressione start": **APROVADO no PPSSPP** (teste21, com saves): aparece, pisca e START abre o menu. Sem saves o jogo
  pede para criar dados (diálogo PT correto) antes do título.

### Lentidão do Histórico — isolamento (23/10)
* JP e EN originais: normais. PT (teste20/21): ao descer o Histórico, a emulação cai para ~0,7% (2,4 Mticks/s) e o jogo fica
  preso no painel — **com ou sem ○** (variantes A/B). Com os **números originais do Histórico (0,8/470)** a mesma sequência é
  normal (variante C). Logo, a causa é a mudança de escala/largura do Histórico, não o ○ nem o texto em si.
* O travamento começa quando a entrada AKYO_0000A @44 ("Não fica bem eu mesmo dizer, mas sou um estudante…", 477 u)
  entra na tela; o rodapé some e × não responde.
* Próximo: variantes D (só escala 0,75) e E (só largura 520) para saber qual valor provoca; depois, escolher a combinação
  que não corta palavra NEM trava, validada com o detector + estresse. Até lá o Histórico fica **REPROVADO** (lentidão).
* **Causa da lentidão isolada**: variante D (só escala 0,75) trava (351 s, 2,4 Mticks/s); variante E (só largura 520, escala
  0,8 original) é normal. → **a escala 0,75 do texto do Histórico provoca a lentidão** (provavelmente glifos renderizados
  num tamanho fracionário fora do cache da fonte no PPSSPP; o original usa 0,8). A largura é inofensiva.
* Com escala 0,8: "escola" já não quebra nem com largura 500, mas as linhas de 480 u terminam em x≈450, sobre a linha da
  barra de rolagem (x≈447) → inaceitável. Testando: F = escala 0,78 + 520; G = escala 0,8 original + 520 + texto começando
  em x=60 (token 4010, era 68).
* Detector: agora só analisa telas do Histórico (backlog_*) e ignora a borda do painel; `teste_backlog.py` confere que o
  painel abriu (cabeçalho verde) — a execução BKIR_0015A anterior capturou telas de diálogo (painel não abriu) e foi descartada.
* **F (escala 0,78 + 520): também trava** → qualquer escala ≠ 0,8 trava. **G (0,8 original + 520 + x inicial 60): normal**,
  passa da @44 (antes travava) e o texto termina em x=440 (barra em 447). **Adotado** (envpsp_numeros.tsv: 4010 68→60,
  4017 470→520). Tabela anterior (0,75/490, reprovada pela lentidão) em `build/experimentos/`.
* ISO **teste22** (build/saida, configuração oficial). Validação do Histórico (velocidade, estresse, detector em 4 cenas) na fila.

### Histórico — validação final (teste22/23)
* **Velocidade** (diag, rolar para baixo): 10 s, emulação normal — APROVADO. **Estresse** (3 ciclos × 100 entradas):
  APROVADO (jogo avança depois). Configuração: escala 0,8 original, largura 520, x inicial 60.
* **Detector** em capturas reais (prólogo, BKIR_0015A, BKIR_0125A — 1.289 linhas): nenhuma fala cortada; 4 suspeitas
  revisadas à mão: 3 falsos alarmes (entrada mais recente ainda digitando na caixa; "com irmãs?」" pela estimativa do 」) e
  **1 real: o título da cena** no cabeçalho do Histórico ("…renegar o hobb|y otaku").
* **Títulos**: 70 dos 299 eram mais largos que a linha do Histórico (até 693 u; o EN tem o mesmo problema, o projeto
  espanhol já quebrava os títulos). `construir.py`: títulos (bloco 700) acima de 460 u recebem quebra natural em 2 linhas
  (`quebra.py`, sem cortar palavra) — 74 títulos. As cópias do envpsp (menu/saves) não mudam. **PPSSPP (teste23,
  BKIR_0109E, o título mais longo)**: cabeçalho "Rota Kirino · Não tem como a minha irmã de agora / se interessar pela
  Comiket" — OK; no início da cena o título não aparece na tela (sem efeito colateral).
* EMAN_0064T: INCONCLUSIVO (o Histórico não abre durante o modo automático da Conversa a Dois — automação).
* **Situação: palavras cortadas no Histórico — RESOLVIDO** (falas e títulos), com a ressalva da Conversa a Dois em modo auto.

### Vídeos GEB01/GEB02 — conferência manual do Mike (24/10)
* Mike assistiu: legendas PT corretas e sincronia adequada nos dois vídeos — **APROVADO** (conferência auditiva feita).
* Dúvida pontual (GEB01, "Ei! Vocês duas!" começando só no 2º "Hey!"): medido — áudio JP tem o 1º chamado isolado em
  11,4–12,3 s e o 2º chamado + "vocês duas" em 16,6–18,8 s; a legenda EN também começa no 2º (16,48 s). **Timing mantido**
  (antecipar exibiria "Vocês duas!" 4 s antes da fala). O 1º chamado fica sem legenda, como no EN; um "Ei!" separado em
  11,4–12,3 s é possível se o Mike quiser (uma linha em videos.tsv).

## 24/10 — Extras: Álbum, Fluxograma, selo NOVO (exploração no PPSSPP)
* **IYAN_0000E** (teste23): **516/516** confirmadas pelo oráculo, 0 divergências — APROVADO.
* **Exploração dos Extras** (`cenarios/explorar_extras.py`, `capturar_fluxograma.py`) achou 3 textos ainda não PT:
  1. **Títulos do Álbum** (87, `omake/omake_cg/data/AlbumList.txt`): estavam em JP (o EN também deixou). O arquivo é lido em
     **cp932** (testado: UTF-8/Latin-1 viram lixo) e o cp932 **não tem letras acentuadas**. Traduzidos do JP em
     `traducao/disco1/sistema/album.tsv` (ortografia correta) e gravados **sem diacríticos** (`ferramentas/album.py`) —
     21 dos 87 perdem acento (ex.: "As irmas da Kuroneko"). PPSSPP: aparecem certos. **DECISÃO DO MIKE pendente**: PT sem
     acento (atual) × manter JP.
  2. **Fluxograma** (`main_resource/.../flowmap/map.dat`): o da ISO EN estava em inglês ("My Little Sister"…). Refeito a partir
     do JP trocando só as 184 strings pelos títulos PT revisados (`ferramentas/fluxograma.py`); estrutura preservada.
     O cabeçalho é 1 linha (não aceita quebra — o ＿ aparece literal) e cortava 29 títulos longos na borda (o EN também
     cortava). Corrigido: envpsp 2993 escala 0,7→0,55 e 2989 x 150→140 (cabem 621 u) + nos 4 títulos ainda maiores o prefixo
     "Rota Kirino ·" vira "Kirino ·" (só no Fluxograma; rota continua nomeada). PPSSPP (teste25): título mais longo inteiro e
     legível; navegação normal (as telas vazias entre nós também ocorrem no JP/EN — transição).
  3. **Painel "Informações" do Fluxograma**: a cópia usada nos Extras é `image_title/fl_info.gim.gz` (ainda mostrava
     "Information" do EN). O mesmo painel tem 4 cópias idênticas — todas recebem a versão PT. PPSSPP: "Informações" OK.
  4. **Selo "NEW" do Álbum** (`al_new.gim.gz`): "NOVO" com a mesma altura do original (11 px), degradê do selo preservado
     (inpaint). Comparação 5×: `testes/visuais/comparacao_23out/album_NEW_x_NOVO_5x.png`. PPSSPP: OK.
* ISO de teste atual: **`build/iso_teste/Oreimo_D1_PTBR_teste25.iso`**.

## 24/10 — Álbum com acentos (decisão do Mike: investigar antes de aceitar o limite) e ajuste fino dos Extras
* **Causa/solução**: o jogo converte cp932 com o mbtowc do newlib ("C-SJIS") e uma **tabela própria código→Unicode no EBOOT**
  (offset 0x23B870). Os códigos de 1 byte 0xA1–0xDF (katakana de meia largura) não são usados por nenhum texto cp932 do
  jogo (scripts e envpsp são UTF-16; o único cp932 com texto é o AlbumList.txt). `ferramentas/eboot_pt.py` remapeia 26
  deles para áàâãéêíóôõúüç/ÁÀÂÃÉÊÍÓÔÕÚÜÇ (glifos que a fonte já tem); `album.py` grava as letras acentuadas nesses bytes.
* **EBOOT**: a ISO passa a levar o EBOOT da ISO EN **decifrado** (PRX, `build/eboot/EBOOT_en_dec.elf`, dump do próprio PPSSPP)
  com essa tabela alterada (52 bytes). PPSSPP carrega PRX decifrado normalmente (boot OK, teste26/27). Validado: título de
  teste "Ação Éé Íí Óó Úú çãõ âêô àü" / "ÁÀÂÃ ÊÔÕ ÇÜ" aparece correto no Álbum. Os 87 títulos saem com acentuação correta.
  Regressão completa com o EBOOT novo (prólogo, Histórico) em andamento. Obs.: em PSP real com CFW um EBOOT decifrado também
  costuma rodar, mas o alvo do projeto é o PPSSPP.
* **Rótulos dos Extras** (pedido do Mike — peso): eram condensada Extra Bold (953 px de tinta, 11 linhas). Agora M PLUS Rounded
  **Medium 8 px**, base na linha 40 (maiúsculas 34–39 como o EN, acentos acima), centrados, cor (129,81,29): 446 px de tinta
  (JP 408, EN 574). Textos inalterados (ÁLBUM, MÚSICAS, CENAS, FLUXOGRAMA, LISTA O.R.E.).
* **"Informações"** (alinhamento): na faixa entre as linhas pontilhadas (y 3–22), alinhado à esquerda em x=10 como o JP,
  maiúsculas y 7–16 (base 17), arredondada Black 14 com espaçamento 0,9 px: 488 px de tinta (JP 450), x 11–107 (JP 10–113).
* **Validação teste27 (EBOOT PT + Extras)**: Extras e Fluxograma no PPSSPP — rótulos finos e centrados, "Informações" na
  faixa — APROVADO; **regressão com o EBOOT novo**: prólogo AKYO_0000A 61/61 e AKYO_0010A 60/60 pelo oráculo, 0 divergências;
  estresse do Histórico APROVADO. ISO de teste atual: **`build/iso_teste/Oreimo_D1_PTBR_teste27.iso`**.

### Pendências para a ISO final (24/10)
* Imagens ainda não vistas no jogo (só aprovadas fora): cut-ins "Fim da Conversa a Dois"/"Fuga de emergência!?", carimbos
  s2_t00x, menus/missões do minigame (não localizei onde aparecem — investigar), estados verde/desativado do menu do título.
* Inglês decorativo de contexto a decidir: sg_hint_good/bad ("Good!!/BAD!" — dicas da Conversa a Dois), sg_go ("Go"),
  sg_page ("page").
* Testes manuais do Mike: vozes, música, sincronia (o resto validado por automação).

## 23/10 (noite) — gráficos ainda não vistos no jogo + inglês/japonês dos ícones (pedido do Mike; nenhum texto aprovado alterado)
* **Cut-ins no PPSSPP**: "Fuga de emergência!?" (CUT_PCUT05, AKYO_0039A) e "Fim da Conversa a Dois" (CUT_PCUT04, fim da
  AKYO_0043T) — APROVADOS (estrela restaurada, degradê). Obs.: a ISO de inspeção simples (`construir.py --inspecao`) trava em
  cenas T (falta a pasta da cena: balões/cut-ins); para T usar `iso_gravacao_jp.py CENA <iso> --base build/saida`.
* **Contexto de cada inglês do JP** (varredura das ~15 mil capturas + sondagens novas `cenarios/sondar_botoes.py`):
  - **Go** = cursor do menu Sistema (START) → **"Ir"**; **page** = balão de página (uso não visto) → **"página"**;
  - **Good!!/BAD!** = dicas da Conversa a Dois (opção ツーショットヒント; não aparece nas Opções de uma partida nova — liberada
    depois) → **"Boa!!"/"Ruim!"** (conferência no jogo: manual);
  - **os_icon** (canto da tela com a palavra-chave O.R.E. disponível — visto na Fuga de emergência): 「SELECT」 é o
    **direcional** animado (← → acendendo), não o botão físico (o botão SELECT liga o pulo) → **"ESCOLHA"**; ←/→ abre a
    escolha ("Fuga de emergência" + 「SET?」 com □) → **"USAR?"**; □ aplica (「SET!!」) → **"USADA!!"** ("usar" = termo do jogo
    para as O.R.E.). PPSSPP (teste28): ESCOLHA/USAR? OK; o quadro grande "USADA!!" saía cortado (o jogo recorta em 39 px) →
    refeito dentro da placa original (revalidar);
  - **WARNING!** = ícone O.R.E. da Fuga de emergência (ORN99) → **"CUIDADO!"** — APROVADO no PPSSPP.
* **Ícones O.R.E. com japonês** (`ferramentas/ornamentos.py`; FORMATOS §8): cada palavra-chave tem a mesma arte em 3 imagens
  (Lista O.R.E. 128×128, "Get!" 128×128, canto 64×48) — traduz-se a de 128 e derivam-se as outras (redução; camada "Get!"
  estimada por mínimos quadrados nos 64 pares, "Get!" intacto). Traduzidos: 兄だろ？ → "É o irmão, não?" (pincel Knewave,
  OFL), 勝率UP! → "VITÓRIA UP!", ゲーム大会 → "TORNEIO" (logotipo シスカリプス mantido), NEW → "NOVO" (3D), carimbo 本物 →
  "ORIGINAL", 京都 → "Kyoto", plaquinhas 俺／妹・黒猫 → "Eu"/"Irmã · Kuroneko". Fundos sob o texto: arte limpa da mesma Kirino
  no ícone vizinho (ORN28↔ORN29) em vez de inpaint. Mantidos (decisão): logotipos/marcas, título da obra manuscrito, escrita
  de ema/amuletos, orz, (@ω@)b, "Get!".
* **Correção de pipeline**: cópias `image_title/*.gim.gz` de sg_go, sg_page e **sg_new** (este já devia ter saído "NOVO")
  não eram trocadas (nome com .gz) → aliases; nomes repetidos com imagens diferentes (image_main/ORNk ≠ image_ornament/ORNk)
  → PNG `pasta@NOME` troca só aquela pasta (imagens_pt.py). ISO **teste28** (305 imagens, 745 entradas).

## 23/10 (madrugada) — correções finais de fidelidade visual e contextual (pedidos do Mike, 4 rodadas)
Regra seguida: problema só visual → texto PT preservado; tradução questionada → conferida no JP/contexto antes.
* **Revisões semânticas (JP como referência)**:
  - 「兄だろ？」: fala do pai ao Kyousuke (BKIR_0045A @43 「おまえは桐乃の兄だろ？」, cobrança/lembrete; 兄 = irmão MAIS
    VELHO; palavra-chave no diálogo 【Irmão mais velho da Kirino, não é?】) → ícone "Irmão / mais / velho, / não é" + "?"
    grande (antes "É o irmão, não?" — perdia o "mais velho").
  - 「妹・黒猫」: o Akagi diz que a Kuroneko é 「妹みたいなモン」 para o Kyousuke (CKUR_0102A @91) → "Irmã" correto.
  - 「本物」 (carimbo; palavra-chave 本物の桐乃 = "A verdadeira Kirino"): = genuíno/o verdadeiro → "ORIGINAL" mantido
    (palavra de carimbo de autenticidade; "VERDADEIRA" não cabe legível no disco).
  - SET?/SET!!: ← → escolhe, □ aplica a palavra-chave (visto no PPSSPP); Dengeki: registros (レコード) que se セット;
    o jogo chama de 使用 → "USAR?" e **"USOU!!"** (o "USADO!!" preferido pelo Mike só cabe com ~80% da altura do JP e
    fica ilegível no quadro pequeno; "USOU!!" é curto, natural, neutro em gênero e cabe na altura cheia).
  - "page" = página das dicas da Lista O.R.E. (L/R) → "página". "Good!!/BAD!" = dica da Conversa a Dois (opção liberada
    após uma rota) se replicar ali é bom/ruim → "Boa!!/Ruim!". "Get!" → mantido (interjeição de recompensa já em inglês
    no JP; nome da palavra-chave traduzido na Lista; alternativas com o dobro de letras perderiam o impacto) — ver QA.
* **Correções gráficas** (todas medidas no JP; comparações em testes/visuais/comparacao_23out_final/):
  - TORNEIO: pincel Kaushan Script com traço chanfrado + contorno branco/borda escura; mesmas dimensões de 「ゲーム大会」
    (91×18 px, mesmo centro/base). VITÓRIA: gótica ultracondensada (Six Caps, engrossada) na altura de 「勝率」 e encostada
    no "UP" (x 7–68, base 47). CUIDADO!: 1 linha livre até o triângulo, como o JP.
  - NOVO (3D): extrusão escura e longa como o NEW (faixas (236,222,25)→(40,37,6)), sem halo; fundo da Kirino de 3 cópias
    limpas da mesma arte (ORN28/ORN23, paleta corrigida) + raios do fundo refeitos pela reta radial (centro 64,64).
  - Carimbo ORIGINAL: causa dos borrões/blocos achada e corrigida na origem — (1) a regra de tinta pegava o CABELO
    laranja (b−g < 8) e o "reconstruía"; (2) inpaint; (3) paletas diferentes entre os ícones-fonte; (4) fundo da foto é
    branco TRANSLÚCIDO (α 223–229) e era refeito opaco; (5) a faixa 18,5–19,5 px tinha pontas de traço não limpas (aro
    medido: raio 19,5–22,5). Agora: só os pixels de tinta trocados; cabelo/blusa/borda da manga vindos das cópias limpas,
    fundo translúcido por plano, borda da manga pela curva dos trechos visíveis, tinta translúcida com textura.
  - 「兄だろ？」: silhueta vermelha só é tocada junto ao texto (antes todos os vermelhos eram "alisados").
  - Plaquinhas da amidakuji: linhas horizontais curtas empilhadas ("Irmã / · / Kuro- / neko"), centradas no eixo da
    plaquinha e inclinadas com ela em "/" (a plaquinha é inclinada ~14°); nada de texto girado 90°.
  - Kyoto: gótica Bold com contorno branco fino (1,2 px) como 「京都」.
  - os_icon: "USOU!!" em gótica condensada pesada (Big Shoulders Bold), borda no vermelho do estouro, altura cheia.
  - página: centrada no CÍRCULO (x 26,9), M PLUS Rounded Black, sem franja; Boa!!/Ruim!: letras finas cheias (sem
    vazado/contorno). Causa comum da "borda" em página/aviso: o helper `letreiro` gravava cor pré-multiplicada como cor
    pura (franja escura) — corrigido na origem.
  - Aviso de ficção: gótica ARREDONDADA ExtraBold (como o JP), passo 42 px, linhas centradas em x 239, verde (139,213,38),
    sem contorno/halo.
  - modo auto: a borda branca superior das abas (linhas 0/18/36) era apagada pela máscara do texto → idêntica ao JP.
  - Estrelas dos cut-ins: borda branca refeita pela silhueta na área restaurada (perfil do JP: ≤ 2 px branco, 2–3 px
    transição) — ponto ciano no vértice e borda falhada do PCUT04 corrigidos; texto/degradê intocados.
  - NOVO (Lista O.R.E.): JP deixa ~5 px entre NEW e "No."; o NOVO encostava → letras de 4 px na mesma grade (x 0–18).
* **Auditoria geral** (mapa de pixels alterados × JP de todas as 57 imagens): só áreas de texto/reconstrução intencional
  mudam; 305 texturas com o mesmo tamanho do JP. Regressões: verificar 0 problemas, quebra 73.916/73.916, roundtrip
  35/35, integridade da ISO 13/13 (teste30).

## 23/10 — rodadas finais de ajuste fino (pedidos do Mike; respostas objetivas)
* **Aviso de ficção (texto verde)**: CORRIGIDO — gótica arredondada **ExtraBold** (peso por fonte, como o 丸ゴシック do JP),
  verde (139,213,38) idêntico, linhas centradas em x 239 com o passo do JP (42 px), **sem contorno/halo**. A aparência de
  "borda" vinha de um bug do helper `letreiro` (cor pré-multiplicada gravada como cor pura → franja escura); corrigido na
  origem, o que também limpou "página", "VITÓRIA", "USOU!!", "Kyoto" e as plaquinhas.
* **"NOVO" encostando no "No." (Lista O.R.E.)**: o problema **foi corrigido** (letras de 4 px, x 0–18; vão igual ao do
  NEW) e **conferido no PPSSPP** (teste31, testes/visuais/v31_AKYO_0030A/01_ltrigger_2). "página 1" centrado no balão
  e ícone TORNEIO na tela de dicas: conferidos no mesmo teste.
* **妹・黒猫**: sorteio de escadinha (amidakuji) cujas pontas são rotuladas 「俺」 (o Kyousuke = "eu") e 「妹・黒猫」
  ("irmã · Kuroneko": o papel e o nome dela). Na cena (CKUR_0102A @91) o Akagi diz que a Kuroneko é 「妹みたいなモン」
  ("tipo uma irmã") para o Kyousuke — a palavra-chave PT é "Tipo uma irmã". 妹 = irmã mais nova; no ícone, "Irmã" (o
  "mais nova" fica implícito, como no próprio 妹 e na palavra-chave) é a adaptação correta. **Balão**: tentei alargar a
  plaquinha (só há espaço à direita) para "Kuroneko" caber numa linha — as letras ficariam com ~5 px (ilegíveis) e
  raspariam a borda inclinada → mantido "Kuro- / neko" (divisão na fronteira 黒|猫), com folga até a borda, mesma fonte em
  tudo, separador redondo grande e todas as linhas inclinadas em "/" com a plaquinha (inclusive o "Eu").
* **GOOD!!/BAD!**: "BOA!!"/"RUIM!" mantidos (dica de timing da réplica: bom/ruim), em **maiúsculas**, marcador irregular
  lúdico (Permanent Marker) como o letreiro JP, mesma área, posição e inclinação, sem contorno.
* **CUIDADO!**: mesmo comprimento do WARNING! (letras x 4–44 × 6 px; JP 3–44). **TORNEIO**: pincel com traço engrossado,
  contorno branco por letra + borda escura, x 20–110 (= JP). **VITÓRIA**: altura e base de 「勝率」, encostada no UP.
* **NOVO (ícone)**: base escura como a do NEW; restos pretos sob O/V eliminados (a máscara não pegava a ponta oliva da
  extrusão); borrão sob a axila eliminado (a máscara pegava a pele bege e a arte era "reconstruída"); manga/braço agora
  originais. **ORIGINAL**: ombro refeito pelo contorno real (vertical até y≈88, depois a dobra), rebarbas por dentro do
  aro e pontos rosados na divisa do cabelo eliminados; aro e fundo translúcido intactos.
* **Validação no jogo**: ícones de palavras-chave obtidas só por escolhas de rota (兄だろ？, VITÓRIA, NOVO, ORIGINAL,
  Kyoto, plaquinhas) não aparecem nas inspeções automáticas (lista vazia) → aprovados **fora do jogo**; o mesmo método
  (128 → 64×48) está aprovado **no jogo** com TORNEIO e CUIDADO! *(correção 25/10: o cut-in "Get!" do CUT_ORN01 NÃO
  chegou a ser capturado no jogo — as inspeções mostram a palavra-chave no texto, sem o cut-in; ver a seção de 25/10)*. Detalhes por recurso em imagens_qa.tsv.

## 23/10 (fim da noite) — ajustes pontuais finais dos gráficos + ISO de entrega (pedidos do Mike; nenhum texto alterado)
Comparações JP×PT 1:1 e ampliadas: `testes/visuais/comparacao_rodada_final/` (geradas por `ferramentas/comparar_imagens.py`).
* **NOVO (ORN29)** e **ORIGINAL (ORN28)**: **APROVADOS PELO MIKE** (23/10) — não mexer. Histórico desta rodada: extrusão em
  leque até a borda de baixo, começando em diagonal no canto do N (manga visível sob a perna), cobertura só pela face sólida
  (sem pixels escapando), máscara do letreiro só em pixels opacos e raios só com α < 120 (mancha branca acima do último O);
  no carimbo, contorno do ombro pelas âncoras do próprio ORN28 (uma âncora espúria cortava o ombro) e borda interna do aro
  redesenhada lisa onde a limpeza a comia (o círculo amarelo). Validação: só fora do jogo (palavras-chave de rota).
* **Estrela "Fim da Conversa a Dois" (CUT_PCUT04)**: traçado da edição do Mike — diagonal até a quina e, depois dela,
  −0,25 px/linha até o contorno do texto; a fileira de ciano escuro (sombra do letreiro JP caída sobre a estrela) saiu.
  **VALIDADA NO PPSSPP** (teste35, `testes/visuais/v35_fim/q/00066.9_b00139.png`; folha `estrela_PPSSPP_teste35.png`):
  borda a ±0,5–1 px do traçado do Mike nas linhas 114–125. (O quadro 67,3 s pega o cut-in já saindo, 4 px à esquerda.)
* **Balão da Kuroneko (ORN37/ORN36/CUT_ORN37)** — **Frame_2 do Figma** do Mike (24/10, 2ª versão): plaquinha esquerda = a
  **original do JP** com o 俺 apagado e "Eu"; plaquinha direita = cápsula do Figma (pontas em meio-círculo, 15°) **atrás da
  cabeça** — base = ícone JP sem as plaquinhas, arte JP por cima (cor de 100 % dos pixels de arte = JP; a borda suave do
  cabelo sobre o balão fica opaca na cor do JP, sem halo claro). O texto vai **junto com o balão**: o Frame_2 moveu o balão
  inteiro (+0,6/−0,64 px) e as palavras mantêm as posições relativas — nada de recentrar palavra por palavra (pedido do
  Mike). "Irmã" / • / "Kuro" / "neko", mesmo corpo (maiúscula 5,8 px), **Barlow Condensed ExtraBold** (a mais próxima das
  proporções do mockup), giradas 15°. Folha: `kuroneko_figma_x_pt.png` (JP | Frame_2 rasterizado e reduzido a 128 | PT).
  **Semântica**: 「妹・黒猫」 = papel 妹 (*imōto*) + nome 黒猫; CKUR_0102A @88–91 (【妹みたいなモン】 → "Tipo uma irmã") →
  **"Irmã · Kuroneko"**. Validação: só fora do jogo (palavra-chave de rota).
* **ORN22/ORN21/CUT_ORN22 "Irmão mais velho, não é?"** — 3ª referência do Mike (24/10, hierarquia): **"Irmão" maior**
  (Knewave corpo 22,3; x 3–60, base 27, a 3 px da cabeça — não invade); **"mais", "velho," e "não é" no mesmo corpo**
  (17,2), cada uma com a margem esquerda e a linha de base da referência; folga ≥ 2 px até a silhueta (a linha só desloca,
  o corpo não muda; folgas finais 15 / 8 / 7 px). O **"?" é o 「？」 do próprio JP na posição original** (como na referência).
  Fonte: **Knewave** (a mesma da referência). **Semântica (reconfirmada)**: BKIR_0045A @41–43 「おまえは桐乃の【兄だろ？】」
  (cobrança; 兄 = irmão mais velho) → mantido. Folha: `orn22_jp_ref_pt.png` (JP | referência | PT). Validação: só fora do jogo.
* **KYOTO (ORN19/ORN18/CUT_ORN19)** — **vertical, em pé** (aprovada pelo Mike como direção): K / Y / O / T / O empilhadas
  (centro x 94,6) com a pilha na **mesma altura da tinta do 「京都」** (y 80–118, 39 px): a referência dele foi escalada por
  inteiro (maiúscula 7,2 → 6,5 px; passo 9 → 8,1 px), sem mudar o estilo. Fonte: **mincho Noto Serif CJK Bold** (o 「京都」
  JP é mincho de traço de pincel), traço engrossado ~0,5 px para o peso do JP, contorno branco de 1 px. Folha:
  `kyoto_vertical.png` (JP | referência | PT, com guias no topo e na base do kanji). Validação: só fora do jogo.
* **Estrela "Fim da Conversa a Dois" — verificação (24/10)**: o código da estrela não mudou desde o teste35 (validado no
  PPSSPP) → a ISO de entrega tem exatamente a estrela conferida: borda branca contínua, diagonal até a quina e, depois dela,
  mais íngreme até o texto, a ±0,5–1 px do traçado da edição do Mike; sem a fileira escura (`estrela_PPSSPP_teste35.png`).
* **RUIM!**: maior corpo ≤ o do BOA!! que cabe com ≥ 1 px de folga na pincelada (corpo 15, 44×16 px; BOA!! intocado, 42×15).
  **TORNEIO**: contorno branco 1,5 px reais (escolha do Mike) — **APROVADO NO PPSSPP** (teste34, v34_AKYO_0030A/02_circle_2).
  **Aviso de ficção**: M PLUS Rounded **Black** (traço ~4 px como o JP), sem contorno — **APROVADO NO PPSSPP** (teste34,
  v34_ficcao/q/00270.0).
* Regressões (teste35/entrega): verificar 0 problemas; quebra 73916/73916; roundtrip 35/35; integridade da ISO 13/13.
* **ISO de entrega gerada**: `entrega/Oreimo_Disco1_PTBR.iso` (1.405.437.952 bytes, md5 be1792763e3a47249037ce0daa7f2c41, versão de 26/10: ícones de palavra-chave JP exceto CUIDADO!, 64 "Pegou!", EBOOT com a tabela de acentos corrigida, "USOU!!" = 4ª edição do Mike, balão "É um mal-entendido"),
  integridade 13/13; verificar 0 problemas; quebra 73916/73916; roundtrip 35/35. Testes de fumaça no PPSSPP (boot, vídeo,
  título, AKYO_0000A com novo jogo): 61/61 caixas confirmadas, 0 divergências — também na versão final de 25/10 (`testes/visuais/entrega_fumaca15`, ISO final de 25/10 noite; fumaca8 = folha de contato revisada).
* **Pendências para o Mike decidir/conferir** (não bloqueiam o teste da ISO): (1) **créditos finais (OIP_ED.pmf)** mantidos em JP
  desde 23/10 (como o EN) — os nomes ficam, mas os cabeçalhos (スペシャルサンクス etc.) são traduzíveis em vídeo; (2) vozes,
  música e sincronia (manual); (3) @89 provisório "Ei..."; (4) dicas BOA!!/RUIM! (exigem liberar a opção); (5) ícones de
  palavras-chave obtidas por escolhas de rota (aprovados fora do jogo).


## 25/10 — rodada final de ícones (pedidos do Mike; referências dele) + "Get!" em português
Folha obrigatória: **`testes/visuais/comparacao_rodada_final/folha_rodada_25out.svg`** (todos os ícones alterados, JP × PT,
1:1 e ampliado com vizinho mais próximo; PNG de apoio ao lado), gerada por `ferramentas/folha_svg.py`.
* **"USOU!!" pequeno (os_icon)** — problema: fino demais (93 px brancos × 134 do "SET!!"). Corrigido: engrossado (0,5 px,
  espaçamento 1,1, 29 px de largura) e aplicada a **edição pixel a pixel do Mike** (texto 1 px à direita, 2º "!" colado ao 1º,
  linha vermelha entre haste e ponto dos "!!", 2 px vermelhos no "S"), guardada em `traducao/disco1/sistema/ref_mike/` e
  reproduzida exatamente (diferença ≤ 11 níveis, arredondamento); centralização conferida (margens 0,9/0,9 px no estouro).
  Visual + semântico (ver abaixo). Imagem: aprovado (folha, seção 1). **Validado no PPSSPP** (bateria37, Fuga AKYO_0039A,
  ← → ← □: quadro `testes/visuais/v37_fuga/04_square_0_b00025.png` — o estouro pequeno aparece em (54,31) e bate com o
  recurso pixel a pixel, diferença média 3 níveis nos pixels opacos; o quadro grande aparece em seguida, `usou_PPSSPP_v37.png`).
  **Retoque do "S" (pedido do Mike, depois da v37)** — problema: no quadro pequeno o "S" lia como um "8" com cortes: os
  miolos saíam quase brancos (G 190–210, contra ~150 nos miolos do U/O) e a espinha era um bloco de 2 linhas na largura
  toda. Corrigido SÓ o "S" (x 13–16, linhas 178–183, 24 pixels): miolos de 1 px em vermelho-rosado abertos para fora
  (o de cima à direita, o de baixo à esquerda) e espinha diagonal, como no "S" do SET!! JP. Mantidos: a linha de cima e
  a de baixo do S, os 2 pixels vermelhos da edição do Mike, todas as outras letras, os "!!" e o centramento (nenhum
  pixel fora do S mudou). Espessura: soma de branco do S 8563 → 8057 (−6%, só pelos miolos abertos). Só visual.
  **Validado no PPSSPP** (bateria38, v38_fuga/04_square_0 e _2: igual ao recurso, diferença média 3 níveis; entre as
  capturas v37 e v38 só mudam pixels dentro do S, x 13–16 × y 178–183; `usou_S_PPSSPP_v37_v38.png`). → SUBSTITUÍDO pela 2ª edição:
  **2ª edição do Mike (S + centralização)** — referência feita por ele sobre a captura do jogo 10× (guardada em
  `traducao/disco1/sistema/ref_mike/usou_pequeno_mike2_x10_jogo54_31.png`); a entrada e a saída do traço do S ainda
  pareciam estranhas. Medido na edição: S com ~4,9 px (antes 4), e o "U" + a borda esquerda da placa ~0,6 px à esquerda;
  do "O" em diante idêntico. Em 1:1: linhas 175–186, colunas x ≤ 11 deslocadas 1 px à esquerda (borda da placa em x 5,
  "U" em x 6–10) e S em x 12–16 no desenho dele encaixado na grade (hastes de 2 px como as do "U", miolos vermelhos de
  2 px, pontas onde ele pôs). A média de área exata da edição deixava os miolos rosados (os traços dele ficam entre
  pixels) → descartada. Texto centralizado na placa: margens 1/1 (placa x 5–35, texto x 6–34). "O", "U" final, "!!",
  estouro e quadro grande intactos. **Validado no PPSSPP** (bateria39, v39_fuga/04_square_0 e _2 = recurso, diferença
  média 3 níveis; v38 × v39 só difere em x 5–16 × y 175–186, a mesma região editada por ele;
  `usou_mike2_PPSSPP_v38_v39.png`). → SUBSTITUÍDO pela 3ª edição:
  **3ª edição do Mike = VERSÃO FINAL, copiada exatamente** (pedido dele: "não reinterpretar", "não fazer aproximação").
  Ele desborrou e ajustou letra por letra sobre a captura 10× da v39 (grade exata de 10 px; quadro em (54,31) = ícone
  (2,167)). Reduzida a 1:1 pela cor majoritária de cada bloco (um único bloco misto, (20,184): 90% branco + um traço
  vermelho de 1 px da edição → branco); guardada em `ref_mike/usou_pequeno_mike3_{x10,1x1}_jogo54_31.png` e aplicada em
  todos os 339 pixels opacos da placa (recurso = edição, diferença 0). Mantidos da 2ª edição: o deslocamento de 1 px
  (borda da placa em x 5), que a 3ª edição já trazia. A paleta P8 do formato muda no máximo 3 níveis (média 0,9).
  **Validado no PPSSPP** (bateria40, v40_fuga/04_square_0 e _2): a captura do jogo × a imagem do Mike, recorte inteiro
  40×25: diferença máx. 3 níveis, média 0,26, nenhum pixel acima de 8 → coincide com a edição
  (`usou_mike3_PPSSPP_v39_v40.png`). → SUBSTITUÍDO pela 4ª edição:
  **4ª edição do Mike = VERSÃO FINAL (pequeno E grande), copiada pixel a pixel.** Ele retocou os dois quadros sobre a
  captura da folha SVG no navegador (`ref_mike/usou_mike4_folha_captura.png`; escala ~0,64: 5,12 px/pixel no pequeno e
  3,97 no grande). Grade ajustada contra o recurso (fora das áreas editadas a captura bate 100 %) e reduzida a 1:1 pelo
  centro dos blocos (`ref_mike/usou_mike4_{pequeno,grande}_1x1_*`). Mudanças dele: pequeno = borda direita da placa (x 35)
  cheia e cantos x 5 / x 34–35 preenchidos (letras iguais à 3ª edição); grande = borda esquerda 1 px à direita (haste do
  "U" com 2 px), "!!" 1 linha mais altos, borda direita (x 38) cheia, 2 px do topo. Aplicadas só as diferenças (> 2 níveis),
  cada pixel com o menor alfa que reproduz a cor dele sobre o cinza da folha; a coluna x 0 da captura do grande é a beira do
  painel (cinza 70) → transparente. **Paleta**: a textura é P8; os dois quadros sozinhos já têm 370 cores → o os_icon agora é
  reduzido a 256 cores com libimagequant (sem pontilhado, determinístico) em vez do Fast Octree do encoder: desvio ≤ 13
  níveis, média < 1 (o octree dava até 22) — só no os_icon. **Validado no PPSSPP** (bateria41, v41_fuga): quadros pequeno
  (04_square_0/2, 05_circle_1) e grande (04_square_1, 05_circle_0/2) idênticos ao recurso final nos pixels opacos
  (diferença 0); folha seção 1 (JP | edição | final) e seção 5 (jogo).
* **ORIGINAL (ORN28/ORN27/CUT_ORN28)** — problema: a dobra/sombra dentro da manga tinha saído com a tinta do carimbo (o lilás
  dela tem a assinatura do "rosa de tinta"). Corrigido: redesenhada pelo polígono do Mike (`Group_14.svg`) na cor do próprio
  JP (#A4839A, presente sob a tinta do 「物」), só sobre o rosa da blusa. Só visual. Imagem: aprovado
  (`original_sombra_manga.png`). Jogo: não alcançável (palavra-chave de rota).
* **Estrela "Fim/Início da Conversa a Dois" (CUT_PCUT04/03)** — problema: na dobra da direita a borda saía ondulada e,
  depois da quina, seguia para a esquerda. Corrigido (recorte do Mike): aresta de cima em reta até a quina e, depois dela,
  para a DIREITA (+0,41 px/linha) até o contorno do texto — o "<" da geometria da estrela. Só visual. **Validado no PPSSPP**
  (v36_fim, quadro 00066.8: x 155→149 nas linhas 110–121, quina em y≈122, depois 149→151; `estrela_PPSSPP_v36.png`).
* **"Get!" → "Pegou!" (CUT_ORN01–64, os 64 cut-ins)** — o "Get!" JP muda de posição e largura conforme a arte (ex.: ORN47
  condensado) → caixa medida por ícone; "Pegou!" com a MESMA altura total do "Get!" (verde de 43 px), condensado na horizontal
  até caber (como o JP faz), M PLUS Rounded Black, verde (92,217,2) semitransparente α 0,97 → 0,61 (a arte aparece por baixo,
  como no JP), contorno branco 2 px, sombra preta deslocada só fora da letra (antes ficava sob o miolo e escurecia o verde).
  Visual + semântico. Imagem: aprovado (folha, seção 4, os 64). Jogo: **não conferido** — o cut-in não aparece nas inspeções
  automáticas (AKYO_0030A @60 mostra 【Torneio de Siscaly】 no texto, sem cut-in); fica para a conferência manual.
* **Revisão contextual "Pegou!" × "Peguei!" e "USOU!!" × "Usei!!" (pedido do Mike)** — quem age nos dois é o protagonista,
  o Kyousuke (o O.R.E. é o registro de memória dele: 俺; a Lista é escrita na 1ª pessoa dele). Funções diferentes: "Get!" =
  OBTENÇÃO (a palavra entra na Lista); "SET!!" = AÇÃO concluída (a palavra foi aplicada na conversa com □), logo após a
  pergunta "SET?" do sistema ao jogador. Os dois são indicadores da mesma interface, que fala com o jogador → mesma voz:
  "USAR?" → **"USOU!!"** e **"Pegou!"** (coloquial como ゲット！). "Peguei!"/"Usei!!" poriam a interface na voz do Kyousuke e
  responderiam a "USAR?" na boca dele; "Obtido!" seria formal/técnico demais; "USADO!!" não cabe legível no quadro pequeno.

## 25/10 (tarde) — "USOU!!" 4ª edição, pasta de comparação, @89, GOOD!!/BAD!, bolinha das Opções
* **"USOU!!"**: 4ª edição do Mike aplicada (ver a seção do os_icon acima); ISO de entrega md5 7a0041b117b2de93c422630dd25f98e4;
  regressões: integridade 13/13, verificar 0, quebra 73916/73916, roundtrip 35/35; v41_fuga = recurso (diferença 0).
* **Pasta `testes/visuais/comparacao_rodada_final/`**: ficou só o que está em vigor e pede revisão (LEIA-ME.txt lista cada
  arquivo); 31 arquivos superados movidos para `antigos/` (nada apagado). Novos: vitoria_ORN08_jp_pt.png,
  boa_sg_hint_good_jp_pt.png, ruim_sg_hint_bad_jp_pt.png (gerados do pipeline atual).
* **BKIR_0083T @89 (reavaliação pedida pelo Mike)**: JP 「……ねえ」; sequência no ramo sem réplica (o único em que @89 existe): @68 Kirino
  「…あんな連中があたしの友達なんて勘弁して」 → janela de réplica perdida → @89 「……ねえ」 → @93 Kirino 「は？　聞こえないんですケド？」 → @146 Kyousuke 「そんなこと、本物の桐乃なら
  言わねえって言ったんだよ！」. O 「って言ったんだよ」 ("EU DISSE que…") retoma o que ele resmungou em @89 = o fim de
  言わねえ ("não diria"); o Kyousuke nunca usa ねえ como chamamento (usa なあ); áudio baixo/grave = resmungo. PROPOSTA (não
  aplicada, decisão do Mike): **"......não diria..."** (resmungo do pedaço audível), que faz o @146 fechar a frase. "Ei..."
  não tem conteúdo para ela "não ouvir" nem para ele repetir; "Não..." seco lê como resposta "não" à fala dela. ST: duvida mantido.
* **GOOD!!/BAD! (sg_hint_good/bad) — investigação (pedido do Mike)**: função confirmada por fonte externa — Dengeki Online
  sobre a versão refinada (https://dengekionline.com/elem/000/000/480/480790/index-2.html): com a ヒント ligada, depois da
  decisão da Conversa a Dois (ツッコミ = replicar / スルー = deixar passar) aparece **Good se a decisão foi correta e Bad se foi
  errada**, com som de quiz (ピンポン / ブブー); a opção não existe no início (como o 弾幕) e pode ser desligada. No jogo: os
  gráficos só são referenciados por índice no pacote image_main (nenhum nome no EBOOT/scripts); no memory stick isolado a
  opção "Comentários" está liberada, mas **"Dicas da Conversa a Dois" não** (Opções com 11 itens) → duas execuções da
  AKYO_0020T a partir do checkpoint AKYO_0010A_fim_t15 (v42_dicas_replica com □ nas 3 janelas 1400; v42_dicas_sem) não
  mostram os ícones (detecção por template em ~3.100 quadros: 0). **Tradução: PROVISÓRIA** (semântica confirmada pela fonte;
  uso não visto no jogo). O SAVEDATA isolado foi copiado antes (build/checkpoints/SAVEDATA_backup_antes_dicas) e restaurado
  depois (a navegação mexeu na opacidade da caixa).
* **Bolinha vermelha das Opções** (pergunta do Mike): é o indicador de POSIÇÃO NA LISTA (y = 38 + passo × índice do item,
  passo = trilho ÷ nº de itens), não acompanha a linha selecionada. Comparado com a ISO JP original na mesma sequência
  (`testes/visuais/interface_JP` × `interface29`/`build/sondagem_dicas`): mesma fórmula e mesmos pontos → **igual ao
  original, nada alterado**. Mesmo trilho/bolinha na lista de saves e no Histórico (mesmo comportamento).
* **Achado novo (não alterado, decisão do Mike)**: envpsp 4370 「既読O.R.E.・緊急回避表示」 está "Destacar O.R.E. lido" (seguiu o
  EN "Highlight Read O.R.E.") — falta o 「緊急回避」 (Fuga de emergência). Sugestão: "Destacar O.R.E./fuga lidas" (conferir largura).
* **Cut-ins de obtenção "Get!" → "Pegou!" — DECISÃO FINAL DO MIKE (25/10, depois de idas e vindas: originais → "PEGOU!" →
  "Pegou!")**: os 64 CUT_ORN com **"Pegou!"** (só a 1ª maiúscula, como o "Get!"), cada um no estilo do SEU "Get!"
  (`ornamentos.estilo_get(k)`): sabendo a arte por baixo, resolve-se a camada do "Get!" daquele cut-in — miolo verde
  separado pela cor; cor + transparência em perfil vertical suave (spline, mínimos quadrados com todos os pixels; prior
  fraco na cor do topo da letra para fundos uniformes, ex. ORN10); contorno branco com espessura medida pelas corridas
  brancas (2 px em 63, 3 px em 1); sombra preta com deslocamento/suavização/intensidade medidos (maioria (2,2)). Achado:
  o "Get!" JP é verde SÓLIDO sobre a arte opaca e só fica translúcido (α 0,97 → 0,6 de cima para baixo) — nos estilos
  escuros (90,213,0) a cor é constante; nos CLAROS (ORN23/28/29/64…) a cor clareia para baixo ((130,226,60) →
  (~190,245,150)): o clareamento embaixo das letras pedido pelo Mike é reproduzido. "Pegou!" (M PLUS Rounded Black)
  esticado para a caixa EXATA do miolo do "Get!" (mesma altura total e largura; caixas medidas: 57 padrão
  (10,75)–(115,122), 7 próprias, ex. ORN47 condensado). Arte: a PT nos 7 ícones traduzidos (TORNEIO, VITÓRIA, KYOTO,
  Irmão mais velho, ORIGINAL, NOVO, Kuroneko — "na dúvida, PT-BR"); no NOVO a arte limpa sem letreiro (o CUT_ORN29 JP não
  tem o NEW); nos outros a JP. Validação do modelo (reconstruir o próprio "Get!" JP): interior da letra 2–4 níveis,
  contorno ~7; o resto do erro é a borda antisserrilhada (as máscaras de validação são binárias; a geração usa cobertura
  fracionária). Corrigido no pipeline: `imagens_texto.gerar()` apaga os PNGs que deixaram de ser gerados (o build
  aplica todo PNG da pasta). No jogo: o cut-in não aparece nas inspeções automáticas → conferência manual.
  **Correção de 3 cut-ins apontados pelo Mike (25/10)**: (1) **ORN47** — o "Get!" dele tem desenho próprio (condensado,
  pesado, letras retas): fonte escolhida pela coincidência de forma das letras ("Get!" esticado para a mesma caixa, IoU):
  Anton engrossada 0,85 × arredondada 0,60 → `FONTE_GET = {47: ("condensada_pesada", 4)}`; (2) **ORN64** — sombra preta
  faltando: a arte é quase toda branca translúcida; a espessura do contorno saía 3 (corridas brancas invadiam a arte) e
  engolia a sombra, e a sombra só era medida pela luminância → corridas aceitas quando terminam numa sombra, espessura
  padrão 2 com pouca medida, e α da sombra pelo canal alfa sobre arte não opaca → sombra (2,2) α 0,98 como no JP;
  (3) **ORN10** — borrado: o contorno era resolvido com transparência e saía α ≈ 0 na metade de baixo (fundo azul
  uniforme) → contorno = branco OPACO medido (α 255 em todos os 64 originais). Efeito nos 64: espessura 2 em todos,
  contorno sólido; grade revista sem regressões. Antes/depois: `comparacao_rodada_final/pegou_3_correcoes_antes_depois.png`.
  Paleta dos 64 cut-ins: reduzidos a 256 cores com libimagequant em `corte()` (erro médio 2–5× menor que o Fast Octree do
  encoder nos degradês) → na ISO os CUT_ORN são idênticos aos recursos gerados (diferença 0). ISO md5 6933cb85…; regressões:
  integridade 13/13, verificar 0, quebra 73916/73916, roundtrip 35/35; 131 entradas CUT_ORN com "Pegou!".
* **Aprovação do Mike (25/10)**: CUT_ORN47, CUT_ORN64 e CUT_ORN10 ("Pegou!" corrigidos) — APROVADOS; não mexer sem motivo
  técnico comprovado. Os outros 61 "Pegou!" ainda aguardam a conferência dele.
* **Folha SVG "com versões antigas" (dúvida do Mike)**: conferida contra a ISO md5 6933cb85… — a seção dos 64 "Pegou!" já
  era idêntica, pixel a pixel, à ISO (64/64, inclusive ORN47/64/10; a folha foi gerada 1 min depois da ISO) → não era
  arquivo desatualizado; o mais provável é cache do visualizador (ou o tamanho 1:1 da grade). Mesmo assim: `folha_svg.py`
  agora lê TODOS os recursos PT da ISO (não do gerador), imprime o md5 e a hora no topo, mostra os 64 a 2× com os 3
  aprovados marcados, e o PNG de apoio usa fonte TrueType (acentos/símbolos). As folhas de referência (Kuroneko, Irmão
  mais velho, KYOTO) estavam SIM desatualizadas no cut-in lateral (ainda com "Get!") → refeitas por
  `ferramentas/comparar_referencias.py` com o PT da ISO; os painéis de referência do Mike foram guardados em
  `traducao/disco1/sistema/ref_mike/ref_*` (os originais dele não estavam mais no projeto). Pasta principal: 9 arquivos +
  LEIA-ME; versões anteriores em antigos/ (nada apagado). ISO não reconstruída.
* **Histórico das artes PT-BR (pedido do Mike, 25/10)**: `traducao/disco1/sistema/historico_icones_ptbr/` (LEIA-ME.md +
  indice.tsv). 612 versões EXATAS (GIM do jogo + PNG) de 362 recursos, tiradas dos RES.DAT antigos que sobraram em
  build/saida* (19/10 e 23/10) e da ISO atual (`ferramentas/historico_icones.py`, só lê); folhas de comparação antigas e
  capturas do jogo das versões do USOU!!/estrela copiadas como registro visual; versões perdidas (ícones O.R.E. anteriores,
  "Peguei!", "Pegou!" genérico, USOU!! intermediários) registradas no LEIA-ME, sem recriação. ISO não alterada.

## 25/10 (noite) — ajustes finais + decisões de fechamento do Mike + verificações no jogo
* **"Pegou!" ORN47**: letras separadas (só o contorno branco se sobrepõe; espaçamento aberto só onde as massas se tocavam —
  nenhum outro ícone mudou) + **miolos abertos pela edição do Mike** (138 px; ref_mike/pegou_ORN47_*): nos pixels que ele
  marcou a letra vira contorno com a cobertura de verde lida da cor dele. Comparação: comparacao_rodada_final/
  pegou_ORN47_antes_referencia_depois.png.
* **Ícones de palavra-chave → ORIGINAIS JP** (decisão do Mike): image_ornament ORN01/08/19/22/28/29/37 e image_main
  ORN00/07/18/21/27/28/36/66/99 (inclui o CUIDADO!/WARNING! da Fuga). PT arquivado em historico_icones_ptbr/icones_ore/
  (`ornamentos.ICONES_PALAVRA_CHAVE_PT = False`). Os 64 cut-ins "Pegou!" continuam PT, com a arte de fundo JP. Conferido na
  ISO: 16/16 ícones idênticos ao original; 131/131 entradas CUT_ORN com "Pegou!".
* **BOA!!/RUIM!**: aprovado pelo Mike. **BKIR_0083T @89**: "......não diria..." (resmungo = fim de 言わねえ; @93/@146), ST ok —
  nenhuma unidade em dúvida no Disco 1. **envpsp 4370**: "Destacar O.R.E. e Fuga já vistos" (os dois conceitos do JP;
  conferido no PPSSPP, 20 px até o "Sim"). **4540/4542** (dados de instalação): "Ore no Imouto … Disc 1" (o EN tinha
  "Tsuzu⁫u") e "… Disc 1 — dados de instalação." (mesmo padrão dos dados salvos).
* **Créditos (OIP_ED.pmf)**: avaliado — rolagem de ~4 min com dezenas de cabeçalhos pequenos sobre arte animada; trocar
  exige apagar o JP quadro a quadro sobre fundo em movimento e redesenhar seguindo a rolagem → rodada própria; NÃO feito.
* **BUG achado e corrigido — 「 aparecia como "à" na Conversa a Dois** desde o EBOOT do Álbum (24/10): o motor converte o 「
  da fala para ｢ (0xA2), um dos códigos que eu tinha remapeado para letras acentuadas. Nova tabela (eboot_pt.CODIGOS):
  26 katakana de meia largura que não aparecem em nenhum texto exibido. PPSSPP (ISO de teste): Conversa a Dois com 「…」
  certo (v48_dicas_*); Álbum com o título de teste "Ação Éé Íí Óó Úú çãõ âêô àü ÁÀÂÃ ÊÔÕ ÇÜ" certo (v48_album).
* **Verificações no jogo (pedido do Mike)**:
  - cut-in "Pegou!": **visto em partida** (AKYO_0030A bloco 94, CUT_ORN01, idêntico ao recurso; v43_cutin_0030A —
    `percorrer_capturando.py` com captura a cada 0,4 s entre as caixas: o cut-in sai ENTRE caixas, por isso as inspeções
    caixa a caixa não o pegavam); Lista O.R.E. com o ícone JP (ゲーム大会) — v43_cutin_0030A/lista_ore_1;
  - Dicas (BOA!!/RUIM!): opção liberada escrevendo as flags de progresso na RAM (08B0C490…, 08B0C554; bloco de opções do
    sistema em 08B0C46A) — "Dicas da Conversa a Dois" aparece e foi posta em Sim; AKYO_0020T com e sem réplica, captura
    contínua na janela: **nenhum ícone apareceu** → INCONCLUSIVO (provável: a função exige o desbloqueio verdadeiro, não só
    o item do menu, ou não age nesta conversa-tutorial);
  - vozes/música/sincronia: AKYO_0000A gravada JP × PT (6 s por caixa, `gravar_vozes.py`; testes/gravacao/vozes_AKYO_0000A_*);
    cada clipe de voz do voice.awb procurado nas duas gravações: 45 de 46 falas idênticas em presença e tempo (atraso
    −0,5 s nos dois); **a exceção é a caixa de continuação**: no PT, ao avançar para a continuação (bloco 140) a voz do pai
    (bloco 139) PARA (energia da voz cai ao nível da música aos 2,8 s; no JP segue até 12 s). Há 50 caixas de continuação,
    todas depois de falas com voz, em 42 cenas (o patch EN tem o mesmo comportamento, em 45 cenas) → DECISÃO DO MIKE;
  - instalação: feita no PPSSPP (v47_instalacao): telas em PT e PARAM.SFO dos dados de instalação com o texto PT;
  - minijogo (bd_*): nenhum script das 299 cenas, menu ou texto o chama; "着せ替えブロック崩し" é o minijogo do Toradora
    Portable! (mesmo motor) → inalcançável no Disco 1; carimbos s2_t001–007: nenhuma cena os carrega (só o pacote global) e não aparecem em nenhum dos 43.542 quadros
    capturados no PPSSPP desde 14/10 (busca por modelo, versões JP e PT) → uso no Disco 1 não encontrado.
* **ISO de entrega desta rodada**: md5 407f09b9a981a11c48a9d24f1dfb50a7 — integridade 13/13, verificar 0 problemas, quebra 73916/73916,
  roundtrip 35/35, fumaça AKYO_0000A 61/61 (entrega_fumaca15).

## 26/10 — decisões finais do Mike e investigação das últimas pendências
* **ORN99 = "CUIDADO!" em PT** (exceção; os outros ícones de palavra-chave continuam JP). Restaurado pelo mesmo gerador —
  idêntico (diferença 0) à última versão PT arquivada.
* **Créditos OIP_ED: ficam em JP** (decisão encerrada; não é pendência de tradução).
* **Aprovações visuais registradas no QA**: os 64 "Pegou!" (CUT_ORN01 visto em partida; os outros 63 não individualmente),
  "USOU!!" pequeno e grande (definitiva), borda da estrela de "Fim da Conversa a Dois" (definitiva; PPSSPP v36_fim),
  BOA!!/RUIM! (tradução e acabamento).
* **Balão 誤解なんだ (TKA0020A, AKYO_0020T @48; TKA0143D, @139)**: "É um mal-entendido" (なんだ explicativo); 2 linhas, margem
  lateral 10 px só nesses dois (`tukkomi.MARGEM`); antes/depois em comparacao_rodada_final/balao_e_um_mal_entendido_antes_depois.png.
* **BOA!!/RUIM! (Dicas) — investigação**: (1) o item "Dicas da Conversa a Dois" fica oculto até um desbloqueio de
  progresso; escrevendo as flags 08B0C490… na RAM o item aparece (nos dois idiomas) e foi posto em Sim; (2) o valor que o
  menu altera não fica no bloco fixo de opções do sistema (08B0C46A não muda; a cópia viva é dinâmica); (3) AKYO_0020T
  com e sem réplica (PT, v47/v48) e BKIR_0103T com réplica, Dicas salva antes (PT, v52): nenhum ícone em ~5.700 quadros;
  (4) **JP original, mesmo procedimento (v50_dicas_JP: ツーショットヒント あり)**: também nenhum Good!!/BAD! em 1.593 quadros
  → não é problema da tradução nem das imagens PT; o desbloqueio por RAM só exibe o item do menu, a função deve depender do
  desbloqueio verdadeiro (ou de condição não identificada). Caminho manual mais curto: terminar uma rota numa partida
  normal, Opções → Dicas = Sim, jogar uma Conversa a Dois replicando e deixando passar. Validação no jogo: INCONCLUSIVA.
* **Falas dubladas com caixa de continuação — investigação**: JP original, avançando antes do fim da voz (bloco 139, aos
  4,8 s): a voz também É CORTADA (o motor corta a voz em todo avanço); PT esperando a voz acabar antes da continuação:
  voz inteira, perfil de energia idêntico ao JP; PT avançando para a continuação aos 2,8 s: corte demonstrado (1 caso
  medido: AKYO_0000A @139); modo automático (Conversa a Dois, BKIR_0103T): a caixa espera a voz acabar (9,22 s na tela ×
  voz de 9,10 s) → sem corte; cenas normais não têm modo auto manual nesta versão (direcionais/R/SELECT testados).
  Conclusão: não é defeito de áudio do PT; é o comportamento do motor + a fala dividida: no JP a fala inteira cabe numa
  caixa e o jogador lê enquanto ouve; no PT, para ver a 2ª parte antes de a voz acabar, o avanço corta a voz. 50 falas
  potencialmente afetadas (42 cenas); demonstrado em 1. Alternativa técnica (NÃO aplicada): patch no EBOOT para não parar a
  voz quando o bloco seguinte for continuação (marcar as continuações com um id próprio, p.ex. 0xFFFE, para não mudar as
  403 falas sem voz do JP); exige achar a chamada de parada da voz (middleware CRI Atom) na rotina de mensagens — ainda não
  localizada; riscos: vozes sobrepostas, travamento, efeito em PSP real; testes: as 50 falas + regressão completa.
* **Histórico (capturas antigas do Mike)**: a captura com "aq|ui", rótulos em inglês ("Backlog Jump"…) e rodapé deslocado
  era da teste4 (14/10, testes/visuais/menu1). Na ISO atual: "…numa escola / aqui do bairro." inteiro, cabeçalho
  "Histórico", rodapé PT dentro da faixa verde, detector sem palavra cortada (44 + 129 linhas; 2 alarmes falsos de 」).
  Rodapé que some e espaço depois de "Minha irmã": IGUAIS ao JP original (v53/v54: no JP o rodapé também some durante a
  rolagem; o título da cena "俺の妹" é a 1ª entrada com o mesmo espaço; "○ Ouvir/再生" só aparece em entrada com voz) →
  nada alterado. Comparações: comparacao_rodada_final/historico_topo_JP_x_PT.png, historico_JP_x_PT.png, rodapes_JP_x_PT.png.


### 26/10 — bateria55: ISO de entrega nova (CUIDADO! + "É um mal-entendido")
* Construída com o mesmo pipeline (`construir.py`); integridade 13/13, `verificar.py` 0 problemas, quebra 73916/73916,
  roundtrip 35/35, fumaça AKYO_0000A 61/61 pelo oráculo.
* PPSSPP: CUIDADO! no HUD da Fuga (v55_fuga/00_parado_b00025.png); balão "É um / mal-entendido" na réplica do bloco 47 de
  AKYO_0020T (v55_balao/quadros/0040.29_b00047.png), sem letra encostando na borda; TKA0143D (@139) usa o mesmo texto e a
  mesma margem, mas não foi visto no jogo.
* **`entrega/Oreimo_Disco1_PTBR.iso` = md5 be1792763e3a47249037ce0daa7f2c41** (1.405.437.952 bytes). A anterior
  (407f09b9…) fica em `build/iso_teste/estavel_407f09b9.iso` como reserva até o Mike conferir a nova.
* Folha: testes/visuais/comparacao_rodada_final/folha_rodada_26out.svg/.png (a de 25/10 foi para antigos/folha_25out/);
  histórico das artes PT: +2 versões (balões TKA0020A/TKA0143D), 622 versões de 362 recursos.

## 27/10 — auditoria final (rosto da Kirino, balões, textos, recursos raros) + ajustes dos balões pedidos pelo Mike
* **Rosto da Kirino sem olhos/boca** (captura do Mike = v55_balao/quadros/0041.43_b00050.png, AKYO_0020T bloco 50): NÃO é
  defeito do jogo nem da tradução. É artefato da captura automática: o roteiro lia só UM dos dois framebuffers do PSP (buffer
  duplo) e às vezes pegava o quadro sendo desenhado (fundo → cabelo de trás → corpo → rosto → olhos → caixa). Prova (v56,
  `sondar_dicas_conversa.py --dois-buffers`): no mesmo instante, um buffer meio desenhado e o outro (o exibido) completo, em
  TODOS os pares; JP original e PT idênticos (comparacao_rodada_final/kirino_rosto_buffers_JP_x_PT.png).
* **Auditoria linguística**: 242 balões de réplica (todos lidos com o contexto JP/EN/PT das falas) + varredura das 18.852
  falas PT (heurísticas de gramática/pontuação/termos) + 2.915 textos de interface. Corrigidos: 9 balões (tukkomi.tsv, notas
  "27/10 auditoria") e 11 falas (NT: em cada cena): "mal-entendido" sem artigo (FAYA_0005A @62, GIFG_0000A @192/@198,
  GIFG_0039E @94, AKYO_0145A, CKUR_0178A, CKUR_0104A, CKUR_0168A), DSAO_0045A @322 (sentido invertível), CKUR_0108T @168
  ("se encurralar" → "se pressionar"), MGIM_0000 @567 (espaço antes de "!"). GLOSSARIO: reticências no início da fala e 誤解.
  Descartados após o contexto: "Porque…?" (AKYO_0062A, LAKA_0000 = だから？), inglês do próprio JP, emoticons do Barrage,
  "se encurralando" de DSAO_0080T @251 (literal e fiel ao contexto), 12 balões com "......" no meio/fim (só estético).
* **Balões brancos (decisão do Mike)**: como na entrega + os 9 textos; só "É um mal-entendido" (TKA0020A/TKA0143D) com fonte
  maior (22 → 25 px, dentro do balão; visto no PPSSPP, v60). Propostas testadas e recusadas: layout v2 em todos os ovais,
  faixa só das letras nos espinhos (antigos/propostas_recusadas_27out/, baloes_espinhos_proposta/).
* **Balões amarelos s2_t001–007**: ver imagens_qa.tsv (traduções da entrega, fonte nova no tamanho/centro da entrega, área do
  nome refeita pela geometria do JP). Não usados por nenhuma cena do Disco 1.
* **BOA!!/RUIM!**: busca do código que lê a opção (sondar_dicas_codigo.py, v57/v57b/v57c/v57d): RAM comparada com o menu aberto
  e ao sair; o único byte que acompanha a opção fica no heap e só foi lido por memcpy → INCONCLUSIVO; investigação encerrada.
  Procedimento manual: testes/manuais/LEIA-ME.md (lançador isolado com janela `ferramentas/ppsspp/abrir_manual.sh`).
* **Minijogo / carimbos**: sem nenhuma referência em scripts, EBOOT, first.dat ou envpsp; inacessíveis no Disco 1.
* **Bateria 61** (ISO final): integridade 13/13, verificar 0, quebra 73916/73916, roundtrip 35/35, fumaça 61/61; diferenças ×
  entrega anterior = 40 arquivos internos, exatamente os previstos; PPSSPP: "É um mal-entendido" maior (v60), fala CKUR_0108T
  @168 corrigida (v61); balões TKC0108C/TKA0082C não capturados nos quadros (só imagem).
* **`entrega/Oreimo_Disco1_PTBR.iso` = md5 5733bd3d7ccba184eeec25dcdc81bd1a**; reserva: build/iso_teste/estavel_be179276.iso.

## 28–30/10 — balões aprovados e layout final dos balões brancos (decisões do Mike)
* **Balões amarelos s2_t001–007: APROVADOS** (28/10); 8 dos 9 textos de balão da auditoria aprovados.
* **ハンデ言うな！ (TKA0056C; AKYO_0056T, Kyousuke → Kuroneko)**: ele pergunta se é peso morto (@63), ela confirma (@68, @88) e diz que uma ハンデ desse
  tamanho está na medida certa (@96): ハンデ = desvantagem que o mais forte assume para equilibrar a disputa, e aqui ELE é essa desvantagem. ハンデって言うな = protesto contra
  a PALAVRA, não negação do fato ("Não sou um handicap!" mudava o sentido). Final: **"Não me chama de desvantagem!"** (balão e falas @99/@109); @96 "Uma desvantagem desse
  tamanho…"; @106 ……ハンディキャップ = "......Contrapeso." (ela troca a palavra, ele repete o protesto, @113 "Não é disso que eu tô falando!"). GLOSSARIO atualizado.
* **Layout final dos 242 balões brancos** (tukkomi.desenhar_linha): 25 px, sempre 1 linha, centro no eixo do □ de cada balão, linha de base fixa. Sequência recusada pelo Mike: fonte
  por balão (v2/v3), 2 linhas com tamanho padrão. Conferência nos 242: desvio do eixo ≤ 1 px; nenhum pixel de letra/contorno/sombra na zona do □ (folga mín. 5 px); margem mín. 46 px até a
  borda da imagem. Na entrega anterior 49 estavam em 2 linhas e 28 tinham texto a 2 px do □. 241 de 242 mudaram (idêntico: TKD0038C).
* **Balão em movimento** (visto no PPSSPP): entra pela direita, assenta perto do centro, deriva para a esquerda e sai; JP igual (x 207–306 no mesmo instante). A frase mais longa
  (205 px na tela) fica em x 68–430 enquanto o balão está assentado → sem corte pela tela.
* **Bateria 63**: integridade 13/13, verificar 0, quebra 73916/73916, roundtrip 35/35, fumaça 61/61; diferenças × entrega anterior = 493 arquivos internos, exatamente os previstos
  (241 balões no pacote global + 251 cópias nas cenas + AKYO_0056T); first.dat só pelo seekmap; EBOOT/envpsp/PARAM iguais. PPSSPP: TKA0056C (janelas 95 e 105), TKC0108C, TKA0020A.
  gravar_cena.py agora captura durante a janela de réplica; ferramentas/comparar_isos.py = comparação de ISOs.
* **`entrega/Oreimo_Disco1_PTBR.iso` = md5 92831eb66220a43e3c0fcafc1776e390**; reserva: build/iso_teste/estavel_5733bd3d.iso.

### 30/10 — contorno verde quando o texto sai do balão (pedido do Mike; 25 px, 1 linha e eixo do □ mantidos)
* JP medido (141 balões com letra fora): preto, branco até ~3 px, verde da borda até ~5 px; nenhuma sombra nas letras (4 direções iguais); nada de verde dentro da área branca.
* `tukkomi.anel_verde`: anel verde (90,213,0), 1,6 px além do contorno branco, só onde o balão é transparente (alfa < 128); fora do balão o brilho branco do texto não é aplicado (cobriria o verde).
  Pegadinha: o branco do balão tem alfa ~247–250, então um anel simplesmente "por baixo" vazava para dentro e alterava todos os 242 → corrigido; todo pixel com alfa ≥ 128 fica intacto.
* **135 balões afetados** (121 com letra atravessando a borda, 14 só com o contorno branco passando); **107 idênticos byte a byte**; 0 pixels alterados dentro do balão, na zona do □ ou nas letras; 0 furos.
* **Bateria 65**: integridade 13/13, verificar 0, quebra 73916/73916, roundtrip 35/35, fumaça 61/61; diferenças × entrega anterior = 275 arquivos internos = 135 balões + 140 cópias nas cenas, nada além.
  PPSSPP: TKA0056C, TKC0108C, TKA0020A. Comparações: comparacao_rodada_final/baloes_contorno_verde/.
* **`entrega/Oreimo_Disco1_PTBR.iso` = md5 37370ce729b7c89ada8408db0c618e15**; reserva: build/iso_teste/estavel_92831eb6.iso.

## 30/10 — encerramento técnico do Disco 1 (pedido do Mike)
* **Aprovações do Mike registradas**: os 242 balões brancos, APROVADOS DEFINITIVAMENTE, incluindo o contorno verde dos 135 afetados; sem mais alterações visuais neles. Mantidas: 7 balões amarelos,
  64 "Pegou!", "USOU!!" nos tamanhos existentes, "CUIDADO!", estrela e demais recursos de "Fim da Conversa a Dois", "BOA!!" e "RUIM!", e demais imagens, ícones, interfaces e traduções já aprovados.
  Não reabrir por preferência estética. Em imagens_qa.tsv, 8 linhas seguem EM REVISÃO por não ter aprovação registrada: 5 do minijogo (inacessível), sg_systex, fl_info, et_bg.
* **Bateria final**: integridade 13/13; verificar 0 problemas (299 cenas, 0 pendentes); quebra 73916/73916; roundtrip 35/35; recursos/áudio/cenas 17/17 (`testes/verificar_recursos_finais.py`, novo: 13.650 texturas, 5 AWB,
  713 HCA, áudio dos PMF, 18.132 ids de voz, saltos); diferença × estável anterior = 275 arquivos previstos. PPSSPP (v66): 18 telas de interface, Extras, título e rodapés com capturas revisadas; AKYO_0000A 61/61, AKYO_0010A 60/60,
  BKIR_0000A 23/24 (1 inconclusiva), DSAO_0009G 17/17, EMAN_0000A 42/42, FAYA_0001A 35/35, GIFG_0000A 98/98, JROC_0000E 113/113; CKUR_0000A 23/33: desvio no bloco 72→109, igual na ISO JP original (ramo do script, não defeito; v66_CKUR_0000A_JP).
  Vozes: AKYO_0000A gravada, 12 de 14 falas com locutor ≥ 0,80 × JP, mediana 0,970 (`testes/comparar_vozes.py`; só energia do áudio). Tudo em testes/relatorios/encerramento_disco1/LEIA-ME.md. Amostras, não conferência manual integral.
* **Reprodutibilidade**: reconstrução a partir das fontes = ISO byte a byte igual. A 1ª tentativa diferiu só nos 2 PMF (x264 não repete bytes): `construir.py` reutiliza `build/video_aprovado/` (`--regerar-videos` recodifica).
  `traducao/disco1/sistema/manifesto_aprovado.tsv` = sha256 dos 1.151 arquivos que diferem do EN.
* **Achado documentado**: sg_hint_good/bad são P4 no JP/EN e P8 no PT (a arte tem 227–232 cores; P4 = 16). Mesmas dimensões; não verificável no jogo, pois a opção não foi liberada.
* **`entrega/Oreimo_Disco1_PTBR.iso`**: 1.405.437.952 bytes, md5 37370ce729b7c89ada8408db0c618e15, sha256 499ef3a59c5abe1c603fdfe24ef26233c4f780f1be4a0ba7c2f68230485a9df9, versão v0.1.0-disc1 (pré-versão).
  Reserva: build/iso_teste/estavel_92831eb6.iso. Backups: build/backup_aprovacoes_30out/, build/backup_auditoria_27out/, build/video_aprovado/, traducao/disco1/sistema/historico_icones_ptbr/, build/checkpoints/, testes/manuais/saves/.
* **Conferência manual do Mike**: testes/manuais/CONFERENCIA_FINAL.md.
* **Repositório público preparado, NÃO publicado**: `/home/mike/Documentos/oreimo-portable-ptbr` (fora do projeto), montado por `ferramentas/publicacao/preparar.py` a partir de `lista_inclusao.txt` + `docs_publicos/`, auditado por `auditar.py`. Não sai `oreimo_core`
  (vendor_gim e fontmap têm origem sem licença; o resto é CC BY-NC-SA com cadeia não resolvida), textos, artes, fontes, GLOSSARIO, STATUS. Nenhum push, tag ou release sem aprovação explícita do Mike. Disco 2 não iniciado.

## 31/10 — correções finais dos Extras, minijogo e avisos + reorganização do GitHub (pedidos do Mike)
* **Extras (et_icon)**: faixa é UMA textura desenhada em x+112, então selecionado e não selecionado não mudam. Blocos medidos: bordas 102–159, 155–212, 211–268, 264–321, 321–378. Rótulos a 7,25 px (7,5 px encosta em CENAS), centrados pela tinta: centros iguais aos dos blocos.
  O bloco é et_cursor.gim.gz, idêntico ao JP. A imagem que pareceu mexer no bloco era simulação minha de tamanhos, não o jogo. PPSSPP (v68/v69): 0 pixels diferentes do JP fora da faixa de texto nas 5 opções.
* **Reconversão de 256 cores**: alterava pixels fora da edição (et_bg 111.967, et_icon nos ícones, al_new no alfa). `imagens_texto.na_paleta_jp` leva só o editado à paleta JP; o resto fica idêntico.
* **NOVO (al_new)**: 32 px de largura, margem 4–5 px no círculo (antes 2 px). **Decisões do Mike nesta rodada**: sg_systex no tamanho do JP, 4 missões iguais, botões no tamanho do inglês, Próxima → Próximo, nomes sem engrossar, BOA!!/RUIM! sem negrito. Detalhes em imagens_qa.tsv.
* **"Ganha" × "Ganhe"**: 「パドルが一機増えるぜ！」 é efeito do item, afirmação em 3ª pessoa, como as outras 7 linhas da ajuda; mantido "Ganha uma raquete extra!".
* **P4**: sg_hint_good/bad são as únicas texturas P4 do jogo, e vendor_gim invertia os nibbles: a referência JP do projeto sempre esteve embaralhada. Original real: GOOD♥ / BAD!. Selos refeitos. Provado no jogo que o motor aceita P4 e P8 no mesmo espaço (`ferramentas/iso_troca_textura.py`, v67_p8_*): imagem que mostra BOA!! no Histórico é ISO de teste.
* **sg_systex**: não reproduzido. SELECT mostra sg_auto_skip; Salvar rápido auto. tem padrão Sim; 806 quadros (AKYO_0010A fim → AKYO_0025A) sem o aviso.
* **Bateria final (v69)**: integridade 13/13; verificar 0; quebra 73916/73916; roundtrip 35/35; recursos/áudio/cenas 17/17; reconstrução byte a byte igual; diferença × entrega anterior = 12 recursos + first.dat. PPSSPP: AKYO_0000A 61/61, AKYO_0010A 60/60, BKIR_0000A 23/24, CKUR_0000A 23/33 (ramo, igual ao JP), DSAO_0009G 17/17, EMAN_0000A 42/42, FAYA_0001A 35/35, GIFG_0000A 98/98, JROC_0000E 113/113; interface, rodapés, título e Extras revisados. Vozes: medida de energia, 9 de 14 ≥ 0,80, mediana 0,897, oscila entre execuções; áudio byte a byte igual ao JP.
* **`entrega/Oreimo_Disco1_PTBR.iso`: 1.405.437.952 bytes, md5 4252605a45c7183c867d19649442edab, sha256 f1e5748b33fa33044907040de6e16430da14a25b6f8446c0ef789227a7c14c71.** Reservas: build/iso_teste/estavel_37370ce7.iso, estavel_92831eb6.iso. Comparações: testes/visuais/comparacao_rodada_final/extras_31out/, minijogo_31out/.

## 31/10 — observações da conferência manual do Mike
* **Ayase travada na 1ª abertura: não reproduzida; isolada/inconclusiva.** 154 recursos da Ayase e 144 do Live2D idênticos ao JP. No histórico, a Ayase saiu no título em 31 execuções sem trava (a que falhou tem outro motivo). 7 boots que expiraram no título ficaram no vídeo de abertura/ciclo título-vídeo: automação, não trava. Boots novos (v72): com save e cache vazio (a condição da 1ª abertura do Mike) sem parada; sem save, parado só na pergunta de criar dados salvos, igual no JP; respondendo, 632 quadros distintos PT × 626 JP, só ~3 s no logo. Nenhuma correção feita. Atenção: o que parecia trava em ambiente limpo era a pergunta sem resposta.
* **Quebras de linha**: `Preciso dar um jeito de acalmar a minha irmã furiosa—` (AKYO_0010A @173) media 484 u; limite 480; quebra automática. Área segura medida: 484 u termina em x≈425, 1ª estrelinha em x≈426, máximo do JP ≈427. `quebra.Layout(maxw_uma)` + `construir.MAX_UMA_LINHA = 484`; regras: fala inteira ≤ 484 em 1 linha; última linha < 76 u sem pontuação recua até pausa natural; linha do meio minguada; artigo no fim da linha aceita os 484 se isso resolver. Nenhum texto alterado. 18.475 falas examinadas, 307 alteradas em 162 cenas (102 viraram 1 linha, 204 só mudaram a quebra, 1 ficou com uma linha a menos): testes/relatorios/encerramento_disco1/rodada_final/quebras_alteradas.tsv. Restam 88 linhas terminando em palavra fraca (sem alternativa sem reescrever) e 109 últimas linhas curtas, com pausa natural. BKIR_0160E @157 tem quebra manual vinda do JP: mantida.
* **Cut-ins Início/Fim**, **NOVO** e botão **Ir** (sem alteração): ver imagens_qa.tsv. Comparações: testes/visuais/comparacao_rodada_final/final_31out/.
* **Bateria final (v73)**: integridade 13/13; verificar 0; quebra 73916/73916; roundtrip 35/35; recursos/áudio/cenas 17/17; reconstrução byte a byte igual; diferença × ISO anterior = 285 arquivos internos: 162 scripts, 61 + 61 cópias dos cut-ins, al_new, + first.dat. PPSSPP: AKYO_0000A 61/61, AKYO_0010A 60/60, BKIR_0000A 23/24, CKUR_0000A 23/33 (ramo, igual ao JP), DSAO_0009G 17/17, EMAN_0000A 42/42, FAYA_0001A 35/35, GIFG_0000A 98/98, JROC_0000E 113/113; interface, Extras, título, rodapés revisados; vozes 14 de 14 ≥ 0,80, mediana 0,921.
* **`entrega/Oreimo_Disco1_PTBR.iso`: 1.405.437.952 bytes, md5 b482e312a1848bd70d1ba6f07ddd1c94, sha256 ff2dcfab24df7c7a4a432046d47f9a3631dad588dabf444bc9227dec64aa4b99.** Reservas: build/iso_teste/estavel_4252605a.iso, estavel_37370ce7.iso, estavel_92831eb6.iso.
* **GitHub**: autor dos commits = Misticoon, Conventional Commits; repositório continua de Solisfeeld; commit e push são do Mike. Disco 2 não iniciado.

## 31/10 — ajustes finais dos recursos do minijogo, avisos e selos (pedidos do Mike)
* **Alterados só em `imagens_texto.py`**: sg_systex, bd_mclear/mcomp/mlost/mstart, bd_pmenu, bd_smenu, sg_hint_good, sg_hint_bad. Detalhes em imagens_qa.tsv. Mantidos: frase em uma linha, cut-ins, NOVO.
* **Missões**: letras brancas no JP/EN; o degradê que o Mike via está no brilho (escuro à esquerda, claro à direita) e foi lido do JP.
* **Selos**: `BOA!!` → `BOA♥` por decisão do Mike. O uso real segue sem reprodução: nem nome nem hash do recurso aparecem no EBOOT ou no envpsp. A imagem do Histórico é ISO de teste e o espaço corta também o JP; o espaço do NOVO corta em ~46 px. `ferramentas/iso_selo_inteiro.py` põe os selos no cut-in de 512 px: GOOD♥, BAD!, BOA♥ e RUIM! inteiros (v75_selos_inteiros).
* **Bateria (v74/v75)**: integridade 13/13; verificar 0; quebra 73916/73916; roundtrip 35/35; recursos/áudio/cenas 17/17; reconstrução byte a byte igual; diferença × ISO anterior = 9 recursos + first.dat. PPSSPP: AKYO_0000A 61/61, AKYO_0010A 60/60, interface, Extras, avisos sem erro.
* **`entrega/Oreimo_Disco1_PTBR.iso`: 1.405.437.952 bytes, md5 48eec89716e95d560aec1609c79363ce, sha256 baa2c214c4916865c2ff1ec92ad866ddd5887f3318aff6e8ecfb22a8a9a96c7f.** Reservas: estavel_b482e312, estavel_4252605a, estavel_37370ce7, estavel_92831eb6. Comparações: comparacao_rodada_final/ajustes_finais/ e final_31out/. As folhas antigas de minijogo foram para antigos/.

## 31/10 — contorno de Autossalvar/Pular/Auto e conclusão técnica dos selos (pedido do Mike)
* **Causa**: o contorno do JP não depende da direção, como eu tinha modelado. A cor depende só da linha da célula: degradê vertical de 218,16,31 a 0,0,0, igual na borda e no halo. "Vermelho em cima, preto embaixo" é esse degradê. A tabela por direção da rodada anterior fazia média de cores de linhas diferentes e lavava as linhas do meio para rosa-acinzentado (~130,70,75).
* **Histórico das versões**: arredondada 15 (26/10): borda escura e sombra vermelha genéricas, vermelho em cima 72 (JP 173). Anton com halo (31/10, 15h): a melhor, cima 176 e baixo 54 (JP 173 e 53), mas halo largo e difuso (alcance à direita 7,7 px; JP 5,0). Arredondada 13 (ISO 48eec897): perdeu o degradê e estourou a largura do JP (tinta até x 85; JP 77). Medidas em testes/visuais/comparacao_rodada_final/contorno_avisos/avisos_medidas.txt.
* **Técnica nova**: cor = degradê lido do JP por linha; forma = dilatação da letra por elemento medido no próprio JP (alfa que cada deslocamento tem em quase toda letra, percentil 7, deslocado para baixo e à direita). Aplicado às letras JP, o modelo erra 22/255 de alfa e 91% do sólido bate. Texto em Anton 13, traço −0,1875: letras de 11 px (y 3–13) e x 5–71 (JP 3–73); tinta x 3–75 (JP 1–77). Nova: sólido cima 1,76 / baixo 2,83 / esquerda 1,06 / direita 3,21 px (JP 1,30 / 2,82 / 1,42 / 2,90). Embaixo o vermelho médio é menor que o do JP (23 × 53) porque toda letra latina termina na linha de base, onde o degradê já é preto.
* **sg_systex** segue sem uso real reproduzido. No jogo, só em ISO de teste, ao lado do JP no cut-in de 512 px (v78_avisos_inteiros): renderiza inteiro. Aprovado depois pelo Mike (ver encerramento abaixo).
* **Selos**: "Texturas completas e formato aceito em teste artificial; recorte e posicionamento durante o uso normal ainda não verificados." Dimensões 64×32 e área útil iguais às do JP; diferença só P4 × P8. Tabela de texturas achada na RAM (FORMATOS §8). Rotina de exibição não identificada: pontos de parada de leitura nos 3 recursos, blocos 35–215 da AKYO_0020T com □ nas 3 janelas e dicas desligadas: nenhuma leitura pelo jogo (v77b); o controle sg_wait provou o método (v77). Relatório: testes/relatorios/encerramento_disco1/rodada_contorno/11_selos_tecnico.md. Nenhum defeito de corte demonstrado; o espaço do ♪ e o do NOVO não valem como prova. Nada foi alterado nos selos.
* **Bateria**: integridade 13/13; verificar 0; quebra 73916/73916; roundtrip 35/35; recursos/áudio/cenas 17/17; reconstrução byte a byte igual; diferença × ISO anterior = sg_systex + first.dat. PPSSPP: AKYO_0000A 61/61, AKYO_0010A 60/60, Extras 9 capturas iguais às da rodada anterior; interface 18 telas, diferenças só de tempo de captura (fade e transição). A bateria acusou "fontes mudaram" porque editei 2 ferramentas de teste durante a execução; nada delas entra na ISO. Amostra de rotas e vozes não reexecutadas: scripts, áudio, EBOOT e envpsp iguais.
* **`entrega/Oreimo_Disco1_PTBR.iso`: 1.405.437.952 bytes, md5 55305fb6cb578730496672e5b44939c6, sha256 c772d9d21b6165636d04b0f66ff30a563fb06d256435cb3a275ee5c24ecd5561.** Reservas: estavel_48eec897, estavel_b482e312, estavel_4252605a, estavel_37370ce7, estavel_92831eb6. Disco 2 não iniciado; sem commit nem push.

## 31/10 — DISCO 1 ENCERRADO (decisão do Mike)
* **Aprovação definitiva** do contorno de Autossalvar/Pular/Auto (`sg_systex`), conforme `avisos_quatro_versoes.png`. Mantidas todas as aprovações anteriores. O Mike aprovou o encerramento considerando os testes técnicos executados e as limitações documentadas.
* **ISO definitiva conferida antes do registro**: `entrega/Oreimo_Disco1_PTBR.iso`, 1.405.437.952 bytes, md5 55305fb6cb578730496672e5b44939c6, sha256 c772d9d21b6165636d04b0f66ff30a563fb06d256435cb3a275ee5c24ecd5561. Não foi reconstruída. Reservas preservadas: estavel_48eec897, estavel_b482e312, estavel_4252605a, estavel_37370ce7, estavel_92831eb6.
* **Sem novas alterações** de tradução nem de gráficos no Disco 1. Disco 2 só com autorização explícita do Mike.
* **Publicação (31/10, autorizada pelo Mike)**: primeiro commit `30860d19bd13619546235af418d8aabe3653f250` em `main`, `feat: publica ferramentas e documentação do Disco 1`, 61 arquivos, autor e committer Misticoon (noreply 107047470+Misticoon@users.noreply.github.com, só neste repositório). Push normal, sem --force, pelo SSH já configurado na máquina, que autentica como Misticoon com escrita em Solisfeeld/oreimo-portable-ptbr. `origin`: busca por HTTPS e envio por SSH (`git remote set-url --push`), sem token em URL. Sem Release, sem tag, sem ISO. O arquivo de credencial do Mike não foi aberto.

## 31/10 — site, licenças, README e Release v0.1.0-disc1 (autorizados pelo Mike)
* **Site**: https://solisfeeld.github.io/oreimo-portable-ptbr/ (branch `gh-pages`, gerada de `site/` em main pelo fluxo `publicar-site.yml`). Arte original, sem capturas nem artes oficiais: os direitos não permitem confirmar o uso. Fonte em `ferramentas/publicacao/docs_publicos/site/`; arte por `ferramentas/publicacao/gerar_arte_site.py`.
* **Patch: não viável agora.** Medição: xdelta JP → PT de 71,7 MB com EBOOT em claro, 2 vídeos, `font.pgf` comercial e material do patch inglês. Instalador não criado. Público em docs/PATCH.md; local em testes/relatorios/publicacao/viabilidade_patch.md. O site e o README dizem que o patch está em preparação.
* **Licenças**: MIT para ferramentas/, testes/, workflows e código do site; CC BY 4.0 para documentação e arte original; `referencia/` sem licença. Auditoria em docs/LICENCAS.md e testes/relatorios/publicacao/origem_arquivos_publicos.json. GitHub detecta MIT e CC-BY-4.0.
* **Release**: tag `v0.1.0-disc1` no commit 1bc3960, pré-lançamento, só ferramentas e documentação, sem anexos, criada pelo fluxo `publicar-versao.yml` com o token temporário do GitHub Actions.
* **Validação**: site em Firefox a 1280, 820, 390 e 320 px sem rolagem horizontal; menu, âncoras, imagens e 404 ok; 36 links externos ok; README renderizado no GitHub em desktop e celular; zip da versão com 88 arquivos e nada proibido; histórico sem token nem arquivo do jogo. ISO continua md5 55305fb6cb578730496672e5b44939c6.
* **Pendente do Mike** (exige conta com admin; SSH não alcança): tópicos e campo Website do repositório. Decisões: titular "Solisfeeld" nas licenças e eventual uso de capturas.

## 31/10 — pedido de publicar a ISO completa: não executado
* O Mike informou autorização da empresa responsável pelo jogo e pediu a ISO na Release e um botão de download direto no site. A autorização não pôde ser verificada e não cobre, em todo caso, `font.pgf` nem o material do patch inglês contidos na ISO.
* **Nada foi enviado nem alterado**: ISO, Release, site e README seguem como estavam. Conferida só por leitura: 1.405.437.952 bytes, md5 55305fb6cb578730496672e5b44939c6, sha256 c772d9d21b6165636d04b0f66ff30a563fb06d256435cb3a275ee5c24ecd5561, integridade 13/13.

## 01/11 — ISO de teste sem arquivos do patch inglês (pedido do Mike)
* `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_sem_ingles.iso`, md5 d5323d86b46f7d23285a9574784654b7: construída sobre a ISO JP (`construir.py --base-jp`). **Não aprovada.** A ISO de entrega não mudou.
* Fonte própria da Noto Sans JP (`ferramentas/pgf.py`, `fonte_pt.py`), EBOOT JP com alterações próprias, ICON0/PIC1 e voicepack JP. Scripts, imagens, vídeos e envpsp iguais aos da ISO aprovada. Detalhes: testes/relatorios/publicacao/sem_ingles/LEIA-ME.md.
* Achado na ISO aprovada: BKIR_0125A sem 33 arquivos de sincronia de boca (blocos 579–657), porque a voicepack vem do EN. As vozes tocam.
* Publicar a ISO completa continua fora do que faço; o site tem galeria de capturas e "Download em preparação".

## 01/11 — ISO de teste com a fonte aprovada (decisão do Mike)
* Decisão do Mike: manter só a FTT-NewRodin Pro DB. `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso`, 1.494.616.064 bytes, md5 53eab2987b900657fc51d702f92518aa, sha256 7cfecbde7222111d3941952b8f04116589e80741788184733507f563348e4d89. **Aguarda aprovação.** A ISO definitiva não mudou. Noto preservada como registro; não vai para a ISO final.
* Ajuste pontual pedido pelo Mike: AKYO_0010A @173 com `＿` antes de "furiosa—"; texto mantido com "a minha". Confirmado no PPSSPP (caixa e Histórico).
* Testes: integridade 13/13, scripts 0, quebras 73.916/73.916, roundtrip 35/35, recursos 17/17; AKYO_0000A 61/61, AKYO_0010A 60/60, BKIR 23/24, CKUR 23/33 (igual ao JP), demais 100%. Aparência igual à aprovada. Detalhes: testes/relatorios/publicacao/base_jp/LEIA-ME.md.
* Boca em BKIR_0125A: os 33 arquivos são 13 da Kirino e 20 do Kyousuke. Só 591 e 597 têm sprite; ali a boca bate com o JP (correlação 1,00). As outras 11 da Kirino são em CG, sem boca animada também no JP. A ISO aprovada tem boca e digitação fora do padrão JP nessa cena; a nova corrige.
* Site e README com a capa oficial (vndb v55519); blocos "Limitações conhecidas", "O que está disponível" e a linha do Claude Code saíram do README.

## 01/11 — ISO definitiva do Disco 1 (aprovação do Mike)
* **`entrega/Oreimo_Disco1_PTBR.iso`: 1.494.616.064 bytes, md5 53eab2987b900657fc51d702f92518aa, sha256 7cfecbde7222111d3941952b8f04116589e80741788184733507f563348e4d89.** Base japonesa, fonte FTT-NewRodin Pro DB idêntica à da versão anterior, boca e digitação de BKIR_0125A iguais ao JP, quebra antes de "furiosa—" em AKYO_0010A @173. Cópia byte a byte da ISO de teste aprovada; integridade 13/13 antes e depois da cópia (`verificar_iso_final.py <iso> --dir-saida build/saida_base_jp --base-jp`; sem esses parâmetros a comparação com o build dá falsas falhas).
* **Backup da definitiva anterior**: `backups/disco1/Oreimo_Disco1_PTBR_BACKUP_2026-10-31_md5-55305fb6.iso`, 1.405.437.952 bytes, md5 55305fb6cb578730496672e5b44939c6, sha256 c772d9d21b6165636d04b0f66ff30a563fb06d256435cb3a275ee5c24ecd5561; conferido byte a byte antes da troca. Não apagar.
* **Fora da entrega**: `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso` (origem da definitiva, mesmos hashes), `base_jp_fonte_aprovada_995c9a3e.iso`, `..._TESTE_sem_ingles.iso` (Noto, descartada) e os `estavel_*`.
* **Apresentação pública** (commits 8f8fbf4 e 02dcfa0): saíram do site e do README a seção de compatibilidade e o aviso sobre a capa e as capturas. Detalhes continuam em docs/COMPATIBILIDADE.md, docs/CREDITOS_E_AVISOS.md e docs/LICENCAS.md.
* **Distribuição, informado pelo Mike**: obteve autorização para distribuir a versão traduzida e usar a FTT-NewRodin Pro DB. Documento não visto aqui.
* **Distribuição, verificação separada e ainda pendente**: alcance dessa autorização sobre o jogo (Fushimi/ASCII Media Works/OIP/NBGI), a fonte (Fontworks/Sony), as bibliotecas da Sony na ISO (libfont.prx, psmf.prx, OPNSSMP.BIN), o EBOOT decifrado e a origem do `font.pgf` no patch inglês. A aprovação técnica não dispensa essa verificação. Nenhuma ISO foi publicada; o site segue com "Download em preparação" e sem botão.

## 01/11 — Internet Archive e limpeza da apresentação pública
* O Mike publicou por conta própria a ISO definitiva no Internet Archive (item `oreimo-portable-ga-tsuzuku-ptbr`) e pediu botão de download direto no site e no README. Metadados do Archive conferem com a ISO local: 1.494.616.064 bytes, md5 53eab298…, sha1 733bf2de…; SHA-256 não é informado pelo Archive e os bytes remotos não foram baixados. Link responde sem login (302 → 200, `application/x-iso9660-image`). A publicação não traz licença nem autorização.
* **Botão não criado**: nenhum link para a ISO no site ou no README; site segue com "Download em preparação". Sem evidência nova de autorização.
* **Publicado** (commits 1685045 e 9493161): instruções simples, README reordenado, crédito pessoal e referências a Claude/Anthropic/IA fora de site, README, docs e notas de versão, aviso legal encurtado. Texto completo de licenças e avisos continua em docs/. A página da Release v0.1.0-disc1 e o histórico do Git ainda têm os textos antigos.

## 01/11 — limpeza do site e do README com o download existente
* Os commits 9b66396 e 51235be (fora desta sessão de trabalho) já tinham colocado o link do Internet Archive no site, no README e em docs/. Pedido do Mike: só organização visual, sem alterar esse link.
* Commits f6c9b3e e 667318d: uma só área de download, cartão do Disco 1 só com título e botão, botão da abertura virou "Ver downloads" (#downloads), fora a faixa de números e as seções "A tradução" e "Estado dos discos", README sem SVGs de estado e com um link só. Nenhum link novo para a ISO foi escrito aqui; o `href` restante ficou idêntico.
* A verificação do alcance dos direitos para distribuir a ISO continua pendente.

## 03/11 — Disco 2: início (autorização do Mike)
* **Regra do Mike**: o Disco 1 é referência de método e qualidade; o JP do Disco 2 é a referência de conteúdo. Nada do Disco 1 entra sem comparação; registro em `traducao/disco2/sistema/reuso_disco1.tsv`.
* **Disco 1**: `entrega/Oreimo_Disco1_PTBR.iso` estava ausente da pasta desde 01/11 13:43 (não por mim); restaurada da cópia idêntica em build/iso_teste (md5 53eab298…, sha256 7cfecbde…, integridade 13/13). Com as ferramentas adaptadas, a reconstrução do Disco 1 sai **byte a byte igual** à ISO aprovada; roundtrip 35/35, quebras 73.916/73.916, verificar 0.
* **Levantamento**: 269 cenas (prefixo `_`), 18.986 unidades, 373 mil caracteres JP; nenhuma cena em comum com o Disco 1. Detalhes técnicos em FORMATOS §11.
* **Ferramentas adaptadas** (o Disco 1 segue igual): `eboot_pt.DISCOS`, `construir.py` (ISO JP do Disco 2, nomes por disco, vídeos por disco, inspeção com `_AKYO_0000A`, comando de escala ｛N：｝), `imagens_pt` (só imagens de conteúdo idêntico), `tradfile` (EN em uma linha), `quebra._base`, `verificar` (escalas), `album` (sem PT = JP), `aplicar_pt` (cenas "_" → disco2), `teste_cena` (prólogo do Disco 2). Novos: `disco2_base.py`, `traducao/disco2/nomes.tsv`, `sistema/{envpsp,envpsp_numeros,album}.tsv`.
* **Tradução (rev1, do JP)**: _AKYO_0000A, _BKIR_0000A–0009A (11 cenas, 939 unidades, 3.8% do texto JP). Lotes em `traducao/disco2/lotes/`. verificar 0 problemas; auditar_caixas: 1 fala em 2 caixas (_BKIR_0006A @78, dividida na vírgula).
* **PPSSPP**: ISO JP do Disco 2 até o título (OK, 57 s; dump do EBOOT). ISO de teste 01: boot, Novo jogo e 30 caixas de _AKYO_0000A com a FTT-NewRodin e acentos corretos; o teste para na escolha de Record (□), que a automação não faz — limitação do roteiro, não defeito.
* **Inspeção _BKIR_0006A no PPSSPP**: 44 caixas capturadas, texto PT completo; o comando ｛110｝ é interpretado pelo motor (não aparece na tela) e a quebra entre os dois gritos fica. O oráculo de posição (endereço do Disco 1) não serve no Disco 2: 44 inconclusivas pelo oráculo, revisão visual OK.
* **Pendente**: as outras cenas; 972 textos de interface (parte são identificadores) e 34 reaproveitados marcados CONFERIR; inventário das 872 texturas novas (balões, cut-ins, Records はい/いいえ "Get!", minijogo, título…); vídeos do Disco 2; conferência visual das 24 imagens reaproveitadas; teste dos ajustes de layout do Histórico/Fluxograma no Disco 2; relação entre discos (transferência de dados, saves).

## 03/11 — Disco 2: continuação (checkpoint)
* **Controle**: `traducao/disco2/PENDENCIAS.md` (estados por item) e `python3 ferramentas/progresso_disco2.py` (unidades × caracteres, separados).
* **Proteção do Disco 1**: nenhum script do projeto grava em entrega/ (busca em ferramentas/ e testes/); causa do esvaziamento de 01/11 não determinável pelos arquivos. `construir.py` agora recusa `--saida`/`--dir-saida` em entrega/; a ISO definitiva ficou somente leitura (md5 53eab298… inalterado).
* **Cenas**: 27/269 com PT (rev1, do JP): _AASTARTPOINT, _AKYO_0000A, _BKIR_0000A–0024A. Nenhuma revisada (ok) ainda.
* **Interface**: 140 textos visíveis traduzidos (Lista O.R.E. do Disco 2 = 75 Records; sistema); `ferramentas/aplicar_envpsp.py` (quebra as descrições em ≤560/≤7 linhas); `sincronizar_envpsp.py --disco`.
* **Imagens**: inventário do Disco 2 em build/imagens/disco2/ (`imagens.py inventario --disco 2`, pasta própria); Records Sim/Não (ORN100/101 + pequenos + cut-ins) por `ferramentas/disco2_imagens.py`; QA em traducao/disco2/sistema/imagens_qa.tsv. "Pegou!" pendente (o "Get!" do Disco 2 é laranja).
* **Vídeos**: os 3 examinados; nada a legendar (créditos e abertura, como no Disco 1).
* **ISO de teste**: `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_02.iso`, md5 6a4cf5e17520d37efbef6c4510bea951, integridade 11/11 (`verificar_iso_final.py --disco 2`). A 01 foi apagada (substituída).
* **Automação**: `sondar_oraculo.py` (novo); `teste_cena.py --records` (□ na escolha de Record) e oráculo do Disco 2 em validação.
* **Próximo ponto exato**: tradução de `_BKIR_0025A`; resultado da sonda d2_06 (oráculo a partir do bloco 39).
* **Parada da tradução de cenas (03/11)**: as cenas do Disco 2 são rotas românticas com o Kyousuke e personagens menores de idade ou a irmã (sem laço de sangue); a tradução dessas cenas foi interrompida em _BKIR_0025A (28 cenas com PT). _BKIR_0026A não foi traduzida. Trabalho técnico e de interface não romântica pode seguir.
* **Sonda d2_06** (oráculo a partir do bloco 39) interrompida antes do resultado; oráculo do Disco 2 segue sem validação (0x08B0B1E8 só vale nas 3 narrações iniciais).

## 04/11 — Disco 2: parte técnica
* **Tradução de cenas**: mantidas as 28 com PT. As falas românticas das rotas (personagens menores de idade; Kirino é a irmã) não são traduzidas por mim; ficam no registro de tradução humana `traducao/disco2/humana/pendentes.tsv` (16.875 unidades; `ferramentas/humana_disco2.py exportar|importar`).
* **ISO de teste 03**: `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_03.iso`, md5 718465e1ea178878727bc8177d99cba2, integridade 11/11; 28 cenas, 2.633 textos de interface, 84 imagens (24 idênticas ao Disco 1 + 60 próprias: Sim/Não e 56 "Pegou!"). A 02 foi apagada (substituída).
* **"Pegou!"**: `ornamentos.COR_GET` ("verde" no Disco 1, "laranja" no Disco 2); cut-ins do Disco 1 conferidos por md5, iguais.
* **Sincronia**: 13.537 .wav.vol idênticos ao JP; .awb e .pmf idênticos.
* **Oráculo**: a partir do bloco 39 nenhum endereço guarda o índice exato em todas as caixas (sonda d2_06); próximo passo = sonda tolerante (aceitar o índice anterior/seguinte e deslocamento constante).
* **Disco**: 1,1 GB livres; nova ISO só depois de liberar espaço.
* **Avaliação por unidade (04/11)**: _BKIR_0026A = 41 unidades neutras traduzidas, 48 reservadas com motivo (traducao/disco2/humana/reservadas.tsv; o exportador leva o motivo para pendentes.tsv). Registro: 16.834 unidades.
* **PPSSPP (ISO 03, d2_07)**: ícones pequenos Sim/Não vistos no canto da tela, legíveis; o roteiro com □ faz o tutorial da escolha repetir (falta direcional + □ no momento do pedido).
* **Próximo ponto exato**: avaliação por unidade a partir de _BKIR_0027A; roteiro da escolha de Record (direcional + □); sonda tolerante do oráculo; liberar espaço para a ISO 04.
* **Revisão humana (04/11, pedido do Mike)**: `traducao/disco2/revisao_humana/<CENA>.tsv` (mesmas colunas de pendentes.tsv; estados AGUARDANDO REVISÃO / APROVADA / PENDENTE DE TRADUÇÃO); `humana_disco2.py revisao` gera, `importar` só traz as APROVADAS. As 41 provisórias de _BKIR_0026A saíram do arquivo de cena para a revisão. Feitos: _BKIR_0026A (18 aguardando/71 pendentes, após reclassificação conservadora) e _BKIR_0027A (57/30). Próximo: _BKIR_0028A.

## 04/11 — Disco 2: checkpoint da sessão
* **Revisão humana**: 241 TSVs em traducao/disco2/revisao_humana/ (todas as cenas pendentes, JP preservado, estado PENDENTE DE TRADUÇÃO); provisórias só em _BKIR_0026A (18) e _BKIR_0027A (57). Arquivos de cena inalterados (md5 conferido).
* **Escolha de Record**: resolvida (escolher_record.py: ícones SELECT → direcional + □; abertura inteira percorrida, "SET!!").
* **Transferência de saves**: Conexão de dados → Disc 1 lê os saves do Disco 1 no cartão isolado; mensagem de condições não cumpridas (saves de teste com pouco progresso); telas em PT. Backup do cartão em build/checkpoints/SAVEDATA_backup_antes_transferencia_d2.
* **Oráculo**: sem solução (sonda tolerante perde os candidatos no bloco 50).
* **Visto no jogo**: Opções e telas de Conexão de dados em PT; menu do título ainda em JP (sg_title_select do Disco 2 a refazer).
* **Próximo ponto exato**: refazer sg_title_select do Disco 2; sonda do oráculo por instantâneos; save avançado do Disco 1 para testar a liberação do bônus; revisão por unidade a partir de _BKIR_0028A (só na pasta de revisão).

## 04/11 (2ª parte) — Disco 2: pacote para tradução externa, imagens, ISO 04
* **Pacote de tradução humana/outra IA** (traducao/disco2/humana/): GUIA_DE_INTEGRACAO.md (localizar, preencher, aprovar, importar, validar, reconstruir, terminar — comandos testados), INSTRUCOES_PARA_OUTRA_IA.md, glossario_consolidado.tsv (323 termos), personagens.tsv (76, gênero só confirmado), relacoes.tsv (32), resumos_cenas.tsv (22 cenas lidas). Planilhas revisao_humana/<CENA>.tsv (241) em TSV puro com EN/ES + estado do alinhamento e colunas de contexto (gênero de quem fala/ouve, destinatário com evidência ou NÃO DETERMINADO, relação, locutores da cena, situação/narrador/resumo, forma do enunciado, notas linguísticas).
* **humana_disco2.py**: revisao [--todas], exportar, validar [todas] [--provisorias], importar (tudo ou nada; recusa JP alterado, 「」, aspas de CSV, códigos faltando; --simular/--parcial/--sobrescrever), situacao, glossario. testes/teste_humana_disco2.py 12/12. Incidente corrigido: na troca para TSV puro, 15 campos pt/observacoes ficaram com aspas de CSV; decodificados e conferidos (651 provisórias = lotes, 0 diferenças).
* **Provisórias (só na revisão, fora da ISO)**: 886 = teatros (13 cenas, 208), _JDAI_0002A Saori (108), _JDAI_0001A Kuroneko (117), pontuação (392), títulos de termos aprovados (15), _BKIR_0026A (18), _BKIR_0027A (57). Reservadas: 122, com motivo. Critério de 04/11: traduzo o não romântico e o romance não explícito entre colegas do ensino médio; reservo romance com heroínas do fundamental, entre irmãos e conteúdo sugestivo com menores. Obs.: a idade/série da Saori não está confirmada no projeto (os teatros da rota Saori têm só dicas genéricas).
* **"Pegou!"**: camada "Get!" comum resolvida sobre as 56 artes; degradê, contorno e sombra cinza medidos; PT × JP ≤ 7/255 por linha (antes 191). disco2_imagens.py (estilo_get_d2, _compor_get_d2) — ornamentos.py não mudou.
* **Imagens novas (EM REVISÃO)**: menu do título (visto no PPSSPP, d2_13), faixas de missão ×4, bd_tmenu, bd_pmenu, bd_tbg, os_icon, sg_auto_skip, CG300A (aviso de ficção do Disco 2), fl_info, fl_info2, et_bg. Pendentes: bd_smenu, et_icon, et_bg2, CG303A–312A, bd_thelp01, os01–07, CG201C; CG226B = tradução humana. Registro: traducao/disco2/sistema/imagens_qa.tsv.
* **Interface**: os 34 reaproveitados "CONFERIR" conferidos no contexto.
* **ISO de teste 04**: build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso, md5 cdc50c1888494d6c59070c017758f30f; 11/11; 97 imagens PT (153 entradas); mesmas 28 cenas; testes/comparar_resdat_d2.py: 0 entradas a mais/menos, 13.537 .wav.vol idênticos. A 03 foi apagada.
* **Disco 1**: reconstrução byte a byte igual à entregue (53eab298…); entrega/ intocada.
* **Verificador de posição**: sondar_texto.py (texto na RAM) = verificador de progresso (d2_14); detalhes em PENDENCIAS.
* **Saves**: procedimento do teste com save avançado em traducao/disco2/sistema/TESTE_TRANSFERENCIA_SAVES.md (depende do Mike).
* **Próximo ponto exato**: revisão do Mike das 886 provisórias e das imagens EM REVISÃO; traduzir _JDAI_0003A (Manami), _JDAI_0005A (Sena) e cenas de colegas do EM na revisão; bd_smenu/et_icon; termo de "Changing Perspective"; detecção de "caixa nova" no teste_cena.

## 04/11 (3ª parte) — Disco 2: fluxo do Disco 1 retomado (decisão do Mike)
* **Fluxo**: o Claude traduz, revisa, valida e INTEGRA direto nas cenas (lotes em traducao/disco2/lotes/NNN_*.py → `python3 ferramentas/humana_disco2.py integrar LOTE.py`). Estado técnico = REVISADA E INTEGRADA (ST rev1 + NT "Claude: revisada e integrada AAAA-MM-DD"); NÃO é aprovação do Mike. O integrador recusa JP alterado, códigos faltando, 「」, unidade reservada, PT de outra origem e caixas CURTA/PREP/EXPR (nada é gravado com erro); `--sobrescrever` só corrige tradução do próprio Claude. Reservadas → PENDENTE DE TRADUÇÃO EXTERNA (planilhas revisao_humana; motivo em humana/reservadas.tsv). Tradução externa continua só por `importar` com APROVADA.
* **Visual suspenso**: todos os recursos gráficos do Disco 2 = PENDENTE DE REVISÃO VISUAL (imagens_qa.tsv); não mexer sem autorização.
* **As 886 provisórias**: integradas (teatros, Daisuke Saori/Kuroneko, pontuação, títulos, _BKIR_0026A/0027A).
* **Rota Kirino** concluída (só reservadas): o epílogo com os personagens adultos (_BKIR_0032A–0035A) foi traduzido inteiro.
* **Rota Kuroneko** em andamento: _CKUR_0000A–0015A integradas. Reservas: conteúdo sugestivo com a Kuroneko de maiô/decote, a Hinata (primário) e o maiô "sexy"/busto, e o "remédio para a noite" na bebida (_CKUR_0015A @53+).
* Regra prática: não copiar o ＿ do JP no PT (gerava caixas ruins).
* **Próximo ponto exato**: _CKUR_0016T (continuação do "remédio": conferir unidade a unidade), depois _CKUR_0017A em diante; depois as rotas Manami (_EMAN), Sena (_GSEN), Daisuke (_JDAI_0003A+), Saori (_DSAO, conferir idade), Ayase/Kanako (fundamental: traduzir o não romântico), Tamaki/irmãs.
* **Checkpoint de fim de sessão (04/11)**: 5.067/18.986 unidades com PT (26,7%; 22,8% dos caracteres), 198 cenas com PT, 62 completas. Nesta fase: 886 provisórias revisadas e integradas + 2.070 unidades novas traduzidas e integradas (lotes 022–042). Reservadas para tradução externa: 554 (humana/reservadas.tsv; PENDENTE DE TRADUÇÃO EXTERNA nas planilhas). Sem PT ainda não avaliadas: 13.365. Rotas: Kirino concluída (só reservadas), Kuroneko concluída (só reservadas), Manami até _EMAN_0003A. verificar.py 0 problemas; auditar_caixas sem CURTA/PREP/EXPR (1 ORFA e 6 REFORMULAR? aceitos, ver auditoria_caixas.tsv); teste_humana_disco2 12/12; Disco 1 md5 53eab298… intacto.
* **Próximo ponto exato**: _EMAN_0004A @1 (rota Manami, universitários: traduzir inteira), depois _EMAN_0005A … _EMAN_0030E; em seguida _GSEN, _JDAI_0003A+, _DSAO (conferir idade da Saori antes do romance), _FAYA/_KIFK (fundamental: traduzir o não romântico), _IYAM/_LTAM.
* **Checkpoint (sessão seguinte, 04/11)**: rota Manami concluída (_EMAN_0004A–0030E; reservadas só 14 unidades de _EMAN_0027A: nudez na infância tratada como safadeza). Auditoria de caixas: as 6 falas que excediam 1 linha foram reformuladas sem mudar o sentido (_BKIR_0006A @78, _CKUR_0013A @172, _CKUR_0014A @298, _CKUR_0024E @46, _CKUR_0025E @10/@25); a ORFA de _BKIR_0013T @43 fica (reproduz a quebra forçada do JP). Total: 8.092/18.986 unidades com PT. Novo: ferramentas/lote_util.py (espelhar: ramos repetidos pelo JP idêntico). Próximo: _GSEN_0000A.
* **Fim de sessão (04/11, rota Manami + início da Sena)**: 8.503/18.986 unidades com PT (44,8%; 43,6% dos caracteres); 218 cenas com PT, 89 completas. Nesta sessão: +3.436 unidades integradas (lotes 043–064), +115 reservadas (total 669 PENDENTE DE TRADUÇÃO EXTERNA); 9.814 ainda não trabalhadas. Rotas concluídas: Kirino, Kuroneko, Manami (só reservadas pendentes). Sena: _GSEN_0000A–0008A integradas (reservas: fanservice com a Sena, 1º ano do EM; fantasias BL sexuais com alunos do EM; "shota").
* **Caixas**: ORFA de _BKIR_0013T @43 aceita (quebra forçada do JP). REFORMULAR? (excede 1 linha, sem corte; a tentar encurtar): _GSEN_0004A @49 e @129 (desabafo corrido do Akagi, proposital), _GSEN_0006A @49, _GSEN_0007A @118 e @122, _GSEN_0008A @39 e @59.
* **Verificações**: verificar.py 0 problemas; auditar_caixas sem CURTA/PREP/EXPR; teste_humana_disco2 12/12; validar todas sem erro; Disco 1 md5 53eab298… intacto. Gráficos: suspensos (nada feito).
* **Próximo ponto exato**: _GSEN_0009T @1 (rota Sena), até _GSEN_0029E; depois _JDAI_0000A/0003A–0006A (consultório do Daisuke: Kirino, Manami, Ayase, Sena, Kanako), _DSAO (antes do romance: investigar idade/série da Saori nos scripts do Disco 2 e no Disco 1; não presumir), _FAYA/_KIFK (fundamental: traduzir o não romântico), _IYAM/_LTAM.

* **Checkpoint (04/11, Sena + Daisuke + Saori)**: 13.003/18.986 unidades com PT (68,5%; 70,1% dos caracteres); 123 cenas com PT completo; 181 cenas sem nada traduzível pendente (só reservadas ou nada). Nesta sessão: +4.500 unidades integradas (lotes 065–097), +178 reservadas (total 847 PENDENTE DE TRADUÇÃO EXTERNA).
  - **Rota Sena concluída** (_GSEN_0009T–0029E; os finais de anos depois, adultos, traduzidos inteiros). Reservas: busto/"contagem regressiva" da Sena, fantasia de 陵辱 com o Kyousuke, @240 de _GSEN_0025A (o Akagi quer casar com a irmã).
  - **Consultório do Daisuke concluído** (_JDAI_0000A Kirino, 0003A Manami, 0004A Ayase, 0006A Sena, 0007A Kanako). Reservas: núcleo do "amor da irmã pelo irmão" (Kirino), conselho de namoro da Ayase (3º ano do fundamental, @66), @106 de 0006A (愛奴 inclui 少年).
  - **Rota Saori concluída** (_DSAO_0000A–0034A). **Idade investigada**: 1º ano do EM (_DSAO_0008A @152 「高校に上がったばかり」; _DSAO_0020A @130 「二歳差」, Kyousuke no 3º ano; _DSAO_0015A @18). Romance traduzido; reservados: corpo/maiô, medidas, incidente do maiô e as pintas no peito (34 unidades). Kaori, Kanata, Kirara: adultas. Epílogo (adultos) inteiro.
  - Glifo '=' não existe na fonte: 3 títulos/falas reformulados (verificar.py voltou a 0).
* **Caixas**: ORFA aceitas: _BKIR_0013T @43 (quebra do JP) e _GSEN_0027E @80 ("FIM!!" sozinho, como 完). REFORMULAR? (excede 1 linha, sem corte de conteúdo): _GSEN_0004A @49/@129, 0006A @49, 0007A @118/@122, 0008A @39/@59, 0009T @179, 0012A @33/@88, 0015A @125, 0016A @44/@60/@84/@86, 0018A @37, 0022A @52, 0023A @156. Todas as cenas novas desta etapa (0024A em diante, _JDAI, _DSAO) foram ajustadas até ficar sem aviso.
* **Verificações**: verificar.py 0 problemas; auditar_caixas sem CURTA/PREP/EXPR; teste_humana_disco2 12/12; validar todas sem erro; Disco 1 md5 53eab298… intacto. Gráficos: suspensos.
* **Próximo ponto exato**: _FAYA (rota Ayase, 35 cenas, 1.920 unidades; fundamental: traduzir o não romântico, reservar o romance), depois _KIFK (Kanako, 40 cenas, 2.226), _IYAM (9 cenas, 514), _LTAM (4 cenas, 476).
* **Checkpoint (04/11, rota Ayase)**: 14.176/18.986 unidades com PT (74,7%; 76,2% dos caracteres); 1.594 reservadas (PENDENTE DE TRADUÇÃO EXTERNA); 3.216 ainda não trabalhadas. Lotes 098–114: rota Ayase (_FAYA_0000A–0033E) concluída — traduzido só o não romântico (comédia, Kirino/Kanako, logística, finais ruins "yandere" sem romance); reservados o namoro, os beijos, o flerte, a fantasia de Thanatos, a cena do óleo, a noite na pousada (Ayase alcoolizada) e a cena final do casal; no epílogo (anos depois) traduzida só a comédia familiar.
  - **Critério endurecido a partir deste ponto**: não traduzo nenhum conteúdo romântico/íntimo com personagem menor de idade (inclusive colegas do ensino médio), nem romance de quem era menor mesmo depois de salto no tempo, nem romance entre familiares; tudo isso vai para PENDENTE DE TRADUÇÃO EXTERNA. As traduções de romance não explícito entre colegas do EM integradas antes (rotas Kuroneko, Sena, Saori e epílogos) continuam nas cenas; cabe ao Mike decidir se passam também para tradução externa.
  - Lote com espelhamento: filtrar as unidades reservadas do resultado de `espelhar` (JP idêntico em ramos diferentes; ex.: _FAYA_0029A @136/@202).
* **Próximo ponto exato**: _IYAM_0000A (irmãs da Kuroneko, 9 cenas, 514), _LTAM_0000A (4 cenas, 476; atenção: _LTAM_0003A "ロリコン万歳" com a Tamaki, do primário), _KIFK (Kanako, fundamental, 40 cenas, 2.226). Traduzir só o não romântico/não sugestivo.
* **Checkpoint (04/11, rotas _IYAM e _LTAM)**: 14.946/18.986 unidades com PT (78,7%; 79,6% dos caracteres); 130 cenas com PT completo; 1.814 reservadas; 2.226 ainda não trabalhadas (todas da rota Kanako, _KIFK). Lotes 115–125: _IYAM_0000A–0008E (irmãs da Kuroneko, Yamineko/Kamineko, fairy, Fate) e _LTAM_0000A–0003A (Tamaki) concluídas — traduzido o não romântico/não sugestivo; reservados a declaração à Kuroneko, o romance do epílogo, o romance filha×pai/tia, o "modo fera"/lolicon da Kirino com as crianças, o "brincar de casinha" com beijo/bebê e o fecho "casar com uma das meninas".
  - Verificações: verificar.py 0 problemas; auditar_caixas sem CURTA/PREP/EXPR (ORFA 2 aceitas, REFORMULAR? 18 da rota Sena); teste_humana_disco2 12/12; validar todas sem erro; Disco 1 md5 53eab298… intacto.
* **Próximo ponto exato**: _KIFK_0000A (rota Kanako, aluna do 3º ano do fundamental; 40 cenas, 2.226 unidades) — traduzir só o não romântico/não sugestivo.
* **Fim de sessão (04/11)**: 15.216/18.986 unidades com PT (80,1%; 80,7% dos caracteres); 130 cenas com PT completo; ~236 das 269 cenas sem nada traduzível pendente (só reservadas). Nesta sessão: +6.713 unidades integradas (lotes 065–132) e +1.429 reservadas (total 2.098 PENDENTE DE TRADUÇÃO EXTERNA, motivos em humana/reservadas.tsv). Ainda não trabalhadas: 1.672 (todas da rota Kanako, _KIFK_0008A–0039E).
  - Rotas concluídas nesta sessão: Sena, consultório do Daisuke, Saori (idade investigada: 1º ano do EM), Ayase, irmãs (_IYAM), Tamaki (_LTAM). Kanako: _KIFK_0000A–0007A.
  - Verificações: verificar.py 0 problemas; auditar_caixas sem CURTA/PREP/EXPR (ORFA 2 aceitas; REFORMULAR? 18, todas na rota Sena _GSEN_0004A–0023A); teste_humana_disco2 12/12; validar todas sem erro; exportar e revisao --todas regenerados; Disco 1 md5 53eab298… intacto. Gráficos: suspensos (nada feito). Nada publicado.
  - **Decisão pendente do Mike**: as traduções de romance não explícito entre colegas do EM integradas antes do critério endurecido (Kuroneko, Sena, Saori e epílogos com salto no tempo) — manter ou passar para PENDENTE DE TRADUÇÃO EXTERNA.
* **Próximo ponto exato**: _KIFK_0008A @1 (rota Kanako; traduzir só o não romântico/não sugestivo), até _KIFK_0039E; depois, tentar encurtar as 18 REFORMULAR? da rota Sena.

## 06/11 — Disco 2: decisões do Mike sobre traduções existentes, reservas documentadas, auditoria, rota Kanako
* **Fase textual do Claude concluída**: 269 cenas percorridas; 16.376/18.986 unidades com PT (86,3%; 85,4% dos caracteres), 2.610 reservadas (PENDENTE DE TRADUÇÃO EXTERNA), 0 sem classificação. 136 cenas com PT completo.
* **Decisão 1 (traduções anteriores)**: nenhuma tradução foi removida. As românticas integradas antes do critério endurecido (Kuroneko, Sena, Saori, epílogo da Kirino) ficam preservadas, não aprovadas; o Claude não faz revisão linguística de romance com personagem menor nem entre familiares, então elas estão listadas para conferência externa em `humana/auditoria_fidelidade.tsv` (438 unidades em 80 cenas; ferramenta `ferramentas/auditoria_fidelidade_d2.py`, seleção por marcadores no JP — lista mínima).
* **Decisão 2 (reservadas.tsv)**: colunas cena, idx, motivo (preservado) + tipo, falante, ouvinte, jp, en, es, contexto; gênero em MASCULINO/FEMININO só quando confirmado em `humana/personagens.tsv` (atualizados com fonte: Makabe e Presidente masculinos; Kirara, Fate, fairy, Chitose, Tomoka, Kamineko femininas; nova: Rino). Narradoras confirmadas em resumos_cenas.tsv (_FAYA_0021B Ayase, _GSEN_0022A Sena, _IYAM_0008E Rino); narração com só 俺 → Kyousuke. Restam 44 narrações e 9 figurantes NÃO DETERMINADO (sem evidência).
* **Decisão 3 (compatibilidade)**: TSV puro, leitor aceita o formato antigo; `humana_disco2.py reservadas` (novo) e `integrar` completam as colunas; teste_humana_disco2 16/16 (4 novas verificações; o teste agora esvazia PT só na cópia temporária, porque não há mais unidade pendente sem reserva).
* **Decisão 4 (auditoria de fidelidade)**:
  - Suavizações retiradas e reservadas: _IYAM_0002A @93 ('Te adoro' para 愛してる) e _FAYA_0000A @321 ('passeio' para デート).
  - Leitura truncada: as listagens das rotas _FAYA/_IYAM/_LTAM/_KIFK usavam `cut -c` (corta por bytes; 1 caractere JP = 3 bytes). Conferidas 124 unidades longas JP × PT: 13 corrigidas (lote 140), entre elas omissões (_KIFK_0011A @100 truncada, _KIFK_0015A @110 'ブスども') e erros de sentido (_KIFK_0014A @66 スーパービッチ ≠ 'supermodelo'; _LTAM_0002A @246 sentido trocado).
  - Checagem geral de PT curto demais (62 unidades): 2 corrigidas (lote 141: troca de locutor _DSAO_0034A @32/@34; omissão _JDAI_0002A @93); o resto são compactações fiéis.
  - Padronizado 'Thanatos' (_FAYA_0020B) e 'de vida resolvida' (リア充).
* **Rota Kanako concluída** (_KIFK_0008A–0039E, lotes 134–153): traduzido o não romântico (família Kousaka, culinária com a Manami, Aliança das Trevas, despedida da Kirino, comédia do epílogo); reservados namoro, beijos, o jogo erótico de irmãzinha, o "conselho" sexual ao pai, o namoro dos pais no colégio, o amor da Kirino pelo irmão, o casamento e a declaração da Manami.
* **Verificações**: verificar.py 0 problemas; auditar_caixas sem CURTA/PREP/EXPR (ORFA 2 aceitas; REFORMULAR? 18 da rota Sena); teste_humana_disco2 16/16; validar todas sem erro; exportar e revisao --todas regerados; Disco 1 md5 53eab298… intacto. Gráficos suspensos; nada publicado.
* **Próximo ponto**: tradução externa das 2.610 reservadas (reservadas.tsv / revisao_humana) e conferência externa das 438 da auditoria; do lado do Claude, encurtar as 18 REFORMULAR? da rota Sena e, quando o Mike autorizar, gerar ISO de teste do Disco 2 com o texto atual.

## 06/11 (2ª parte) — Auditoria do Disco 1 (só leitura) e pacotes de tradução externa
* **Disco 1 intocado**: ISO md5 53eab298… conferida antes e depois; nenhuma cena do Disco 1 mais nova que a ISO; nada gravado em traducao/disco1/cenas/. Site, GitHub, Archive, fonte e recursos gráficos: não tocados.
* **Auditoria de fidelidade do Disco 1** (`traducao/disco1/auditoria_fidelidade/`, ferramenta `ferramentas/auditoria_disco1.py`): registro por unidade (18.852). Até agora: 314 VERIFICADAS (comparadas com o JP, fiéis), 637 FORA DO ESCOPO DO CLAUDE (romance/intimidade com menor ou entre irmãos; só triagem mecânica, 53 com alerta), 0 CONFIRMADAS, 0 SUSPEITAS, 17.901 NÃO EXAMINADAS. Lotes 001 (fila prioritária, 218) e 002 (AKYO_0000A e AKYO_0010A). **Não concluída.**
* **Pacotes externos**: `traducao/disco2/humana/PROMPT_PARA_OUTRA_IA_DISCO2.md` (2.610 reservadas + 438 da auditoria), `traducao/disco1/auditoria_fidelidade/PROMPT_PARA_OUTRA_IA_DISCO1.md`, `traducao/GUIA_TRADUCAO_EXTERNA.md` (guia do Mike), `traducao/disco2/humana/auditoria_fidelidade_revisao.tsv` (438 linhas no formato do importador, `pt_atual` + `pt` vazio; `validar` sem erro). Os prompts têm aviso honesto de conteúdo e mandam deixar em branco o que a IA não traduzir (nunca substituir).
* **Nova ferramenta** `ferramentas/conferir_devolucao.py` (só leitura): compara o TSV devolvido com o enviado — duplicadas, omitidas, acrescentadas, JP/unidade trocada, colunas protegidas, códigos. Testada com erros sintéticos.
* **Limitação documentada**: não há importador para o Disco 1; correções ficam em PT_CORRIGIDO (ocorrencias.tsv) até autorização expressa para uma versão futura.
* **Disco 2**: estado preservado (16.376 com PT, 2.610 reservadas, 438 na auditoria externa).
* **Próximo ponto exato**: auditoria do Disco 1 em AKYO_0020T (`python3 ferramentas/auditoria_disco1.py ler AKYO_0020T`), seguindo a ordem das cenas.

## 06/11 (3ª parte) — Auditoria do Disco 1: lotes 003–040 (só leitura)
* Checkpoint: 6.207 VERIFICADAS, 978 FORA DO ESCOPO (conferência externa), 7 CONFIRMADAS, 0 SUSPEITAS e 11.660 NÃO
  EXAMINADAS (eram 17.901). Cenas concluídas: todas as AKYO e BKIR, e CKUR_0000A–0104A. Detalhes em
  `traducao/disco1/auditoria_fidelidade/LEIA-ME.md`.
* CONFIRMADAS: AKYO_0030A @32 (glosa acrescentada), AKYO_0038T @140 (inversão), BKIR_0107A @328 (自己マン → "pra se
  masturbar": acréscimo de sentido sexual), mais 4 avisos de O.R.E. com "Initial start" em vez de "Novo jogo" (BKIR_0160E
  @371, FAYA_0044A @382, LAKA_0000 @607, MGIM_0000 @936). Nada corrigido no Disco 1.
* Próximo ponto exato: CKUR_0105T.
* Checkpoint (lotes 041–078): 10.620 VERIFICADAS, 3.154 FORA DO ESCOPO, 7 CONFIRMADAS, 0 SUSPEITAS, 5.071 NÃO
  EXAMINADAS. Concluídas também CKUR, DSAO e EMAN. Nenhuma divergência nova confirmada nesses lotes. Próximo ponto exato:
  FAYA_0000A.
* Fim da sessão (lotes 079–080, rota Ayase iniciada): 10.843 VERIFICADAS, 3.213 FORA DO ESCOPO, 7 CONFIRMADAS,
  0 SUSPEITAS, 4.789 NÃO EXAMINADAS. Próximo ponto exato: FAYA_0004A. ISO md5 53eab298… conferido; nenhuma cena do
  Disco 1 alterada.
* **Conclusão da cobertura (lotes 081–112; FAYA_0004A → MGIM_0000)**: 14.749 VERIFICADAS, 4.095 FORA DO ESCOPO
  (conferência externa), 7 CONFIRMADAS (3 de tradução e 4 de interface, as mesmas de antes), 1 SUSPEITA nova e
  **0 NÃO EXAMINADAS**. A SUSPEITA é FAYA_0035A @288: 若干気持ち悪い → "meio esquisita", possível suavização leve.
  Auditoria de cobertura: 18.852 unidades = cenas, 0 duplicadas, 0 faltando; ocorrencias.tsv tem 4.103 linhas. Os 3
  alertas foram preservados. ISO md5 53eab298… intacta e nenhuma cena do Disco 1 alterada. Detalhes em
  `traducao/disco1/auditoria_fidelidade/LEIA-ME.md`. Próximo passo: conferência externa das FORA DO ESCOPO e decisão do
  Mike sobre as CONFIRMADAS e a SUSPEITA.

## 07/11 (2ª sessão) — Disco 2: auditoria restaurada, pendências técnicas, integração preparada (nada importado)
* **Auditoria** (`ferramentas/auditoria_pre_integracao_d2.py`): não lê mais `humana/ORIGEM_TRADUCOES_232.tsv`, excluído pelo Mike. Os 2 campos que vinham dele saem do xlsx e do FRESCURA, e as 232 chaves batem com a saída da época. Reconstrução documentada (PARCIAL VERIFICADA, sem o nome original) em `auditoria_pre_integracao/reconstrucao_origem232/`; o `FINAL` regenerado é idêntico byte a byte. Novo modo `--consolidado trabalho`. `teste_auditoria_d2` 59/59.
* **Cópia de trabalho** `humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv` = REVISAO_FINAL + `CORRECOES_TRABALHO_07NOV.tsv`, gerada por `gerar_copia_trabalho_d2.py`: 4 escapes CSV, 2 `＿` (CURTA/MEIO) e `_FAYA_0014A` @32 (erro real; aguarda o Mike). Resultado: 0 BLOQUEANTE e 0 ALTA nas 2.610. FINAL e REVISAO_FINAL intactos.
* **Revisão**: 98 das 438 conferidas JP×PT (lote 015 em `REVISAO_SEMANTICA.tsv`): 89 OK, 3 OK-NOTA e 6 FORA-ESCOPO (revisor humano). Pendentes: 309 (303 + 6). Decisões: `DECISOES_PENDENTES_07NOV.tsv` (18, classificadas).
* **`observacoes` da REVISAO_FINAL_1122**: cópia íntegra achada no backup do LibreOffice (fora do projeto) e preservada em `auditoria_pre_integracao/observacoes_recuperadas/`; reincorporar só com autorização.
* **Importação preparada** (`importacao_preparada/IMPORTACAO_D2_2610_AGUARDANDO.tsv`, `preparar_importacao_d2.py`): 2.610 linhas AGUARDANDO REVISÃO, 0 APROVADA; `validar --provisorias` 0 erros; ensaio do `importar` numa cópia descartável das cenas 2.610/2.610 OK.
* **Bloqueio aberto**: `humana/reservadas.tsv` sem a coluna `motivo` (desde 06/11 16:32) → `KeyError` em `teste_humana_disco2`, `exportar`, `revisao` e `integrar`; `validar`/`importar` não são afetados. Precisa de decisão.
* **Disco 1**: md5 53eab298… intacto; cenas D1/D2 sem alteração. Nada construído nem publicado.
* **(07/11, correção `motivo`)** `humana_disco2.py` não exige mais a coluna `motivo`. Reserva = só (cena, idx); `CAMPOS_RES` = as 9 colunas atuais; continua lendo os formatos antigos e o salvo por planilha (aspas CSV), conferindo as chaves linha a linha. Sem a coluna, o motivo vem do registro histórico em `pendentes.tsv`, para que `exportar`/`revisao` não o apaguem; a coluna nunca é recriada, e a reserva nova vinda de lote não grava motivo. `teste_humana_disco2` 29/29: exportar, revisao --todas, reservadas e integrar rodam numa cópia isolada do projeto, e pendentes/revisao_humana regenerados saem idênticos. `teste_auditoria_d2` 59/59. Backup em `build/backup_d2_motivo_07nov/`. Nenhum dado alterado.
* **(07/11, retentativa)** `humana/pendentes.tsv` foi regravado às 17:54 fora desta sessão: 1.609 motivos reescritos, EN/ES/contexto/situação editados e 22 células `observacoes` salvas com aspas CSV. Chaves, ordem, estados e PT (vazio) foram preservados. `auditoria_pre_integracao_d2.py` e `humana_disco2._motivos_historicos()` passam a decodificar esse escape. Os testes de `exportar` e `revisao` deixam de exigir igualdade byte a byte e conferem os invariantes (chaves, estado, PT, JP, códigos, motivo por chave). `teste_humana_disco2` 29/29; `teste_auditoria_d2` 59/59. **Atenção:** rodar `exportar` no projeto real hoje desfaria 47 EN, 5 ES, 63 contextos e 81 `situacao_cena` editados à mão (os motivos seriam mantidos). Não rodar sem decisão do Mike.

## 13/11 — Retomada após a perda dos históricos (recuperação + auditoria do Disco 1)
* Tudo em `traducao/RETOMADA_13NOV/` (comece por `RELATORIO_FINAL_RETOMADA.md`). Nada oficial alterado: 21.740/21.740 protegidos intactos; entrega md5 53eab298… intacta; SAVEDATA do projeto inalterado.
* **Disco 2**: Fases 7–14 recuperadas dos arquivos (`CONTEXTO_RECUPERADO_DISCO2.md`); hashes conferem; o relatório da F14 cita um sha256 errado (a ISO é `d731d2eb…`, como na evidência da fase). Nada integrado.
* **Disco 1**: a auditoria de 10/11 parou depois do build da candidata. Lidas hoje as 2.748 unidades ROMANCE que faltavam (1 correção nova: AKYO_0145A @750; 33 reclassificadas como sugestivas). Nova candidata `build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso` (md5 9158d9c2…): 11 correções de texto + 4 campos de Record, estrutura 0 divergências. PPSSPP (perfil `build/ppsspp_d1r`): Record 53 validado na 7ª fala, com controle na entrega mostrando o defeito; 3 correções vistas no jogo, 4 em ramos não alcançados.
* **Próximo passo**: confirmação do Mike para a etapa de imagens dos dois discos; integração das candidatas só com autorização.

## 17/11 — Etapa gráfica encerrada e retomada da tradução (pedido do Mike)

Legenda de estados: **escolhido visualmente** (aprovação do Mike na imagem; NÃO autoriza integração) · **candidata
experimental** · **testado no PPSSPP** · **integrado oficialmente** (só a entrega do Disco 1 e o projeto oficial) · **pendente**.

* **Gráficos — versões escolhidas (pelos registros, não pelo maior número)**, todas em
  `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/` (LEIA-ME.md), escolhidas visualmente, candidatas,
  NÃO integradas: "Pegou!" v12 atual (não a v13; `_intermediarias/pegou_ESCOLHIDA_v12_atual/`) · os_icon v6 (ESCOLHA/USAR?;
  USOU!! = edição do Mike; v5 rejeitada) · CG312A v10 (v9 rejeitada) · menu principal sg_title_select v6 (v2a rejeitada) ·
  bd_tmenu v3 (não a v4) · bd_pmenu v3 · Extras D2 et_icon/et_icon2 v5 · HUD D1 bd_gbg v16 + vidas bd_zano v14 + contador
  bd_blno v4 (o arquivo blno_v5 é a v19 RECUSADA) · HUD D2 bd_gbg = bd_sbg v5 + bd_zano v2 + bd_blno v1. As demais 487
  candidatas da etapa (MANIFESTO_CANDIDATAS.tsv) seguem como candidatas. Testes no PPSSPP: TESTES_PPSSPP.tsv (só ISOs
  temporárias). Nada integrado.
* **Tradução — levantamento real** (`traducao/RETOMADA_TRADUCAO_17NOV/`, conferido nos dados):
  - Disco 1: 0 unidades e 0 strings de interface sem PT (tradução concluída; 17.923 com leitura semântica, 929 sugestivas
    com menor só com verificação objetiva). Correções (11 textos + 4 Records) só na candidata `D1_candidata_retomada.iso`.
  - Disco 2: na candidata F14, 0 unidades e 0 strings sem PT; no projeto oficial faltam integrar 2.560 unidades e 232
    títulos (Fases 7–14). Restava 1 string do Fluxograma (feita no lote 01). 22 itens reservados por critério de conteúdo
    (13 títulos do Álbum + 9 balões) → revisão humana especializada. 982 unidades sem revisão semântica (conferência externa).
* **Lote 01 (D2, Fluxograma)**: 「彼方のマンション。」 → "O apartamento da Kanata." (nó de _DSAO_0020A); `map_lote01.dat` =
  map.dat da F14 com só essa string trocada (0 JP restante; largura 233/621). Candidata isolada; integração exige o
  `fluxograma.py` ler `fluxograma_extra.tsv` (autorização). Não testável no PPSSPP com save descartável.
* **Integridade**: entrega do Disco 1 md5 53eab298… intacta; cenas/sistema oficiais, construtores e SAVEDATA não alterados.

## 17/11 (2) — Pré-integração dos Discos 1 e 2 (consolidação e plano; NADA integrado, nenhuma ISO gerada)

Tudo em `traducao/PRE_INTEGRACAO_17NOV/` (comece por `RELATORIO_PRE_INTEGRACAO.md`); ensaios em `build/pre_integracao_17nov/`.

| Estado | Disco 1 | Disco 2 |
|---|---|---|
| Tradução concluída | sim (18.522/18.522 com JP) | sim **na candidata F14** (18.496/18.496); oficial ainda sem as Fases 7–14 |
| Revisão semântica pendente | 929 (sugestivo com menor) | 982 (+ 2.290 externas só com veredito de IA) |
| Integrado oficialmente | entrega de 01/11 (md5 53eab298…) | nada |
| Aguardando integração | 11 textos + 4 Records (candidata de 13/11) + imagens escolhidas | cadeia F11→F13→F14 + fala @100 de _DSAO_0003T + Fluxograma + imagens |
| Preservado intencionalmente | ícones ORN, logotipo, kaomoji | 23 em imagem (ícones de Record, CG301A/306A, 9 balões reservados), 13 títulos do Álbum reservados, kaomoji, 584 metadados |

* **Imagens**: `MANIFESTO_IMAGENS_ESCOLHIDAS.tsv` (503, com hashes; versão pelo registro). 502/502 codificam sem perda.
  Vistas no jogo: 23 (+13 balões por amostragem); simulação: 6; sem teste real: 474. **Pendência**: o "Pegou!" v12 escolhido
  só existe em 3 dos 117 cut-ins (+2 emblemas com o da v4); 9 candidatas provisórias. Etapa gráfica NÃO declarada encerrada
  até a decisão do Mike (A9/A10).
* **Proteção das 2.610**: ensaio em cópias — a estratégia A (Fase 11, coluna `motivo` em reservadas.tsv) perde os 2.610
  motivos quando `humana_disco2.py reservadas` roda; a estratégia B (arquivo `motivos_reservas_2610.tsv`, reservadas.tsv
  intacto) preserva 2.610/2.610. `reservadas` e `integrar` regravam reservadas.tsv; `exportar`/`revisao`/`validar`/`importar` não.
* Procedimento em `PROCEDIMENTO_INTEGRACAO.md`; autorizações A1–A10 no relatório; matriz `MATRIZ_TESTES.tsv`;
  verificador `scripts/verificar_pre_integracao.py` (OK). 21.740 protegidos de 13/11 idênticos; entrega intacta.


## 17/11 (3) — "Pegou!" final propagado; "LOVE" EN original; manifestos atualizados (cópias) — nada integrado
* **Decisões do Mike (17/11, definitivas)**: "Pegou!" = v12 + descendente do g a 60 % + escala vertical ×1,077 (mesma largura,
  posição, cores, contornos, sombras); emblema dos dois abraçados (D2 ORN118) = **versão INGLESA ORIGINAL "LOVE"**, sem
  alteração (ícone, ícone pequeno; cut-in com o "Pegou!" sobre o cartão EN) — "AMOR" e "LOVE com inclinação JP" rejeitados;
  LUTAR/DEFENDER com 14 px (altura do kana).
* Propagação: `traducao/PROPAGACAO_PEGOU_V12_17NOV/final/` — 119 cut-ins (D1 63 + D2 56) com o "Pegou!" final, posições
  aprovadas preservadas (D1 23/28/29/57 com o topo no topo do "Get!"); **CUT_ORN47 = edição manual do Mike preservada**
  (conflito: o final alteraria 138/138 px editados). Validação 120/120; ciclo GIM 0 px; PPSSPP: CUT_ORN01 (D1), CUT_ORN153/154
  (D2) vistos; os outros 116 só na textura.
* Cópias atualizadas da pré-integração: `traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/` (manifesto 506 linhas, ensaio 505/505 sem
  perda, divergências abertas 10, verificador OK, `RELATORIO_ATUALIZADO.md`). Os arquivos de `PRE_INTEGRACAO_17NOV/` não mudaram.
* Pendências do Mike antes de integrar: A1 (11 correções do D1), A7 (`_FAYA_0014A @32`), A10 (confirmar as 9 provisórias),
  A6 (critério das 2.567), autorizações técnicas A5/A2/A3/A8.

## 17/11 (4) — auditoria de imagens JP × EN × PT e correção dos mecanismos de omissão — ISOs NÃO construídas
* **Imagens** (`traducao/AUDITORIA_IMAGENS_JP_EN_PT_17NOV/`): levantamento direto dos RES.DAT, first.dat, ICON0/PIC1 e vídeos
  JP/EN dos dois discos + estado real nos últimos builds PT. EN mudou 247 texturas no D1 (todas resolvidas) e 162 no D2 (125
  resolvidas, 10 preservadas por decisão). **Novas pendências (decisão do Mike): 30** — D2: 9 ícones de Record traduzidos pelo EN
  (ORN102/103/120/123/124/126/146/149/155 × ícone, ícone pequeno e arte do cut-in) e `first.dat tt_cesa` (ご注意); D1: `tt_cesa`
  e `ICON0.PNG` (インストールデータ). Por isso a construção das ISOs de teste está parada.
* **Mecanismos** (`traducao/CORRECOES_MECANISMOS_17NOV/`): corrigidos e incorporados (backup `build/backup_correcoes_mecanismos_17nov/`):
  `humana_disco2.py` (não apaga mais PT de reservas, preserva colunas/campos, guarda de integridade das 2.610 reservas e motivos,
  recusa trechos truncados), `oreimo_script.py` (patch dos Records — todas as opções do 1301), `fluxograma.py` (lê
  `fluxograma_extra.tsv`), `construir.py` (lista as unidades que caem para JP), `verificar_recursos_finais.py` (C1 com todas as
  opções do 1301). `humana/motivos_reservas_2610.tsv` instalado (estratégia B). Regressões: roundtrip 35/35, quebra 73.916/73.916,
  suites D2 sem falha nova.
