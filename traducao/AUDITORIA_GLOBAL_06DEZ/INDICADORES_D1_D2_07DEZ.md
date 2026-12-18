# Indicadores do projeto por disco — 07/12/2026 (item 6 do pedido de continuidade pós-A6)

> **08/12/2026, 20h45 — PAUSA PELO LIMITE SEMANAL (pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`). Retomar por `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`** (estado exato, checkpoints, próxima ação, comandos). Pedido de rotas de 08/12 continua EM ANDAMENTO: D2 15/23 fins e D1 13/34 fins em jogo normal (todas as partidas iguais ao roteiro); 1ª fase do D1 concluída (d1_01–d1_16, inclusive AG21 reproduzido na EXP); 2ª fase parada com segurança (PARAR_LOTE) depois do d1_17; guias da internet: prioridade da próxima sessão. Nada alterado em ISO oficial, manifesto, A3 ou tradução; nada promovido ou publicado.

Só contagens medidas nos arquivos oficiais, no manifesto 22NOV_ap, na matriz `COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv` e em
`OCORRENCIAS_06DEZ.tsv`. Nenhum percentual estimado. **Simulação não conta como teste no jogo**, e PT preenchido não é cobertura de jogo.
Estados detalhados: `ESTADOS_COBERTURA_SEPARADOS_06DEZ.md`.

| indicador | Disco 1 | Disco 2 | os dois |
|---|---|---|---|
| **tradução textual — cenas** | 18.852 de 18.852 unidades com PT | 19.004 de 19.006 (faltam as 2 de depuração de `_AASTARTPOINT`) | 37.856 de 37.858 |
| tradução textual — fora das cenas | envpsp: 0 tokens japoneses sem PT; Álbum 87/87; Fluxograma 0 faltando | envpsp: 0 tokens japoneses sem PT; **Álbum 58/71** (13 reservados); Fluxograma 0 faltando; balões: 9 reservados em JP | Álbum 145/158 |
| **revisão editorial** | 18.852 com ST ok; entrega aprovada | ST ok 0. Revisões registradas nos relatórios: G1 1.628 (JP×PT pela IA), G2 665 (só verificação objetiva), G3 260 (reservadas a revisão humana), G4 14 (aguardam o Mike), 18 do tipo 104 (aguardam o Mike), 43 da V4 sem ST; nenhuma aprovação do Mike registrada por unidade | — |
| **localização gráfica** (manifesto 22NOV_ap) | 340 linhas, 0 pendentes para a A3; ocorrências abertas só registradas (AG02/AG03/AG04/AG14) | 236 linhas (+1 comum): **232 entram, 5 fora** (ORN120 ×2, ORN126 ×3, pendentes); abertas: P03/P05/P10/P11/AG05/AG07/AG09/AG10 (candidatas aguardam o Mike), P04 Sim/Não (EBOOT, depende de autorização), P08 (texto) | 577 linhas |
| **integração** | ISO de entrega (md5 53eab298) | Textos: tudo nos arquivos oficiais (A6 + tipo 104 em 06/12). Gráficos: pela A3 sobre uma ISO. **ISO com o estado oficial pós-A6: não gerada** (plano em `PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md`) | — |
| **reprodutibilidade** | OBJ dos oficiais = entrega, salvo 4 cenas (M7); build exige `OREIMO_ANEL_LEGADO=1` enquanto as 119 correções não forem autorizadas | OBJ dos oficiais = F14 em 269 de 269 cenas (em memória), salvo os 18 blocos do tipo 104; envpsp = F14; gráficos = manifesto + A3 (simulação 232/5/371/4 = ISO 22NOV_ap) | — |
| **teste no PPSSPP — recursos gráficos** | 308 de 340 linhas vistas (66 vistas + 242 por amostra); 13 só textura; 16 não alcançadas/inconclusivas | 152 de 236 vistas (71 + 81 por amostra); 65 só textura; 19 não alcançadas/inconclusivas | 460 de 576 |
| teste no PPSSPP — cenas citadas por nome em sessões registradas | 34 de 299 | 7 de 269 | 41 de 568 |
| teste no PPSSPP — telas e funções (matriz, PARTE 2) | auditoria por arquivo, sem sessão nesta etapa | 9 vistas; 7 não vistas (sg_auto_skip, sg_systex, Opções, Extras, Conexão de dados, Instalar, Finais/créditos) | — |
| validado no jogo pelo Mike (n8) | não registrado por cena | não registrado por cena; ORN149: teste técnico feito (sw1x + OpenGL 2×, capturas), **avaliação visual do Mike pendente** (`ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md`) | — |
| transparências (E5) | 84 candidatas prontas (simulação da A3 OK; entrega intocada; sem build) | 53 integradas na ISO EXPERIMENTAL (md5 0f8c3adc); validadas no jogo por amostra (OpenGL 2×, vídeo); aprovação do lote: Mike; ORN118/ORN149 fora; CUT_ORN120/126 com o vigente | 137 |
| integração (ISO experimental D2, 07/12) | — | A6 + 18 do tipo 104 + 22NOV_ap + E5 numa ISO de teste; contra a 22NOV_ap muda só o esperado; regressões e roundtrip OK | — |
| cobertura real no PPSSPP (07/12) | — | título, menu, Extras, Lista O.R.E., Dicas, Carregar, prólogo (ramo B do 104, "não jogou", cut-ins, escolhas), Histórico, USOU!! (`COBERTURA_SESSOES_07DEZ.md`) | — |
| armazenamento (07/12) | — | — | camadas 1–2 executadas: 16,10 GiB recuperados, livre 20,95 GiB; camadas 3–4 não autorizadas |

## Pendências para a entrega

**Disco 2** (cada item depende do Mike ou de autorização):

1. revisão editorial: 43 da V4 (regularizadas como ST rev1 + NT em 07/12; não é aprovação), G4 14, as 18 do tipo 104, G2 665 e G3 260 (conteúdo reservado), 13 títulos do Álbum, 9 balões;
2. decisões da conferência textual (`CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md`): Dicas (13 mudanças de redação + 1 quebra
   manual), P08, 2 linhas de depuração (D-DEP);
3. gráficos: lote de transparências AG16/E5 (57 correções propostas, D-E5a…d), ORN120, ORN126, bd_thelp01, os 14 degraus de balões, os_icon (lettering, D-L1…D-L4), P05/P10, P11, Sim/Não do EBOOT (P04);
4. ISO de teste pós-A6 (build autorizado; espaço resolvido em 07/12) e testes no PPSSPP: ORN149, tipo 104, Dicas e as 7 telas não vistas; rotas,
   finais e Records sem sessão;
5. ISO final, só quando não restar conteúdo traduzível pendente nem problema relevante aberto (regra da entrega).

**Disco 1** (entregue; nada muda sem autorização): só registros. São eles as 119 correções do anel (AG14/D-D1), os 11 A1, os Records, P04
Sim/Não, os_icon e sg_auto_skip (AG02–AG04) e os 6 títulos longos das Dicas que podem tocar o ícone (AG06).

## Atualização 07/12/2026 (noite) — indicadores por área, com numerador/denominador

Só contagens medidas. "—" = não se aplica. **"n/m" sem percentual** quando o denominador não está fechado (cobertura de jogo).

| área | Disco 1 | Disco 2 | os dois |
|---|---|---|---|
| **tradução textual** (unidades de cena com PT) | 18.852/18.852 (100 %) | 19.004/19.006 (99,99 %; faltam as 2 de depuração) | 37.856/37.858 (99,99 %) |
| tradução fora das cenas | Álbum 87/87; Fluxograma e envpsp sem JP | Álbum 58/71 (13 reservados); Fluxograma sem JP na ISO EXP (AG18); envpsp sem token JP; balões 9 reservados | — |
| **revisão editorial** (ST ok) | 18.852/18.852 (100 %) | 0/19.004 (0 %): todas em rev1 (G1 1.628 pela IA; G2 665; G3 260 e as 43 da V4 reservadas; G4 14 com o Mike; 18 do tipo 104) | 18.852/37.856 (49,8 %) |
| **localização gráfica** (linhas aprovadas do 22NOV_ap que entram) | 341/341 (340 + 1 comum) | 232/237 (5 pendentes: ORN120 ×2, ORN126 ×3) | 573/578 |
| **correções técnicas** (E5 transparências) | 84/84 preparadas (0 integradas) | 53/57 integradas na ISO EXP (4 excluídas por decisão/pendência) | 137/141 |
| correções técnicas (outras) | AG19: 0 casos | AG19: 3/3 preparadas (1 comprovada no jogo); AG20 aberta | — |
| **integração oficial** (ISO de entrega) | 1 entrega (md5 53eab298); não inclui o v6 nem o E5 | 0 (sem entrega) | — |
| **integração experimental** | 0 ISO (escopo pronto; build não autorizado) | 1 ISO EXP (md5 0f8c3adc): A6 + 104 + 22NOV_ap + 53 E5 | — |
| **reprodutibilidade** | roundtrip 35/35 | base D2 reconstruída com o mesmo md5 (1/1); ISO EXP × 22NOV_ap só com as diferenças esperadas (101 folhas, todas explicadas) | — |
| **testes de regressão** | roundtrip 35/35; quebra 73.916/73.916 | A3 32/32; 5/5 gráficas; verificação de recursos = 22NOV_ap; `teste_auditoria_d2`: 5 falhas explicadas (expectativa pré-integração), sem regressão | — |
| **cobertura real no PPSSPP** (07/12; cenas/telas efetivamente percorridas) | sem sessão em 07/12 | 2 cenas de história (`_AKYO_0000A` por save, normal; `_KIFK_0015A` por **inspeção**) + título, menu, Extras, Lista O.R.E., Dicas, Álbum (vazio), Opções, Conexão de dados, Carregar, Histórico, minijogo (menus + início da fase 1) | denominador de cenas: 299 (D1) + 269 (D2); percorridas nesta etapa: 0 + 2. Total histórico em `COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv` |
| **aprovações pendentes do Mike** | 19 itens em `CONFERENCIA_MIKE_07DEZ/INDICE.md` (vários valem para os dois discos) | idem | 19 |
| **preparação para entrega** | entrega existente; nova ISO depende de: E5, v6/CAND3, P11, Dicas, AG14/A1, contornos, bd_tbg | depende de: aprovação do E5, itens 2–19 da conferência, revisão editorial (0 % ok) e cobertura de rotas/finais | — |

## Atualização 07/12/2026 (noite 2) — estado real por etapa (item 11 do prompt "AUTORIZAÇÕES PÓS-CONFERÊNCIA")

Cada linha é uma etapa distinta; nenhuma soma uma etapa com outra. Contagens medidas nos arquivos (scripts: `tradfile.parse` nas cenas,
manifesto 22NOV_ap, resumos da A3). **573/578 não quer dizer "99,13 % pronto"**: é só a fração de linhas aprovadas do manifesto que
entram na A3. **As 137 correções do E5 não estão integradas oficialmente**: só experimentalmente.

| etapa | Disco 1 | Disco 2 | os dois |
|---|---|---|---|
| unidades catalogadas (arquivos de cena) | 18.852 | 19.006 (inclui 20 `fala104`) | 37.858 |
| traduções existentes (PT preenchido) | 18.852 | 19.004 (faltam as 2 linhas de depuração do `_AASTARTPOINT`, D-DEP, decisão do Mike) | 37.856 |
| traduções importadas oficialmente nesta etapa | 0 | 2.567 (A6, 06/12) + 18 do tipo 104 (E2B, 06/12) | 2.585 |
| traduções com revisão editorial concluída (ST ok) | 18.852 | **0** (19.004 em rev1; G2 665, G3 260, G4 14, 43 da V4, 18 do tipo 104 aguardam o Mike) | 18.852 |
| mudanças oficiais de quebra (AG19, 07/12) | 0 | 3 unidades (só quebras; diff = 3 linhas; validadas no jogo) | 3 |
| textos fora das cenas | Álbum 87/87 | Álbum 58/71: **13 títulos reservados** ao Mike; balões 9 reservados | — |
| linhas do manifesto vigente (22NOV_ap) aprovadas que entram na A3 | 341/341 (340 + FONTE.PGF comum) | 232/237 (5 fora por estado: ORN120 ×2, ORN126 ×3) | 573/578 linhas |
| recursos gráficos únicos no manifesto | 341 | 237 | 577 linhas (1 comum) |
| ocorrências no jogo (entradas gravadas pela A3) | ISO EXP D1: 755 entradas do RES.DAT + 4 do first.dat (343 linhas; ex.: CUT_PCUT03 tem 60 cópias por cena) | ISO EXP D2: 374 + 4 (234 linhas) | — |
| correções técnicas E5 (transparências) preparadas | 84 | 57 | 141 |
| … integradas **experimentalmente** | 84 (ISO EXP D1 1ea0b2ba, 07/12) | 53 (ISO EXP D2 0f8c3adc; 4 excluídas por decisão/pendência) | 137 |
| … integradas **oficialmente** (manifesto vigente/entrega) | 0 | 0 | 0 |
| AG20 (bd_pmenu "Personagens") | candidata pronta; o minijogo não aparece no Extras do D1 com o save de teste (validação só por textura) | candidata pronta; ISO de teste só com essa troca; validação no jogo em andamento | 0 aprovadas |
| testes técnicos (D1 EXP) | A3 32/32; 5 regressões gráficas OK; roundtrip 35/35; reprodutibilidade (base e EXP com md5 idênticos); comparação com a entrega: só diferenças explicadas | teste novo `teste_estado_d2_pos_A6.py`: TUDO OK + 12/12 negativos detectados; teste histórico preservado (5 falhas explicadas); `teste_area_segura_caixas.py` (novo) | — |
| cobertura PPSSPP (07/12, noite) | EXP sw1x: título, Extras, Álbum (3 CGs desbloqueadas + NOVO), Músicas (lista), Cenas, Fluxograma, Lista O.R.E. (vazia), Carregar, Conexão de dados; OpenGL 2× (vídeo) JP × entrega × EXP em título/Extras/Álbum/CG; **cut-ins "Pegou!", balões TK e Conversa a Dois do D1 ainda não vistos no jogo** | tipo 104 ramo A (6/6 no Histórico) e B; AG19 3/3; minijogo (pausa) | denominador de cenas: 299 + 269; rotas/finais/Records não percorridos |
| revisões humanas pendentes | conferência dos 19 itens; E5 D1 (84) | conferência dos 19 itens; revisão editorial (0 % ok); 13 títulos do Álbum; 2 linhas de depuração | — |

## Atualização 07/12/2026 (noite 3) — continuidade pós-ISO EXP do D1
Os números textuais não mudaram desde a noite 2: nenhuma cena oficial foi alterada nesta rodada.

| indicador | D1 | D2 |
|---|---|---|
| cenas com saltos, opções de Record e ids de voz = JP (ISO EXP; E11) | 300/300 | 269/269 |
| idem, na ISO entregue | 299/300 (AG21) | — |
| grafo de cenas (703) PT = JP (EXP) | sim | sim |
| finais alcançáveis do início no grafo | 30/30 | 17/17 |
| cenas fora do grafo a partir do início (fora o menu de depuração) | 0 | 7 (`_JDAI`, Cenários extras, acesso pelo Extras com desbloqueio por save do D1) |
| cut-ins / balões do lote E5 vistos no jogo (inspeção, JP × entrega × EXP, sw1x e OpenGL 2×) | 3 recursos (CUT_ORN01, CUT_PCUT03, TKA0020A) | 2 Pegou! no jogo (s33–s35), USOU!!, NOVO, Extras, Lista/Dicas (tarde de 07/12, vídeo OpenGL 2×) |
| verificador histórico, invocação `--base-jp` | entrega 16/17 (C1 = AG21); EXP 15/17 (G3 HUD, M1 retrato antigo) | — |
| M1 da EXP: diferenças explicadas | 757/757 (524 manifesto, 228 E5, 4 M7, 1 envpsp `--hud`) | — |
| ramos do tipo 104 vistos | — | A e B; C bloqueado (save real) |
| AG19b (linhas largas): vistas no jogo sem contato | — | 3/4 (`_GSEN_0003A`@72 inconclusiva: ramo de Record) |
| AG22 (texto ampliado ｛N：｝ acima da altura máxima do JP, 330, em 3 linhas) | 0 | 7 caixas: 1 cortada no jogo, 1 rente ao pé, 5 só por medida |

Estados separados (sem mudança): integrado oficialmente ≠ revisado editorialmente ≠ aprovado pelo Mike. O D2 continua com 0 unidades ST ok.

## Atualização 07/12/2026 (noite 4) — mesma rodada, continuação
Os números textuais não mudaram, porque nenhuma cena oficial foi alterada.

| indicador | D1 | D2 |
|---|---|---|
| AG19b: linhas vistas no jogo sem contato | — | **4/4** (`_GSEN_0003A`@72 na s70: x≈415) |
| janela de Record vista no jogo | **AKYO_0030A bloco 118, JP/entrega/EXP, sw1x + OpenGL 2× (s72–s77)** | (já vista: s12–s20, s66, s70, s71) |
| escolha de rota em execução normal | — | **1 (Kirino, s71: janela 915 → `_BKIR_0000A`)** |
| encadeamento de cenas por 703 visto no jogo | — | `_GSEN_0024A`→`0025A`→`0027E` (s65), `_GSEN_0000A`→`0001T`→`0002A`→`0003A` (s70), `_AKYO_0000A`→`_BKIR_0000A` (s71) |
| finais vistos no jogo | 0 | 1 (`_GSEN_0027E`, inspeção, s65) |
| Instalar | visto antes (v47) | **visto (s78, EXP)** |
| vídeo e HCA iguais ao JP (estático) | sim (verificador A1–A4) | **sim, 10/10 (`e11_audio_video_d2_07dez.py`)** |
| ramo C: lógica | — | **lida no código: ULJS00358 elemento 166 ∈ {1,2} ou NPJH50568 byte 8 ≠ 0 (CGs completas)**; teste bloqueado (sem save real) |
| AG21 visto no jogo | não (a condição da 2ª entrada não foi identificada) | — |
