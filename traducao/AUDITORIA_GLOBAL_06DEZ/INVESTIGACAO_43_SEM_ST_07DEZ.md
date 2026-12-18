# As 43 unidades do D2 com PT e sem ST — histórico, causa e estado editorial (07/12/2026)

Pedido do Mike (07/12, item 4): investigar o histórico e a causa; não marcar como aprovadas; determinar o estado editorial pelos
registros. **Nenhum arquivo oficial foi alterado nesta investigação.**

## 1. Quem são

As 43 unidades do D2 que têm PT e não têm linha ST em `traducao/disco2/cenas/` (41 falas tipo 100 e 2 títulos tipo 700, em 26 cenas)
são **exatamente as "43 da V4"**: `traducao/disco2/auditoria_pre_integracao/INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv` (mesmas cena e @idx,
43/43). Elas já não tinham ST antes da importação A6 de 06/12: conferido no backup `PF/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/`.

## 2. Histórico

| data | etapa | o que aconteceu | registro |
|---|---|---|---|
| 07–08/11 | V3/V4 (Claude) | 43 correções sobre o PT de trabalho (37 herdadas da V3 + 6 novas), conferidas contra o JP | `VALIDACAO_CLAUDE46_303/v4/RELATORIO_V4.md`, `DIFERENCAS_V4_VS_TRABALHO.tsv` |
| 08/11 | reavaliação e parecer (IA) | classificação: 29 APROVAR_V4, 13 AJUSTAR_V4, 1 RETRADUZIR; parecer: 21 indispensáveis, 18 recomendadas, 4 opcionais, 0 para conferência humana | `REAVALIACAO_CRITICA_V4/`, `APROVACAO_EDITORIAL_V4/RELATORIO_APROVACAO_V4.md`, `TABELA_APROVACAO_43.tsv` |
| 08/11 | **integração V4, autorizada pelo Mike** | 43 INSERT (PT vazio → texto final) em 26 cenas, com backup | `INTEGRACAO_V4/RELATORIO_INTEGRACAO_V4.md` ("Autorização: Mike, 2026-11-08") |
| 08/11 | ISO V4_INTEG_TESTE | 43/43 nos OBJ; **nenhuma vista no PPSSPP** | `BUILD_TESTE_V4/RESULTADOS_TESTES_PPSSPP.md` |
| 09/11 | recuperação de integridade | 7 das 43 tinham sido gravadas **truncadas** na integração; as versões completas foram restauradas na cópia, mas o oficial continuou truncado (AG12) | `RECUPERACAO_INTEGRIDADE_09NOV/DIVERGENCIAS_43.tsv`, `TRUNCAMENTOS_CONFIRMADOS.tsv` |
| 09–10/11 | F11–F13 | as 43 protegidas e preservadas ("43/43 idênticas"). A F13 **não as reexaminou semanticamente**: aplicou só as decisões, porque todas pertencem ao grupo das 303 de conteúdo reservado | `FASE11…/PROTECAO_43_E_7.tsv`, `FASE13…/RELATORIO_FINAL.md` |
| 06/12 | A6 oficial (autorizada) | patch 7 restaurou as 7 truncadas (`_GSEN_0003A`@69, `_GSEN_0013T`@124, `_GSEN_0022A`@28, `_GSEN_0023A`@77, `_GSEN_0025A`@156, `_GSEN_0027E`@13/@15); a troca condicionada F13 E04 mudou `_CKUR_0018A`@73 (única com NT) | `AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/` |

Situação atual, conferida unidade a unidade: 35 têm o texto final da integração V4 (22 APROVAR, 12 AJUSTAR, 1 RETRADUZIR). As outras
8 têm a versão completa das 7 restauradas mais a E04 da F13.

## 3. Causa da ausência do ST

O script da integração V4 de 08/11 gravou só a linha `PT:`, sem a linha `ST:`. O `RELATORIO_INTEGRACAO_V4.md` descreve
"PT: vazio → texto final" e não menciona estado. Os importadores posteriores (`humana_disco2.py importar`, A6) gravam `ST: rev1`, mas
**não tocam** nas 43 por regra de proteção (F11). Foi assim que a lacuna se manteve. O ST não entra no build: o OBJ não muda.

## 4. Estado editorial determinado pelos registros

* **Não estão aprovadas editorialmente pelo Mike.** A autorização de 08/11 foi para integrar, e o parecer editorial é da IA.
* **Revisadas pela IA contra o JP** (V3/V4 + parecer independente). Pertencem ao conteúdo reservado (grupo das 303), que espera
  **revisão humana especializada**.
* **Nunca vistas no jogo**: 0 de 43 no PPSSPP.
* Estado equivalente no padrão do projeto: **`ST: rev1`** (1ª versão revisada, aguardando revisão), o mesmo das 2.567 da A6 e das 18
  do tipo 104. **Não é `ok`.**

## 5. Proposta (não aplicada; depende da autorização do Mike)

Acrescentar às 43 a linha `ST: rev1` e uma NT de procedência: "V4 integrada em 08/11 (autorização de integração do Mike; parecer
editorial da IA: <classificação>); grupo das 303 reservadas — revisão humana especializada pendente; ST ausente por omissão do script
de integração V4, corrigido em <data>". Não muda nenhum OBJ (o ST não entra no build). Com backup antes e conferência em memória de que
os 26 OBJ ficam idênticos.
