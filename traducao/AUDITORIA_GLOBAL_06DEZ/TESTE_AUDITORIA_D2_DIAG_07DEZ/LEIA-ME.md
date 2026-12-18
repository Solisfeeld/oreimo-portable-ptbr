# As 5 falhas de `testes/teste_auditoria_d2.py` — diagnóstico (07/12/2026)

Pedido do Mike (07/12, item 6). **O teste e a linha de base não foram alterados.**

Script: `AG/scripts/diag_teste_auditoria_d2_07dez.py`. Ele monta uma raiz temporária com `traducao/` oficial. "AS 232 FALAS" só existe
nas raízes de fase; na raiz do projeto essa pasta nunca existiu, por isso o teste aborta lá. O script roda a auditoria como o teste e
compara campo a campo com `testes/auditoria_d2/base_original` (saída do script ORIGINAL de 07/11). Resultado completo:
`DIAG_oficial_07dez.json`.

## 1. As 5 verificações
| # | verificação | esperado (base de 07/11) | atual (oficiais de 07/12) | diferença |
|---|---|---|---|---|
| 1 | ocorrências técnicas idênticas ao script original | 207 | 2.821 | +2.610 "a unidade já tem PT no arquivo de cena (não deveria: ainda não integrada)" + 4 "pt_atual da planilha ≠ PT do arquivo de cena" |
| 2 | COBERTURA: validação estrutural idêntica | OK (ou os erros antigos) | ERRO "já tem PT…" | 2.604 OK→ERRO; 4 de escape CSV, 1 de glifo (`_GSEN_0009T`@184) e 1 de devolução (`_FAYA_0014A`@32): os erros antigos foram substituídos pelo mesmo "já tem PT" |
| 3 | 438: estrutural/apresentação idênticas | OK | ALTA "pt_atual da planilha ≠ PT da cena" | 4 unidades: `_CKUR_0000A`@330, `_CKUR_0003A`@197, `_CKUR_0013A`@137, `_DSAO_0019A`@124 |
| 4 | `_GSEN_0009T`@184: '=' some na cópia | validação OK e estado CORRECAO_PENDENTE | validação "já tem PT…", estado CORRECAO_PENDENTE | só a validação mudou, pelo mesmo motivo |
| 5 | modo trabalho: nenhum BLOQUEANTE/ALTA nas 2.610 | 0 | 2.610 | todas "já tem PT…" |

## 2. Causa: expectativas anteriores à integração; nenhuma regressão
- **2.610 = 43 da V4 (integradas em 08/11) + 2.567 da A6 (importadas em 06/12).** A ferramenta de auditoria pré-integração foi escrita
  para um estado em que essas unidades ainda NÃO tinham PT nas cenas. Depois da integração autorizada, ela as acusa por definição.
- **As 4 da verificação 3** são as trocas editoriais condicionadas da F13, aplicadas pela A6 (registradas na NT de cada unidade):
  - K13: "...... só isso." → "...... brincadeira.";
  - K14: "Eu também gosto desse seu lado" → "Gosto desse seu lado também";
  - K15: "…ficasse brava com você" → "…deixasse de gostar de você";
  - M1: "maninha" → "mana".
  Fazem parte das 24 trocas previstas na importação oficial (`AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md`).
- **Não há relação com os ST.** O teste compara PT, validação e apresentação; as 43 regularizadas em 07/12 só ganharam NT/ST, e os PT
  não mudaram (conferido).

## 3. Histórico (comparado, não presumido)
| fase | falhas | quais | registro |
|---|---|---|---|
| F9 (oficial e experimental) | 3 | 1 ocorrências, 2 COBERTURA, 5 modo trabalho | `FASE9_PATCH_RECORD_EXPERIMENTAL/resultados/suite_resumo.txt` |
| F10 | 3 | as mesmas, "preexistentes" | `FASE10_TESTE_CONJUNTO/RELATORIO_FINAL_FASE10.md` |
| F11 / F12 | 4 | as 3 com 2.817 ocorrências (250 + 2.567) + `_GSEN_0009T`@184 | `FASE11…/RELATORIO_FINAL_FASE11.md` §(testes); `FASE12…/RELATORIO_FINAL_FASE12.md` |
| 17/11 (correções de mecanismos) | 3 | as mesmas 3 | `CORRECOES_MECANISMOS_17NOV/RELATORIO.md` |
| **07/12 (oficiais; também na raiz da F14)** | **5** | as 4 da F11/F12 (agora 2.821 = 2.817 + 4) + a 438 (as 4 trocas da F13) | este diagnóstico |

As falhas cresceram em passos que batem um a um com integrações autorizadas: V4, ensaio/importação das 2.567 e trocas da F13. Nenhuma
falha nova sem causa documentada.

## 4. Proposta (não aplicada) para uma bateria confiável antes da entrega
1. O `teste_auditoria_d2.py` testa a **ferramenta de auditoria pré-integração** e não o estado do jogo. Depois da A6, as premissas dele
   (unidades sem PT nas cenas) deixaram de valer, então ele não pode passar sem mudar de significado. Proposta: tratá-lo como teste
   histórico, executável nas raízes de fase anteriores à integração. O script original de 07/11 não foi preservado, então uma base
   "do original" sobre os dados atuais não pode ser regenerada de forma legítima.
2. Para o estado pós-A6, a regressão confiável já existe e foi executada em 07/12:
   - OBJ em memória e na ISO = F14 + os 18 blocos 104;
   - ISO × 22NOV_ap folha a folha;
   - roundtrip 35/35, quebra, A3 32/32 e 5 regressões gráficas.
   Proposta: um teste novo `testes/teste_estado_pos_A6.py` que fixe essas verificações com linhas de base datadas: sha256 das cenas
   oficiais, as 24 trocas previstas, o conjunto 2.610, os 18 blocos 104 e o nó do Fluxograma.
   **Depende da sua autorização** (é um teste novo; nenhum teste existente seria alterado).

## 5. TESTE NOVO criado (07/12, noite — autorização do Mike, item 4): `testes/teste_estado_d2_pos_A6.py`
**O teste histórico e a linha de base de 07/11 ficam intactos** (`testes/teste_auditoria_d2.py`, `testes/auditoria_d2/base_original/`;
hashes em `SHA256_TESTE_HISTORICO_PRESERVADO_07dez.txt`). Nenhuma expectativa antiga foi alterada. O histórico continua com as mesmas
5 falhas explicadas (§1–2): ele mede a auditoria PRÉ-integração.

**O teste novo não aceita o estado atual por ser atual.** Ele RECONSTRÓI o estado esperado a partir de instantâneos e registros
gravados ANTES de cada etapa e exige igualdade unidade a unidade (chave = cena + @N):
| elo | evidência independente | o que é exigido |
|---|---|---|
| S0 | tar das cenas antes da A6 + `SHA256_ANTES_A6.txt` | hashes batem |
| A6 | `importacao_A6_oficial_06dez.tsv` (2.567) + `RESULTADO_IMPORTACAO_OFICIAL.json` (24 alterações previstas = 17 editoriais F13 + 7 truncadas) | S0→S1 muda só essas; PT/ST/NT de cada importada = tabela; contagens 16.419 → 18.986 |
| S1 | backup antes do E2B + `SHA256_DEPOIS_A6.txt` | hashes batem |
| E2B | `RESULTADO_E2B_OFICIAL.json` + `PROPOSTA_P07_…_REVISADA_06dez.tsv` | 18 falas 104 do `_AKYO_0000A` com o PT revisado e ST rev1; 2 do `_AASTARTPOINT` sem PT |
| REG | backup + `SHA256_ANTES/DEPOIS` da regularização | exatamente 43 unidades com PT e sem ST → rev1 + NT de procedência; PT intacto |
| AG19 | backup + `APLICACAO_AG19.tsv` | só os 3 PT; hashes antes/depois batem |
| atual | todas as cenas | = esperado em tipo, locutor, JP, EN, PT, ST e NT |
Relações adicionais: **2.610 da linha de base de 07/11 = A6 (2.567) ∪ V4/43**; **438 ∩ alterações previstas = exatamente K13, K14,
K15, M1** (é a falha 3 do teste histórico, agora prevista por registro); chaves, tipo, locutor e JP = OBJ JP original; escalas ｛N：｝
do JP no PT com os mesmos N e chaves balanceadas; todo PT com ST; **ST "ok" só com registro de aprovação humana**
(`traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`, que hoje não existe → 0 "ok"; uma promoção automática reprova); sem PT só as 2 linhas
de depuração; **OBJs montados agora × ISO 22NOV_ap (F14)**: 269 cenas, só 4 diferem (`_AKYO_0000A` nos 18 blocos 104 + as 3 do AG19,
com texto idêntico sem a quebra).

**Testes negativos controlados (12, em memória, sobre cópias):** PT apagado; PT preexistente alterado; troca F13 K13 revertida;
escala removida; ST promovido a ok sem registro; unidade apagada; JP alterado; AG19 revertido; fala 104 alterada; ST da regularização
perdido; hash de arquivo alterado; OBJ divergente. **Os 12 são detectados.**

**Resultado 07/12 (noite):** TUDO OK. Estados editoriais reais do D2: 19.004 `rev1`, 0 `ok`, 2 sem PT (depuração). Log:
`teste_estado_d2_pos_A6_07dez.log`.
Dois ajustes de construção do teste, ambos documentados no código e nenhum para "fazer passar": (1) o leitor de TSV passou a não
interpretar aspas (16 PT que começam com `"` eram cortados pelo `csv`; era defeito do leitor, não dos dados); (2) na comparação de
OBJ, `｝＿｛N：` conta como uma quebra, porque o construtor reabre a escala em cada linha.
Quando o Mike aprovar unidades, cada uma entra no registro de aprovações. Cada etapa nova de texto precisa de backup, hash e tabela
próprios, e o teste ganha um elo novo.
