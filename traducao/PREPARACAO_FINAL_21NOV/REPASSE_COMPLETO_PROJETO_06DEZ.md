# REPASSE COMPLETO — atualização de 06/12/2026 (etapa D)

> **08/12/2026, 20h45 — PAUSA PELO LIMITE SEMANAL (pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`). Retomar por `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`** (estado exato, checkpoints, próxima ação, comandos). Pedido de rotas de 08/12 continua EM ANDAMENTO: D2 15/23 fins e D1 13/34 fins em jogo normal (todas as partidas iguais ao roteiro); 1ª fase do D1 concluída (d1_01–d1_16, inclusive AG21 reproduzido na EXP); 2ª fase parada com segurança (PARAR_LOTE) depois do d1_17; guias da internet: prioridade da próxima sessão. Nada alterado em ISO oficial, manifesto, A3 ou tradução; nada promovido ou publicado.

Complementa o `REPASSE_COMPLETO_PROJETO_04DEZ.md`, que **continua válido** para estrutura, ferramentas, comandos, fluxos, regras e
histórico até 04/12. Este arquivo registra só o que mudou em 06/12. Nada desta etapa foi formalizado.

## 1. Pedidos do Mike nesta etapa
- **Prompt V4 de 04/12** (`traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_04DEZ_V4_COMPLETO.txt`):
  - investigar P01–P11;
  - fazer a auditoria global D1/D2 e a matriz de cobertura;
  - testar o ORN149 no PPSSPP;
  - criar saves e checkpoints próprios;
  - preparar propostas para ORN120/ORN126/bd_thelp01 e os 14 degraus;
  - documentar continuamente;
  - entregar o relatório A–M.
  - As restrições do §10 seguem em vigor: sem manifesto, A3, ISO, executável ou scripts de cena; D1 vigente intocado; sem formalizar;
    sem registrar aprovação.
- **1º complemento (06/12):**
  - acabamento antigo do D1;
  - tratamento interno das letras (SELECT/ESCOLHER/SET?/USAR?, contraformas, borda de 1 px, antisserrilhado), sem forçar vazados onde a
    anatomia não comporta;
  - indicadores de modo com a base alinhada ao ■ como no EN, inclusive no D1;
  - auditoria geral.
- **2º complemento (06/12):**
  - **ESCOLHER + USAR?** (preferência terminológica);
  - letras mais leves e naturais sem perder a altura;
  - reproduzir o "embaçado" do original por construção, nunca por desfoque gaussiano;
  - vazados e borda de 1 px também no USAR?;
  - família única;
  - liberdade para sair da geometria binária do v6, mantendo o v6 e as anteriores como controle;
  - escolha visual, não só por métricas;
  - alinhamento dos indicadores pela base do ■ ("é precisamente o que eu queria");
  - não considerar correto só por existir no JP;
  - atualizar CLAUDE.md, STATUS, HANDOFF, CHECKPOINT, PROMPT_RETOMADA, REPASSE, INDICE e OCORRENCIAS;
  - cuidar do espaço em disco.

## 2. Resultados (detalhe em `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_GLOBAL_D1_D2_06DEZ.md`)
- **Lettering os_icon:**
  - **Modelo do original medido:** tinta antisserrilhada de ≈1 px; a placa é uma dilatação em tons de cinza da tinta, com a curva de
    cada disco; os vazados surgem onde não há tinta a ≤1 px; sombra (+1,+1). O "embaçado" está na textura; o PPSSPP 2× só acrescenta a
    filtragem bilinear.
  - **Motor:** `AG/scripts/lettering_os_icon_v2.py`, com glifos vetoriais, calibrado no SELECT/SET? (massa 64,5 × 62,9).
  - **Rodadas:** CAND2 (glifos 2.0, controle; tinha o S com cara de "$" e o C com gancho) e **CAND3** (glifos 2.1) N1 calibrada, N2
    leve e N4 aberta (U/A/R de 5 px, com vazados naturais).
  - D2 com os círculos do JP (corrige o □ rosado).
  - Documentação: `AG/P03_P02_lettering_os_icon/candidatas_v21_06dez/LEIA-ME.md`.
- **P11:** AA e integração com as faixas conferidos; `sg_systex` medido (sem defeito).
- **P09:** pulsação de 250 ms (código), geometria igual à do JP: sem defeito técnico.
- **P10:** **confirmado no D2** em OpenGL 2× sobre a parede clara (s16): linha escura à direita do USOU!! pequeno, por causa dos
  transparentes pretos; a candidata de paleta corrige na simulação.
- **P07:** **confirmado no jogo** (s18, ramo B, nomes e falas em JP na cena e no Histórico); checkpoint slot05.
- **AG06:** o JP mantém as linhas 1–4 curtas ao lado do ícone (s19, ISO JP; 0 páginas acima do limite nos 2 discos); o PT invade em
  todas. Auditoria e proposta em `AG/AG06_dicas_sobre_icone/`.
- **AG11:** 2.567 unidades vazias nos arquivos de cena do D2, mas em PT na ISO de teste (herdadas da base F14).
  - **Correção (06/12, noite):** essas unidades não eram traduções faltantes. Foram traduzidas, consolidadas e auditadas nas Fases
    8–14, e a importação (A6) estava só adiada.
  - Um build novo as poria em **JP**, não em EN, porque o D2 usa `--base-jp`. Isso foi medido.
  - **Importadas OFICIALMENTE em 06/12** (etapa E, autorizada): ST rev1, revisão editorial pendente. Ver §7.
- **Matriz de cobertura:** `AG/COBERTURA_JOGO_D1_D2.tsv` (script `AG/scripts/matriz_cobertura.py`).

## 3. Scripts novos (todos em `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/`)
- `lettering_os_icon_v2.py`: opções `--glifos 2.1`, `--aberta`, `--circulo-jp`. Sem opções, reproduz a CAND2 bit a bit.
- `folha_lettering_v2.py`: folhas comparativas com 4 fundos, alfa, tinta, diferença, 1:1 e simulação 2×, mais métricas.
- `auditar_dicas_icone.py`: AG06.
- `matriz_cobertura.py`: matriz D1/D2.
- Anteriores da etapa: `candidata_sg_auto_skip_base.py`, `candidata_sg_auto_skip_d1.py`, `folha_sg_auto_skip.py`,
  `candidata_lettering_os_icon.py`, `simular_filtragem.py`, `candidata_paleta_transparente.py`, `auditar_bordas_*.py`.

## 4. PPSSPP (ambiente isolado)
- Sessões s12–s19 (`testes/visuais/etapaD_06dez/`); tabela em AUDITORIA §3.
- Checkpoints `build/checkpoints/D2_22NOV_ap_slot01…05_*`; o cartão atual tem os slots 01–05.
- Config: software 1× (backups `build/ppsspp/ppsspp_ini_sw1x_antes_sessao_s1{3,5}_*.ini`).
- Vídeos em `build/ppsspp/config/ppsspp/PSP/VIDEO/` (s13 PT, s14 JP, s16 P10).
- Lições de navegação: PROMPT_RETOMADA_06DEZ §5.

## 5. Pendências e decisões
Lote de decisões D-L1…D-D1 em AUDITORIA §6. Continuam pendentes de antes:
- ORN120 (pequeno + cut-in), ORN126, bd_thelp01 e as 14 candidatas de degraus: sem avanço nesta etapa;
- teste do ORN149 pelo Mike no PPSSPP;
- importação A6;
- revisão editorial do D2 (0 `ok`).

## 6. Erros e correções desta etapa (registro)
- 1ª candidata P11 do D2 movia o ■: descartada.
- DIAGNOSTICO_P02_P03 dizia que as células 0/1 eram iguais: corrigido.
- CAND2: S com cara de "$", C com gancho, perna do R e haste do "?" fora da grade; corrigidos na CAND3. Duas versões intermediárias
  do "?" liam como "7" e foram refeitas antes de qualquer registro.
- s15: "Novo jogo" por engano. s17: janela 215 passada sem Record. Nas duas, nada foi salvo.
- Matriz de cobertura: a 1ª versão confundia nomes de cena do D1 e do D2; corrigida (prefixo "_" e pasta da sessão).

## 7. Etapa E (06/12, noite) — o que mudou nos arquivos oficiais (autorização do Mike)
* **Pedidos do Mike:** `AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt`, `AG/PROMPT_MIKE_06DEZ_COMPLEMENTO_HISTORICO_AG11.txt` e
  `AG/PROMPT_MIKE_06DEZ_AUTORIZACAO_IMPORTACAO.txt`. Checkpoint: `PF/CHECKPOINT_06DEZ_ETAPA_E.md`.
* **A6 (importação oficial):**
  * o que mudou: `traducao/disco2/cenas`, `sistema/envpsp.tsv` e `sistema/album.tsv`;
  * script: `AG/scripts/a6_importacao_oficial.py`;
  * relatório: `AG/AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md`;
  * backup: `PF/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/`.
* **Tipo 104:**
  * o que mudou: `ferramentas/{oreimo_script,tradfile,alinhar,construir}.py`, `traducao/disco2/cenas/_AKYO_0000A.txt` (e
    `_AASTARTPOINT`, 2 unidades de depuração sem PT) e `traducao/disco2/alinhamento.csv`;
  * script: `AG/scripts/e2b_tipo104_oficial.py`;
  * relatório: `AG/P07_falas_tipo104/integracao_oficial_06dez/LEIA-ME.md`;
  * backup: `PF/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ/`.
* **Relatórios derivados regenerados:** `traducao/disco2/auditoria_caixas.tsv` (38 `REFORMULAR?`, 2 ORFA, iguais à F11/F13) e
  `ore_termos.tsv`.
* **Propostas não aplicadas:**
  * E4/AG06: `AG/AG06_dicas_sobre_icone/revisao_E4/`;
  * E3: cópias do EBOOT com Sim/Não em `build/e3_eboot/`;
  * E2: tradução das 18 falas, já integrada com ST rev1.
* **Novos:**
  * AG15: título do PARAM.SFO em JP (decisão);
  * matriz v2 com 8 níveis: `AG/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv` (script `AG/scripts/matriz_cobertura_v2.py`).
* **Ferramentas, usar assim:**
  * a validação em memória `AG/scripts/ag11_validar_build_independente.py --raiz . --saida <json>` confere que as cenas oficiais
    reproduzem a F14 sem gerar ISO;
  * `construir.py` recusa um bloco 104 que precise de 2 caixas.

## 8. Continuidade pós-A6 e auditoria de armazenamento (06–07/12)
* **Pedidos do Mike:** `AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_A6.txt` e `AG/PROMPT_MIKE_06DEZ_AUDITORIA_ESPACO.txt`. Checkpoint: passos C1–C7
  em `PF/CHECKPOINT_06DEZ_ETAPA_E.md`.
* **Documentos novos (AG):**
  * `CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md`: pacote textual para o Mike;
  * `ESTADOS_COBERTURA_SEPARADOS_06DEZ.md`: extraído, traduzido, importado, experimental, revisado, aprovado, em JP, intencional,
    inacessível, fora das cenas;
  * `INDICADORES_D1_D2_07DEZ.md`: indicadores por contagem;
  * `PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md`: `construir.py --disco 2 --base-jp` + A3 22NOV_ap `--hud`, validação contra a 22NOV_ap,
    espaço necessário ≈ 5 GiB com margem;
  * `ESPACO_06DEZ/`: inventário, duplicatas por sha256, tabela das 39 ISOs, camadas e política.
* **Ferramenta:** `ferramentas/sincronizar_envpsp.py`, linha 36: o tipo 104 nunca é tratado como título de cena (o original está no backup
  E2B).
* **Achados:**
  * 43 unidades do D2 com PT e sem ST: são as "43 da V4", que já estavam assim antes da A6;
  * o `build/imagens/disco2/pt_ui/` oficial tem 74 PNGs, contra 169 na raiz da F14. As 95 a mais entram pelo manifesto (A3), que é o
    mecanismo previsto;
  * as 4 raízes de fase do D2 guardam cada uma uma cópia exata da ISO JP original (5,58 GiB no total);
  * `Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso` é idêntica à entrega;
  * `build/ollama` (13,64 GiB): modelos do tradutor_contextual, sem uso desde 07/11.
* **Ferramentas de espaço** (só leitura): `AG/scripts/auditoria_espaco.py` (cerca de 10 min; sha256 só de arquivos de mesmo tamanho),
  `auditoria_espaco_isos.py` e `auditoria_espaco_camadas.py`.

## 9. Execução das camadas 1 e 2 do plano de espaço e continuidade E5–E13 (07/12)
* **Pedido do Mike:** `AG/PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt` (camadas 1 e 2 autorizadas; 3 e 4 não; Ollama preservado; nenhum build
  só para testar a limpeza; continuar E5–E13; não construir a ISO nova ainda). Checkpoint: C8–C9 em `PF/CHECKPOINT_06DEZ_ETAPA_E.md`.
* **Execução:** `AG/scripts/espaco_executar_camadas12_07dez.py` (`--simular`/`--executar`; recusa caminhos protegidos; confere a pasta
  inteira, arquivo a arquivo, antes de trocar por link). Registro: `AG/ESPACO_06DEZ/EXECUCAO_07DEZ/REGISTRO.tsv` (caminho, tamanho, sha256,
  cópia preservada) e `RELATORIO_EXECUCAO_CAMADAS_1_2.md`. 16,10 GiB recuperados; livre 4,85 → 20,95 GiB.
* **Antes de remover os `build/saida_*`:** `AG/scripts/espaco_unicidade_saidas.py` comparou cada folha GPDA (OBJ, GIM, áudio, gz
  descompactado) com as 39 ISOs e os outros RES.DAT/first.dat. Só 4 pastas sem nenhuma folha única foram removidas; 11 guardam gráficos/OBJ
  únicos de outubro e ficaram (por isso a camada 1 rendeu 0,86 e não 2,95 GiB).
* **Links:** só links simbólicos de pasta, no padrão que `d1final`/`d1retomada` já usavam; nenhum hard link. Cada raiz tem um
  `LEIA-ME_LINKS_07DEZ.md` com o que aponta para onde. O venv das raízes continua funcionando (numpy/PIL/cv2 importam).
* **Validação sem build:** md5 das 9 ISOs protegidas; backups C0, A6 e E2B; manifesto 293772fa, A3 PADRAO 22NOV_ap, envpsp D1; OBJ em
  memória = F14 (exceto os 18 blocos 104); A3 32/32; 5 regressões gráficas; teste_quebra. O roundtrip NÃO foi rodado, porque grava ISO.
* **Dependências novas:** `build/venv`, `build/extraido/*`, a pasta original do Disco 2 JP e `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso`
  (usada pelo `testes_a3.py` N4).
* **Investigações:** 43 sem ST (`AG/INVESTIGACAO_43_SEM_ST_07DEZ.md`): estado ≈ rev1, proposta não aplicada. ORN149
  (`AG/ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md`): falta só a avaliação visual do Mike e animação/áudio.

## 10. E5 (transparências), E6, E12 e E13 — 07/12, manhã
* **Método E5:** simulação bilinear 2× (RGBA não pré-multiplicado × pré-multiplicado), seis fundos (três claros e três escuros),
  calibrada pelo P10 (jogo −36 × simulação −33). As candidatas mexem só na paleta ou nos transparentes: A = cor do JP; B =
  sangramento (cor dos visíveis vizinhos). Todas foram verificadas com visíveis e alfa idênticos e recodificação pela A3 idêntica.
  Scripts: `AG/scripts/e5_transparencias_07dez.py`, `e5_varredura_simulada_07dez.py`, `e5_lettering_cand3_paleta_07dez.py`,
  `e5_resumo_07dez.py`.
* **Achado AG16:** os PNGs do lote final "Pegou!" (30/11) têm os transparentes em (71,112,76), e o JP usa branco. A heurística da
  etapa D (luminância < 64) não pegava esse caso, mas a varredura completa pegou. Afeta 46 cut-ins do D2. No D1 entregue, os 61 cut-ins
  "Pegou!" têm os mesmos transparentes (71,112,76), conferido na ISO de entrega.
* **Proposta (nada aplicado):** D2 com 57 correções, D1 com 84 (só plano). O ORN149 é protegido e fica sem candidata.
* **E6:** o lixo lido pela GPU na linha 40 do sg_start são restos do `al_bg.gim.gz` comprimido no heap. A remap de paleta reduz o
  alfa médio de 90 para 13, mas é frágil e a ordem dos índices não sobrevive à A3. Decisão do Mike.
* **E12:** os 14 degraus estão sem problema de transparência; CUT_ORN120/126 entram no AG16.
* **E13:** `AG/E13_PLANO_D1_07DEZ.md` traz o inventário do D1 e um plano em etapas (escopo D-D1).
* **ISO de teste D2:** pacote único de candidatas em `AG/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5. Build NÃO executado.

## 11. Execução, ISO experimental do D2 e testes no jogo (07/12, tarde)
* **Pedido:** `AG/PROMPT_MIKE_07DEZ_EXECUCAO_INTEGRACAO.txt`. Checkpoint X1–X10.
* **Ferramentas novas** (`AG/scripts/`):
  * `regularizar_43_st_07dez.py`;
  * `e7_usou_set_07dez.py`;
  * `exp_manifesto_e5_07dez.py [2|1]`: manifesto experimental = 22NOV_ap + lote E5, com conferência de alfa e visíveis contra o PNG aprovado;
  * `a3_exp_07dez.py`: roda a A3 oficial com um manifesto experimental registrado só em memória;
  * `validar_iso_exp_d2_07dez.py`: folha a folha contra a 22NOV_ap;
  * `e5_comparar_video_usou_07dez.py` e `e5_comparar_telas_video_07dez.py`: medianas de quadros dos vídeos do PPSSPP e diferença de
    luminância.
* **ISO experimental do D2:** `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…). Relatório:
  `AG/ISO_EXP_D2_07DEZ/LEIA-ME.md`. A base intermediária `build/iso_teste/Oreimo_D2_posA6_base_07dez.iso` é reprodutível.
* **Achados:**
  * AG18: na 22NOV_ap havia um nó do Fluxograma em JP; os oficiais atuais já o traduzem;
  * AG19: linhas de 627/519 px com palavras alongadas sem espaço;
  * os rótulos de Extras ficam mais leves sem a franja, como no JP.
* **Validação no jogo:** sessões s20–s35 em `testes/visuais/etapaE_07dez/` (s21/s22/s23/s31 descartadas).
* **Lição de navegação:** em OpenGL 2× a captura pelo servidor sai preta. Mapear o caminho em software 1× e repetir em OpenGL gravando
  vídeo.

## 12. Continuidade pós-ISO experimental (07/12, noite) — checkpoint Y1–Y10
* **Ferramentas novas** (`AG/scripts/`):
  * `folhas_conferencia_07dez.py`: folhas JP/EN/PT/candidata em 1:1 e ampliadas sem interpolação;
  * `montar_conferencia_07dez.py`: monta a pasta de conferência copiando os arquivos;
  * `diag_teste_auditoria_d2_07dez.py`: diagnóstico das falhas sem alterar o teste;
  * `ag19_linhas_largas_07dez.py`: linhas acima de 480 u nos dois discos.
* **Unidade de largura:** unidade da tabela da fonte (≈ 0,75 px; FORMATOS §6). O "px" do log do `construir.py` é, na verdade, unidade.
* **EBOOT PT (D1 e D2):** a quebra automática do motor está desligada (470 → 1280). Palavra maior que 480 u fica numa linha só; o
  `quebra.Layout` não a parte.
* **Teste de mecanismo:** ISO de inspeção (`construir.py --inspecao`) e raiz temporária com links (`build/ag19_raiz_07dez/`) para
  testar candidatas textuais sem tocar nos arquivos oficiais.
* **Lição:** no PPSSPP, o cursor do menu de título volta para posições diferentes conforme a tela de onde se sai. Capturar a cada
  passo em software 1×.


## Atualização 07/12/2026 (noite 2) — autorizações pós-conferência
- Ferramentas/testes novos:
  - `testes/teste_area_segura_caixas.py` (linhas > 484 u, cenas e ISO, com negativos; exceções em `testes/area_segura_excecoes.tsv`);
  - `testes/teste_estado_d2_pos_A6.py` (estado do D2 pós-A6 com cadeia de hashes, 12 negativos);
  - `AG/scripts/validar_iso_exp_d1_07dez.py`, `ag19_aplicar_quebras_07dez.py`, `ag20_bd_pmenu_07dez.py`, `ag20_manifestos_teste_07dez.py`,
    `ag20_folha_jogo_07dez.py`, `sessao_ppsspp_gravada_07dez.sh`.
- Cenas oficiais alteradas: só as 3 do AG19 (quebras). Manifesto 22NOV_ap, A3, EBOOT e entrega do D1: inalterados.
- ISOs de teste novas: D1 EXP (1ea0b2ba…) + base 24ca10d7…; D2 AG20 (19c23a39…). Prova de reprodutibilidade do D1: md5 idênticos.
- Detalhes: `CHECKPOINT_06DEZ_ETAPA_E.md` (Z1–Z12) e `STATUS.md`.


## Atualização 07/12/2026 (noite 4) — mesmo pedido, continuação
- Ferramentas novas em `AG/scripts/` (só leem):
  - `e11_audio_video_d2_07dez.py`: compara uma ISO do D2 com o JP (USRDIR, `.awb`, `.pmf`, HCA do RES.DAT). Na EXP: 10/10 OK;
  - `d1_folha_janela118_07dez.py`: folhas da janela de Record do D1 (JP/entrega/EXP).
- Ramo C do tipo 104: blocos 224/225 do `_AKYO_0000A` consultam `SYSTEM.DAT` do ULJS00358 (elemento 166) e do NPJH50568 (byte 8).
  Basta um dos dois. Detalhes e disassembly: `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §9 e `ramo_C_logica_07dez/`.
- AG19b concluído 4/4 (exceção do `testes/area_segura_excecoes.tsv` atualizada; teste 37166/37166).
- Instalar do D2 testado (s78); os dados instalados foram retirados do cartão isolado e guardados em `build/checkpoints/_INSTALACAO_s78_07dez/`.
- Nenhuma cena, manifesto, A3, EBOOT ou ISO oficial alterada. Detalhes: `CHECKPOINT_06DEZ_ETAPA_E.md` (N4-1…N4-11).

## Atualização 07/12/2026 (noite 3) — continuidade pós-ISO EXP do D1
- Ferramentas novas (todas só leem as bases e não alteram ISOs oficiais), em `AG/scripts/`:
  - `iso_inspecao_pasta_07dez.py`: ISO de inspeção com a pasta inteira da cena, sobre qualquer base, D1 ou D2;
  - `d1_cutin_franja_video_07dez.py`, `d1_franja_tela_07dez.py` e `d1_folha_0020T_07dez.py`: franja e halo no vídeo 2× e folhas;
  - `m1_lista_completa_07dez.py`: lista completa do M1, sem alterar o verificador;
  - `e11_grafo_cenas_07dez.py`: saltos e opções PT = JP por cena, grafo de cenas e alcance dos finais.
- Achado AG21 (entrega do D1, BKIR_0107A, Record → salto de cena). Está corrigido na ISO EXP do D1.
- Achado AG22 (D2): o construtor conta a escala ｛N：｝ na largura, mas não na altura. 7 caixas de 3 linhas passam do máximo do JP (330); 1 está
  cortada no jogo. Script `AG/scripts/ag22_altura_escala_07dez.py`. Nada alterado.
- Matriz de cobertura v3: `AG/COBERTURA_JOGO_D1_D2_v3_07dez.tsv` (a v2 fica).
- Nenhuma cena, manifesto, A3, EBOOT ou ISO oficial alterada. As 6 ISOs de inspeção do D1 foram removidas depois da prova de
  reprodutibilidade.
- Detalhes: `CHECKPOINT_06DEZ_ETAPA_E.md` (N3-1…N3-11) e `STATUS.md`.
