# Progresso Codex — Disco 2

Atualizado em 06/11/2026 (America/Sao_Paulo).

Foram examinadas as 516 unidades do escopo: 454 vazias nas 132 devoluções Claude2 e 62 de `_FAYA_0014A`, cuja devolução não existia. A comparação usou `reservadas.tsv`, as planilhas originais, as devoluções Claude2, o checkpoint e o PT real dos arquivos de cena. O índice real `reservadas.tsv` possui nove colunas e não possui coluna `motivo`; seu conteúdo foi preservado integralmente.

- **224 novas traduções**, todas em `AGUARDANDO REVISÃO`.
- **292 unidades ainda sem PT**, discriminadas por cena/idx em `PENDENTES_RESTANTES.tsv`, na ordem do índice original.
- **224 unidades relidas duas vezes contra o japonês**, além da leitura de tradução. Controle por unidade em `CONTROLE_REVISAO_CODEX.tsv`, vinculado ao SHA-256 do PT final.
- **11 correções linguísticas**, sendo nove na primeira releitura e duas na segunda; antes/depois em `CORRECOES_LINGUISTICAS.tsv`.
- **66 cenas examinadas**, com **32 cenas recebendo traduções novas**.
- **66 cópias integrais** das planilhas originais: 32 modificadas somente em `pt`/`estado` e 34 idênticas aos originais.
- **62/62 unidades de `_FAYA_0014A` traduzidas** e relidas duas vezes; nenhuma pendência nessa cena.
- Nenhuma nova tradução ficou com a conferência de fidelidade por esta instância incompleta. A aprovação humana continua pendente para todas elas.

| Origem do escopo | Inicialmente sem PT | Novas PT Codex | Ainda sem PT |
|---|---:|---:|---:|
| Vazias nas devoluções Claude2 | 454 | 162 | 292 |
| `_FAYA_0014A`, sem devolução Claude2 | 62 | 62 | 0 |
| Total | 516 | 224 | 292 |

O balanço do Disco 2, considerando os arquivos separados, é: 16.376 PT já integradas + 2.094 PT Claude2 + 224 PT Codex + 292 sem PT = 18.986 unidades. As traduções Codex e Claude2 permanecem separadas; nenhuma integração foi executada.

As cópias Codex partem das planilhas originais e contêm apenas as novas PT desta instância. Suas 1.415 linhas incluem 224 novas PT, 899 linhas que continuam vazias nestas cópias mas já têm PT em Claude2, e 292 pendências reais. Portanto, **não use a contagem de campos vazios da pasta Codex isoladamente para contar as pendências do projeto**. Use `PENDENTES_RESTANTES.tsv` e `RESUMO_POR_CENA.tsv`.

A validação existente (`ferramentas/humana_disco2.py`, função `validar` com `provisorias=True`, equivalente a `validar <arquivo> --provisorias`) conferiu as 66 planilhas: **0 erros e 0 avisos de caixa**. O log integral está em `VALIDACAO_OFICIAL.txt`. A largura foi simulada pelo mecanismo existente; não foi feita inspeção visual no PSP/emulador.

A conferência adicional confirmou cabeçalhos, quantidade e ordem de linhas, identificadores, JP, referências EN/ES, contexto, falante, destinatário, códigos e ausência de duplicatas. Todas as observações permaneceram intactas, inclusive nas unidades vazias. As 1.191 linhas não traduzidas pelo Codex permaneceram idênticas às linhas originais. Os SHA-256 de 539 arquivos protegidos foram comparados antes/depois, sem alterações: cenas oficiais, planilhas oficiais, devoluções Claude2, índice e planilha da auditoria de fidelidade. Evidências em `BASE_PROTEGIDA.json` e `VALIDACAO_TECNICA.json`.

Todas as gravações desta sessão ficaram nesta pasta. Não houve alteração de ISO, integração ou publicação.

O próximo ponto é a revisão humana das 224 novas PT, começando por `_FAYA_0014A.tsv` se a prioridade for a cena antes não examinada. Para continuar exclusivamente a tradução do que falta, use `PENDENTES_RESTANTES.tsv`: a primeira chave é `_CKUR_0000A @182`. Não refazer as 224 PT Codex nem as 2.094 PT Claude2. Não há lote adicional deixado em andamento por esta instância.

Arquivos auxiliares gerados:

- `BASE_PROTEGIDA.json`
- `CONTROLE_REVISAO_CODEX.tsv`
- `CORRECOES_LINGUISTICAS.tsv`
- `ESCOPO_454_CLAUDE2.tsv`
- `ESCOPO_62_FAYA_0014A.tsv`
- `ESCOPO_INICIAL.tsv`
- `PENDENTES_RESTANTES.tsv`
- `PROGRESSO_CODEX.md`
- `PT_ANTES_DAS_REVISOES.json`
- `RESUMO_POR_CENA.tsv`
- `VALIDACAO_OFICIAL.txt`
- `VALIDACAO_TECNICA.json`

Planilhas integrais geradas e distribuição do escopo:

| Arquivo | Escopo inicial | Novas PT | Ainda sem PT |
|---|---:|---:|---:|
| `_CKUR_0000A.tsv` | 4 | 0 | 4 |
| `_CKUR_0014A.tsv` | 1 | 0 | 1 |
| `_CKUR_0015A.tsv` | 10 | 2 | 8 |
| `_CKUR_0016T.tsv` | 6 | 2 | 4 |
| `_CKUR_0017A.tsv` | 10 | 6 | 4 |
| `_CKUR_0017B.tsv` | 23 | 9 | 14 |
| `_CKUR_0018A.tsv` | 52 | 28 | 24 |
| `_CKUR_0018B.tsv` | 43 | 30 | 13 |
| `_CKUR_0020T.tsv` | 17 | 16 | 1 |
| `_DSAO_0008A.tsv` | 8 | 0 | 8 |
| `_DSAO_0009A.tsv` | 3 | 1 | 2 |
| `_DSAO_0012A.tsv` | 3 | 2 | 1 |
| `_DSAO_0017A.tsv` | 3 | 3 | 0 |
| `_DSAO_0031A.tsv` | 13 | 2 | 11 |
| `_EMAN_0027A.tsv` | 6 | 2 | 4 |
| `_FAYA_0000A.tsv` | 1 | 0 | 1 |
| `_FAYA_0002A.tsv` | 2 | 1 | 1 |
| `_FAYA_0006G.tsv` | 11 | 0 | 11 |
| `_FAYA_0014A.tsv` | 62 | 62 | 0 |
| `_FAYA_0019A.tsv` | 2 | 1 | 1 |
| `_FAYA_0021B.tsv` | 5 | 1 | 4 |
| `_FAYA_0022A.tsv` | 5 | 3 | 2 |
| `_FAYA_0027A.tsv` | 23 | 0 | 23 |
| `_FAYA_0029A.tsv` | 11 | 5 | 6 |
| `_FAYA_0030A.tsv` | 3 | 2 | 1 |
| `_FAYA_0031E.tsv` | 5 | 4 | 1 |
| `_FAYA_0032A.tsv` | 9 | 6 | 3 |
| `_GSEN_0000A.tsv` | 5 | 0 | 5 |
| `_GSEN_0001T.tsv` | 3 | 0 | 3 |
| `_GSEN_0002A.tsv` | 4 | 0 | 4 |
| `_GSEN_0003A.tsv` | 11 | 0 | 11 |
| `_GSEN_0005T.tsv` | 8 | 1 | 7 |
| `_GSEN_0006A.tsv` | 5 | 0 | 5 |
| `_GSEN_0007A.tsv` | 5 | 0 | 5 |
| `_GSEN_0008A.tsv` | 1 | 0 | 1 |
| `_GSEN_0009T.tsv` | 4 | 0 | 4 |
| `_GSEN_0010A.tsv` | 2 | 0 | 2 |
| `_GSEN_0011A.tsv` | 7 | 0 | 7 |
| `_GSEN_0012A.tsv` | 3 | 0 | 3 |
| `_GSEN_0013T.tsv` | 2 | 0 | 2 |
| `_GSEN_0014G.tsv` | 1 | 0 | 1 |
| `_GSEN_0015A.tsv` | 1 | 0 | 1 |
| `_GSEN_0016A.tsv` | 6 | 0 | 6 |
| `_GSEN_0018A.tsv` | 1 | 0 | 1 |
| `_GSEN_0020T.tsv` | 2 | 0 | 2 |
| `_GSEN_0021G.tsv` | 3 | 0 | 3 |
| `_GSEN_0022A.tsv` | 1 | 0 | 1 |
| `_GSEN_0023A.tsv` | 3 | 0 | 3 |
| `_GSEN_0024A.tsv` | 1 | 0 | 1 |
| `_GSEN_0025A.tsv` | 15 | 4 | 11 |
| `_GSEN_0027E.tsv` | 2 | 0 | 2 |
| `_GSEN_0028A.tsv` | 6 | 0 | 6 |
| `_JDAI_0006A.tsv` | 1 | 0 | 1 |
| `_KIFK_0002A.tsv` | 6 | 3 | 3 |
| `_KIFK_0003A.tsv` | 10 | 6 | 4 |
| `_KIFK_0006T.tsv` | 2 | 0 | 2 |
| `_KIFK_0007A.tsv` | 4 | 2 | 2 |
| `_KIFK_0021A.tsv` | 2 | 0 | 2 |
| `_KIFK_0022A.tsv` | 5 | 4 | 1 |
| `_KIFK_0023A.tsv` | 6 | 6 | 0 |
| `_KIFK_0030T.tsv` | 2 | 0 | 2 |
| `_KIFK_0031A.tsv` | 3 | 2 | 1 |
| `_LTAM_0000A.tsv` | 2 | 0 | 2 |
| `_LTAM_0001A.tsv` | 12 | 1 | 11 |
| `_LTAM_0002A.tsv` | 14 | 5 | 9 |
| `_LTAM_0003A.tsv` | 4 | 2 | 2 |

Os escopos iniciais de 454 e 62 unidades também estão separados em `ESCOPO_454_CLAUDE2.tsv` e `ESCOPO_62_FAYA_0014A.tsv`. As 292 pendências ficam sem justificativas individuais ou alterações dos campos originais.
