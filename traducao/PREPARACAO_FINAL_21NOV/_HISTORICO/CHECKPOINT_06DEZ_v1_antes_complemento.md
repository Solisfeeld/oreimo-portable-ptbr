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
| D2 | Investigação dos 11 pontos (texturas JP/EN/PT, PNG→GIM→ISO, textos, RAM) | EM ANDAMENTO | P04 causa comprovada (EBOOT, D1+D2) `AG/P04_sim_nao/DIAGNOSTICO_P04.md`; P07 causa comprovada (blocos tipo 104) + proposta `AG/P07_falas_tipo104/`; P01 causa comprovada no jogo (borda da textura 128×40 declarada 128×64; existe no JP) `AG/P01_P06_borda_inferior/DIAGNOSTICO_P01.md`; demais em andamento |
| D3 | PPSSPP autônomo: ORN149 (prólogo → Record 10 → Sena → `_GSEN_0011A`), capturas, save states | EM ANDAMENTO (ferramenta pronta) | servidor de comandos `ferramentas/ppsspp/cenarios/servidor_comandos.py` + cliente `ferramentas/ppsspp/cmd.py` (novos); sessões em `testes/visuais/etapaD_06dez/`; backup do cartão isolado `build/checkpoints/SAVEDATA_backup_antes_etapaD_06dez/`; backup da config isolada `build/ppsspp/ppsspp_ini_backup_antes_etapaD_06dez.ini` (config isolada TEMPORARIAMENTE em OpenGL 2× para reproduzir o P01 — restaurar antes do percurso longo) |
| D4 | Candidatas gráficas e propostas textuais (pastas separadas, nada formalizado) | NÃO INICIADO | — |
| D5 | Auditoria global D1/D2 (inventário, matriz de cobertura) | NÃO INICIADO | — |
| D6 | Documentos de continuidade e lote de decisões para o Mike | NÃO INICIADO | — |

**Próximo passo seguro:** D2 (só leitura de texturas e textos). Nada nesta etapa grava em ISO, manifesto ou A3.
