# Índice de pendências — estado no encerramento da sessão de 01/12/2026

> **22/12/2026 — PROJETO RETOMADO (modo nuvem, ramo `arquivo-completo`; pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_22DEZ_RETOMADA_NUVEM_LOTES_1_2.md`).**
> A suspensão de 17/12 está encerrada e a ordem de apagar arquivos locais não vale mais. **Etapa L1, lotes 1 e 2: 119 falas aprovadas em 17/12
> aplicadas ao fonte** (50 propostas + 18 do T-6, agora ST ok + 51 de pontuação final; D1 16, D2 103):
> `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/aplicacao/LEIA-ME.md`. Testes sem jogo OK; **pendente na etapa local**: OBJ em memória
> (`teste_estado_d2_pos_A6.py` e `teste_dialogos_escala_100.py` completos). Nenhuma ISO; entrega do D1 intocada. **Próximo: lote 3** (17 propostas + 5 de
> pontuação a reavaliar, para aprovação do Mike) → L2 (1.901 falas do D2, 1.862 em BKIR) → L5 (travessão e reticências R-A).

> **17/12/2026, ≈ 23h — PROJETO SUSPENSO e arquivado (GitHub privado). Pendências exatas e próximo passo: `RETOMADA_COMPLETA_OREIMO.md` §7 e §15 (raiz).** As decisões da etapa 2 da auditoria linguística (17/12, 22h30) ficaram INICIADAS, NADA APLICADO.

> **17/12/2026 (noite) — auditoria linguística, etapa 2 (10 pontos do Mike):** T-5 confirmado (KIFK_0015A@108 mantida; conferência visual na ISO consolidada); 80 propostas por gravidade (`PROPOSTAS_v2`), 60 de pontuação final (310 conferidas uma a uma), norma do travessão T1–T7 (2.429 ocorrências, 198 para conferir), achado das reticências (D2 usa "......" no meio/fim em ≈ 3.850 lugares, contra o glossário; R-A/B/C), níveis escolares (sem contradição; recomendação A), T-6 com JP/EN/PT, plano L0–L7 (≈ 31.600 falas de leitura; reservas D1 FORA 4.073 + D2 G2 655 / G3 257 dependem do Mike); teste/ferramenta históricos REVERTIDOS (6/6 hashes; adendo em `AG/T5_APROVADO_17DEZ/`); nada aplicado, nenhuma ISO; G-12/G-13 adiados. Pasta: `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/etapa2/LEIA-ME.md`.

> **15/12/2026 — conferência dos 27 itens:** G-1 APROVADO (E5 D1 84 + D2 53; entra no 22NOV_aq). Pendência nova do G-11: ordem
> QUEBRA-BLOCOS / TROCA-ROUPA no `et_icon`/`et_icon2` do D2 (APROVADA 15/12 com o et_icon2; reservada para o 22NOV_aq: `AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`). G-2 (NOVO, sg_new D1/D2) APROVADO e encerrado; já contido nas linhas E5 do G-1. G-3: APROVADO em 15/12 na versão final (CAND4b sem o pixel G-4 (USOU!! pequeno e grande, D1/D2) APROVADO e encerrado em 15/12; já contido nas texturas finais do G-3 (sem entrada nova). G-5 (indicadores Auto/Pular, D1/D2) APROVADO e encerrado em 15/12, 20h06: versões finais de `AG/G5_INDICADORES_FONTE_EN_15DEZ/` (D1 85c1567b, D2 8f6d2e6b), reservadas para o 22NOV_aq (D2 linha 344; D1 só num novo build); PPSSPP na ISO de teste consolidada. G-6 (ORN120, D2) APROVADO em 15/12, 21h44: ícone 18/11 (l.540), pequeno traduzido (l.541), cut-in traduzido 30/11 + E5 A (l.453, md5 fe450e78), em `AG/G6_ORN120_FINAL_15DEZ/`, reservados para o 22NOV_aq. G-7 (ORN126) APROVADO e encerrado em 15/12, 22h13: recuo do JP (8,7 px; o "!" fora da área visível, aprovado assim; md5 b54684ea, l.546); pequeno (l.547) e cut-in de 30/11 (l.459) sem alteração; reservados para o 22NOV_aq. Derivados com o recuo do JP APROVADOS em 15/12, 22h28 (pequeno d3e8f95c, l.547; cut-in + E5 A a055e53e, l.459; `AG/G7_ORN126_DERIVADOS_15DEZ/`); reserva atualizada; G-7 definitivamente encerrado, resta o PPSSPP na ISO de teste consolidada. T-8 (Dicas): simulação dos 6 títulos longos do D1 rediagramada (título em 2 linhas, nada no pontilhado) em `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/`; diagramação APROVADA VISUALMENTE em 16/12; análise técnica `ANALISE_TECNICA_16DEZ.md`; teste em memória no PPSSPP feito em 16/12 (`AG/T8_DICAS_TITULOS_LONGOS_15DEZ/teste_memoria_16dez/`): descrição deslocada OK, título em 2 linhas NÃO suportado (limitação registrada); revisão do diagnóstico em 16/12 (`revisao_diagnostico_16dez/`): D1 5 títulos invadem (06, 08, 18, 46, 64), No. 22 não; D2 nenhum; investigação localizada (`INVESTIGACAO_TITULOS_LOCALIZADA_16DEZ.md`): sem EBOOT/fonte/encurtar não há solução localizada; única localizada = EBOOT (escala automática só no título que não cabe); simulação visual da C em `simulacao_alternativa_C_16dez/` (NÃO aprovada); nova proposta: título 0,82 em 2 linhas + descrição 0,7 deslocada 28 px (`proposta_titulo_2linhas_16dez/`; APROVADA VISUALMENTE em 16/12); diagnóstico do depurador (`DIAGNOSTICO_DEPURADOR_16DEZ.md`): título só em 0x6b9f8 (exclusivo das Dicas), U+000A sem efeito na lista/barra do Record, folga 2 px nos Nº 08/64; estratégia de patch AGUARDA AUTORIZAÇÃO (área do código ainda a provar); 17/12: CORREÇÃO EXECUTADA EM ISOs DE TESTE (`AG/T8_CORRECAO_COMPLETA_17DEZ/LEIA-ME.md`; D1 0a2dfc09, D2 f3275816; 165/165 páginas no padrão; 5 redações E4 aguardam decisão editorial); 17/12 (tarde): diagramação considerada satisfatória pelo Mike; 5 páginas revisadas (`AG/T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez/`; ISOs v2 D1 b676d4c6, D2 0c2d0a56); 17/12: v2 APROVADA VISUALMENTE e protegida em `AG/T8_APROVADO_V2_17DEZ/`; barra do Record (5 palavras-chave, 0 px × entrega) e OpenGL 2× (9 páginas) feitos; revisão linguística pedida antes do encerramento: candidata v3 em `AG/T8_REVISAO_LINGUISTICA_17DEZ/` (58 strings; ISOs v3 D1 5b8b5a68, D2 8a5781a0); 17/12 (tarde): **v3 conferida pelo Mike** (`PROMPT_MIKE_17DEZ_T8_CONFERENCIA_V3_REFINAMENTO_14.md`): diagramação satisfatória; **44 das 58 alterações APROVADAS** (incl. "Sete Estrelas do Norte" e "O famoso armário"); 14 refinadas na **v4** (`AG/T8_REFINAMENTO_V4_17DEZ/`: `CONFERENCIA_14_REFINAMENTOS.md` + 14 pares; ISOs v4 D1 9fdcd954, EBOOT = aprovado; D2 01c879fa; 14/14 no padrão); 17/12: T-8 APROVADO DEFINITIVAMENTE E ENCERRADO (`PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`): v4 = referência definitiva (165 páginas, 58 alterações, EBOOT do D1), protegida em `AG/T8_APROVADO_V4_17DEZ/` (somente leitura; procedimento de integração + `testes/teste_t8_dicas_aprovado.py`); reservado para o 22NOV_aq; nada promovido; 17/12: G-9 APROVADO (`PROMPT_MIKE_17DEZ_G9_APROVACAO_BD_THELP01.md`): PT corrigida de 20/11 (md5 2349a899) nos dois discos, protegida em `AG/G9_BD_THELP01_APROVADO_17DEZ/` e reservada para o 22NOV_aq (2 linhas); START verificado no D2 (s02: pausa congela, Continuar retoma; "Pausar o jogo" correto); pendente: tela Ajuda em sw 1× e GL 2× na ISO de teste consolidada do D2; 17/12: G-10 APROVADO (`PROMPT_MIKE_17DEZ_G10_APROVACAO_BOTOES_PAUSA_PENDENTE.md`): os 14 balões, somente leitura, reservados para o 22NOV_aq (14 linhas do D2); PPSSPP por amostra no teste consolidado. Pendência separada (adiada pelo Mike): botões/textos do menu de pausa do minijogo (G-12/AG20); escopo (17/12): revisão gráfica futura dos três botões, Continuar, Personagens e Título, não só do "ersonagens" cortado. G-11 ENCERRADO (17/12): bd_tbg V4 dos dois discos APROVADAS definitivamente ("a" de um andar e espaçamento do JP; D1 e47f4b13, D2 999efb95), protegidas em `AG/G11_BD_TBG_V4_APROVADO_17DEZ/` e reservadas para o 22NOV_aq (D1 linha nova; D2 l.352 no lugar da V3); sem ISO. G-13 ADIADO (17/12): B não aprovada; revisão gráfica futura em conjunto com o cartaz CG312A ("SALA DE CONSELHOS DE VIDA" em uma linha) e o pictograma do ícone CENÁRIOS EXTRAS (peso, proporção, legibilidade e acabamento equivalentes ao JP); kanji JP mantido temporariamente; B só como referência. Pendências gráficas adiadas: G-12 (três botões da pausa) e G-13 + CG312A. T-1 ENCERRADO (17/12): alternativa D aplicada no `_JDAI_0001A` @168/@169 do D2 (ST ok; `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`; `AG/T1_APROVADO_17DEZ/`); PPSSPP no teste consolidado. T-2 ENCERRADO (17/12, alternativa A): D1 3215/4545 "Pressione um botão" no `envpsp.tsv` oficial do D1 (`traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv`; `AG/T2_APROVADO_17DEZ/`; só num build novo do D1). T-3 ENCERRADO (17/12, alternativa A): "Comentários de CG 2" nas 6 ocorrências (só D1 3213 e D2 3253 alterados; `AG/T3_APROVADO_17DEZ/`). T-4 ENCERRADO (17/12, alternativa B): aviso 3214/3254 "※Neste estado, fazendo a "Conexão de dados" no Disc 2, / o "Bônus de conexão de dados" é liberado." (`AG/T4_APROVADO_17DEZ/`). T-5: **100 % APROVADO e aplicado** (`AG/PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md`): 368 falas do D2 sem ｛N：｝ + 2 ＿ retiradas; `AG/T5_APROVADO_17DEZ/`; reserva 22NOV_aq; regressão `testes/teste_dialogos_escala_100.py`; pendente: capturas reais (10 do AG22 + amostra; sw 1× e GL 2×) na ISO de teste consolidada do D2. Auditoria linguística geral D1+D2, 1ª etapa (`AG/AUDITORIA_LINGUISTICA_17DEZ/LEIA-ME.md`): varredura de 100 % (37.156 falas) + leitura manual de 572 falas do D2; **70 propostas** aguardando conferência (4 ALTA: L01 exemplo, L23, L24, L28); normas do travessão e do ponto final para decisão; nada aplicado; cobertura manual restante ≈36,6 mil falas. G-8 (ORN149 A27m4) APROVADO VISUALMENTE em 16/12; já no 22NOV_ap; animação/áudio no teste consolidado.
> do canto; `AG/G3_LETTERING_FINAL_15DEZ/`), reservado para o 22NOV_aq. Os demais itens:
> `AG/DECISOES_MIKE_13DEZ/LEIA-ME.md`.

> ## INVENTÁRIO DE FECHAMENTO — 12/12/2026 (item E do complemento de 12/12; substitui a leitura das atualizações abaixo, que ficam como histórico)
> Fontes de cada linha: `AG` = `traducao/AUDITORIA_GLOBAL_06DEZ`; ocorrências em `AG/OCORRENCIAS_06DEZ.tsv`; conferências em
> `AG/CONFERENCIA_MIKE_07DEZ/INDICE.md` (itens 1–19), `AG/CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/INDICE.md` e
> `AG/CONFERENCIA_MIKE_12DEZ_EDITORIAL/LEIA-ME.md`; cobertura em `AG/ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/LEIA-ME.md`.
>
> **1. Concluído (não reabrir).**
> - Finais em jogo normal: **D1 34/34, D2 30/30** (`AG/ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv`). Álbum do D1 100 %; Conexão de dados do D2;
>   os 7 Cenários extras (`_JDAI`) percorridos; ramo C do tipo 104 visto (18/18 falas, ramos A+B+C).
> - AG21 reproduzido na EXP e na ENTREGA do D1. AG19 aplicado; AG19b 4/4; USOU!! encerrado; A6 importada; E5 classificado; P01, P06, AG15 e AG17
>   decididos (manter como no JP); P02 e P09 sem defeito; AG11 resolvido; ORN149 encerrado (A27m4 formalizada).
> - Método de rotas por saves do próprio jogo (árvore + retomada), `d1_lote.sh` v7 (rota bloqueada não para o lote).
>
> **2. Defeitos comprovados ainda não corrigidos.**
> - **D1 (só na entrega 53eab298, que é intocável sem autorização):** AG21 (ALTA: Record 28 no `BKIR_0107A`@217 salta para `BKIR_0109E`;
>   correto na EXP do D1); AG16 (franja escura nos transparentes do lote "Pegou!"/cut-ins; corrigida na EXP do D1, 84 recursos); `--hud`
>   ("CUIDADO!" V13, ausente da entrega; presente na EXP); AG04 (os_icon antigo; o v6 vigente é limpo, falta build); P11 (texto do modo
>   pular 1 px fora); AG03 (degradê); subtítulo do bd_tbg antigo (o D2 tem a V3); AG14 (119 contornos de balão: `OREIMO_ANEL_LEGADO=1`).
> - **D1 e D2:** P04 (はい/いいえ na janela "Voltar para esta fala?": executável); AG20 ("ersonagen" na pausa do minijogo).
> - **D2:** AG22 (texto ampliado em 3 linhas passa do pé da caixa; 13/12: as 7 caixas vistas em jogo normal: 5 cortadas, que são
>   `_GSEN_0025A`@20, `_JDAI_0003A`@254/@528, `_GSEN_0016A`@58 e `_FAYA_0030A`@130, e 2 rentes e legíveis; `AG22_altura_escala_07dez/LEIA-ME.md` §6); P08
>   (comandos do Histórico fora da faixa); P05/P10 (NOVO e exclamações do USOU: halo/linha; corrigidos na EXP do D2 pela E5).
>
> **3. Correções experimentais aguardando aprovação (nada promovido).**
> - Lote E5 de transparências: D2 53 na EXP 0f8c3adc (+ ORN120/126 de fora), D1 84 na EXP 1ea0b2ba → conferência item 1.
> - AG20 (mancha alongada; ISO `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso`) → item 19. AG21 → só por build do D1.
> - Lettering ESCOLHER/USAR? v6 × CAND3 N1/N2/N4 (D-L1..D-L4, AG05/AG09/AG10) → item 3. Indicadores de modo P11 → item 5.
> - ORN120 pequeno + cut-in (item 6), ORN126 posição (item 7), bd_thelp01 (item 9), 14 degraus (item 10), et_icon + bd_tbg V3 no D1 (item 11).
> - Dicas O.R.E. AG06 (13 redações + 1 quebra + 6 títulos do D1, item 14); P08 "Trocar exibição" (item 15).
>
> **D-D1 (14/12, 22h46): decidido.** Reconstruir com E5+AG21+v6 como ISO de teste.
> - ISO `build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez.iso` (md5 1ea0b2ba), bit a bit igual à EXP do D1, com os testes OK
>   (`AG/DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`).
> - **PROMOVIDA em 14/12, às 23h17, com autorização do Mike:** entrega D1 = md5 1ea0b2ba, igual à EXP. A anterior (53eab298) está em
>   `backups/disco1/`; a ISO de teste foi apagada (G17dez).
> - Pendente só do Mike: publicação externa (o Archive tem a 53eab298) e as outras candidatas.
>
> **4. Verificações ainda necessárias (minhas, sem decisão do Mike).**
> - **Cobertura por fala — AUDITORIA FUNCIONAL ENCERRADA pelos critérios de 13/12** (14/12, 22h34; 153 partidas repetidas, 151 OK,
>   60.786 posições do traço, 0 fora; matriz `AG/COBERTURA_JOGO_D1_D2_v5_12dez.tsv`; detalhes `AG/ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/
>   CLASSIFICACAO_LACUNAS_13DEZ.md` §7.2):
>   - **D1 18.472/18.475** pela repetição validada pelo traço. As 3 restantes ficam registradas abaixo do limite de 3 falas por
>     partida: `BKIR_0125A`@205/206 e `FAYA_0042A`@208.
>   - **D2 18.427/18.681** pela repetição. Das 254 de fora, 251 estão fechadas por outro critério: 240 `_JDAI` e 9 do tipo 104 por
>     captura, 2 por código morto. As 3 restantes ficam registradas abaixo do limite: `_DSAO_0031A`@20 e `_IYAM_0003T`@53–56.
>   - Lotes de 14/12, todos no fim planejado:
>     - s127c: 9 partidas integrais;
>     - s129b: partida parcial do D2, passo 5e;
>     - s130: 1 partida integral;
>     - s131: árvore GIFG, 7 ramificações a partir de saves legítimos.
>   - Repetição corrigida em 13/12, à noite: consultas 1900 combinadas (5c), curto-circuito do E e Fuga sempre disponível.
> - **Automação (13/12):** `guarda_lotes.py` + `lote_destacado.sh` v2.1 (corrigido o GUARDA.pid velho). Encerramento até 01h00 (limite
>   01h05); fila; eventos sem `pgrep`; validado em `testes/teste_guarda_lotes.sh`.
>   - 14/12: estimativa da meia-noite corrigida; cenário J acrescentado. Suíte **10/10 (A–J)** em 14/12, às 22h41.
>   - Relatório do dia: `testes/visuais/etapaE_08dez/ENCERRAMENTO_20261214.md`.
> - AG22: as 7 caixas acima de 330 vistas em jogo normal (13/12). Variantes de formato calculadas (`AG22_altura_escala_07dez/LEIA-ME.md` §7:
>   forma 1 = ¶ com a escala do JP, todas ≤ 300). Falta só a decisão do Mike (T-5).
> - Ver no jogo, na ISO final, cada correção aprovada (regra 3: nada "validado" sem teste correspondente).
>
> **5. Decisões que são só do Mike.** **Índice único, com materiais, opções e consequências de aprovar ou rejeitar:
> `AG/DECISOES_MIKE_13DEZ/LEIA-ME.md`** (13/12; ids X-1, G-1…G-13, T-1…T-11, E-1/E-2, L-1). Lista resumida:
> - Conferência de 07/12, itens 1, 2, 3, 5, 6, 7, 8 (avaliação visual/animação/áudio do ORN149), 9, 10, 11, 12 (18 falas 104), 13 (2 falas
>   de depuração), 14, 15, 16 (13 títulos do Álbum do D2 em JP), 18 e 19.
> - Pacote editorial de 12/12 (6 itens: "Ninguém quem?" no `_JDAI_0001A`@169; "Aperte"/"Pressione um botão" no D1; "Comentários das CGs 2"
>   × "de CG 2"; "Disc 2"; "Bônus de Integração" × "de conexão de dados"; ícone et_icon2 「人生相談」).
> - AG22: forma da correção (quebra manual, ampliar só o trecho do JP ou escala menor). AG08 (datas AA/MM/DD).
> - Revisão editorial: 2.567 da A6, 43 da V4, 18 do tipo 104 em rev1; G4 14; G2 665 e G3 260 reservadas.
> - **D-D1:** reconstruir o D1 (e com qual escopo: E5, `--hud`, AG21, AG14, v6, P11, bd_tbg, itens editoriais) ou manter a entrega.
> - P04 (mexer no executável). Limpeza: as ISOs `estavel_*`, `TESTE_sem_ingles` e `base_jp_fonte_aprovada` (≈ 9,8 GB, únicas, só em parte
>   reprodutíveis) ficam até a decisão dele.
>
> **6. Trabalho necessário para o build final.**
> - D2: manifesto 22NOV_aq com o que for aprovado (coluna aprovacao_visual sem "CANDIDATA|aguarda|conferir|pendente|derivado"); A3
>   `PADRAO` atualizado; cenas com as decisões editoriais; `construir.py --base-jp` + A3 `--hud`; ISO `entrega/Oreimo_Disco2_PTBR.iso`.
> - D1 (se D-D1 autorizar): `construir.py` com as cenas oficiais (`OREIMO_ANEL_LEGADO=1` enquanto o AG14 não for autorizado) + A3 com o
>   manifesto aprovado + `--hud`; a correção do AG21 entra pelo construtor (já presente na EXP).
>
> **7. Regressões finais (sobre as ISOs finais).**
> - `testes/teste_roundtrip_disco1.py`, `testes/verificar_recursos_finais.py` (D1) e `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/verificar_recursos_finais_D2_04dez.py` (D2),
>   `testes/verificar_iso_final.py`, `ferramenta_a3/testes_a3.py` (32) + as 5 regressões gráficas, `testes/teste_area_segura_caixas.py`,
>   `testes/teste_estado_d2_pos_A6.py`, `testes/teste_quebra.py`, `ferramentas/auditar_caixas.py`, `ferramentas/verificar.py`, grafo E11
>   (0 erro, finais alcançáveis), comparação de áudio/vídeo com o JP e uma amostra no jogo de cada correção aprovada.
>
> **8. O que falta para cada disco ser considerado completo.**
> - **D1:** decisão D-D1. Sem build, a entrega continua com AG21, AG16, sem `--hud`, os_icon antigo, P11, bd_tbg antigo e as diferenças
>   editoriais. Com build: aprovações dos itens 1/3/5/9/11/14/19 e do pacote de 12/12 que tocam o D1, mais as regressões do §7.
> - **D2:** aprovações (§5), decisão e correção do AG22, revisão editorial das unidades rev1, fim da cobertura do §4, manifesto 22NOV_aq,
>   build final e regressões (§7).

> **08/12/2026, 20h45 — PAUSA PELO LIMITE SEMANAL (pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`). Retomar por `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`** (estado exato, checkpoints, próxima ação, comandos). Pedido de rotas de 08/12 continua EM ANDAMENTO: D2 15/23 fins e D1 13/34 fins em jogo normal (todas as partidas iguais ao roteiro); 1ª fase do D1 concluída (d1_01–d1_16, inclusive AG21 reproduzido na EXP); 2ª fase parada com segurança (PARAR_LOTE) depois do d1_17; guias da internet: prioridade da próxima sessão. Nada alterado em ISO oficial, manifesto, A3 ou tradução; nada promovido ou publicado.

> **Atualização 07/12, noite 4:** ramo C: lógica esclarecida, teste bloqueado (save real). AG19b 4/4 (concluído). Janela de Record do D1 vista nas 3 versões, sem franja nem halo. E11: escolha de rota, Instalar e áudio/vídeo do D2 (10/10). AG21: condição da 2ª entrada desconhecida. Pendentes: decisões do Mike (conferência v2 + complemento N3/N4, AG20, E5 do D1, AG21, AG22), save real para ramo C/`_JDAI`, rotas e finais completos em jogo. Checkpoint N4-1…N4-11.
> **Atualização 07/12, noite 3:** cut-ins do D1 vistos no jogo (a EXP tira a franja, sem halo novo). **AG21 novo (ALTA, entrega do D1, Record do BKIR_0107A)**. Verificador 14/17 explicado. E11: grafo estático OK nos dois discos; Cenários extras do D2 bloqueados (save do D1). Ramo C bloqueado. AG20: no D1 o minijogo não está no Extras, igual ao JP. AG19b: 3/4 vistas sem contato. **AG22 novo (D2, texto ampliado passa do pé da caixa; 1 cortado no jogo)**. Pendentes: decisões do Mike (conferência v2 + complemento N3, AG20, E5 do D1, AG21/escopo do D1), AG19b restantes (@72 = ramo de Record), E11 em jogo (rotas, finais, Instalar). Checkpoint N3-1…N3-11.
> **Atualização 07/12, noite 2:** AG19 aplicado. AG20 é candidata validada no jogo do D2 (aprovação do Mike). USOU!! encerrado. Há teste novo do D2 pós-A6 e a ISO EXPERIMENTAL do D1 (1ea0b2ba…), além do ramo A do tipo 104. Pendentes: decisões da conferência (arquivos N2_* + ZIP v2), AG19b (4 linhas marginais), cut-ins do D1 no jogo, ramo C (save real) e E11. Checkpoint Z1–Z12.

> **Atualização 07/12, noite:** **07/12/2026, noite — continuidade pós-ISO experimental (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_CONTINUIDADE_POS_ISO_EXP.txt`; checkpoint Y1–Y10):** a ISO experimental do D2 (md5 0f8c3adc…) é preservada como referência e não é promovida. 57 → 53: ficaram fora ORN118 ×2 e CUT_ORN120/126 (`traducao/AUDITORIA_GLOBAL_06DEZ/ISO_EXP_D2_07DEZ/CORRESPONDENCIA_57_53.tsv`). **Conferência completa:** `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ/INDICE.md` (19 itens, folhas padronizadas JP/EN/PT/candidata em 1:1 e ampliadas, capturas reais) e o ZIP `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ.zip`. USOU!!: a diferença de acabamento existe, mas é estrutural; a correção descaracterizaria a edição do Mike, então fica a versão atual (`E7_USOU_07DEZ/acabamento_07dez/`). AG19: a quebra automática do EBOOT PT está desligada e o construtor não parte palavra maior que a linha. Só 3 casos (todos no D2); `_KIFK_0015A`@108 cortado no jogo; candidatas com ＿ testadas no jogo e completas; não aplicadas. As 5 falhas do `teste_auditoria_d2` têm uma causa só: expectativas anteriores à integração (2.610 = 43 V4 + 2.567 A6, mais as 4 trocas da F13). Sem regressão (`TESTE_AUDITORIA_D2_DIAG_07DEZ/`). ISO base intermediária removida (reprodutível byte a byte; autorizado). Escopo da ISO experimental do D1: `CANDIDATAS_D1_07DEZ/LEIA-ME.md` §4. E11: minijogo, Álbum, Opções e Conexão de dados percorridos. Achado novo AG20: "ersonagen" cortado na pausa do minijogo (bd_pmenu v3). Indicadores com numerador/denominador em `INDICADORES_D1_D2_07DEZ.md`.

> **Atualização 07/12, tarde:** **07/12/2026, tarde — execução autorizada pelo Mike (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_EXECUCAO_INTEGRACAO.txt`; checkpoint X1–X10):** ISO EXPERIMENTAL do D2 gerada e validada: `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…). Ela traz as cenas oficiais (A6 + 18 falas do tipo 104) e o 22NOV_ap, mais 53 correções de transparência do E5 (manifesto experimental separado; A3 e 22NOV_ap intactos). Contra a 22NOV_ap só mudam o lote E5, os 18 blocos 104 e um nó do Fluxograma que estava em JP (AG18, agora PT). Regressões OK: A3 32/32, 5 gráficas, roundtrip 35/35, quebra. **No jogo** (OpenGL 2× em vídeo, JP × 22NOV_ap × EXP): a franja escura some no USOU!!, NOVO, Extras, Lista/Dicas e cut-ins "Pegou!", com 0 px mais escuros; software 1× idêntico. O tipo 104 aparece em PT na cena e no Histórico (ramo B). As 43 sem ST foram regularizadas como rev1 + NT (não é aprovação). E7: USOU!! vigente mantido, só a correção de transparência. D1: 84 candidatas de transparência prontas (simulação da A3 OK); reconstrução não autorizada. Decisões registradas: ORN118 sem alteração, ORN149 preservado, riscos "pressione start"/"Ir" como no JP. Pasta de conferência do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ/LEIA-ME.md`. Cobertura real: `traducao/AUDITORIA_GLOBAL_06DEZ/COBERTURA_SESSOES_07DEZ.md`.

> **Atualização 07/12, manhã:** **07/12/2026, manhã — E5 (transparências) CONCLUÍDO como classificação + candidatas; E6, E12 e E13 iniciados/registrados (checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`):** nenhuma ISO, manifesto, A3 ou arquivo oficial alterado. E5 (`traducao/AUDITORIA_GLOBAL_06DEZ/E5_TRANSPARENCIAS_07DEZ/LEIA-ME.md`): simulação bilinear 2× calibrada pelo P10, fundos claros e escuros; varredura de todas as 573 texturas PT ≠ JP; 209 classificadas. Achado AG16: o lote final "Pegou!" (30/11) tem transparentes (71,112,76), o JP tem branco → franja escura em OpenGL 2× (só simulação). Ação CORRIGIR proposta: D2 57 (46 cut-ins, os_icon P10, sg_new P05, bd_pmenu, et_icon ×2, CUT_PCUT03, ícones), D1 84 (só plano). Candidatas A/B só de paleta/transparentes: nenhum pixel visível muda; reencode pela A3 idêntico (0 falhas). ORN149 protegido (sem candidata). E6 (`traducao/AUDITORIA_GLOBAL_06DEZ/P01_P06_borda_inferior/E6_07dez/LEIA-ME.md`): o lixo da linha 40 = restos do al_bg.gim.gz no heap (AG17); nenhuma solução totalmente segura; candidata parcial de remap (alfa 90 → 13). E12: 14 degraus sem problema de transparência; CUT_ORN120/126 entram no AG16. E13: `traducao/AUDITORIA_GLOBAL_06DEZ/E13_PLANO_D1_07DEZ.md`. Pacote único de candidatas para a ISO de teste D2: `traducao/AUDITORIA_GLOBAL_06DEZ/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5 (build NÃO executado).
> - Decisões novas do Mike: D-E5a (os_icon B / CAND3 corrigida), D-E5b (sg_new A), D-E5c (lote AG16, 57 no D2), D-E5d (ORN118 LOVE), E6 (manter × experimento C na RAM × EBOOT), D-D1 (escopo do plano E13).

> **Atualização 07/12, 01h:** **07/12/2026, 01h — camadas 1 e 2 do plano de espaço EXECUTADAS (autorização do Mike, `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt`; checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`, C8–C9):** 16,10 GiB recuperados, livre 4,85 → 20,95 GiB; registro item a item (caminho, tamanho, hash, cópia preservada) em `traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_07DEZ/` (RELATORIO_EXECUCAO_CAMADAS_1_2.md + REGISTRO.tsv). Camada 1: 4 `build/saida_*` sem folha GPDA única + 685 `__pycache__` (11 `saida_*` com gráficos/OBJ únicos de outubro MANTIDOS, 2,09 GiB não realizados). Camada 2: 1 ISO idêntica à entrega D1, 1 WAV duplicado; venvs, `extraido/*` e pastas "Japan Disc 2" das 7 raízes de fase trocados por links simbólicos de pasta para a cópia preservada (sem hard links). Validação: 9/9 ISOs protegidas, backups C0/A6/E2B íntegros, manifesto 22NOV_ap/A3/envpsp D1 inalterados, OBJ em memória = F14 (exceto os 18 blocos 104 do _AKYO_0000A), A3 32/32, 5 regressões e teste_quebra OK; nenhum build. Camadas 3 e 4 NÃO autorizadas; Ollama (`ferramentas/tradutor_contextual/`) é ferramenta do projeto e foi preservado. Novas dependências: `build/venv`, `build/extraido/*` e a pasta original do Disco 2 JP alimentam as raízes; `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` é usada pelo `testes_a3.py` (N4). Também: 43 unidades com PT sem ST = "43 da V4" (integradas em 08/11; estado correto ≈ rev1, NÃO ok; proposta ST rev1 + NT não aplicada — `traducao/AUDITORIA_GLOBAL_06DEZ/INVESTIGACAO_43_SEM_ST_07DEZ.md`); ORN149: teste técnico já feito (sw1x + OpenGL 2×), falta só a avaliação visual do Mike + animação/áudio (`traducao/AUDITORIA_GLOBAL_06DEZ/ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md`). Próximo: E5 (transparências).
> - Pendências do Mike: ST rev1 + NT nas 43 (proposta); camadas 3/4 (não autorizadas); build da ISO de teste D2 pós-A6; conferência textual; avaliação visual do ORN149.

> **Atualização 07/12, 00h:** **07/12/2026, 00h — continuidade pós-A6 + auditoria de espaço (checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`, passos C1–C7):** nenhuma ISO gerada, nenhum build, nada apagado/movido/ligado/compactado. Prontos para o Mike: conferência textual (`traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md`: 18 falas 104, 2 de depuração, 13 títulos do Álbum, Dicas = 13 mudanças de redação + 1 quebra manual, 6 títulos longos do D1); estados de cobertura em separado (`AG/ESTADOS_COBERTURA_SEPARADOS_06DEZ.md`); indicadores D1/D2 por contagem (`AG/INDICADORES_D1_D2_07DEZ.md`); plano da ISO de teste D2 pós-A6, build NÃO executado (`AG/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md`); AG15 decidido (PARAM.SFO em JP = decisão de localização). **Auditoria de armazenamento** (`traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/PLANO_OTIMIZACAO_ESPACO.md`): projeto 108,7 GiB, livre 4,40 GiB, 39 ISOs = 54,3 GiB, duplicatas exatas 28,1 GiB; camadas sem dupla contagem 1 = 2,95 · 2 = 15,23 · 3 ≈ 5,7 · 4 = 49,73 GiB — aguardam autorização camada a camada. Próximo: E5.
> - Pendências novas para o Mike: autorização das camadas 1–4 do plano de espaço; autorização do build da ISO de teste D2 pós-A6.

> **Atualização 06/12, noite — etapa E:** **06/12/2026, noite — etapa E (checkpoint `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md`):** por autorização do Mike ("COMPLEMENTO — AUTORIZAÇÃO DA IMPORTAÇÃO TEXTUAL", `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_06DEZ_AUTORIZACAO_IMPORTACAO.txt`): (1) **importação OFICIAL A6 executada** — as 2.567 unidades do D2 (já traduzidas, consolidadas e auditadas nas Fases 8–14; NÃO eram traduções faltantes) estão nos arquivos de cena oficiais com ST rev1 e NT de procedência/grupo; autorização de importação ≠ aprovação editorial (G1 1.628 revisadas pela IA na F13, G2 665 só verificação objetiva, G3 260 reservadas a revisão humana, G4 14 aguardam o Mike); 18.986/18.986 com PT, 0 sobrescritas indevidas, 24 trocas previstas (patch 7 + 17 editoriais F13), OBJ em memória 269/269 = F14 = 22NOV_ap (`traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md`; backup `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/`); (2) **extrator corrigido para o tipo 104** nas ferramentas oficiais + as 18 falas no `_AKYO_0000A` (ST rev1, revisão do Mike pendente); D1 com OBJ idênticos; D2 muda só os 18 blocos (`traducao/AUDITORIA_GLOBAL_06DEZ/P07_falas_tipo104/integracao_oficial_06dez/LEIA-ME.md`); (3) E4/AG06 (Dicas O.R.E.): proposta completa, 157 páginas no perfil do ícone, NÃO aplicada (`traducao/AUDITORIA_GLOBAL_06DEZ/AG06_dicas_sobre_icone/revisao_E4/LEIA-ME.md`); (4) busca de textos ignorados: nada novo além do AG15 (título do PARAM.SFO em JP: decisão). Matriz de cobertura v2 (8 níveis + indicadores): `traducao/AUDITORIA_GLOBAL_06DEZ/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv`. Nenhuma ISO gerada ou alterada, nenhum build. Correção de registro: "build novo usaria a reserva EN" estava errado (o D2 usa --base-jp: sem PT → JP) e não se aplica mais.
> - Pendências novas/atualizadas para o Mike: revisão editorial das 2.567 (G2/G3/G4) e das 18 falas 104; D-AG06 (Dicas: requebra + 13 mudanças de redação + 1 quebra manual; corrigido de "14 mudanças"); D-AG15 (título do PARAM.SFO); ISO de teste D2 com A6 + 104 (+ AG06) para conferir no PPSSPP. D-A6 está DECIDIDA (opção a, importada).

> **Atualização 06/12, noite (etapa D CONCLUÍDA quanto à investigação) — nada formalizado, nenhuma ISO/manifesto/A3 alterado. Estado por ponto e lote de decisões: `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_GLOBAL_D1_D2_06DEZ.md` (§1 e §6).**
> - Confirmados no jogo: P04, P07 (ramo B; checkpoint slot05), P08, **P10** (D2, OpenGL 2×, fundo claro), **AG06** (Dicas sobre o ícone 128; proposta de requebra em `AG/AG06_dicas_sobre_icone/`, texto NÃO revisado).
> - P09: sem defeito técnico (pulsação de 250 ms do código; geometria igual à do JP). P11 §6: AA e integração OK; `sg_systex` sem defeito.
> - Lettering os_icon (ESCOLHER + USAR?): CAND3 N1 calibrada / N2 leve / N4 aberta, D1 e D2 (D2 também com o círculo do JP) — `AG/P03_P02_lettering_os_icon/candidatas_v21_06dez/LEIA-ME.md` (decisões D-L1..D-L4).
> - Auditoria global e matriz de cobertura (`AG/COBERTURA_JOGO_D1_D2.tsv`); **AG11**: 2.567 unidades D2 vazias nas cenas, em PT na ISO só pela F14 [corrigido em 06/12, noite: não eram traduções faltantes; o build novo usaria JP (--base-jp), não EN; IMPORTADAS oficialmente na etapa E].
> - Pendências que aguardam o Mike: decisões D-L1..D-L4, D-P10, D-P05, D-P11, D-P07, D-P08, D-AG06, D-P04/D-AG08, D-A6, D-ISO (ISO de teste para conferir as candidatas), D-D1 (build do D1); teste do ORN149 pelo Mike; ORN120, ORN126, bd_thelp01, 14 degraus (sem avanço); revisão editorial do D2 (0 cenas `ok`).
> - Não visto no jogo: Opções, Extras, Conexão, Instalar, finais, P07 ramos A/C, sessões do D1.

> **Atualização 06/12 (etapa D, continuação + COMPLEMENTO do Mike) — nada formalizado, nenhuma ISO/manifesto/A3 alterado:**
> - **ORN149 visto no jogo** (software 1×): cut-in, pequeno e ícone 128 = A27m4 — `traducao/AUDITORIA_GLOBAL_06DEZ/ORN149_PPSSPP_06dez/RELATORIO_ORN149_PPSSPP.md`. Falta OpenGL 2× e a conferência do Mike.
> - P08 **confirmado no jogo**: proposta "Trocar exibição" nos tokens D2 4205/4227/4256/4271 (= solução do D1) — `AG/P08_faixa_historico/`.
> - P11 + complemento item 3: bases do texto 1 px fora do EN nas 3 faixas, no D2 **e no D1 entregue**; candidatas D2 v2 e D1 (recomposta sobre o JP, que também restaura o degradê da faixa) — `AG/P11_modo_pular/DIAGNOSTICO_P11.md`.
> - Complemento item 1: o "acabamento antigo" é o os_icon do **D1 entregue**; o `d1_os_icon_v6` vigente já é limpo (falta um build do D1, que exige autorização) — `AG/P03_P02_lettering_os_icon/LEIA-ME.md` §1.
> - Complemento item 2: candidatas de lettering (meios-tons do JP; S/C/L/? do original; ESCOLHER com R de 6 linhas) para D1 e D2, folhas nos 4 fundos e métricas — mesmo LEIA-ME §2. Massa de branco quase igual à do v6 (USAR? +6–9 %); ficar realmente mais leve exigiria letras mais estreitas (caminho da v5 rejeitada) — decisão do Mike.
> - P04 reproduzido no jogo (e "Sim/Não" simulado na RAM); novos registros AG03–AG07 (degradê do D1, os_icon D1 antigo, quantização do círculo v6, **Dicas da Lista O.R.E. por cima do ícone 128**, lettering) em `AG/OCORRENCIAS_06DEZ.tsv`.
> - OpenGL 2× (vídeo, PT × JP): **P06 = P01** (o JP também tem a linha abaixo do "Go"); P05 compatível com a causa (NOVO escuro × NEW rosa); P10 inconclusivo (fundo preto); ORN149 visto também em OpenGL 2×; AG08 = datas AA/MM/DD herdadas do JP (ex.: 26/12/06 = 06/12/2026).
> - Decisões pendentes do Mike: P03 (ESCOLHA/ESCOLHER), lettering, P08, P11, P07, P04 (EBOOT), integração no D1 (os_icon v6, sg_auto_skip), ISO de teste para conferir tudo.

> **Atualização 06/12 (etapa D, EM ANDAMENTO) — 11 problemas novos relatados pelo Mike (capturas em `traducao/AUDITORIA_GLOBAL_06DEZ/referencias_mike_06dez/`), todos EM INVESTIGAÇÃO; nada confirmado, nada corrigido, nada formalizado. Checkpoint `PF/CHECKPOINT_06DEZ.md`; ocorrências `traducao/AUDITORIA_GLOBAL_06DEZ/OCORRENCIAS_06DEZ.tsv`.**
> - P01 (§2.1) risco horizontal escuro abaixo de "pressione start" (tela de título) — em investigação.
> - P02 (§2.2) altura tipográfica do "USAR" × "SET" original — em investigação.
> - P03 (§2.3) SELECT: "ESCOLHA" × "ESCOLHER" (termo) e tamanho visual — em investigação.
> - P04 (§2.4) janela "Voltar para esta fala?" com はい / いいえ em japonês — em investigação (texto/textura não traduzido; alcance a levantar).
> - P05 (§2.5) indicador "NOVO" com borda/halo claro × "NEW" — em investigação.
> - P06 (§2.6) traço fino escuro abaixo do botão "Ir" — em investigação.
> - P07 (§2.7) histórico com nomes (きりりん, くろにゃん) e falas em japonês (save do jogo anterior) — em investigação (lacuna textual/ramificação).
> - P08 (§2.8) comandos do Histórico escapando da faixa amarela/alaranjada (D2; corrigido no D1?) — em investigação.
> - P09 (§2.9) USOU grande × pequeno: refinamento e pareamento como o SET — em investigação.
> - P10 (§2.10) linha escura à direita das exclamações do USOU — em investigação.
> - P11 (§2.11) "modo pular" alto demais na faixa × EN — em investigação.
> - Continuam valendo as pendências anteriores (ORN149 no PPSSPP; ORN120; ORN126; bd_thelp01; 14 degraus; REPASSE_COMPLETO §13).

> **Atualização 04/12 (etapa B) — ISO de teste D2 GERADA e validada (04/12, autorização do Mike): `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (1.705.205.760 bytes; md5 0bd94f1dc7af0ccd9188523ae30e639b; sha256 a7e03d510409fdec897e9a9704b532838e0d377d053e38e3aeb6a396310a02f7); A3 manifesto completo 22NOV_ap + --hud sobre a F14 (F14 inalterada, md5 363bddc7…): 232 entram / 5 fora / 371 RES.DAT / 4 first.dat, = simulação; ORN149 nos 4 destinos = PNGs A27m4 (0 px); validação E1–E6 OK; nenhum OBJ alterado. Resumo `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/ISO_TESTE_D2_22NOV_ap.md`. **PPSSPP NÃO realizado** — roteiro `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md` §2.**
> - Pendências, em ordem: 1. **teste do ORN149 no PPSSPP pelo Mike** (ISO acima); 2. registrar o resultado (manifesto 22NOV_aq, coluna ppsspp); 3. ORN120 pequeno + cut-in (formalização); 4. ORN126; 5. bd_thelp01; 6. 14 degraus nos balões D2; 7. demais (REPASSE_COMPLETO §13). Cada uma aguarda o Mike.

> **Atualização 04/12 (fim da sessão), ORN149 A27m4 APROVADA DEFINITIVAMENTE E FORMALIZADA — manifesto VIGENTE 22NOV_ap
> (sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b), A3 `PADRAO = "22NOV_ap"`:**
> - O Mike aprovou definitivamente a A27m4 nos 3 formatos (ícone 4ea60f65…, pequeno 9a4d6f67…, cut-in A cdf09385…); B só experimental.
>   **Trabalho gráfico do ORN149 ENCERRADO** — nenhuma nova intervenção autorizada. Registro: `REC/ORN149_definitivos_A27m4_04dez/APROVACAO_DEFINITIVA_04DEZ.md`.
> - 22NOV_ap = 22NOV_ao (J, preservado) com só as linhas 482/550/551 trocadas (`IF/COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.md`). Testes 32/32,
>   5 regressões OK, simulações 3/0/4 e 232/5/371/4; só o ORN149 mudou (`FORMALIZACAO_22NOV_ap.md`). VALIDACAO_TECNICA +3, DECISOES_IMAGENS +1,
>   registros (STATUS, HANDOFF, DECISOES_MIKE, REGISTRO_APROVACOES, painel, LEIA-ME da A3) atualizados.
> - Conhecimento do ORN149 (reutilizável × específico): `PF/CONHECIMENTO_ORN149_04DEZ.md`. Retomada: `PROMPT_RETOMADA_04DEZ.md` (raiz),
>   `PF/REPASSE_COMPLETO_PROJETO_04DEZ.md`, `PF/CHECKPOINT_04DEZ.md`.
> - **Pendências, em ordem (cada uma aguarda o Mike):** 1. ISO de teste D2 (A3 `--aplicar --hud` sobre a F14); 2. PPSSPP do ORN149
>   (NÃO realizado; `PROCEDIMENTO_PPSSPP_ORN149.md`); 3. pequeno + cut-in do ORN120 (formalização); 4. ORN126; 5. bd_thelp01;
>   6. 14 candidatas de degraus pontuais nos balões D2; 7. demais (REPASSE_COMPLETO §13).
> - Progresso gráfico (sem mudança): D1 99,7 % / 99,7 %; D2 97,6 % / 98,4 %; total 98,8 % / 99,2 % (feito / pronto).
> - Os blocos de 04/12 abaixo (A27m4, A27m3 …) descrevem etapas anteriores; onde dizem "nada formalizado / vigente 22NOV_ao", estão superados.

> **Atualização 04/12, A27m4 (ORN149 — NADA FORMALIZADO; manifesto vigente continua 22NOV_ao, fbe8a97b…, com a J; A3 `PADRAO = "22NOV_ao"`):**
> - O Mike autorizou a correção exclusiva do (39,98), o px isolado do canal D–R da A27m3. Composição artística definitivamente aprovada;
>   esta é a última intervenção gráfica no ORN149.
> - **A27m4** = A27m3 + esse px: sha256 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6, md5 cf1c4e668e03bc4a5ce8369c4915a6d1.
>   - (39,98) 241,0,0,112 → 239,0,0,246 (mesmo critério dos 5 px: média dos vizinhos de contorno, cor existente; ROTTEN mediana 247).
>   - Exatamente 1 px × A27m3 e 6 px × A27m2; nenhuma cor nova; reprodutível.
> - **Consolidação** `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/`: auditoria **20/20 + 9/9**, 0 defeitos; folhas `m4_1`–`_10`;
>   SHA256SUMS/MD5SUMS (433 arquivos). A27m3, A27m2, K3.2 e J intocadas.
> - **Derivados CANDIDATOS:** pequeno 9a4d6f67… / eaed456c… (4 px × A27m3, junto do (39,98)); cut-in A cdf09385… / 6673d48b…
>   (só o (39,98)); B 1e4f1582… só como experimental; os 6 px de sombra dão os mesmos números.
> - Troca das 3 linhas só **preparada** (`PREPARACAO_FORMALIZACAO.md` da A27m4, substitui os da A27m3, da A27m2 e da K3.2).
> - **Aguardam o Mike:** 1. aprovação final da A27m4 e dos derivados; 2. autorização para formalizar; 3. ISO de teste e PPSSPP.

> **Atualização 04/12, A27m3 (ORN149 — NADA FORMALIZADO; manifesto vigente continua 22NOV_ao, fbe8a97b…, com a J; A3 `PADRAO = "22NOV_ao"`):**
> - O Mike autorizou a opção B: corrigir só os 5 px de canal vermelho apontados na auditoria da A27m2, sem nenhuma alteração artística.
> - **A27m3** = A27m2 + esses 5 px, pelo critério da K3.2 e pela régua do ROTTEN: sha256
>   84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90, md5 871a5a95e091a44653685500787c518a.
>   - Px corrigidos: (38,98) 11→252, (37,98) 111→255, (25,72) 109→228, (28,69) 111→243, (32,84) 162→255.
>   - Exatamente 5 px diferentes da A27m2, nenhuma cor nova, reprodutível.
> - **Consolidação** `IF/candidatas/d2/records/ORN149_definitivos_A27m3_04dez/`: auditoria **20/20 + 9/9**, 0 defeitos; folhas `m3_1`–`_10`;
>   SHA256SUMS/MD5SUMS. A27m2, K3.2 e J intocadas.
> - **Derivados CANDIDATOS:**
>   - pequeno 48324bca… / 5bbe0aee…;
>   - cut-in A 881069bf… / 80d7905c…;
>   - B d20faf1a… só como experimental;
>   - os 6 px de sombra dão os mesmos números da A27m2.
> - **Observação apresentada, não alterada:** (39,98) α 112 ficou isolado abaixo do furo fechado; pela régua não é defeito (mínimo 104).
> - Troca das 3 linhas só **preparada** (`PREPARACAO_FORMALIZACAO.md` da A27m3, substitui os da A27m2 e da K3.2).
> - **Aguardam o Mike:**
>   1. aprovação final da A27m3 e dos derivados, e decisão sobre o (39,98);
>   2. autorização para formalizar;
>   3. ISO de teste e PPSSPP.

> **Atualização 04/12, consolidação (ORN149 A27m2 — NADA FORMALIZADO; manifesto vigente continua 22NOV_ao, fbe8a97b…, com a J; A3 `PADRAO = "22NOV_ao"`):**
> - O Mike aprovou definitivamente a **A27m2** como matriz artística final do ORN149, no lugar da J e da K3.2. O trabalho artístico do
>   ORN149 está encerrado.
>   - Matriz preservada byte a byte: sha256 cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca, md5
>     af4c623f9fef0055314d02c35f377d48.
>   - A K3.2 fica preservada como aprovada e superada; não entra no manifesto.
> - **Consolidação:** `IF/candidatas/d2/records/ORN149_definitivos_A27m2_04dez/` (LEIA-ME, RELATORIO_TECNICO com a evolução J → K3.2 →
>   A27m2, métodos §6, folhas `def_1`–`_11`, SHA256SUMS/MD5SUMS).
> - **Derivados CANDIDATOS**, sem aprovação registrada:
>   - pequeno 0a6eb740… / 547aef70…;
>   - cut-in A d3702c0b… / 72e1a97b…;
>   - B (e1a7daaa…) só como experimental; A mais fiel nos 6 px (21×79, 26,5×65,5, 27,4×83,6).
>   - Pequeno e cut-in A idênticos byte a byte às simulações.
> - **Auditoria técnica: 19/20 ok, 1 DEFEITO CONCRETO, matriz NÃO alterada.**
>   - Canais vermelhos entre letras pela régua do ROTTEN: furo (38,98) α 11 no D–R e descontinuidades (37,98), (25,72) e (28,69).
>   - Os quatro surgiram no render da A27 (na J eram 190/202/202/193). O (32,84) α 162 já vem da J.
>   - Ver `RELATORIO_TECNICO.md` §2.1 e a folha `def_9`.
> - Troca das linhas 482/550/551 só **preparada** (`PREPARACAO_FORMALIZACAO.md`, substitui a da K3.2). Contagens esperadas iguais às do ao:
>   32/32, 5 regressões, 3/0/4 e 232/5/371. Pré-validação: GIM 5, ciclo 0 nos três.
> - **Aguardam o Mike, nesta ordem:**
>   1. decisão sobre o defeito dos canais (aceitar ou corrigir; corrigir = matriz nova e nova aprovação);
>   2. aprovação do pequeno e do cut-in;
>   3. autorização para formalizar;
>   4. ISO de teste e PPSSPP (`PROCEDIMENTO_PPSSPP_ORN149.md`).

> **Atualização 04/12 (ORN149 — EXPERIMENTAL, NADA FORMALIZADO; vigente continua 22NOV_ao com a J):**
> - O Mike pediu para usar a **J** como base praticamente final e só **descer o PODRE e a caveira**, juntos e de leve.
> - Candidatas J_d2 / J_d3 / J_d4 (2, 3 e 4 px) em `IF/candidatas/d2/records/podre_lettering_J_desce_04dez/` (LEIA-ME, folhas, SHA256SUMS).
>   Recomendada: J_d2 (d79279cd…).
> - 2ª rodada (refino de posição): R1 / R2 / R3 em `IF/candidatas/d2/records/podre_lettering_J_refino_04dez/`. Recomendada **R2**
>   (f91d5453…): lettering 4 px abaixo e 2 px à direita, sem P mordido; caveira 4 px abaixo e 2 px à esquerda.
> - 3ª rodada: posição medida na referência do Mike (anexo 27, Paint) → A27 (`podre_lettering_J_anexo27_04dez/`); depois o pé do P
>   refeito pelo pé do R do EN → A27_peP (`podre_lettering_J_A27_peP_04dez/`, 03e90f80…).
> - 4ª rodada (refino localizado, intervenção mínima sobre a A27_peP): A27r (`podre_lettering_J_A27r_04dez/`, f00effbb…):
>   O mais regular (mesma área/ângulo), pé do P em "U", faixa acima do P pela J transladada; 0 px mudados fora da área local.
> - 6ª rodada: **A27m2** (`podre_lettering_J_A27m2_04dez/`, cbe8a72b…), a versão mais recente = A27m + os 4 px do 2º Paint do Mike
>   (1 no topo do D, 3 na base do O; ref. `referencias_mike/ORN149_ref_A27m_D_topo_O_base_04dez.png`); resto = A27m byte a byte.
> - 5ª rodada: A27m (`podre_lettering_J_A27m_04dez/`, cc82f7d1…) = A27_peP + O da A27r + os 19 px pintados
>   pelo Mike (haste branco-claro, topo do P; ref. `referencias_mike/ORN149_ref_A27peP_branco_P_04dez.png`) + fumaça do anexo 22 acima do P
>   refeita pelo fundo limpo + contorno vermelho contínuo cabeça × P + 3 px da borda da cabeça pelo EN; 0 px fora das áreas de correção.
> - Consolidação K3.2 intocada. **Aguardam o Mike:** a escolha da variante (e se substitui a K3.2), e depois derivados e formalização, cada
>   um com autorização própria.

> **Atualização 03/12, noite (ORN149 K3.2 — NADA FORMALIZADO; manifesto vigente continua 22NOV_ao, fbe8a97b…, com a J):**
> - O Mike aprovou definitivamente a matriz **K3.2** do ORN149 PODRE como nova matriz artística, no lugar da J (sha256
>   ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855, md5 176641e30ca0b90020081c66e1f058a6). O trabalho artístico do ícone
>   está encerrado.
> - Derivados CANDIDATOS (sem aprovação registrada): pequeno bf7ecc83… / 71e91f1b… e cut-in A f798e840… / 29c72474…. A variante B
>   (a28a45fe…) fica só como experimental.
> - Consolidação `IF/candidatas/d2/records/ORN149_definitivos_K3.2_03dez/` (auditoria `resumo_ok = true`).
> - Substituição das linhas 482/550/551 só **preparada** (`PREPARACAO_FORMALIZACAO.md`): manifesto novo, sem linha nova. Contagens esperadas
>   iguais às do ao: 32/32, 5 regressões, 3/0/4 e 232/5/371.
> - **Aguardam o Mike:** aprovação do pequeno e do cut-in A da K3.2; autorização para formalizar; ISO de teste e PPSSPP.
> - O resto das pendências fica como abaixo.

> **Atualização 03/12 (manifesto 22NOV_ao, VIGENTE; sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d):** Record **ORN149 PODRE**
> APROVADO DEFINITIVAMENTE pelo Mike nos três formatos derivados da matriz J ("família condensada"): ícone cb832959…, pequeno 64×48 b29dd4ae…
> (refino localizado) e **cut-in A** 9bc76ba4… ("Pegou!" camada limpa); a variante B fica só como alternativa experimental documentada; trabalho
> artístico encerrado. Consolidação `IF/candidatas/d2/records/ORN149_definitivos_J_03dez/` (`FORMALIZACAO_22NOV_ao.md`, `conferencia_final/`).
> 22NOV_ao = an com só as linhas 482/550/551 trocadas (`IF/COMPARACAO_MANIFESTOS_22NOV_an_x_ao.md`). A3 `PADRAO = "22NOV_ao"`; 32/32; 5 regressões OK;
> simulação ORN149 3 linhas/4 entradas OK; D2 completo `--hud` OK (**232** entram, 371 entradas — o "233" do plano estava errado: a linha 550 já
> entrava no an). Nenhum outro Record mudou; nenhuma ISO gravada. **PPSSPP NÃO realizado**: procedimento em
> `ORN149_definitivos_J_03dez/PROCEDIMENTO_PPSSPP_ORN149.md` (cena `_GSEN_0011A`, rota da Sena; bloco 143 = cut-in, 144 = concessão do Record,
> logo após o @140; janela de uso 172 → 193). Progresso: D1 99,7 % / 99,7 %; D2 97,6 % / 98,4 %; total 98,8 % / 99,2 %. Derivados que só faltam
> formalizar: 2 (pequeno + cut-in do ORN120). **Próximo:** ISO de teste D2 (A3 `--aplicar` sobre a F14) + teste do ORN149 no PPSSPP pelo Mike —
> aguardam autorização; depois pequeno + cut-in do ORN120, ORN126, bd_thelp01; 14 candidatas de degraus pontuais (D2) aguardam o Mike.

> **Atualização 02/12 (manifesto 22NOV_an, VIGENTE; sha256 6767f39faba9bad011cccd50a5554ece5f187c6210dabc8602f6e0d749015019):** Records ORN102 (ALUNA DO
> FUNDAMENTAL, distribuição tonal leve −6%) e ORN103 (ALUNA DO ENSINO MÉDIO, moderada −25%) APROVADOS DEFINITIVAMENTE pelo Mike — ícone, pequeno e cut-in
> (6 arquivos exatos da folha `IF/folhas/RECORDS_ORN102_ORN103_final_02dez.png`): fundo do JP (luz radial, cantos arredondados, cor do JP), marca numa
> linha (Saira ExtraCondensed 900, M corrigido, peso óptico D/A/O), cor da tipografia e sombra pelo JP, "Pegou!" definitivo recomposto ("sobre").
> 22NOV_am (sha256 46616ba4…) = 1ª formalização; o texto de aprovação de image_main/CUT acrescentado ao antigo continha "derivado" → a A3 os lia como
> pendentes; 22NOV_an corrige só o texto (arquivos idênticos). A3 `PADRAO = "22NOV_an"`; 32/32; 5 regressões OK; simulação D2 6 chaves/8 entradas OK;
> D2 completo `--hud` OK (230 entram). Progresso: D1 99,7 % / 99,7 %; D2 96,8 % / 98,4 %; total 98,5 % / 99,2 %. Derivados que só faltam formalizar: 4
> (pequeno + cut-in do ORN120 e do ORN149). **Em execução: ORN149 PODRE** — lettering reconstruído do zero sobre a arte limpa do Mike
> (`IF/referencias_mike/ORN149_arte_limpa_Mike_02dez.png`; referência tipográfica `ORN149_ref_tipografica_PODRE_02dez.png`), O e E do ROTTEN; só o
> ícone (pequeno e cut-in depois). Candidata de 02/12 "branco +0,75 px" (`candidatas/d2/records/podre_contorno_02dez/`) substituída por esse pedido.
> 14 candidatas de degraus pontuais em balões D2 continuam aguardando o Mike.


> **Atualização 01/12 (manifesto 22NOV_al, VIGENTE; sha256 b4ac11bc4105a2d61fd3eefb7ac6e6136e6b7c4002c59fd61b61af0f1e0a13c2):** KIFK_0028TD final (coluna original_jp completada) e KIFK_0030TA (traço à direita do
> último "o" = degrau na faixa de 1 px entre as zonas da faixa e do fundo) formalizados — os 9 reservados do D2 estão aprovados. Auditoria agora cobre os 91
> (BALOES_91; conferência 91/91 em `IF/auditoria_acabamento_01dez/conferencia_91.tsv`). Achado: mesmo degrau pontual em 14 balões JÁ APROVADOS
> (fronteira texto/miolo e bordas de espinho/cauda, 12–21 níveis) → CANDIDATAS `candidatas/d2/degraus_01dez/<N>_degrau_01dez.png` (folha
> `folhas/DEGRAUS_PONTUAIS_D2_14_01dez.png`), aguardam o Mike — a revisão dos balões do D2 só encerra depois disso. Cadeia: etapa 8 inclui degraus
> (`degraus_pontuais_01dez.py`); 5 regressões OK. Progresso: D1 99,7 % / 99,7 %; D2 95,2 % / 98,4 %; total 97,8 % / 99,2 %. Próxima pendência registrada:
> 8 derivados dos Records (formalização; folha `IF/folhas/RECORDS_DERIVADOS_102_103_120_149_pegou_final_30nov.png`).


> **Atualização 01/12 (manifesto 22NOV_ak, VIGENTE; sha256 739d33c32ae4f8ddb3dcdc2f403a9002b67df92feb929bfd426c7736d4b1df79):** acabamento final formalizado em 88 balões D2 aprovados (aprovações preservadas) +
> GSEN_0005TA APROVADO (linha nova). Os 106 px "letra/sombra" das fusões = 96 sombra + 10 botão □ (0 px de letra). Universo 91 = 90 auditados +
> **KIFK_0028TD**, excluído das auditorias de 01/12 porque sua linha no manifesto não tem `image_tukkomi/` na coluna original_jp (grupo "T. auditoria
> JP×EN×PT 17/11"); conferido agora: só 3 px (ilha de 2 px + ponto verde original do □ = JP) → candidata `acabamento_01dez/KIFK_0028TD_acab_01dez.png`
> (rascunho `_RASCUNHO_faixa_sem_defeito`), aguarda o Mike. A3 `PADRAO = "22NOV_ak"`; 32/32; 5 regressões OK; simulação 89 OK. Progresso: D1 99,7 % / 99,7 %;
> D2 94,8 % / 98,4 %; total 97,7 % / 99,2 %. **Próximo: KIFK_0030TA** (último reservado) e KIFK_0028TD.


> **Atualização 01/12 (manifesto 22NOV_aj intacto) — acabamento, 2ª rodada:** furo cinza do FAYA_0025TC (2 px α 0x16 no branco) corrigido (único nos 90);
> frestas: só fios de 1 px são preenchidos (parede ≈ 3 px, como CKUR_0016TC/GSEN_0001TC); vãos de 2 px = espaçamento natural pelo modelo do anel
> (FAYA_0013TC, FAYA_0025TB ×2, EMAN_0015TB e as pontas do GSEN_0005TB voltaram ao natural); paleta P8 sem acúmulo de erro (fusões ≤ 3 níveis, medidas da cor
> original; antes chegavam a 5). Cadeia final: etapa 8 (`acabamento_cadeia_01dez.py`); teste `testes/teste_acabamento_contorno.py`; 5 regressões OK;
> conferência 90/90. Candidata final = `acabamento_01dez/<N>_acab_01dez.png` se existir, senão `contorno_jp_01dez/<N>_contorno_01dez.png`. **Aguarda o Mike.**


> **Atualização 01/12 (manifesto 22NOV_aj intacto) — auditoria completa do acabamento dos 90 balões D2:** (1) contorno original intacto
> requantizado pela P8 (só ~16 % igual ao JP) → valores RGBA EXATOS do JP em 82.380 px nos 90 (`candidatas/d2/contorno_jp_01dez/`; fusão de paleta
> ≤ 3 níveis fora do contorno em 22); (2) ilhas (11 balões) e fios paralelos entre anéis ≥ 7 px (20 balões) corrigidos em 20 balões
> (`candidatas/d2/acabamento_01dez/`); entalhes em V de 3–6 px = junções naturais, preservados. CANDIDATA FINAL de cada balão =
> `acabamento_01dez/<N>_acab_01dez.png` se existir, senão `contorno_jp_01dez/<N>_contorno_01dez.png`. Conferência 90/90
> (`IF/auditoria_acabamento_01dez/conferencia_final.tsv`); 4 regressões OK. Folhas `ACABAMENTO_*_01dez.png`. **Aguarda o Mike.**
> Pendência técnica: a cadeia final ainda não tem a restauração do contorno/ilhas/frestas (etapa 8) — só nas candidatas.


> **Atualização 01/12 (manifesto 22NOV_aj intacto):** resíduo verde eliminado em candidatas: GSEN_0005TA v4 (`retoque_01dez/GSEN_0005TA_v4.png`,
> 82 px) e 20 aprovados (`candidatas/d2/residuo_verde_01dez/<NOME>_verde_01dez.png`); conferência 21/21; varredura dos 90 balões D2 (com as
> candidatas) = 0 resíduo; ponto verde do □ preservado. Regra: arte do balão correspondente ao JP → cor do JP; isolado no branco → branco vizinho;
> lettering/área limpa → curva laranja. Rascunhos `_RASCUNHO_curva_paleta`, `_RASCUNHO_jp_texto`, `_RASCUNHO_limpo_igual`. Cadeia etapa 7 atualizada;
> 4 regressões OK. Folhas `GSEN_0005TA_JP_EN_PT_1x_3x_6x_01dez_v4.png`, `GSEN_0005TA_residuo_verde_v4_trechos_01dez.png`,
> `RESIDUO_VERDE_D2_representativos_01dez.png`. **Aguarda o Mike.** Lista de 21 da auditoria = 20 aprovados + GSEN_0005TA (reservado).


> **Atualização 01/12 (manifesto 22NOV_aj intacto):** GSEN_0005TA v3 = v2 + 2 px esverdeados (173,57)/(173,58) f0f5d7/fc → fefefe/f8
> (`retoque_01dez/GSEN_0005TA_v3.png`; folhas `GSEN_0005TA_JP_EN_PT_1x_3x_6x_01dez_v3.png`, `GSEN_0005TA_residuo_12x_24x_01dez.png`) — aguarda o Mike.
> Auditoria do resíduo verde (`IF/auditoria_residuo_verde_01dez/`): 20 aprovados D2 com pixels G > R que não existem no JP (antisserrilhado claro da
> borda f0f5d7 e sombra escura 0b1305, mesmas coordenadas entre balões; 5 px isolados no branco em BKIR_0020TA, CKUR_0001TC, FAYA_0017TC, GSEN_0013TA ×2) —
> SÓ DOCUMENTADOS. Origem: P8 antes da conversão de cor + verde do limpar() do D1; cadeia final etapa 7 (`residuo_verde_baloes_01dez.py`);
> teste `testes/teste_residuo_verde.py`. GSEN_0005TA v3 ainda tem 82 px verdes no antisserrilhado da borda (mesma classe; documentados).


> **Atualização 01/12 (manifesto 22NOV_aj, VIGENTE; sha256 31658ea3d3c6a313a3c5a4aa115b8f43b686bab102a1895c37c052d81d0f02bf):** GSEN_0001TC V4 APROVADO (`retoque_01dez/GSEN_0001TC_v4.png`; v3 preservada).
> A3 `PADRAO = "22NOV_aj"`; 32/32; regressões OK. Progresso: D1 99,7 % / 99,7 %; D2 94,4 % / 98,4 %; total 97,5 % / 99,2 %. **Próximo: GSEN_0005TA**
> (`faixa_branca_01dez/GSEN_0005TA_v2.png`; folhas `IF/folhas/GSEN_0005TA_JP_EN_PT_1x_3x_6x_01dez.png`, `GSEN_0005TA_juncoes_01dez.png`): resíduo de 2 px
> esverdeado (f0f5d7/fc) em (173, 57–58) no branco — a decidir. Depois: KIFK_0030TA (último reservado).


> **Atualização 01/12 (manifesto 22NOV_ai, VIGENTE; sha256 13b3bc0470ffe238540c661b8f8a16eb2d4a0a9d1c14e0ce5077823ad83bdea0):** FAYA_0005TC V2 APROVADO. A3 `PADRAO = "22NOV_ai"`; 32/32; regressões OK.
> Progresso: D1 99,7 % / 99,7 %; D2 94,0 % / 98,4 %; total 97,3 % / 99,2 %. **Próximo: GSEN_0001TC** (`fundo_bordas_01dez/GSEN_0001TC_v3.png`;
> folhas `IF/folhas/GSEN_0001TC_JP_EN_PT_1x_3x_6x_01dez.png` e `GSEN_0001TC_juncoes_01dez.png`): fresta de fundo de 1 px entre os anéis de '…' e 'com'
> (x 151–152, y 62–72), igual à corrigida no CKUR_0016TC — aguarda decisão. Restam também GSEN_0005TA e KIFK_0030TA.


> **Atualização 01/12 (manifesto 22NOV_ah, VIGENTE; sha256 7d8a61d077c2dc68d4dc424476c9212e4bca1bc8a8c72461f749b51cfad9b662):** CKUR_0020TC V3 APROVADO (`fundo_bordas_01dez/CKUR_0020TC_v3.png`). A3 `PADRAO = "22NOV_ah"`;
> 32/32; regressões OK. Progresso: D1 99,7 % / 99,7 %; D2 93,6 % / 98,4 %; total 97,2 % / 99,2 %. **Próximo: FAYA_0005TC**
> (`faixa_branca_01dez/FAYA_0005TC_v2.png`; folha `IF/folhas/FAYA_0005TC_JP_EN_PT_1x_3x_6x_01dez.png`). Restam GSEN_0001TC, GSEN_0005TA, KIFK_0030TA.


> **Atualização 01/12 (manifesto 22NOV_ag, VIGENTE; sha256 5ab1ee7aa5b92d90a5db1add86374fb9c62388063d5093c85752bd21ab90b9b0):** degradê do fundo corrigido em 56 balões D2 aprovados (aprovações, anel e faixa
> preservados) + CKUR_0020TB V3 APROVADO. Candidatas: CKUR_0020TC, GSEN_0001TC, KIFK_0030TA (`fundo_bordas_01dez/<NOME>_v3.png`), FAYA_0005TC e
> GSEN_0005TA (`faixa_branca_01dez/<NOME>_v2.png`). A3 `PADRAO = "22NOV_ag"`; 32/32; regressões OK (0 faixa, 0 fio, 0 anel escurecido no manifesto).
> Progresso: D1 99,7 % / 99,7 %; D2 93,2 % / 98,4 %; total 97,0 % / 99,2 %. **Próximo: CKUR_0020TC** (`IF/folhas/CKUR_0020TC_JP_EN_PT_1x_3x_6x_01dez.png`).


> **Atualização 01/12 (manifesto 22NOV_af intacto):** fio/mancha branca no miolo translúcido FORA do lettering (mesma causa da faixa: P8 antes do
> ajuste do degradê). Auditoria `IF/auditoria_fundo_bordas_01dez/`: 56 de 84 aprovados + 4 de 6 reservados (CKUR_0020TB, CKUR_0020TC, GSEN_0001TC,
> KIFK_0030TA). 60 CANDIDATAS em `IF/candidatas/d2/fundo_bordas_01dez/` (`<NOME>_fundo_01dez.png` aprovados, `<NOME>_v3.png` reservados; conferência 60/60
> OK; rascunhos `_RASCUNHO_*`). Origem: cadeia final etapa 6; teste `testes/teste_fundo_bordas.py`. Folhas `IF/folhas/CKUR_0020TB_fundo_bordas_01dez.png`,
> `FUNDO_BORDAS_D2_representativos_01dez.png`. **Aguarda o Mike** (CKUR_0020TB v3 e as 59 demais). D1 não auditado nem alterado.


> **Atualização 01/12 (manifesto 22NOV_af, VIGENTE; sha256 83a08cd650551758c43bc2eb9f9c2e4e712db81e04f062e55c7043ae3eb5cb33):** CKUR_0016TC V3 APROVADO (`IF/candidatas/d2/retoque_01dez/CKUR_0016TC_v3.png`,
> md5 5236381f…; rascunhos preservados). A3 `PADRAO = "22NOV_af"`; testes 32/32; regressões OK. Progresso: D1 99,7 % / 99,7 %; D2 92,8 % / 98,4 %;
> total 96,8 % / 99,2 %. **Próximo: CKUR_0020TB** (`IF/folhas/CKUR_0020TB_JP_EN_PT_1x_3x_6x_01dez.png`), aguarda avaliação. Achado: fio de 1 px de
> branco mais opaco (α f5–f9 × e0 do JP) na linha 71, junto ao anel nas duas pontas (x 158–166 e 340–353), herdado da v1 (P8 + degradê, fora da área do texto).


> **Atualização 01/12 (manifesto 22NOV_ae, VIGENTE; sha256 c721447038ba3d76fcea3ad24eb2113a6479cdb5e22b3ddddd781017fd4e898e):** faixa branca corrigida nos 81 balões D2 aprovados (aprovações preservadas;
> anel contínuo preservado). Os 7 reservados seguem candidatas (`IF/candidatas/d2/faixa_branca_01dez/<NOME>_v2.png`, com anel + faixa). D1 intocado.
> A3 `PADRAO = "22NOV_ae"`; testes 32/32; `teste_anel_continuo` e `teste_faixa_branca` OK (0 balões D2 com a faixa no manifesto). Progresso: D1 99,7 % / 99,7 %;
> D2 92,4 % / 98,4 %; total 96,7 % / 99,2 %. **Próximo: CKUR_0016TC** (`IF/folhas/CKUR_0016TC_JP_EN_PT_atual_01dez.png`), aguarda avaliação.


> **Atualização 01/12 (manifesto 22NOV_ad, VIGENTE; sha256 4f20b831b45be79fd737f6ee4f62aa6cb5af351227cee7574fdacdf43015a654):** CKUR_0016TB V2 APROVADO (acabamento branco sem a faixa da quantização P8).
> Auditoria da faixa branca (`IF/auditoria_faixa_branca_01dez/`): D2 81 de 83 aprovados + 7 de 7 reservados com o defeito; D1 0 de 242.
> Correções = CANDIDATAS (`IF/candidatas/d2/faixa_branca_01dez/`: `<NOME>_faixa_01dez.png` aprovados, `<NOME>_v2.png` reservados; conferência 89/89 OK);
> folha `IF/folhas/FAIXA_BRANCA_D2_representativos_01dez.png`. Origem corrigida: `baloes_reservados_d2_final_29nov.py` etapa 5 (OREIMO_FAIXA_LEGADA=1 =
> 29/11); teste `testes/teste_faixa_branca.py`. A3 `PADRAO = "22NOV_ad"`; testes 32/32. Progresso: D1 99,7 % / 99,7 %; D2 92,4 % / 98,4 %; total 96,7 % / 99,2 %.
> **Aguarda o Mike:** avaliação das correções da faixa (88 balões); depois, próximo reservado (CKUR_0016TC).


> **Atualização 01/12 (manifesto 22NOV_ac, VIGENTE; sha256 dcd1618a5f7e25036dfca8435beca82851686fe857ba4df5333df7738d648ad9):** CKUR_0016TA V2 APROVADO (anel amarelo contínuo); correção do anel
> escurecido aplicada nos 9 balões D2 aprovados afetados (BKIR_0020TB, BKIR_0030TA, CKUR_0001TC, DSAO_0003TB, EMAN_0008TC, EMAN_0015TC, FAYA_0013TA,
> FAYA_0013TB, GSEN_0001TA; FAYA_0009TA era falso positivo). Acentos da FONTE.PGF aprovados (Á 2 px; nenhum outro glifo alterado).
> CKUR_0016TC e GSEN_0005TA corrigidos = candidatas (`IF/candidatas/d2/anel_continuo_01dez/*_v2.png`). Origem: gerador D2 passa a usar
> `ferramentas/tukkomi.py` (anel sobre a sombra); teste `testes/teste_anel_continuo.py`. D1: 54 aprovados + 34 das 119 candidatas com núcleo
> escurecido (critério refinado) — só registro, sem autorização. A3 `PADRAO = "22NOV_ac"`; testes 32/32. Progresso: D1 99,7 % / 99,7 %; D2 92,0 % /
> 98,4 %; total 96,5 % / 99,2 %. **Próximo: CKUR_0016TB** (`IF/folhas/CKUR_0016TB_JP_EN_PT_01dez.png`), aguarda avaliação.


> **Atualização 01/12 (manifesto 22NOV_ab, VIGENTE):** glifo Á APROVADO DEFINITIVO (Mike): agudo deslocado 2 px (`FONTE_A_agudo_v1_desl2.pgf`, md5 fabd7365…),
> D1 e D2; grave, circunflexo e til intactos; a variante de 3 px fica só como histórico (0444, sem teste). `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_ab.tsv`
> (sha256 9a2f4e4444bd38816a8bb9063c28617c0423dadb26b2c17ea98f18f2b48b8091); A3 `PADRAO = "22NOV_ab"`, Á fora da `PENDENTES_LISTA`; testes 32/32; simulações D1 (ENT) e D2 (F14) OK (só FONTE.PGF, 67 bytes).
> Progresso: D1 99,7 % / 99,7 %; D2 91,6 % / 98,4 %; total 96,3 % / 99,2 %. **Próximo: CKUR_0016TA** (1º dos 9 balões reservados D2; folha
> `IF/folhas/CKUR_0016TA_JP_EN_PT_01dez.png`), aguarda avaliação. O resto deste documento descreve o estado anterior (22NOV_aa).


Este índice substitui, como lista vigente, o `PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md` e os índices dos ZIPs de 30/11. Os anteriores
ficam como histórico.

**Manifesto vigente:** `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_aa.tsv` (sha256 2ae654e2ad35d5c825106b71cfe4bfc57f62e67d72ec70aabe9140d5437e8a1b, 0444).
A A3 está sincronizada com ele (`PADRAO = "22NOV_aa"`) e passou nos testes (32/32).

**ZIP das pendências gráficas:** `PF/OREIMO_PENDENCIAS_GRAFICAS_01DEZ.zip`.

Abreviações: IF = `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/`, PF = `traducao/PREPARACAO_FINAL_21NOV/`,
EG = `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/`.

---

## 0. Ponto de retomada

A próxima sessão começa **exclusivamente pela avaliação do glifo Á da FONTE.PGF** (D1 e D2). O Mike **não** aprovou nenhuma variante.
Ninguém escolhe por ele.

---

## 1. Progresso gráfico

| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 347 | 251 | 598 |
| Resolvidos (aprovados) | 340 | 216 | 556 |
| Mantidos por decisão | 5 | 13 | 18 |
| Aguardam aprovação visual | 1 (Á) | 10 (Á + 9 balões) | 11 |
| Só formalização | 0 | 8 (derivados dos Records) | 8 |
| Decisões do Mike | 1 (bd_thelp01) | 4 (ORN126 ×3, bd_thelp01) | 5 |
| Correções, envios ou traduções faltando | 0 | 0 | 0 |
| **% feito** | **99,4 %** | **91,2 %** | **96,0 %** |
| **% pronto** (feito + candidatas prontas + só formalização) | **99,7 %** | **98,4 %** | **99,2 %** |

A tabela segue o critério fixo do §9 do handoff. O progresso gráfico não mede a conclusão do jogo; essa está na seção 5.

---

## 2. Pendências gráficas

### 2.1 Aguardam aprovação visual

#### A. Glifo Á da FONTE.PGF (D1 e D2) — PRIMEIRO ITEM DA PRÓXIMA SESSÃO

O agudo do "Á" se lê como grave, parecido com "À". O problema aparece no cabeçalho "Álbum" e em 2 falas do D1 e 6 do D2.

O manifesto tem uma linha só para os dois discos: "1 e 2 / FONTE.PGF (glifo Á)", com texto "CANDIDATA PROVISÓRIA". Ela continua na
`PENDENTES_LISTA` da A3 para os dois discos.

| Variante | Arquivo | md5 | sha256 | Situação |
|---|---|---|---|---|
| Original (glifo atual) | `build/fonte/fonte_aprovada.pgf` — é a FONTE.PGF da ISO D1 entregue e da F14 | 225271460b9bff835200612d9a090871 | 5d015b910d4d658e0931a9869a2bd91309c5534e800cc258a7b0ea04ef31bc8d | em uso nas ISOs |
| Agudo deslocado 2 px | `EG/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf` | fabd736574b674828ae6b9a71c3b2e3e | a5cdd6c856ab807a5ce38c2b5b0d37aa0b75d000fd76afe91e765f6b8292d0c8 | candidata do manifesto (provisória); **não aprovada** |
| Agudo deslocado 3 px | `EG/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl3.pgf` | 6a8871be75eed3867d17d84f323a1063 | 752d75f11d0dffaba0ef5b54a2c39e44ceb51797ad9f8d4668d3dffe7f214af1 | alternativa guardada; **não aprovada; sem folha comparativa e sem captura no jogo** |

- **Gerador:** `EG/scripts/corrigir_glifo_A_agudo.py <ISO de origem> <saída.pgf> --deslocar N`. Ele desloca só as linhas do acento,
  sem mudar o tamanho do arquivo. Foram conferidos 9.885 glifos idênticos.
- **Material existente (13/11)**, em `EG/PREVIAS_PARA_AVALIACAO/LOTE_01/`:
  - `01a_G01_glifo_A_matriz.png`: matriz Á atual × Á corrigido (2 px) × À × Ó;
  - `01b`: cabeçalho "Álbum" no D2, no PPSSPP, antes × depois;
  - `01c`: o mesmo no D1;
  - `01d`: uma fala do D2.
- **Capturas antigas:** `testes/visuais/acentos_album/` e `testes/visuais/v83_acentos/` são de 23/10, anteriores à correção. Mostram só
  o Á original.
- **Ao avaliar, mostrar** as variantes existentes: original, 2 px e 3 px. A de 3 px só tem o arquivo .pgf. **Não gerar candidata nova
  antes da avaliação do Mike.**
- **Depois da escolha:** novo manifesto, tirar o Á da `PENDENTES_LISTA` (D1 e D2), testes A3 e simulações. A fonte do D1 entregue só
  muda numa ISO nova do D1, que depende de autorização de integração.

#### B. Nove balões reservados (D2)

Os nove: CKUR_0016TA, CKUR_0016TB, CKUR_0016TC, CKUR_0020TB, CKUR_0020TC, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA e KIFK_0030TA.

- **Candidatas de 29/11:** `IF/candidatas/d2/baloes_reservados_29nov/final/*_v1.png`. Folha: `IF/folhas/BALOES_RESERVADOS_D2_29nov.png`.
- **Contorno corrigido (30/11):** existe para 5 deles, em `IF/candidatas/contorno_baloes_30nov/d2/`: CKUR_0016TA, CKUR_0016TC, FAYA_0005TC,
  GSEN_0001TC e GSEN_0005TA. Essas são as versões a apresentar. Os outros 4 não tinham falha de contorno.
- Ainda não estão no manifesto. Na aprovação, entram com o contorno corrigido quando houver.

### 2.2 Só formalização (D2)

Oito derivados dos Records ORN102, 103, 120 e 149: os pequenos `image_main/ORN1xx` (64×48) e os cut-ins `CUT_ORN1xx`.

- Os ícones grandes estão aprovados desde 18/11 e o "Pegou!" está aprovado.
- A conferência de 30/11 não achou defeito: `IF/candidatas/d2/records/conferencia_derivados_102_103_120_149_30nov.txt`.
- Folha: `IF/folhas/RECORDS_DERIVADOS_102_103_120_149_pegou_final_30nov.png`.
- Falta só a confirmação do Mike.

### 2.3 Decisões do Mike

- **ORN126** (D2; ícone, pequeno e cut-in): o recuo da linha. O texto "Garotas otaku, unidas!" já está aprovado. Folhas:
  `IF/folhas/ORN126_decisao_pegou_final_30nov.png` e `ORN126_recuo.png`. As variantes com o recuo do EN cortam o "!".
- **bd_thelp01** (D1 e D2): escolher entre a PT atual (do construtor) e a PT corrigida de 20/11 (md5 2349a899…). Folha:
  `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png`. Depois da escolha, entram 2 linhas no manifesto.

### 2.4 Correções sem autorização (registradas e separadas; NÃO integrar)

- **119 correções de contorno dos balões do D1:** `IF/candidatas/contorno_baloes_30nov/d1/`. Folhas:
  `IF/folhas/CONTORNO_BALOES_D1_localizadas_30nov_01..07.png`. Aguardam a autorização do Mike. O D1 entregue não muda.
- **Inconsistência do subtítulo do bd_tbg entre D1 e D2:**
  - o D2 tem a V3 aprovada (Jost, peso do JP, sem restos);
  - o D1 entregue tem o subtítulo antigo (M PLUS Rounded, mais fino, com restos do romaji);
  - fica só registrada (regra do D1); corrigir exige autorização e uma ISO nova do D1.
  - **17/12: correção APROVADA (G-11, V4 dos dois discos)**: `AG/G11_BD_TBG_V4_APROVADO_17DEZ/`, reservada para o 22NOV_aq; a entrega do D1 continua com o subtítulo antigo até um build novo do D1.
  - Folha do D2: `IF/folhas/D2_bd_tbg_subtitulo_JP_v1_v2_v3_01dez.png`.

### 2.5 Riscos técnicos registrados

- **`ferramentas/tukkomi.py` aplica a correção do contorno por padrão (30/11).** Um build futuro do D1 sem `OREIMO_ANEL_LEGADO=1`
  reproduziria automaticamente as 119 correções do D1, que não foram autorizadas. Isso acontece porque `construir.py` →
  `imagens_pt._pngs()` → `tukkomi.py gerar`. Para manter os balões do D1 como na ISO entregue: `OREIMO_ANEL_LEGADO=1`.
  A saída legada foi conferida byte a byte em 10 balões.
- **Números de linha do manifesto:** o 22NOV_y inseriu a linha 522 (fl_info) e o 22NOV_z inseriu a linha 352 (bd_tbg). As linhas
  seguintes andaram. Os testes da A3 não dependem do número da linha, mas referências antigas "linha N" valem só para o manifesto da época.
- **Fontes acrescentadas a `ferramentas/fontes/`** (OFL, com licença):
  - `jost/`: subtítulo do bd_tbg D2;
  - `archivo/`: "Missão" dos letreiros do D1.
- **`missao_letreiros_01dez.py`:** ganhou em 01/12 um tratamento para linhas encostadas na função `linhas()`. Não muda nenhuma
  candidata já gerada.
- **ISOs de teste antigas:** as capturas de acentos (23/10) e várias colunas "ppsspp" do manifesto descrevem versões anteriores. Ver 2.6.

### 2.6 Validação no PPSSPP pendente (teste manual do Mike)

Contagem pela coluna `ppsspp` do 22NOV_aa:

| Situação | Linhas |
|---|---|
| Amostra vista | 323 |
| Conferido só na textura | 118 (+4 "nesta versão") |
| Não testado no jogo | 62 (+4 "nesta versão", +2 "não testado") |
| Uso no jogo não localizado | 14 |
| Não alcançado (exige vencer a fase) | 10 |
| Não exibido nos percursos | 4 |
| Não testável (minijogo do D1 sem acesso) | 7 |

Itens desta sessão ainda sem captura no jogo:
- letreiros de missão do D2 V2;
- bd_tbg D2;
- fl_info e fl_info2 D2;
- tt_cesa (D1 e D2);
- KIFK_0028TD e os 41 balões D2 com contorno novo;
- glifo Á: a variante de 3 px nunca foi capturada.

Áudio, sincronia e animações também são teste manual do Mike.

---

## 3. Formalizações

São as 8 da seção 2.2. Não há outra.

## 4. Decisões

São as 2 da seção 2.3. Também dependem de autorização: as 119 correções do D1 (2.4), qualquer mudança no D1 entregue, a integração e a
publicação.

## 5. Fora da etapa gráfica

| Frente | Estado |
|---|---|
| Tradução textual | D2: ~~2.567 unidades sem PT~~ → **importadas oficialmente em 06/12** (A6 autorizada; ST rev1; revisão editorial G2/G3/G4 + Mike pendente; inventário `PF/INVENTARIO_A6_2567.tsv`) |
| Revisão editorial | D1: 18.852 unidades `ok`. D2: 16.378 em `rev1` e **0 `ok`**; a revisão do D2 está por fazer |
| Integração | Nada integrado. As imagens novas exigem uma ISO nova do D1 (o ENT não muda) e a ISO do D2. Só com autorização |
| A3 | Simulações OK. O teste real de gravação e recuperação numa ISO descartável **não foi feito**; só com autorização |
| QA | QA visual e de áudio do D2 no PPSSPP (Mike); ver também 2.6 |
| Publicação | Nada público; exige autorização (regra 5 do CLAUDE.md) |

---

## 6. Encerrados nesta etapa (não reabrir)

**Antes desta sessão:** Extras (et_bg/et_bg2), "CUIDADO!", ícones e círculo "Disc", CGs, PIC1 V2, selos V5b, SIM/NÃO, "Pegou!" (lote
final), Records ORN123/124/146/155, CG201C.

**Nesta sessão (30/11–01/12):**

| Recurso | Manifesto |
|---|---|
| KIFK_0028TD + contorno dos 41 balões D2 aprovados | 22NOV_v |
| tt_cesa (D1 e D2) | 22NOV_w |
| fl_info2 D2 | 22NOV_x |
| fl_info D2 | 22NOV_y |
| bd_tbg D2, subtítulo V3 | 22NOV_z |
| Letreiros de missão (D1 V3b, D2 V2) | 22NOV_aa |
