# PROMPT DE RETOMADA — 06/12/2026 (vigente; substitui o PROMPT_RETOMADA_04DEZ.md, que fica como histórico)

Projeto: tradução PT-BR de *Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai* (PSP, 2 discos), em
`/home/mike/Documentos/Oreimo`. Dono: Mike. Responder em português do Brasil, curto e objetivo, sem emojis.

## 1. Ler antes de agir (nesta ordem)
1. `CLAUDE.md`: regras permanentes (prevalecem sobre tudo).
2. **`traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_06DEZ_ETAPA_E.md` (etapa atual, E0–E13)** — prevalece sobre o `CHECKPOINT_06DEZ.md`
   (etapa D, D0–D6, concluída). **Retomar pelo primeiro passo não concluído** (em 07/12, noite: Y1–Y10 do checkpoint; conferência do Mike em `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ/INDICE.md` + ZIP; próximos: decisões do Mike, E11 (Músicas/Cenas/Fluxograma/Instalar/rotas), build do D1 e aplicação do AG19 só com autorização) e build de teste do D1 só com autorização).
   **08/12/2026, 20h45 — PAUSA PELO LIMITE SEMANAL (pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`). Retomar por `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md`** (estado exato, checkpoints, próxima ação, comandos). Pedido de rotas de 08/12 continua EM ANDAMENTO: D2 15/23 fins e D1 13/34 fins em jogo normal (todas as partidas iguais ao roteiro); 1ª fase do D1 concluída (d1_01–d1_16, inclusive AG21 reproduzido na EXP); 2ª fase parada com segurança (PARAR_LOTE) depois do d1_17; guias da internet: prioridade da próxima sessão. Nada alterado em ISO oficial, manifesto, A3 ou tradução; nada promovido ou publicado.
   **08/12 (vigente):** retomar pela seção R do checkpoint (R1…R9; pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_08DEZ_ROTAS_FINAIS_DESBLOQUEAVEIS.txt`).
   Rotas: `traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/LEIA-ME.md` (§6 = método do jogo normal e lições do piloto); partidas feitas em
   `ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv` (registrar com `AG/scripts/rotas_registrar_partidas_08dez.py`); planos em `ROTAS_08DEZ/planos_piloto/`;
   executor `AG/scripts/rotas_sessao/rodar_rotas.sh ISO SLOT PREFIXO PLANOS…` (SLOT 0 = Novo jogo). Planos sempre com `--iso=` (índice PT).
   Record obtido numa partida anterior vale num Novo jogo (s86: Record 46 → rota LTAM); ao carregar um save antigo, não testado. Os 10 finais
   bons do D2 já foram alcançados em jogo normal (checkpoint `D2_ROTAS_08dez_09_pos_LTAM_0003A`). D1: plano do CG completo em
   `ROTAS_08DEZ/ROTAS_D1_PLANO_CG.txt` (~23 partidas); antes da 1ª partida do D1, guardar e retirar o save antigo do D1 do cartão
   isolado (sistema limpo = só jogo normal). Checkpoints do cartão: `build/checkpoints/D2_ROTAS_08dez_0*`.
   **07/12, noite 4 (histórico):** retomar por N4-1…N4-11 do checkpoint (a noite 3 abaixo fica como histórico; o AG19b está concluído 4/4). Pendentes:
   - decisões do Mike: conferência (ZIP v2 + `COMPLEMENTO_N3/INDICE.md`, com o acréscimo N4), AG20, E5 do D1, AG21 (escopo do D1), forma de correção do AG22;
   - ramo C e `_JDAI`: lógica conhecida (`DIAGNOSTICO_P07.md` §9); exigem save real do 2011 (ULJS00358) ou do D1 com CGs completas — não fabricar;
   - AG21 no jogo: falta a condição da 2ª entrada do O.R.E. 28 (`COMPLEMENTO_N3/20_…/AG21.md`);
   - E11 em jogo: rotas completas e finais (até agora, amostras); conferir o cartão depois de cada sessão do D2.
   **07/12, noite 3:** retomar por N3-1…N3-11 do checkpoint. Pendentes:
   - decisões do Mike: conferência (ZIP v2 fixo + `traducao/AUDITORIA_GLOBAL_06DEZ/CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/INDICE.md`), AG20, E5 do D1, AG21 (escopo do D1);
   - AG19b: `_GSEN_0003A`@72 exige usar o O.R.E. 47 no bloco 62 (jogar de `_GSEN_0000A`). As outras 3 foram vistas sem contato;
   - AG22 (texto ampliado ｛N：｝ que passa do pé da caixa no D2): decisão do Mike sobre a forma de correção;
   - depois de cada sessão do D2, conferir o cartão isolado (o jogo autossalva). Restaurar a partir do checkpoint slot05;
   - ramo C e Cenários extras (`_JDAI`): só com um save real;
   - E11 em jogo: rotas, finais, Instalar.
   Inspeção de cena: use `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/iso_inspecao_pasta_07dez.py ISO_BASE CENA SAIDA`, que copia a pasta inteira da cena
   e não só o OBJ. A medida de franja no vídeo 2× fica em `d1_cutin_franja_video_07dez.py` (arte 1:1). Para arte com escala, use comparação visual ou a diferença entre versões com a mesma arte visível.
   **07/12, noite 2:** retomar por Z1–Z12 do checkpoint. Pendentes:
   - decisões do Mike: conferência (arquivos `N2_*` + `CONFERENCIA_MIKE_07DEZ_v2.zip`), AG20, E5 do D1;
   - D1 no jogo: cut-ins "Pegou!", TK e CUT_PCUT03 por ISO de inspeção;
   - ramo C: só com um save real;
   - E11: rotas, finais, Records.
   A ISO EXP do D1 é `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`. O `until` do servidor de comandos precisa de uma palavra
   ÚNICA na RAM: confira se ela não está nos textos do sistema (`traducao/disco2/sistema/`), senão o comando para na hora.
   **07/12, tarde:** ISO experimental do D2 `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…; relatório `traducao/AUDITORIA_GLOBAL_06DEZ/ISO_EXP_D2_07DEZ/LEIA-ME.md`).
   A A3 com manifesto experimental roda por `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/a3_exp_07dez.py` (registra o manifesto só em memória). Em OpenGL 2× o framebuffer
   lido pelo servidor de comandos sai preto: mapear o caminho em software 1× com capturas e repetir em OpenGL 2× com OREIMO_GRAVAR=1.
   `findall`/`until` contam cópias na RAM (o OBJ inteiro fica na RAM), então usar uma palavra única e o mínimo de cópias. Nunca usar `pkill -f` com padrão que apareça no próprio comando.
   **07/12, manhã:** E5 → `traducao/AUDITORIA_GLOBAL_06DEZ/E5_TRANSPARENCIAS_07DEZ/LEIA-ME.md` (AG16: lote "Pegou!" com transparentes 71,112,76; 57 correções propostas no D2, 84 no D1; nada aplicado);
   E6 → `P01_P06_borda_inferior/E6_07dez/LEIA-ME.md`; E13 → `E13_PLANO_D1_07DEZ.md`; pacote único da ISO de teste → `PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5.
   **07/12, 01h: camadas 1 e 2 do plano de espaço EXECUTADAS** (16,10 GiB; livre 20,95 GiB; registro em
   `traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_07DEZ/RELATORIO_EXECUCAO_CAMADAS_1_2.md`). As raízes de fase usam links de pasta para
   `build/venv`, `build/extraido/*` e a pasta original do Disco 2 JP (não mover/apagar os alvos). Camadas 3/4 NÃO autorizadas; Ollama preservado.
   07/12: conferência textual, estados de cobertura, indicadores, plano da ISO D2 pós-A6 e **auditoria de armazenamento**
   (`traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/PLANO_OTIMIZACAO_ESPACO.md`) prontos; build só com autorização.
   Estado novo (06/12, noite, autorizado pelo Mike): importação OFICIAL A6 das 2.567 feita (ST rev1; NÃO é aprovação editorial);
   extrator oficial corrigido para o tipo 104 + 18 falas (ST rev1); E4/AG06 proposta completa não aplicada. Nenhuma ISO nova.
   Pedidos do Mike desta etapa: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_06DEZ_*.txt` (continuidade, complemento AG11, autorização).
3. `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_GLOBAL_D1_D2_06DEZ.md`: auditoria global, testes no PPSSPP, riscos e **lote de decisões
   do Mike** (§6).
4. `traducao/PREPARACAO_FINAL_21NOV/REPASSE_COMPLETO_PROJETO_06DEZ.md`: o que mudou desde o repasse de 04/12, que continua válido para
   estrutura, ferramentas e fluxos.
5. Topo de `traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md` e de `STATUS.md`.
6. Prompts do Mike desta etapa: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_04DEZ_V4_COMPLETO.txt` (V4 e §10, restrições) e os dois
   complementos de 06/12, resumidos no checkpoint e no repasse.

## 2. Conferir o estado real (só leitura)
```bash
cd /home/mike/Documentos/Oreimo
sha256sum traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv   # 293772fa… (vigente; NÃO alterar)
grep -n '^PADRAO' traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py    # PADRAO = "22NOV_ap"
md5sum build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso                                 # 0bd94f1dc7af0ccd9188523ae30e639b
md5sum entrega/Oreimo_Disco1_PTBR.iso                                                     # 1ea0b2ba2f9c3f636a0a50b812b26380 (desde 14/12, D-D1; a anterior 53eab298 está em backups/disco1/)
grep -n '^SoftwareRenderer \|^InternalResolution' build/ppsspp/config/ppsspp/PSP/SYSTEM/ppsspp.ini   # True / 1 (software 1×)
df -h /home | tail -1                                                                     # 3,5 GB livres em 06/12 19:45
```

## 3. Estado em 06/12 (noite)
- **Etapa D:** investigação dos 11 problemas do Mike (P01–P11), dos complementos e da auditoria global, com **nada formalizado**:
  - sem alteração de ISO, manifesto, A3, executável, scripts de cena, arquivos vigentes do D1 ou Records;
  - nenhuma aprovação do Mike registrada.
- **ORN149 A27m4:** intacto e encerrado (sem nova intervenção). Visto no jogo em software 1× e OpenGL 2×.
- **Ocorrências:** `traducao/AUDITORIA_GLOBAL_06DEZ/OCORRENCIAS_06DEZ.tsv` (P01–P11, AG01–AG11), com evidências e estado de cada uma.
- **Candidatas prontas** (pastas separadas, aguardando o Mike):
  - lettering os_icon CAND3 N1/N2/N4 (ESCOLHER/USAR?);
  - paletas os_icon (P10) e sg_new (P05);
  - sg_auto_skip D2 v2 e D1 recomposta (P11).
- **Propostas textuais prontas:** P07 (18 falas do tipo 104), P08 (faixa do Histórico), AG06 (requebra das Dicas O.R.E.).
- **PPSSPP isolado:** sessões s12–s19 em `testes/visuais/etapaD_06dez/`; checkpoints `build/checkpoints/D2_22NOV_ap_slot01…05_*`
  (cada um com META.md). A config isolada volta sempre para software 1× (backups `build/ppsspp/ppsspp_ini_*`).

## 4. Próximos passos seguros (sem nova autorização)
- D5 complementar: percorrer telas não vistas (Opções, Extras, Conexão de dados, Instalar) em software 1× com a ISO 22NOV_ap, e o
  ramo A do P07 com um cartão isolado sem NPJH50568 (cópia de trabalho; nunca saves pessoais).
- Revisão humana das quebras simuladas do AG06 (coluna `simul_texto_NAO_REVISADO`) e preparação de uma proposta revisada, sem aplicar.
- Depois das escolhas do Mike: uma única candidata integrada do os_icon (lettering + paleta + círculos). Integração, manifesto novo e
  ISO de teste só com autorização específica.

## 5. Cuidados aprendidos nesta etapa
- Menu do título: esperar o menu aparecer antes de ← / →. Um START a mais confirma "Novo jogo".
- Janelas de Record (ex.: 215): ficam abertas durante a fala e **não seguram o avanço**. Um ○ conta como "Não". Aplicar ← □ assim que a
  fala aparecer (`until <palavra> … circle 1.0 <cópias base+1>`).
- Em OpenGL 2× a captura pela VRAM sai vazia: gravar (`OREIMO_GRAVAR=1`) e decodificar o AVI (`ffmpeg -update 1`).
- A amostragem a cada 0,5 s esconde a pulsação do USOU!! (250 ms): decodificar todos os quadros.
- Disco cheio: não gerar ISO sem conferir o espaço; não apagar nada importante (o vídeo da s15 é descartável).
