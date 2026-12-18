# CHECKPOINT 06/12/2026 — etapa D: 11 problemas novos do Mike, auditoria global D1/D2, PPSSPP autônomo (ORN149 + cobertura)

Prevalece sobre o `CHECKPOINT_04DEZ.md` (etapas A e B concluídas; a etapa C — teste autônomo do ORN149 — ficou só com C0 "EM
ANDAMENTO", sem nenhum arquivo produzido; é absorvida por esta etapa D, passo D3).

Autorização (Mike, prompt "RETOMADA 04/12 V4 COMPLETA", cópia em `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_04DEZ_V4_COMPLETO.txt`):
investigar os 11 pontos (§2.1–§2.11), auditoria ampla D1/D2 só leitura, candidatas e propostas em pastas separadas, scripts auxiliares,
PPSSPP autônomo em ambiente isolado (ORN149 + exploração), save states/saves próprios do ambiente de teste.
**Não autorizado nesta etapa:** alterar PNGs A27m4, manifesto 22NOV_ap, A3; criar manifesto; modificar/gerar ISO; modificar scripts de
cena, executáveis, arquivos vigentes do D1, ORN120/ORN126/Records; saves pessoais; formalizar; aplicar propostas textuais; registrar
aprovação do Mike.

Pasta de trabalho da etapa: `traducao/AUDITORIA_GLOBAL_06DEZ/` (sigla AG).

Estado de cada passo: CONCLUÍDO / EM ANDAMENTO / NÃO INICIADO.

| # | passo | estado | arquivos / evidência |
|---|---|---|---|
| D0 | Conferência do estado real (só leitura) | CONCLUÍDO (06/12) | manifesto 22NOV_ap sha256 293772fa…ac4b OK; 22NOV_ao fbe8a97b… OK; A3 `PADRAO = "22NOV_ap"` (linha 139); A27m4 SHA256SUMS/MD5SUMS OK, 3 PNGs = tabela; ISO teste D2 1.705.205.760 bytes, md5 0bd94f1dc7af0ccd9188523ae30e639b, sha256 a7e03d51…02f7 OK; ENT md5 53eab2987b900657fc51d702f92518aa OK. **Divergências: nenhuma.** Espaço livre 4,7 GB (era 6,3 GB em 04/12 — consumo externo ao projeto; nenhuma ISO nova é necessária nesta etapa) |
| D1 | Registro das 8 referências do Mike e dos 11 problemas | CONCLUÍDO (06/12) | `AG/referencias_mike_06dez/` (8 webp originais + png, 0444, SHA256SUMS); índice `PF/INDICE_PENDENCIAS_01DEZ.md` (bloco 06/12 no topo; backup `_HISTORICO/INDICE_PENDENCIAS_01DEZ_ANTES_06dez.md`); `AG/OCORRENCIAS_06DEZ.tsv` |
| D2 | Investigação dos 11 pontos (texturas JP/EN/PT, PNG→GIM→ISO, textos, RAM) + complemento do Mike (itens 1–4) | CONCLUÍDO quanto à investigação (06/12, noite); P05 e as candidatas no jogo dependem de ISO de teste (não autorizada); P07 ramos A/C não vistos | (estado final por ponto: `AG/AUDITORIA_GLOBAL_D1_D2_06DEZ.md` §1)  **Comprovados:** P01 (motor; existe no JP) `AG/P01_P06_borda_inferior/`; P04 (EBOOT, D1+D2; reproduzido no jogo + simulação RAM do Sim/Não) `AG/P04_sim_nao/`; P07 (blocos tipo 104; ramo ainda não atingido no jogo) `AG/P07_falas_tipo104/`; **P08 confirmado no jogo** (D2 sem a correção "Trocar exibição" do D1; proposta 4 tokens) `AG/P08_faixa_historico/`; **P11 medido** (bases 12/32/48 × EN 13/31/49; D1 entregue igual) `AG/P11_modo_pular/DIAGNOSTICO_P11.md`; P02 sem defeito no D2. **Complemento:** item 1 (D1 entregue com os_icon antigo; d1_v6 vigente já limpo, falta build do D1) e item 2 (lettering) em `AG/P03_P02_lettering_os_icon/LEIA-ME.md`; item 3 = P11 (D1+D2). Achados AG03–AG07 em `AG/OCORRENCIAS_06DEZ.tsv`. **OpenGL 2× (sessões s13 PT e s14 JP, vídeo):** P06 confirmado = P01 (o JP também tem a linha) `AG/P01_P06_borda_inferior/DIAGNOSTICO_P06.md`; P05 compatível com a causa (NOVO mais escuro, bordas acinzentadas × NEW rosa); P10 inconclusivo (cena com fundo preto); AG08 datas AA/MM/DD (= JP). **Em andamento:** P09, P10 em fundo claro, P07 no jogo, AG06 (Dicas sobre o ícone) |
| D3 | PPSSPP autônomo: ORN149 (prólogo → Record 10 → Sena → `_GSEN_0011A`), capturas, save states | ORN149 VISTO NO JOGO em software 1× (cut-in bloco 143 = A27m4 ±1; pequeno janela 172 em escala ≈0,79×; ícone 128 ±3) — `AG/ORN149_PPSSPP_06dez/RELATORIO_ORN149_PPSSPP.md`; checkpoints slot01–04 `build/checkpoints/D2_22NOV_ap_slot0*`; config isolada restaurada para software 1× (OpenGL 2× guardada em `build/ppsspp/ppsspp_ini_etapaD_06dez_opengl2x.ini`). OpenGL 2× visto por vídeo na s13 (`AG/ORN149_PPSSPP_06dez/opengl2x_video/`); config isolada restaurada para software 1× depois das s13/s14. **Falta:** a conferência do Mike | servidor de comandos `ferramentas/ppsspp/cenarios/servidor_comandos.py` + cliente `ferramentas/ppsspp/cmd.py` (novos); sessões em `testes/visuais/etapaD_06dez/`; backup do cartão isolado `build/checkpoints/SAVEDATA_backup_antes_etapaD_06dez/`; backup da config isolada `build/ppsspp/ppsspp_ini_backup_antes_etapaD_06dez.ini` (config isolada TEMPORARIAMENTE em OpenGL 2× para reproduzir o P01 — restaurar antes do percurso longo) |
| D4 | Candidatas gráficas e propostas textuais (pastas separadas, nada formalizado) | CONCLUÍDO nesta etapa (06/12, noite): candidatas prontas para a escolha do Mike; ORN120/ORN126/bd_thelp01/14 degraus sem avanço | os_icon paleta (P10) e sg_new paleta (P05) `AG/P05_P09_P10_bordas_transparentes/`; lettering os_icon ESCOLHA/ESCOLHER/USAR? D1+D2 `AG/P03_P02_lettering_os_icon/candidatas/` (1ª rodada) + **2ª/3ª rodadas 06/12 (complemento): motor `AG/scripts/lettering_os_icon_v2.py` (placa = dilatação medida no JP; glifos vetoriais), CAND2 `candidatas_v2_06dez/` (controle) e CAND3 N1/N2/N4 glifos 2.1 `candidatas_v21_06dez/` + LEIA-ME + `folhas_v21_06dez/`; D2 com círculo do JP (□ rosado, AG09); AG10 = C lido como G no fundo branco (também no JP); decisões D-L1..D-L4**; sg_auto_skip D2 v2 + D1 (2) `AG/P11_modo_pular/`; propostas textuais P07 e P08. **Nenhuma formalizada; nenhuma testada no PPSSPP (exige ISO nova, não autorizada)** |
| D5 | Auditoria global D1/D2 (inventário, matriz de cobertura) | CONCLUÍDO — 1ª versão (06/12, noite) | `AG/AUDITORIA_GLOBAL_D1_D2_06DEZ.md`; `AG/COBERTURA_JOGO_D1_D2.tsv` (script `AG/scripts/matriz_cobertura.py`: D1 299 cenas, todas `ok`, 34 citadas em sessões; D2 269 cenas, 0 `ok`, 7 vistas); AG11 (2.567 unidades vazias nas cenas D2, em PT na ISO via F14). **Não coberto no jogo:** Opções, Extras, Conexão, Instalar, finais, P07 ramos A/C, sessões do D1 |
| D6 | Documentos de continuidade e lote de decisões para o Mike | CONCLUÍDO (06/12, noite) | `PROMPT_RETOMADA_06DEZ.md` (raiz, novo); `PF/REPASSE_COMPLETO_PROJETO_06DEZ.md` (novo, só as mudanças desde 04/12); topo de STATUS.md, `PF/INDICE_PENDENCIAS_01DEZ.md`, CLAUDE.md; nota no `PF/HANDOFF_COMPLETO_22NOV.md`; lote de decisões = AUDITORIA §6. Backups `PF/_HISTORICO/*_antes_06dez_noite.md` |

**Concluído depois (06/12, tarde/noite):** P09 = pulsação medida quadro a quadro (pequeno/grande a cada 250 ms, código;
geometria = JP; sem defeito técnico). P10 = **CONFIRMADO no D2** em OpenGL 2× sobre fundo claro (s16, janela 946: linha escura de
1 px à direita do USOU!! pequeno, ΔL −36; a candidata de paleta dá +2,3 na simulação, como o JP). P11 §6: AA e integração com as faixas
conferidos; `sg_systex` medido, sem defeito. Lettering CAND3 (glifos 2.1). Config isolada de volta em software 1×
(backup `build/ppsspp/ppsspp_ini_sw1x_antes_sessao_s15_P10_06dez.ini`); cartão = slot04 (nada salvo). Vídeos novos:
`…/VIDEO/NPJH50569_2026-12-06_19-06-26.avi` (s16, 87 MB) e `…19-05-03.avi` (s15, tentativa sem uso, 17 MB, pode ser apagado).

**P07 reproduzido no jogo (s18, software 1×):** ramo B, com 261/263/266 e os nomes em japonês na cena e no Histórico; checkpoint novo
`build/checkpoints/D2_22NOV_ap_slot05_AKYO0000A_p175_tutorial_SIM_antes_janela215/` (cartão com os slots 01–05). A s17 passou a
janela 215 sem Record (ramo @309) e foi encerrada sem salvar.

**AG06 confirmado (06/12, noite):** o JP mantém as linhas 1–4 curtas ao lado do ícone (s19, ISO JP; 0 páginas acima do limite nos 2
discos); o PT invade em todas (D1 79/80, D2 77/77). Auditoria e proposta em `AG/AG06_dicas_sobre_icone/` (não aplicada).

**D5 e D6 concluídos (06/12, noite)** — ver tabela.

**Próximo passo seguro:** aguardar as decisões do Mike (AUDITORIA §6). Sem decisão, ainda é possível, só em leitura ou em pastas
separadas: telas não vistas (Opções, Extras, Conexão, Instalar) no PPSSPP isolado com a ISO 22NOV_ap; P07 ramo A (exige cartão sem
NPJH50568); revisão humana das requebras do AG06; propostas para ORN120/ORN126/bd_thelp01/14 degraus. Qualquer conferência no jogo das
candidatas (P05, P10, P11, lettering) exige uma ISO de teste nova, que depende de autorização. Nada nesta etapa grava em ISO,
manifesto ou A3. Nenhum servidor do PPSSPP aberto. Espaço livre: 3,5 GB (06/12, noite; queda por consumo externo ao projeto).

Erros corrigidos nesta etapa (registro): 1ª candidata P11 do D2 movia o ■ junto com o texto → descartada e refeita (v2);
DIAGNOSTICO_P02_P03 §4 dizia que as células 0/1 são cópias → corrigido (diferem no círculo).

**Verificação final de integridade (06/12, noite):** manifesto 22NOV_ap sha256 293772fa… OK; A3 `PADRAO = "22NOV_ap"` (linha 139); A27m4 SHA256SUMS 451/451 OK; ISO de teste D2 22NOV_ap e D1 entregue com tamanho e data inalterados (04/12 e 01/11); sha256 das 6 CAND3 = LEIA-ME.
