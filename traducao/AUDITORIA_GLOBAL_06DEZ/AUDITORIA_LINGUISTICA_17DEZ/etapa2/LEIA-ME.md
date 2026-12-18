# Auditoria linguística D1+D2, etapa 2 (17/12/2026): resposta aos 10 pontos do Mike

Pedido: `AG/PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`.

**NADA FOI APLICADO.** Também não houve ISO nova nem alteração de texto oficial (ver `GLOSSARIO_E_AUTORIZACOES.md` §2).
G-12 e G-13 continuam adiados. O T-5 está confirmado; a conferência visual fica para a ISO consolidada.

| Ponto | Arquivo | Resumo |
|---|---|---|
| 1–2 propostas completas, por gravidade | `PROPOSTAS_v2.md` / `.tsv` | 80 propostas, cada uma com JP, EN, PT vigente, PT proposto, fala anterior e seguinte, justificativa e layout simulado (0 problema). Sentido 8 · Terminologia 22 · Naturalidade 34 · Gramática 4 · Pontuação 10 · Diagramação 2. As 70 da etapa 1 continuam em `../PROPOSTAS.md` para comparação. |
| 3 níveis escolares | `NIVEIS_ESCOLARES.md` + `NIVEIS_ESCOLARES_DIALOGOS.tsv` | 123 falas e 8 textos de interface; nenhuma contradição; recomendação A (manter primário / fundamental / ensino médio e registrar no glossário) |
| 4 glossário e autorizações | `GLOSSARIO_E_AUTORIZACOES.md` | linha 275: só a coluna JP (小学生 → 高校生), para bater com os Records 2590/2593; nenhum texto do jogo mudou; a reversão do teste histórico está explicada |
| 5 travessão | `NORMA_PONTUACAO_TRAVESSAO.md` §1 + `TRAVESSAO_OCORRENCIAS.tsv` | norma T1–T7 (interrupção, retomada, autointerrupção, pausa, inserção, prolongamento, silêncio); 2.429 ocorrências: 2.231 conformes, 198 para conferir |
| 5b reticências (achado) | `NORMA_PONTUACAO_TRAVESSAO.md` §2 | o D2 usa "......" no meio e no fim em cerca de 3.850 lugares, contra o glossário, que o D1 segue; alternativas R-A/B/C |
| 6 pontuação final | `NORMA_PONTUACAO_TRAVESSAO.md` §3 + `PONTUACAO_FINAL_CLASSIFICADA.tsv` | 310 falas, uma a uma: 250 mantidas com motivo, 60 propostas |
| 7 decalques e termos, um a um | `PROPOSTAS_v2.md` (seção Naturalidade e "Retiradas") | 58 ocorrências de "Como esperado"/"Mais importante" lidas no contexto: 2 propostas retiradas, 9 novas; "Mana" também em 姉さん (Saori) → L36; "Aneki" (L27) mantida |
| 8 T-6 | `T6_18_FALAS.md` + `T6_18_FALAS_TIPO104.tsv` | as 18 falas com JP, EN e PT, por ramo; nenhum problema; aguarda aprovação |
| 9 plano | `PLANO_REVISAO_LINGUISTICA.md` | cobertura real por disco; etapas L0–L7; cerca de 31.600 falas de leitura (≈ 55 blocos do tamanho medido); reservas (4.985 falas) dependem do Mike |
| 10 `AS 232 FALAS/` | `AG/TESTE_AUDITORIA_D2_DIAG_07DEZ/pos_T5_17dez/LEIA-ME.md` (cópia no ZIP) | falha preexistente: a pasta nunca existiu na raiz; o teste histórico roda pelo script de diagnóstico; nada foi enfraquecido |

Scripts (somente leitura dos arquivos de cena; reproduzem tudo):
- `AG/scripts/auditoria_linguistica_propostas_v2_17dez.py`;
- `AG/scripts/auditoria_ling_pontuacao_final_17dez.py`;
- `AG/scripts/auditoria_ling_travessao_17dez.py`.

Integridade: `SHA256SUMS.txt`.
