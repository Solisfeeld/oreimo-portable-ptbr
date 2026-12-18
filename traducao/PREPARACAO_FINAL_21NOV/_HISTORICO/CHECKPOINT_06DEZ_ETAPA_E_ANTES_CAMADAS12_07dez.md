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
| E5 | transparências: classificação das 90+ texturas | NÃO INICIADO | AG/P05_P09_P10_bordas_transparentes/ |
| E6 | riscos P01/P06: candidata segura | NÃO INICIADO | AG/P01_P06_borda_inferior/ |
| E7 | USOU!! grande/pequeno: lettering parelhado | NÃO INICIADO | AG/P05_P09_P10_bordas_transparentes/ ou pasta nova |
| E8 | P11 + P08 (Histórico D2) | NÃO INICIADO | AG/P11_modo_pular/, AG/P08_faixa_historico/ |
| E9 | folhas comparativas completas N1/N2/N4 + círculos do JP | NÃO INICIADO | AG/P03_P02_lettering_os_icon/ |
| E10 | evidências do ORN149 para o Mike | NÃO INICIADO | AG/ORN149_PPSSPP_06dez/ |
| E11 | cobertura ampliada (PPSSPP + estrutural), matriz com 8 níveis | INICIADO: matriz v2 com os 8 níveis e indicadores textuais (AG/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv, script matriz_cobertura_v2.py; o v1 fica preservado); PPSSPP ampliado NÃO iniciado | AG/COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv |
| E12 | pendências antigas (ORN120, ORN126, bd_thelp01, 14 degraus) | NÃO INICIADO | — |
| E13 | D1: candidatas e plano | NÃO INICIADO | — |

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

**Auditoria de espaço (07/12, 00h):** projeto 108,7 GiB alocados, 285.265 arquivos; livre 4,40 GiB; 39 ISOs = 54,3 GiB; duplicatas
exatas 28,1 GiB. Camadas sem dupla contagem: 1 conservadora 2,95 GiB · 2 deduplicação 15,23 · 3 arquivamento .tar.zst ≈ 5,7 (medido
por amostragem) · 4 ampla (25 ISOs superadas, Ollama, gravações) 49,73. Recompressão PNG sem perdas não compensa (+18,7 %).

**Arquivos oficiais modificados nesta etapa (com backup):** `traducao/disco2/cenas/*.txt` (A6 + 104), `traducao/disco2/sistema/envpsp.tsv`,
`traducao/disco2/sistema/album.tsv`, `traducao/disco2/alinhamento.csv` (+20 linhas), `traducao/disco2/auditoria_caixas.tsv` e
`ore_termos.tsv` (relatórios derivados regenerados), `ferramentas/{oreimo_script,tradfile,alinhar,construir}.py` (tipo 104) e
`ferramentas/sincronizar_envpsp.py` (linha 36: o tipo 104 nunca é tratado como título de cena; original no backup E2B).
Nada do D1 (cenas, envpsp, entrega) foi alterado; o patch das ferramentas não muda nenhum OBJ do D1 (verificado em memória).

**Próximo passo seguro:** E5 (transparências), depois E6–E13. Para o Mike: conferência textual (C1: Dicas D-AG06, 18 falas 104,
D-DEP, P08), autorização das camadas do plano de espaço (C7), autorização do build da ISO de teste D2 pós-A6 (C5; com as camadas 1–2
o espaço deixa de ser limitante).
