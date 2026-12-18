# CHECKPOINT — etapa E (06/12/2026, continuação pós-auditoria)

Pedido do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt` (16 itens) + complemento
`AG/PROMPT_MIKE_06DEZ_COMPLEMENTO_HISTORICO_AG11.txt` (as 2.567 NÃO são traduções faltantes: importação A6 adiada; não retraduzir).
Etapa anterior (D0–D6, concluída): `PF/CHECKPOINT_06DEZ.md`. AG = `traducao/AUDITORIA_GLOBAL_06DEZ/`; PF = `traducao/PREPARACAO_FINAL_21NOV/`.

**Restrições vigentes:** nenhuma ISO, manifesto (22NOV_ap), A3 ou EBOOT/executável alterado; nenhum build executado (conferências de
OBJ só em memória). Nova ISO só com autorização. Espaço livre no início: 3,5 GB; após a etapa: 4,5 GB.
**Exceções autorizadas pelo Mike em 06/12 (noite, "COMPLEMENTO — AUTORIZAÇÃO DA IMPORTAÇÃO TEXTUAL";
`AG/PROMPT_MIKE_06DEZ_AUTORIZACAO_IMPORTACAO.txt`):** (1) importação OFICIAL das 2.567 pela A6 em `traducao/disco2/` (cenas,
envpsp.tsv, album.tsv) — FEITA; (2) correção do extrator para o tipo 104 nas ferramentas oficiais (`oreimo_script`, `tradfile`,
`alinhar`, `construir`) + as 18 falas no `_AKYO_0000A` — FEITA. Autorização de importação ≠ aprovação editorial (ST rev1 + NT).

| passo | item do Mike | estado | onde |
|---|---|---|---|
| E0 | registro do pedido + este checkpoint | CONCLUÍDO | AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt |
| E1 | AG11/A6: 2.567 unidades, F13/F14, construir.py, importação experimental em cópia, build independente | CONCLUÍDO; **importação OFICIAL executada em 06/12 (autorizada)**: AG/AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md — 18.986/18.986 com PT, 0 sobrescritas indevidas, 24 trocas previstas, 2.567 = F14, OBJ em memória 269/269 = F14 = 22NOV_ap; backup PF/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/; revisão editorial (G2/G3/G4, Mike) PENDENTE; roundtrip (grava ISO temp.) e PPSSPP NÃO executados | AG/AG11_A6_reprodutibilidade/RELATORIO_AG11_A6.md: ensaio (patch 7 + 17 trocas F13 + 2.567 + envpsp + álbum) em `build/ag11_a6_ensaio_06dez/raiz` → 269/269 OBJs = F14 = 22NOV_ap, envpsp.dat = F14; oficial de hoje → 2.567 em JP (modo --base-jp), 138 OBJs ≠; AG12 (7 truncadas no oficial), AG13 (aspas do consolidado; rótulo do importador); conjuntos 232/303/438/1.122/1.628 cruzados |
| E2 | blocos 104 e tipos ignorados pelo extrator (D1+D2), extrator experimental, regressão | CONCLUÍDO; **E2b 06/12 (autorizado): extrator OFICIAL corrigido + 18 falas integradas (ST rev1, revisão do Mike pendente)**: AG/P07_falas_tipo104/integracao_oficial_06dez/LEIA-ME.md — cenas D2 +20 unidades 104, 0 alteradas; OBJ D1 idêntico; D2 só _AKYO_0000A (exatamente os 18 blocos); backup PF/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ/; busca ampliada (RES.DAT fora do roteiro, first.dat, PARAM.SFO, fluxograma/álbum em memória): nada novo além do AG15 (título PARAM.SFO em JP, decisão); PPSSPP dos ramos A/C e das falas traduzidas: NÃO executado (exige ISO) | AG/P07_falas_tipo104/extrator_experimental/LEIA-ME.md: único texto jogável não extraído = 18 falas 104 do _AKYO_0000A (resto = depuração AASTARTPOINT ou falso positivo); 18 traduções revisadas (sem tradução histórica PT); extrator experimental R1–R5 OK; AG14 (D1: Records + A1, já conhecidos) |
| E3 | Sim/Não no EBOOT (cópia isolada) + datas | CONCLUÍDO (cópias experimentais; teste no jogo da cópia depende de ISO); datas: falta localizar a rotina no depurador | AG/P04_sim_nao/DIAGNOSTICO_P04.md §6: 8 strings JP por EBOOT (1 exibida = はい＿いいえ; 2 a investigar no jogo: を入手しました, ありえんｗ; 5 de erro/depuração); `build/e3_eboot/D{1,2}_EBOOT_SimNao_EXPERIMENTAL.BIN` (12 bytes; md5 no JSON); data montada por código (sem string de formato) |
| E4 | AG06: revisão das 80+77 páginas | CONCLUÍDO (PROPOSTA, não aplicada; D-AG06) | AG/AG06_dicas_sobre_icone/revisao_E4/LEIA-ME.md: 157 páginas no perfil do ícone, 0 finais fracos; 5 reformulações + 8 ajustes de redação + 1 quebra manual (13 mudanças de texto; corrigido de "9 ajustes" em 06/12) (justificativas pelo JP); tabela completa; envpsp_D{1,2}_PROPOSTA.tsv (D2 sobre o envpsp pós-A6); SIMULAÇÕES com a PGF calibrada (controle captura × simulação); achado: 6 títulos longos do D1 (risco potencial) |
| E5 | transparências: classificação das 90+ texturas | **CONCLUÍDO (07/12; classificação + candidatas; à tarde, lote D2 na ISO experimental e validado no jogo — X4–X6)**: simulação bilinear 2× calibrada pelo P10 (jogo −36 × simulação −33), 6 fundos (claros e escuros: nenhuma correção cria franja clara acima do JP/PT). As 90 da heurística + varredura de TODAS as texturas PT ≠ JP (573 únicas) → 209 classificadas: D2 2 no jogo (P05, P10), 63 em simulação, 45 risco; D1 89 em simulação, 6 risco. Achado: lote final "Pegou!" (30/11) com transparentes (71,112,76) — JP branco (AG16). Ação CORRIGIR: **D2 57** (46 cut-ins, os_icon B, sg_new A, bd_pmenu B, et_icon ×2, CUT_PCUT03, ORN100/101/118×2/146), **D1 84** (plano E13). Candidatas A (paleta, cor do JP) e B (sangramento): visíveis e alfa idênticos; reencode A3 idêntico (0 falhas). ORN149 protegido (sem candidata). CAND3 do os_icon com a correção. Decisão do Mike: D-E5a/b/c/d | AG/E5_TRANSPARENCIAS_07DEZ/LEIA-ME.md (+ RESUMO_E5.md, ACOES_E5.tsv, CLASSIFICACAO_E5.tsv, VARREDURA_SIMULADA_TODAS.tsv, folhas/, candidatas/); scripts AG/scripts/e5_*.py |
| E6 | riscos P01/P06: candidata segura | CONCLUÍDO (investigação, 07/12): o lixo da "linha 40" = restos do `al_bg.gim.gz` comprimido no heap (determinístico); só a linha 40 é amostrada. Opções: 64 linhas (muda dimensões — não), bloco maior que o cabeçalho (risco de memória — não), **remap de índices da paleta (candidata C, parcial: alfa médio da linha 40 90 → 13; frágil; não passa pela A3)**, EBOOT (fora do escopo). Nenhuma solução totalmente segura; decisão do Mike; experimento na RAM proposto (não executado); sg_go sem dump | AG/P01_P06_borda_inferior/E6_07dez/LEIA-ME.md; AG17 |
| E7 | USOU!! grande/pequeno: lettering parelhado | CONCLUÍDO (07/12, X3): vigente mantido + correção de transparência; sem candidata tipográfica | AG/P05_P09_P10_bordas_transparentes/ ou pasta nova |
| E8 | P11 + P08 (Histórico D2) | PREPARADO na etapa D (06/12): P11 candidatas D1/D2 (base +1/−1/+1; sem franja de transparentes, conferido no E5) e P08 proposta textual do D2 no padrão do D1; NÃO aplicados; teste no jogo depende da ISO única | AG/P11_modo_pular/DIAGNOSTICO_P11.md, AG/P08_faixa_historico/DIAGNOSTICO_P08.md |
| E9 | folhas comparativas completas N1/N2/N4 + círculos do JP | PRONTAS (06/12, rodada CAND3 com `--circulo-jp` no D2; folhas v21 com métricas e tamanho real simulado); 07/12: versões das CAND3 do D2 com a correção de transparentes (A e B) no E5; aguardam o Mike | AG/P03_P02_lettering_os_icon/candidatas_v21_06dez/, folhas_v21_06dez/; AG/E5_TRANSPARENCIAS_07DEZ/lettering_CAND3_com_correcao/ |
| E10 | evidências do ORN149 para o Mike | CONCLUÍDO (esclarecimento 07/12: teste técnico já feito em sw1x e OpenGL 2×; falta só a avaliação visual do Mike, incl. ícone 128 em OpenGL 2×, + animação/áudio; nenhum teste técnico novo) | AG/ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md |
| E11 | cobertura ampliada (PPSSPP + estrutural), matriz com 8 níveis | INICIADO: matriz v2 com os 8 níveis e indicadores textuais (AG/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv, script matriz_cobertura_v2.py; o v1 fica preservado); PPSSPP ampliado NÃO iniciado | AG/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv |
| E12 | pendências antigas (ORN120, ORN126, bd_thelp01, 14 degraus) | INICIADO (07/12): continuam decisões do Mike (folhas prontas); conferida a franja de transparentes das candidatas pelo codificador da A3: 14 degraus = PT atual (transparentes brancos como o JP; nada a corrigir); ORN120/ORN126 ícone e pequeno sem franja escura; **CUT_ORN120/CUT_ORN126 com franja escura (85 e 1.303 px simulados; JP 7 e 0)** → entram no lote AG16 | AG/E5_TRANSPARENCIAS_07DEZ/LEIA-ME.md §6 |
| E13 | D1: candidatas e plano | INICIADO (07/12): inventário dos problemas do D1 entregue + plano experimental em etapas (escopo D-D1 a decidir); candidatas do D1 já prontas: os_icon v6 (no manifesto), CAND3 D1, P11 D1, E5 D1 (84 CORRIGIR), Sim/Não EBOOT, Dicas D1; nenhum build | AG/E13_PLANO_D1_07DEZ.md |

**Pedido seguinte do Mike (06/12, "CONTINUIDADE APÓS A IMPORTAÇÃO OFICIAL DA A6", `AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_A6.txt`) e
complemento "AUDITORIA E OTIMIZAÇÃO DO ESPAÇO EM DISCO" (`AG/PROMPT_MIKE_06DEZ_AUDITORIA_ESPACO.txt`):**

| passo | item do Mike | estado | onde |
|---|---|---|---|
| C1 | pacote de conferência textual (18 falas 104, 2 de depuração, 13 títulos do Álbum, Dicas, quebra manual, 6 títulos longos do D1, folhas) | CONCLUÍDO (aguarda o Mike) | AG/CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md (script AG/scripts/conferencia_textual_06dez.py) |
| C2 | título do PARAM.SFO | DECIDIDO pelo Mike: manter o JP (decisão de localização; AG15) | AG/OCORRENCIAS_06DEZ.tsv |
| C3 | continuar E5–E13 | E5 é o próximo | tabela acima |
| C4 | estados de cobertura em separado + 104 no pipeline oficial | CONCLUÍDO | AG/ESTADOS_COBERTURA_SEPARADOS_06DEZ.md |
| C5 | plano da ISO de teste D2 pós-A6 + espaço | CONCLUÍDO (plano; **build NÃO executado**) | AG/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md |
| C6 | indicadores D1/D2/ambos + documentos de continuidade | CONCLUÍDO | AG/INDICADORES_D1_D2_07DEZ.md; matriz v2 |
| C7 | auditoria de armazenamento (inventário, duplicatas por sha256, ISOs, imagens, 4 camadas, política) | CONCLUÍDO (só inventário e plano; **nada apagado, movido, ligado ou compactado**; aguarda autorização camada a camada) | AG/ESPACO_06DEZ/PLANO_OTIMIZACAO_ESPACO.md (+ TABELA_ISOS.md, CAMADAS.tsv; scripts AG/scripts/auditoria_espaco*.py) |
| C8 | pedido "OTIMIZAÇÃO DE ESPAÇO E CONTINUIDADE E5–E13" (`AG/PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt`): camadas 1 e 2 AUTORIZADAS | **EXECUTADO e validado (07/12, 01h)**: 16,10 GiB recuperados (camada 1: 0,86 — 4 `build/saida_*` sem folha única + 685 `__pycache__`; camada 2: 15,23 — 1 ISO = entrega D1, 1 WAV, 7 venvs, 18 `extraido/*` e 4 pastas "Japan Disc 2" das raízes trocados por links simbólicos de pasta para a cópia preservada; nenhum hard link). Livre 4,85 → 20,95 GiB. Não realizado: 11 `saida_*` com folhas únicas de outubro (2,09 GiB) mantidos. Validação: 9/9 ISOs protegidas, backups C0/A6/E2B íntegros, manifesto/A3/envpsp D1 inalterados, OBJ em memória 268/269 = F14 (+ _AKYO_0000A = 104), A3 32/32, 5 regressões, teste_quebra OK; roundtrip NÃO rodado (grava ISO). Camadas 3 e 4 NÃO autorizadas; Ollama reclassificado como ferramenta (preservado) | AG/ESPACO_06DEZ/EXECUCAO_07DEZ/RELATORIO_EXECUCAO_CAMADAS_1_2.md (+ REGISTRO.tsv, 720 linhas; script AG/scripts/espaco_executar_camadas12_07dez.py); LEIA-ME_LINKS_07DEZ.md em cada raiz |
| C9 | 43 unidades com PT e sem ST | CONCLUÍDO (investigação): são as "43 da V4" integradas em 08/11 com autorização (o script gravou só o PT); estado correto = equivalente a rev1, NÃO ok; proposta ST rev1 + NT de procedência NÃO aplicada (aguarda o Mike) | AG/INVESTIGACAO_43_SEM_ST_07DEZ.md |

**Auditoria de espaço (07/12, 00h):** projeto 108,7 GiB alocados, 285.265 arquivos; livre 4,40 GiB; 39 ISOs = 54,3 GiB; duplicatas
exatas 28,1 GiB. Camadas sem dupla contagem: 1 conservadora 2,95 GiB · 2 deduplicação 15,23 · 3 arquivamento .tar.zst ≈ 5,7 (medido
por amostragem) · 4 ampla (25 ISOs superadas, Ollama, gravações) 49,73. Recompressão PNG sem perdas não compensa (+18,7 %).

**Arquivos oficiais modificados nesta etapa (com backup):** `traducao/disco2/cenas/*.txt` (A6 + 104), `traducao/disco2/sistema/envpsp.tsv`,
`traducao/disco2/sistema/album.tsv`, `traducao/disco2/alinhamento.csv` (+20 linhas), `traducao/disco2/auditoria_caixas.tsv` e
`ore_termos.tsv` (relatórios derivados regenerados), `ferramentas/{oreimo_script,tradfile,alinhar,construir}.py` (tipo 104) e
`ferramentas/sincronizar_envpsp.py` (linha 36: o tipo 104 nunca é tratado como título de cena; original no backup E2B).
Nada do D1 (cenas, envpsp, entrega) foi alterado; o patch das ferramentas não muda nenhum OBJ do D1 (verificado em memória).

**Novas dependências (07/12):** as raízes `build/fase1{0,1,3,4}/raiz`, `build/d1final/raiz_{candidata,oficial}` e `build/d1retomada/raiz`
usam links para `build/venv`, `build/extraido/<sub>` e para a pasta original "Ore no Imouto … (Japan) Disc 2" — não apagar nem mover esses
alvos. `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` é dependência do `testes_a3.py` (N4).

**Pacote único para a ISO de teste D2** (07/12): `AG/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5 (D-E5a…d, D-L, D-P11, D-P08, D-AG06, D-DEP). Build NÃO executado.

**Próximo passo seguro:** E5 (transparências), depois E6–E13. Para o Mike: conferência textual (C1: Dicas D-AG06, 18 falas 104,
D-DEP, P08), ST rev1 + NT nas 43 (C9), camadas 3/4 do plano de espaço (não autorizadas), autorização do build da ISO de teste D2 pós-A6
(C5; com as camadas 1–2 executadas o espaço — 20,95 GiB livres — deixa de ser limitante).

**Pedido do Mike 07/12 (tarde), "AVANÇAR PARA A EXECUÇÃO, INTEGRAÇÃO EXPERIMENTAL E TESTES NO JOGO"** (`AG/PROMPT_MIKE_07DEZ_EXECUCAO_INTEGRACAO.txt`):

| passo | item | estado | onde |
|---|---|---|---|
| X1 | decisões do Mike: ORN118 LOVE sem alteração; ORN149 preservado; riscos de "pressione start"/"Ir" mantidos como no JP, sem mexer no executável; camadas 3/4 não; Ollama e históricos preservados | REGISTRADO | este checkpoint; OCORRENCIAS (P01/P06/AG17) |
| X2 | 43 unidades sem ST → **ST rev1 + NT de procedência** (não é aprovação editorial) | **CONCLUÍDO**: 43 unidades em 26 cenas; PT/JP inalterados (conferido com `tradfile.parse`); D2 agora tem 0 unidades com PT e sem ST; backup e hashes em `PF/_HISTORICO/REGULARIZACAO_43_ST_07DEZ/` | `AG/scripts/regularizar_43_st_07dez.py` |
| X3 | E7 (USOU!! × SET!!) antes da ISO | **CONCLUÍDO**: vigente mantido; só a correção de transparência (B) no D2; sem candidata tipográfica (a diferença de antisserrilhado pequeno/grande fica registrada); pulsação = original | `AG/E7_USOU_07DEZ/LEIA-ME.md` |
| X4 | transparências: lote D2 na ISO; D1 como candidatas efetivas | **CONCLUÍDO**: D2, manifesto experimental com 53 texturas (ORN118 e ORN149 excluídos; CUT_ORN120/126 pendentes ficam com o vigente); D1, 84 candidatas + manifesto experimental + simulação da A3 sobre a entrega OK. O RGB dos transparentes sobrevive ao percurso real até o GIM (conferido na ISO) | `AG/ISO_EXP_D2_07DEZ/`, `AG/CANDIDATAS_D1_07DEZ/` |
| X5 | **ISO experimental do D2** (autorizada) | **GERADA E VALIDADA**: `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso`, md5 0f8c3adc… (construir.py oficial + A3 oficial com o manifesto experimental registrado em memória; 22NOV_ap/A3 intactos). Contra a 22NOV_ap só mudam: 98 folhas GIM do lote E5 (todas OK), o OBJ `_AKYO_0000A` (exatamente os 18 blocos 104) e o nó do Fluxograma que estava em JP (AG18, agora PT). Nada voltou ao JP. Regressões: A3 32/32, 5 gráficas OK, **roundtrip 35/35**, quebra 73.916/73.916 | `AG/ISO_EXP_D2_07DEZ/LEIA-ME.md` |
| X6 | validação das transparências no jogo | **FEITA (amostra, D2)**: OpenGL 2× em vídeo, comparando JP, 22NOV_ap e EXP: USOU!!, NOVO, ícones de Extras, Lista/Dicas, 2 cut-ins "Pegou!". A franja escura some, há 0 px mais escuros e nenhuma franja clara nova; software 1× idêntico pixel a pixel. Falta: ESCOLHER/USAR? medido, CUT_PCUT03, minijogo, ícones grandes fora das Dicas. Aprovação do lote = Mike | idem §3 |
| X7 | item 9 (texto na ISO) | **FEITO**: tipo 104 em PT no jogo (ramo B, cena e Histórico) e a ramificação seguindo normalmente; 0 recuo para JP além das 2 de depuração; kaomoji são texto. Ramos A/C não vistos (sem save) | idem; `AG/COBERTURA_SESSOES_07DEZ.md` |
| X8 | pasta de conferência objetiva | **CONCLUÍDA** (15 itens + pendências; imagens copiadas) | `AG/CONFERENCIA_MIKE_07DEZ/LEIA-ME.md` |
| X9 | E11 cobertura real | **INICIADO**: título, menu, Extras, Lista O.R.E., Dicas, Carregar, prólogo (ramo B, "não jogou", cut-ins, escolhas de destino), Histórico, USOU!!. Não percorridos: rotas, finais, Álbum, Fluxograma, minijogo, Opções, Conexão, Instalação, vídeos e o D1. Achado AG19 (3 linhas largas: palavras alongadas) | `AG/COBERTURA_SESSOES_07DEZ.md` |
| X10 | D1 no mesmo padrão | **PREPARADO** (candidatas; reconstrução NÃO autorizada) | `AG/CANDIDATAS_D1_07DEZ/LEIA-ME.md`, `AG/E13_PLANO_D1_07DEZ.md` |

**Arquivos oficiais modificados nesta etapa:** só as 26 cenas do D2 da regularização (linhas NT/ST). Novos em build/: a ISO experimental,
a ISO base intermediária `build/iso_teste/Oreimo_D2_posA6_base_07dez.iso` (reprodutível; pode ser apagada), a recuperação da A3,
`build/saida_d2_posA6_exp07dez/` e `build/trabalho_07dez/` (cópias de trabalho de RES/first). Livre: 11,66 GiB.
**Próximo passo seguro:** decisões do Mike (`AG/CONFERENCIA_MIKE_07DEZ/`); continuar o E11 (rotas, menus, AG19); o build de teste do D1
só com autorização.

**Pedido do Mike 07/12 (noite), "CONTINUIDADE PÓS-ISO EXPERIMENTAL…"** (`AG/PROMPT_MIKE_07DEZ_CONTINUIDADE_POS_ISO_EXP.txt`):

| passo | item | estado | onde |
|---|---|---|---|
| Y1 | preservar a ISO EXP e as referências | FEITO (0f8c3adc conferido; nada promovido) | — |
| Y2 | 57 → 53 e as 4 exclusões | CONCLUÍDO | `AG/ISO_EXP_D2_07DEZ/CORRESPONDENCIA_57_53.tsv` |
| Y3 | pacote de conferência + índice + ZIP | CONCLUÍDO (19 itens; 21 folhas padronizadas; ZIP 144 arquivos) | `AG/CONFERENCIA_MIKE_07DEZ/INDICE.md`, `AG/CONFERENCIA_MIKE_07DEZ.zip` |
| Y4 | USOU!! acabamento | CONCLUÍDO: diferença comprovada e estrutural; tentativa rejeitada (56 px, mais de 256 cores); mantida a versão atual; GIF da pulsação | `AG/E7_USOU_07DEZ/acabamento_07dez/LEIA-ME.md` |
| Y5 | AG19 | CONCLUÍDO (investigação + candidata testada no jogo; aplicação = Mike): u = unidade da fonte (≈0,75 px); EBOOT PT sem quebra automática; só 3 casos; @108 cortado (s36), candidata completa (s37) | `AG/AG19_linhas_largas_07dez/LEIA-ME.md` |
| Y6 | 5 falhas do `teste_auditoria_d2` | CONCLUÍDO: expectativa pré-integração + as 4 trocas da F13; sem regressão; teste novo pós-A6 PROPOSTO (não criado) | `AG/TESTE_AUDITORIA_D2_DIAG_07DEZ/LEIA-ME.md` |
| Y7 | E11 | EM ANDAMENTO: s36–s38 (inspeção AG19; minijogo; Álbum; Opções; Conexão de dados). Achado AG20. Faltam Músicas, Cenas, Fluxograma no jogo, Instalar, rotas, finais, Conversa a Dois, vídeos e o D1. Ramo A do 104: exige tirar temporariamente o save do D1 do cartão isolado (não feito sem aval); ramo C: não fabricável | `AG/COBERTURA_SESSOES_07DEZ.md` |
| Y8 | D1 | escopo exato da ISO experimental do D1 PRONTO (build não autorizado); A3 sobrepõe o CUIDADO! V13 e todos os aprovados | `AG/CANDIDATAS_D1_07DEZ/LEIA-ME.md` §4 |
| Y9 | texto fora das cenas | CONCLUÍDO: na ISO EXP, só os títulos reservados do Álbum (`AlbumList.txt`); Fluxograma 0 trechos JP (o JP tem 119) | `AG/ISO_EXP_D2_07DEZ/JP_FORA_DAS_CENAS.txt` |
| Y10 | remoção da ISO base intermediária | FEITA (condições comprovadas; reprodução com o mesmo md5) | `AG/ISO_EXP_D2_07DEZ/REMOCAO_ISO_BASE_07DEZ.md` |

**Novos em build/ (só teste, reprodutíveis):**
- as ISOs de inspeção do AG19 `build/iso_teste/Oreimo_D2_INSPECAO_KIFK0015A_AG19{,_CANDIDATA}_07dez.iso`;
- `build/ag19_raiz_07dez/` (raiz temporária com links; cópia só das 3 cenas, com a candidata);
- `build/saida_d2_posA6_repro07dez/`, `build/saida_inspecao_d2_ag19*/`.

**Arquivos oficiais modificados:** nenhum nesta rodada.
**Próximo passo seguro:** suas decisões (`AG/CONFERENCIA_MIKE_07DEZ/INDICE.md`); continuar o E11 (Músicas, Cenas, Fluxograma, Instalar, rotas);
build experimental do D1 e aplicação do AG19 só com autorização.


**Pedido do Mike 07/12 (noite 2), "AUTORIZAÇÕES PÓS-CONFERÊNCIA, ISO EXPERIMENTAL DO D1 E CONTINUIDADE DOS TESTES"**
(`AG/PROMPT_MIKE_07DEZ_AUTORIZACOES_POS_CONFERENCIA.txt`, 12 itens):

| passo | item | estado | onde |
|---|---|---|---|
| Z1 | AG19: 3 quebras oficiais + regressão | **CONCLUÍDO**: só ＿ nas 3 unidades (diff = 3 linhas; backup `PF/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ/`); 3/3 vistas no jogo (sw1x, inspeção); teste novo `testes/teste_area_segura_caixas.py` + `testes/area_segura_excecoes.tsv`; EBOOT e quebrador NÃO alterados. Achado **AG19b**: mais 4 linhas marginais (485–489 u) | `AG/AG19_linhas_largas_07dez/LEIA-ME.md` §6–§7 |
| Z2 | AG20 bd_pmenu "Personagens" | **CANDIDATA + VALIDADA NO JOGO (D2)**: causa = palavra v3 95 px × mancha ~80 px no estado vazado; candidata só alonga a mancha (0 px fora da célula); no jogo, vigente "ersonagens" × candidata inteira; D1 só por textura (minijogo não aparece no Extras do D1). Aprovação = Mike | `AG/AG20_bd_pmenu_07dez/LEIA-ME.md` §5; ISO `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso` (19c23a39…) |
| Z3 | USOU!! | **ENCERRADO** (decisão do Mike: versão atual mantida, sem variante nova) | `AG/E7_USOU_07DEZ/acabamento_07dez/LEIA-ME.md` §5 |
| Z4 | teste novo do D2 pós-A6 | **CONCLUÍDO**: `testes/teste_estado_d2_pos_A6.py` — TUDO OK + 12/12 testes negativos detectados; teste histórico e base 07/11 preservados (sha256) | `AG/TESTE_AUDITORIA_D2_DIAG_07DEZ/LEIA-ME.md` §5 |
| Z5 | ISO experimental do D1 | **GERADA E VALIDADA**: `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso` (md5 1ea0b2ba…); construtor + A3 (343 linhas); diferenças × entrega todas explicadas; A3 32/32, 5 regressões, roundtrip 35/35, quebra, área segura; reprodutível (md5 idênticos); entrega intacta (53eab298) | `AG/ISO_EXP_D1_07DEZ/LEIA-ME.md` |
| Z6 | transparências D1 no jogo | **PARCIAL**: sw1x (título, Extras, Álbum/NOVO, Músicas, Cenas, Fluxograma, Lista O.R.E., Carregar, Conexão) e OpenGL 2× em vídeo JP × entrega × EXP (título, Extras, Álbum, CG): sem franja nova; NOVO = entrega. Cut-ins "Pegou!", TK e CUT_PCUT03 do D1 ainda não vistos (exigem inspeção de cenas) | `AG/ISO_EXP_D1_07DEZ/LEIA-ME.md` §4 |
| Z7 | ramos A e C do tipo 104 | **A VISTO** (6/6 no Histórico; cartão isolado restaurado 12/12); **C**: requisitos investigados; precisa de save real de jogo completo; nada fabricado | `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §7 |
| Z8 | E11 cobertura | EM ANDAMENTO (sessões s39–s50, s5x, s5y). AG19b: 2/4 linhas vistas sem contato; @72 do `_GSEN_0003A` fora do caminho padrão; `_GSEN_0024A` inconclusivo (o emulador para em modo inspeção) — `AG/AG19_linhas_largas_07dez/LEIA-ME.md` §8 | `AG/COBERTURA_SESSOES_07DEZ.md` |
| Z9 | pacote de conferência | ATUALIZADO com arquivos `N2_*` (os anteriores intactos); ZIP v2 ao lado do v1 | `AG/CONFERENCIA_MIKE_07DEZ/INDICE.md` (seção "noite 2") |
| Z10 | espaço | FEITO: as 2 ISOs de inspeção do AG19 removidas após prova de reprodutibilidade; nenhuma outra ISO anterior removida; camadas 3/4 não; Ollama e backups preservados | `AG/AG19_linhas_largas_07dez/aplicacao_oficial/REMOCAO_ISOS_INSPECAO_AG19_07DEZ.md` |
| Z11 | indicadores | FEITO (etapas separadas; 573/578 e 137 explicados) | `AG/INDICADORES_D1_D2_07DEZ.md` (seção "noite 2") |
| Z12 | continuidade | docs atualizados (backup `PF/_HISTORICO/DOCS_ANTES_NOITE2_07DEZ/`) | — |

**Arquivos oficiais modificados nesta rodada:** só 3 cenas do D2 (AG19: `_KIFK_0015A`, `_BKIR_0018A`, `_FAYA_0006G`, só quebras).
**Novos em build/iso_teste/ (teste, reprodutíveis):** ISO EXP do D1 + recuperação, base intermediária do D1 (24ca10d7), ISO de teste do AG20 (D2).
As cópias de prova (REPRO) e as ISOs de inspeção criadas nesta rodada foram apagadas depois do uso (documentado em cada pasta).
**Próximo passo seguro:** decisões do Mike (conferência, AG20, E5 D1); D1 no jogo: inspeção de uma cena com "Pegou!" e de uma com réplica
(cut-ins e TK do lote E5); ramo C só com um save real; AG19b restantes (jogo normal ou inspeção com a pasta inteira); E11 (rotas, finais, Records, Conversa a Dois). Espaço livre: 12 GiB.


**Pedido do Mike 07/12 (noite 3), "CONTINUIDADE PÓS-ISO EXPERIMENTAL DO D1 E AMPLIAÇÃO DA VALIDAÇÃO FINAL"**
(`AG/PROMPT_MIKE_07DEZ_CONTINUIDADE_POS_ISO_EXP_D1.txt`, 11 itens). Nada promovido, aprovado ou publicado. Nenhuma ISO oficial
alterada; a entrega D1 (53eab298) está intacta.

| passo | item | estado | onde |
|---|---|---|---|
| N3-1 | preservação | FEITO: ISO EXP D1 (1ea0b2ba) e D2 (0f8c3adc), entrega, F14, 22NOV_ap, originais, manifestos e ZIP v2 (md5 7652a6a3) intactos | — |
| N3-2 | transparências D1 no jogo (cut-ins/TK) | **CONCLUÍDO**: script novo `AG/scripts/iso_inspecao_pasta_07dez.py` (pasta inteira da cena); AKYO_0030A (Pegou! ORN01) e AKYO_0020T (Início da Conversa a Dois + balão □), JP × entrega × EXP, sw1x e OpenGL 2×. Pegou! OpenGL 2×: franja escura 1,81 % (entrega) → 0,51 % (EXP) ≈ 0,27 % (JP); halo claro EXP 0,86 % ≈ JP 0,83 %. PCUT03: entrega → EXP 0 px mais escuros, 358 mais claros (só na borda externa). Geometria e posição preservadas | `AG/D1_CUTINS_JOGO_07DEZ/LEIA-ME.md` |
| N3-3 | AG20 | FEITO: ISO de teste preservada; D1 sem o minijogo no Extras = igual ao JP; coerência D1×D2 conferida; sem variantes novas | `AG/AG20_bd_pmenu_07dez/LEIA-ME.md` §6 |
| N3-4 | AG19 / AG19b | AG19 preservado. **3/4 vistas sem contato**: `_GSEN_0024A`@329 vista (s67, pasta inteira + O.R.E. 55): x≈412; o "Bad execution access" era da inspeção só-OBJ. `_GSEN_0003A`@72 = ramo de Record (O.R.E. 47 de `_GSEN_0000A`): INCONCLUSIVO. Falas não alteradas; exceções individuais atualizadas (teste 37.166/37.166). **Achado novo AG22** (texto ampliado passa do pé da caixa; `_GSEN_0025A` bloco 20 cortado no jogo) | `AG/AG19_linhas_largas_07dez/LEIA-ME.md` §9–§10 |
| N3-5 | verificador 14/17 | **CONCLUÍDO**: G1 = invocação sem `--base-jp`; G3 (EXP) = HUD bd_zano aprovado; C1 (entrega) = **defeito real AG21**; M1 = retrato da entrega × correções aprovadas/experimentais (757/757 classificadas, 0 sem explicação). Com `--base-jp`: entrega 16/17, EXP 15/17. Verificador e expectativas não alterados | `AG/VERIFICADOR_14_17_D1_07DEZ/LEIA-ME.md` |
| N3-6 | ramo C | **BLOQUEADO** (registrado): as consultas da janela 1900 do D2 são ao Tsuzuku D1 (NPJH50568, provado) e quase certamente ao Portable 2011 (ULJS00358); C exige save completo de um dos dois; não há nos ambientes autorizados; nada fabricado | `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §8 |
| N3-7 | E11 | AVANÇADO: grafo estático (script novo `AG/scripts/e11_grafo_cenas_07dez.py`): D1 EXP 300 cenas 0 erro, D2 EXP 269 cenas 0 erro, grafos = JP, finais 30/30 e 17/17 alcançáveis; entrega D1 = 1 erro (AG21). `_JDAI_*` (D2) = Cenários extras, desbloqueio por save do D1: bloqueado. Matriz v3 | `AG/E11_COBERTURA_07DEZ/LEIA-ME.md`; `AG/COBERTURA_JOGO_D1_D2_v3_07dez.tsv` |
| N3-8 | conferência | pasta complementar `AG/CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/` (itens 01, 12, 17, 18, 19 e o novo 20 = AG21); v2 intocado | `…/COMPLEMENTO_N3/INDICE.md` |
| N3-9 | próxima construção D2 | lista de diferenças preparada (o que a EXP D2 não tem: AG19 ×3 e as candidatas que dependem do Mike); nenhum build | `AG/PROXIMA_CONSTRUCAO_D2_07DEZ.md` |
| N3-10 | espaço | 6 ISOs de inspeção do D1 e 2 do D2 (`_GSEN_0024A`) removidas depois da prova de reprodutibilidade (REPRO = md5 igual); camadas 3/4 não executadas; Ollama preservado | `AG/D1_CUTINS_JOGO_07DEZ/REMOCAO_ISOS_INSP_*.txt` |
| N3-11 | documentação | STATUS, CLAUDE.md, PROMPT_RETOMADA, REPASSE, HANDOFF, INDICE_PENDENCIAS, indicadores, cobertura (backup `PF/_HISTORICO/DOCS_ANTES_N3_07DEZ/`) | — |

**Achados novos:**
- AG21 (ALTA): a janela de Record do BKIR_0107A na **entrega** do D1: a 2ª opção salta para outra cena. Está correto na EXP. Não foi
  confirmado no jogo.
- AG22 (MÉDIA, D2): texto ampliado ｛N：｝ em 3 linhas passa do pé da caixa. 1 caso cortado no jogo, 1 rente e 5 por medida. Nada
  alterado (`AG/AG22_altura_escala_07dez/LEIA-ME.md`).
- Cartão isolado: a s64 gravou o save do D2. Ele foi restaurado do checkpoint slot05 (12/12), e os alterados foram guardados em
  `build/checkpoints/_CARTAO_ALTERADO_s64_07dez_NPJH50569/`.
**Arquivos oficiais modificados nesta rodada:** nenhum.
**Config/cartão do PPSSPP isolado:** voltou a software 1×; o cartão foi conferido (12/12).

### Continuação 07/12/2026 (noite 4) — mesmo pedido, depois do limite de uso (N4)
Nenhum arquivo oficial, ISO oficial, manifesto, A3 ou entrega foi alterado. As ISOs EXP D1 (1ea0b2ba) e D2 (0f8c3adc) e o ZIP v2
(7652a6a3) estão intactos.

| passo | item | estado | onde |
|---|---|---|---|
| N4-1 | ramo C | **LÓGICA ESCLARECIDA** (s68/s69/s69b, depuração só de leitura). 1ª consulta: ULJS00358 `SYSTEM.DAT`; 2ª: NPJH50568 `SYSTEM.DAT`. Valor 2 = elemento 166 ∈ {1,2} (2011) ou byte 8 ≠ 0 (D1); basta um. "Completo" = CGs de evento completas (textos 3213/3214/4766/4768), a mesma condição do Bônus que libera os `_JDAI`. Teste ainda BLOQUEADO (sem save real) | `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §9, `…/ramo_C_logica_07dez/` |
| N4-2 | AG19b | **CONCLUÍDO 4/4**: `_GSEN_0003A`@72 vista (s70; série `_GSEN_0000A`→`0003A`, O.R.E. 47 usado): x≈415; exceção atualizada; teste 37166/37166 | `AG/AG19_linhas_largas_07dez/LEIA-ME.md` §11 |
| N4-3 | transparências D1: janela de Record / ícones | **CONCLUÍDO**: AKYO_0030A bloco 118, JP/entrega/EXP, sw1x (s72–s74) e OpenGL 2× (s75–s77); `os_icon` v6 aprovado na EXP; sem franja nem halo | `AG/D1_CUTINS_JOGO_07DEZ/LEIA-ME.md` §5 |
| N4-4 | E11 | AVANÇADO: escolha de rota em execução normal (s71); encadeamento `_GSEN` (s70); Instalar do D2 (s78); vídeo e HCA do D2 10/10 = JP (`AG/scripts/e11_audio_video_d2_07dez.py`); matriz v3 com a coluna N4 | `AG/E11_COBERTURA_07DEZ/LEIA-ME.md`, `COBERTURA_SESSOES_07DEZ.md` |
| N4-5 | AG21 | analisado: duas entradas para o O.R.E. 28 (campo +18 = 0/4); a condição da 2ª não foi identificada, por isso não foi visto no jogo | `…/COMPLEMENTO_N3/20_…/AG21.md` |
| N4-6 | AG19 no pacote | confirmado: as evidências das 3 correções estão no ZIP v2, item 17 | — |
| N4-7 | próxima construção D2 | lista conferida: depois da ISO EXP só mudaram os 3 arquivos do AG19 | `AG/PROXIMA_CONSTRUCAO_D2_07DEZ.md` |
| N4-8 | conferência | acréscimo N4 no `COMPLEMENTO_N3/INDICE.md` (itens 1, 12, 17, 18, 20 + observação "Troca concluída") | — |
| N4-9 | espaço | ISO de inspeção `_GSEN_0000A` e as 3 do AKYO_0030A (reconstruídas, md5 = registro) apagadas depois da prova; dados instalados da s78 retirados do cartão e guardados em `build/checkpoints/_INSTALACAO_s78_07dez/` (198 MiB); 10,97 GiB livres medidos no fim (os vídeos de gravação do PPSSPP isolado ocupam 2,4 GiB; mantidos) | `REMOCAO_*` |
| N4-10 | PPSSPP | config de volta a software 1× (DumpFrames/DumpAudio False); cartão 12/12 depois de cada sessão; vídeos OpenGL s75–s77 em `build/ppsspp/config/ppsspp/PSP/VIDEO/` | — |
| N4-11 | documentação | **CONCLUÍDO**: STATUS, CLAUDE.md, PROMPT_RETOMADA, REPASSE, HANDOFF, INDICE_PENDENCIAS, indicadores e cobertura (backup `PF/_HISTORICO/DOCS_ANTES_N4_07DEZ/`) | — |

**Não executado / pendente:** rotas completas e finais em execução normal (só amostra); ramo C, `_JDAI` e AG21 no jogo (exigem save
real ou condição desconhecida); camadas 3 e 4 de limpeza (não autorizadas). **Próximo passo seguro:** as decisões do Mike (conferência
v2 + complemento N3/N4, AG21, AG22, AG20, E5 do D1). Mais cobertura de rotas pode seguir pelo mesmo método da s71, a partir de saves
isolados.

### 08/12/2026 — pedido "CONTINUIDADE PÓS-N4, COBERTURA DAS ROTAS, FINAIS E CONTEÚDOS DESBLOQUEÁVEIS" (R)
Pedido: `AG/PROMPT_MIKE_08DEZ_ROTAS_FINAIS_DESBLOQUEAVEIS.txt`. Nenhum arquivo oficial, ISO oficial ou experimental, manifesto, A3, EBOOT
ou entrega alterado. Backup dos documentos: `PF/_HISTORICO/DOCS_ANTES_R_08DEZ/`.

| passo | item | estado | onde |
|---|---|---|---|
| R1 | mapa estático de rotas D1/D2 (semântica do tipo 0/1 lida no EBOOT; comparadores) | CONCLUÍDO | `AG/ROTAS_08DEZ/LEIA-ME.md` |
| R2 | roteiros mínimos D2 (23 fins) e D1 (22 fins da 1ª partida, todos conferidos por reexecução exata) | CONCLUÍDO: D2 23 fins (+ roteiro KIFK com Records 45/46); D1 34 fins, todos com testemunha conferida (22 da 1ª partida + 12 de progresso, com `--sistema`/`--passar`) | `AG/ROTAS_08DEZ/ROTAS_D{1,2}_ROTEIRO*.tsv` |
| R3 | piloto de rotas no PPSSPP isolado (execução normal, só botões + leitura de RAM) | FEITO; correções: lado na janela, réplica na fala seguinte, parada no título (D1 sem "_"), `parado_seg`, índices PT (`--iso`), janela de uma fala, □ repetido, espera de vídeo só na fala antes do 706 (`videos_fala`) e com limite (`video_max_seg`); executor encerra emulador travado | `ferramentas/ppsspp/piloto.py`; lições em `AG/ROTAS_08DEZ/LEIA-ME.md` §6 |
| R4 | partidas normais D2 | **10/10 finais bons do D2 em jogo normal** (`_BKIR_0035A`, `_CKUR_0024E`, `_CKUR_0024F`, `_DSAO_0034A`, `_EMAN_0029E`, `_FAYA_0033E`, `_GSEN_0029E`, `_IYAM_0008E`, `_KIFK_0039E`, `_LTAM_0003A`) + 5 finais ruins (`_BKIR_0040B`, `_IYAM_0007B`, `_DSAO_0060B`, `_EMAN_0026B`, `_FAYA_0026B`); LTAM exigiu o Record 46 (KIFK com as 2 réplicas do `_KIFK_0006T`) e Novo jogo. Finais ruins restantes (8) não jogados | `AG/ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv`; checkpoints `build/checkpoints/D2_ROTAS_08dez_0*` |
| R5 | AG21 (item 4) | CONCLUÍDO (análise): entrada 1 inerte (contagem 0), entrada 2 ativa; entrega salta ao `BKIR_0109E`; EXP certa; reprodução no jogo pendente (rota Kirino do D1) | `AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md` |
| R6 | AG22 (item 5) | CONCLUÍDO (resumo para decisão; JP × EN × PT) | `AG/AG22_altura_escala_07dez/LEIA-ME.md` §5 |
| R7 | texto 4623 (item 9) | CONCLUÍDO (contexto com capturas da s78); nada alterado | `AG/TEXTO_4623_08DEZ/LEIA-ME.md` |
| R8 | ramo C / `_JDAI` (item 3) | BLOQUEADO por progresso: "CG completo" do D1 = 86 entradas do Álbum; limite inferior de 16 partidas; plano de 21 partidas que cobre as 167 imagens (`ROTAS_D1_PLANO_CG.txt`) — partidas do D1 EM ANDAMENTO (R10) | `AG/ROTAS_08DEZ/ROTAS_D1_PARTIDAS_CG.txt` |
| R10 | partidas normais D1 (EXP, sistema limpo) | EM ANDAMENTO: NPJH50568 antigo copiado (`build/checkpoints/D1_CARTAO_ANTES_ROTAS_08dez/`) e retirado do cartão; 1ª inicialização (criar dados salvos) e Opções "Pular" = Tudo (○ Confirmar); endereços `0x08B0D1E8`/`0x08B0D1E4` conferidos; partida 1 do plano (`BKIR_0160E` via `BKIR_0130G`) rodando (s87) | `AG/ROTAS_08DEZ/LEIA-ME.md` §6 itens 15–16 |
| R9 | matriz v4 (item 13) | gerador pronto (`AG/scripts/rotas_matriz_v4_08dez.py`); gerar no fim da rodada | — |

**Observação de método:** o cartão isolado já tinha progresso de sessões anteriores (inclusive inspeções). Por isso Álbum e Fluxograma
do D2 (Progresso 22% em 08/12) não servem de numerador de jogo normal; o numerador é o registro de partidas.

### 08/12/2026, 20h45 — pausa pelo limite semanal (estado da seção R)
| passo | estado | onde |
|---|---|---|
| R2 jogo normal D2 | 15/23 fins (10 bons + 5 ruins); 8 maus finais com plano pronto, NÃO executados | `AG/ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv`, `planos_piloto/rota6_*` |
| R2/R3 jogo normal D1 | 1ª fase CONCLUÍDA (16 partidas, 13 fins, 0 cena fora do roteiro); 2ª fase INICIADA: d1_17 em curso às 20h40, lote com parada segura (PARAR_LOTE) depois dele; d1_18–d1_24 NÃO executados | `testes/visuais/etapaE_08dez/lote_d1_s90.log`, `build/checkpoints/D1_ROTAS_08dez_*` |
| R4 AG21 | EXP REPRODUZIDA em jogo normal (s90r5); entrega NÃO executada (plano pronto) | `AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md` §4 |
| R8 matriz v4 | GERADA (só partidas com fim) | `AG/COBERTURA_JOGO_D1_D2_v4_08dez.tsv` |
| R10 CG completo / ramo C / _JDAI | dependem da 2ª fase; NÃO alcançados | `AG/ROTAS_08DEZ/ROTAS_D1_PLANO_CG.txt` |
| Guias da internet (pedido da noite) | NÃO iniciado (limite semanal) — prioridade da retomada | `AG/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md` §9–§10 |
| Relatório itens 1–14 | EM ANDAMENTO (esqueleto) | `AG/ROTAS_08DEZ/RELATORIO_08DEZ_ITENS_1_14.md` |
Próximo comando seguro: `AG/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md` §3 (conferir) e §12 (relançar). Backup dos documentos: `PF/_HISTORICO/DOCS_ANTES_RETOMADA_08DEZ/`.
Desfecho 21h04: d1_17 travou em `FAYA_0031A`@1; lote saiu por PARAR_LOTE; cartão = checkpoint d1_15 (12/12 sha256); próximo plano d1_17.
09/12 20h21: 2ª fase do D1 CONCLUÍDA (s91; 10/10 partidas iguais ao roteiro; D1 284/299 cenas, 21/34 fins, imagens 167/168). "CG completo"
ainda NÃO conferido no jogo (próximo passo: Álbum do D1 → Conexão de dados no D2). Detalhes: `AG/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md` §16.
