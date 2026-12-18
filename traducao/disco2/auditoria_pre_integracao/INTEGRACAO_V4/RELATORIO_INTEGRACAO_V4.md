# Relatório de Integração — V4 Disco 2

Data: 2026-11-08 19:25:42
Autorização: Mike, 2026-11-08

---

## 1. Resumo

| Item | Valor |
|---|---|
| Entradas integradas | **43** |
| Aplicadas (INSERT) | **43** |
| Já corretas (SKIP) | **0** |
| Falhas | **0** |
| Arquivos de cena modificados | **26** |
| Alterações fora do escopo | **0** |
| Arquivos protegidos alterados | **0** |

## 2. Classificação editorial

| Classificação | Quantidade |
|---|---|
| APROVAR_V4 | 29 |
| AJUSTAR_V4 | 13 |
| RETRADUZIR | 1 |
| **Total** | **43** |

| Confiança | Quantidade |
|---|---|
| ALTO | 34 |
| MEDIO | 9 |

## 3. Procedimento

1. Tabelas de referência lidas e cruzadas (TRADUCOES_FINAIS_PROPOSTAS_CORRIGIDA.tsv × TABELA_REAVALIACAO_43_CORRIGIDA.tsv): 43 entradas, 0 divergências.
2. Arquivos protegidos verificados (hashes SHA-256): 3 arquivos, todos intactos.
3. Dry-run: 43 INSERT (PT: vazio → texto final), 0 conflitos, 26 arquivos identificados.
4. Backups criados para os 26 arquivos com hashes SHA-256 pré-integração.
5. Integração aplicada: 43 entradas escritas nos arquivos de cena.
6. Validação: 43/43 corretas, 0 alterações fora do escopo, protegidos intactos.
7. Spot-check manual: #11 (＿), #39 (tag), #43 (título), #24 (retradução) — todos corretos.

## 4. Verificações críticas

- **＿ em #11** (`_CKUR_0018B @85`): marcador presente no PT ✓
- **Tag em #39** (`_KIFK_0007A @120`): `｛150：Viva os lolicons!!!｝` ✓
- **Título #43** (`_LTAM_0003A @1`): `Viva os lolicons!` (minúscula) ✓
- **Retradução #24** (`_GSEN_0003A @67`): parsing corrigido (com meu irmão) ✓
- **Pendências externas**: 店員 e maninha/mana — não tocadas ✓

## 5. Arquivos modificados

- `_CKUR_0017B.txt`: 9570f870a41b2940... → 602a30e86a266f22...
- `_CKUR_0018A.txt`: 082f7eecbae97167... → 7ba2688ce250fb39...
- `_CKUR_0018B.txt`: 08d5de5e88aff3e6... → 7a3e3ba53468940b...
- `_CKUR_0020T.txt`: 172dd5ca393c2ea8... → 255151ce2af682e1...
- `_DSAO_0031A.txt`: 7c58d478dafdd582... → 7a1fb7658c3a9325...
- `_FAYA_0002A.txt`: 45feaaa637fd0d0d... → 14c70ec5669aec47...
- `_FAYA_0027A.txt`: 96393ae463d7999d... → 2e42b77a7ab8d27d...
- `_FAYA_0032A.txt`: 53e6ab4f9d3df9ab... → 83176f5537986a55...
- `_GSEN_0001T.txt`: 594d1144162fc5da... → 726b12dcd9c714b9...
- `_GSEN_0002A.txt`: 101aecff17cdf6ed... → 9f56535f522b94c8...
- `_GSEN_0003A.txt`: fb71636aa632bbf9... → 1998b68c447d43b8...
- `_GSEN_0005T.txt`: fda702e7cf4a0383... → b6bec0b973f26e54...
- `_GSEN_0006A.txt`: 47de031b82f6b90f... → 72136c6c6a8800ca...
- `_GSEN_0009T.txt`: 0fcb2c4131f80be7... → 54820acd3bb618e4...
- `_GSEN_0013T.txt`: c3cdf5e7fcf66881... → 4da2846f490b6a6b...
- `_GSEN_0014G.txt`: bf603a9acfe444ec... → 3d3af000bea047a0...
- `_GSEN_0022A.txt`: 00ad7559d40689bc... → 6198e09edcac26de...
- `_GSEN_0023A.txt`: eab1bee8cf11aaa6... → a4fe2f0ef6b74cf4...
- `_GSEN_0025A.txt`: 93de06c73d8347a3... → 030315556ab5a72c...
- `_GSEN_0027E.txt`: 3567f866579c6fa7... → 19abdb4a08fb7c87...
- `_GSEN_0028A.txt`: 9826dbece919a115... → 9ff863e43acdf5d5...
- `_KIFK_0003A.txt`: a9afdb843c9473dd... → 797261089b9e3e8d...
- `_KIFK_0007A.txt`: 952d465ee0d65cec... → 7a224268d2e4e559...
- `_LTAM_0000A.txt`: 63106dcfcc972f23... → a98900638a59905a...
- `_LTAM_0001A.txt`: e447a26edf089976... → c05be14ff612f686...
- `_LTAM_0003A.txt`: 686680a4d595666f... → 25bad24ddc92bdbe...

## 6. Limitações

- **Nenhuma validação visual no PPSSPP** foi realizada para as 43 entradas.
- As 30 alterações APROVAR_V4 sem teste visual permanecem pendentes.
- A ISO de teste **não foi gerada** (aguardando autorização).
- O consolidado (TSV de trabalho) **não foi alterado** (arquivo protegido).

## 7. Entregáveis desta integração

| Arquivo | Descrição |
|---|---|
| `RELATORIO_INTEGRACAO_V4.md` | Este relatório |
| `LISTA_43_ENTRADAS.tsv` | 43 entradas com resultado da integração |
| `COMPARACAO_ANTES_DEPOIS.tsv` | PT antes/depois para cada entrada |
| `HASHES.tsv` | Hashes SHA-256 pré e pós-integração |
| `VERIFICACAO_INTEGRIDADE.md` | Resultado das verificações de integridade |
| `TESTES_PPSSPP_PENDENTES.md` | Lista de testes visuais pendentes |
| `resultado_integracao.json` | Dados brutos da integração |
| `plano_integracao.json` | Plano do dry-run |
| `backups/` | 26 arquivos de cena (estado pré-integração) |
