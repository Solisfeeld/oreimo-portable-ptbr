# Disco 2: pendências resolvidas e integração preparada (07/11/2026, 2ª sessão)

> **ATUALIZAÇÃO POSTERIOR:** Este documento registra o estado histórico da auditoria de 07/11/2026. A dependência da coluna `motivo` já foi corrigida e os 88 testes passaram (29/29 em `teste_humana_disco2` e 59/59 em `teste_auditoria_d2`). As classificações históricas em `pendentes.tsv` não constituem revisão semântica individual. Permanecem 303 traduções novas e 6 antigas sem revisão JP × PT concluída, além de 18 decisões linguísticas a confirmar. Consulte os arquivos e resultados atuais antes de iniciar novos trabalhos.

Nada foi importado, aprovado, construído ou publicado. O Disco 1 não foi tocado (ISO md5 `53eab2987b900657fc51d702f92518aa`, conferido no fim). Cenas do Disco 1 e do Disco 2: hash idêntico antes e depois.
`TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv` e `…_REVISAO_FINAL.tsv` estão intactos: SHA-256 igual ao do início da sessão.

## 1. Dependência de `humana/ORIGEM_TRADUCOES_232.tsv` (excluído de propósito)

* **Quem dependia:** só `auditoria_pre_integracao_d2.py`. Ele lia dois campos, `pt_revisada_xlsx` e `versoes_alternativas`, para as colunas `versao_excel` e `relacao_excel_frescura` da `CONFERENCIA_232.tsv`. Quem gerava o arquivo era `consolidar_232_disco2.py`, que se recusa a rodar porque o `FINAL` existe. Ele não foi executado sobre os arquivos oficiais.
* **Dependência removida.** A auditoria passou a derivar os dois campos diretamente das fontes preservadas (xlsx e FRESCURA), com a mesma regra do consolidador (`relacao_excel_frescura()`).
  Prova: nas 232 chaves, os valores são idênticos aos de `testes/auditoria_d2/base_original/CONFERENCIA_232.tsv`, gerada quando o original ainda existia. O teste verifica isso.
* **Reconstrução documentada, não restauração.** O arquivo não foi recriado com o nome original. `ferramentas/reconstruir_origem232_d2.py` reexecuta a lógica do consolidador com as saídas desviadas. O resultado está em `reconstrucao_origem232/`.
  * O `FINAL` regenerado sai **idêntico byte a byte** ao oficial. Isso prova que as entradas preservadas reproduzem a escolha de cada PT.
  * 232/232 chaves conferidas contra a evidência independente (`VALIDACAO_POR_CHAVE.tsv`).
  * **Classificação: PARCIAL VERIFICADA.** Não existe cópia nem hash do original. Os campos `fontes_encontradas`, `pt_notebook`, `problemas_alinhamento` e `revisao_humana` foram recalculados pela mesma regra, sem prova de que o valor original era igual.
  * `problemas_tecnicos` depende do estado **atual** das cenas e do layout, e não pode ser verificado contra o original.
  * A origem de cada campo está em `PROVENIENCIA_CAMPOS.tsv`.
* **Outros caminhos excluídos** (`devolucoes_claude48/`, `devolucoes_claude48_auditoria438/`, `LEIA_ME_RECUPERACAO_224_CODEX.md`): nenhuma ferramenta atual depende deles. Só aparecem como hashes históricos em `humana/VALIDACAO_RECUPERACAO_224_CODEX.json`. Continuam ausentes. O teste garante que a auditoria não os lê.

## 2. Coluna `observacoes` de `REVISAO_FINAL_1122.tsv`

* **Achada uma cópia íntegra** fora do projeto: o backup automático do LibreOffice, `~/.config/libreoffice/4/user/backup/REVISAO_FINAL_1122.tsv.bak` (sha256 `8a948456…`), com a mesma hora do salvamento que perdeu a coluna. A cópia foi apenas lida e comparada; nada foi alterado lá.
  * As 1.122 chaves estão na mesma ordem, e as 6 colunas restantes são idênticas depois de decodificar o escape CSV (7 células `erro_confirmado` só ganharam aspas de planilha no salvamento).
  * A coluna `observacoes` está preenchida nas 1.122 linhas.
* Preservada em `observacoes_recuperadas/REVISAO_FINAL_1122_OBSERVACOES_RECUPERADAS.tsv`, com `VALIDACAO.json`. O motivo: o LibreOffice pode sobrescrever esse backup na próxima gravação.
* **Não reincorporada** ao `REVISAO_FINAL_1122.tsv`. A fonte está fora do projeto (CLAUDE.md, regra 2): **precisa da sua autorização**.
* O que a coluna recupera:
  * nas 232 externas, **8** tiveram a versão Excel comparada e **224** não;
  * as 303 NÃO ANALISADAS têm o motivo registrado (o conteúdo sexualiza ou insinua sexo envolvendo personagem menor).
* A auditoria funciona sem a coluna: ela emite um aviso de esquema. Nenhuma decisão depende dela; o estado vem de `resultado`/`revisada_jp_pt`. As justificativas das 8 correções estão íntegras em `CORRECOES_REVISAO_1122.tsv`.

## 3. Auditoria completa: confirmação dos números

| | FINAL | REVISAO_FINAL | TRABALHO_07NOV (nova) |
|---|---|---|---|
| chaves distintas | 2.610 | 2.610 | 2.610 |
| PT igual à devolução de origem | 2.605 | 2.597 | 2.600 |
| correção da revisão 1122 | — | 8 | 8 |
| correção registrada 07/11 (técnica, sem mudar palavra) | — | — | 2 |
| escape CSV | 4 | 4 | **0** |
| diverge da devolução | 1 | 1 | **0** |
| BLOQUEANTE / ALTA técnicos | 5 / 2 | 4 / 2 | **0 / 0** |
| MEDIA técnicos (2.610) | 28 | 28 | 24 |

* JP e metadados: as 2.610 conferem com os arquivos de cena. Diferenças FINAL × REVISAO_FINAL: exatamente as 8 correções. Diferenças REVISAO_FINAL × TRABALHO: exatamente as 7 chaves do registro, e nelas só a célula `pt-br` mudou.
* Revisão linguística das 2.610: 2.296 revisadas JP×PT (2.290 fiéis + 6 fiéis com nota), 9 correções pendentes (8 da RF + `_FAYA_0014A` @32), 2 dúvidas e 303 NÃO ANALISADAS. Os números históricos se confirmam.
* Histórico das 438: 340 revisadas e 98 sem registro. **Agora:** 432 revisadas (427 fiéis + 5 com nota) e 6 FORA-ESCOPO (ver 5).
* Testes: `testes/teste_auditoria_d2.py` → **59 verificações, 0 falhas**. Eram 51; entraram 8 novas: independência dos arquivos excluídos, derivação dos campos 232, lote 015 e modo `trabalho`.

## 4. Correções na nova cópia de trabalho

Arquivo: `humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv`. Ele é gerado por `ferramentas/gerar_copia_trabalho_d2.py` a partir de `REVISAO_FINAL` + `CORRECOES_TRABALHO_07NOV.tsv`. Esse registro guarda, por chave: texto anterior, texto novo, tipo e justificativa.

| chave | tipo | o que mudou |
|---|---|---|
| `_DSAO_0012A` @160, `_FAYA_0002A` @124, `_FAYA_0027A` @55, `_LTAM_0002A` @439 | técnica | escape CSV removido; texto = devolução Codex, caractere por caractere |
| `_GSEN_0021G` @40 | técnica | `＿` → espaço: deixa de dar 2 caixas (MEIO + CURTA, que bloqueia o `integrar`) e passa a 1 caixa sem sinal |
| `_GSEN_0011A` @279 | técnica | `＿` removido: a caixa deixa de cortar "gosta \| de levar..."; resta só um aviso REFORMULAR? não bloqueante |
| `_FAYA_0014A` @32 | **linguística: erro real** | 「わたしは、真面目なんですから」 = "sou uma garota séria" (caráter da Ayase), não "estou levando isto a sério" (EN). Volta o texto da devolução Codex. **Aguarda sua confirmação** |

Mantido de propósito: o `＿` de `_GSEN_0007A` @183. Ele reproduz o 「揉む！」 isolado na linha do JP (efeito cômico), cabe em 1 caixa e não gera sinal.

## 5. Revisão linguística

* **98 das 438 (lote 015, em `REVISAO_SEMANTICA.tsv`, linhas acrescentadas ao final):** comparação JP×PT individual, com contexto nas unidades em que o PT fixa sujeito, referente, gênero ou número.
  * Resultado: 89 OK e 3 OK-NOTA (`_CKUR_0000A` @330 なんてね; `_CKUR_0013A` @137 嫌われたくない; `_CKUR_0013A` @118 押せ押せ).
  * **6 FORA-ESCOPO**: `_GSEN_0029E` @37/@53 e as insinuações com a Saori em `_DSAO_0005A` @96/@122 e `_DSAO_0006A` @116/@132. Pelo mesmo critério das NÃO ANALISADAS da RF (ex.: `_GSEN_0003A` @72), não recebem veredito meu e vão para o revisor humano.
  * As minúsculas iniciais desse lote são continuação da unidade anterior (que termina em "—", "mas" ou ":"). Não são erro.
* **303 NÃO ANALISADAS das 2.610:** não examinadas, por restrição de conteúdo. Tradução preservada. Encaminhadas ao revisor humano de japonês (`execucao_07nov/lotes_trabalho/revisao_pendente_revisor_humano.tsv`, só chaves). Entre elas estão as **224 externas** sem comparação FRESCURA × Excel.
* **Pendentes de revisão linguística: 309** (303 + 6). Eram 401.

## 6. Decisões pendentes: `DECISOES_PENDENTES_07NOV.tsv` (18, sem duplicidade)

São as 16 históricas (8 correções da RF + 1 divergência + 2 dúvidas + 5 notas, todas com chaves distintas) mais as 2 notas novas com sugestão.

| classificação | chaves | recomendação |
|---|---|---|
| erro real de significado (3) | `_GSEN_0025A` @70 (meliante), `_FAYA_0006G` @38 (少なくとも omitido), `_FAYA_0014A` @32 | aceitar |
| erro de nuance (4) | `_BKIR_0026A` @156; 438: `_CKUR_0003A` @197, `_CKUR_0013A` @137, `_DSAO_0019A` @124 (maninha × irmã mais velha; o D2 usa "mana") | aceitar; as 3 das 438 exigem alterar a cena |
| registro/tom (2) | `_LTAM_0002A` @383/@395 (ちゅー infantil → "beijinho") | aceitar |
| técnica (1) | `_GSEN_0009T` @184 (`=` → `＝`) | aceitar (necessária) |
| estilística opcional (5) | `_CKUR_0000A` @139, `_KIFK_0012A` @382, `_KIFK_0021A` @70 (o original **não** é erro), `_KIFK_0022A` @98, 438 `_CKUR_0000A` @330 | sua escolha |
| sugestão não procede (1) | `_FAYA_0000A` @140: o contexto @133/@134 mostra que quem tem pressa é a Ayase; o "eu" tem base | manter o PT atual |
| dúvida não resolvida (2) | `_FAYA_0028A` @69/@74 (gênero do 店員: o JP não define) | **ouvir o áudio JP** de `_FAYA_0028A` @54/@56/@61/@73; se a voz for feminina, uniformizar @55/@69/@74 |

## 7. Bloqueios técnicos

* **Resolvidos na cópia TRABALHO (8):** 4 escapes CSV, `=` (já resolvido na RF), divergência `_FAYA_0014A` @32, CURTA `_GSEN_0021G` @40 e MEIO `_GSEN_0011A` @279. Somam-se a falha `FileNotFoundError` da auditoria e as verificações de teste que dependiam dela.
* **Continuam, sem bloquear a importação:**
  * 20 avisos REFORMULAR?: caixas de continuação em fim de frase, sem palavra órfã. Pelo CLAUDE.md, não exigem reformulação. Conferir no PPSSPP.
  * 3 linhas acima de 484 (485/487/496, abaixo de 512) com `｛N：｝` N>100 (`_FAYA_0006G` @73, `_GSEN_0003A` @52/@72). A causa é a medida em `construir.py` (`_escala_por_palavra` × `_juntar_escala`), **ferramenta compartilhada: não alterada**. Proposta: medir a linha já reagrupada por `_juntar_escala` antes de aceitar a quebra. Precisa da sua autorização e de teste visual.
  * 6 MEDIA nas 438, já gravadas nas cenas (não alteradas).
* **RESOLVIDO EM SESSÃO POSTERIOR — dependência da coluna `motivo`:** `humana_disco2.py` foi corrigido para funcionar sem a coluna `motivo` em `humana/reservadas.tsv`. A coluna não foi recriada. Os comandos `exportar`, `revisao`, `reservadas`, `integrar`, `validar` e `importar` foram testados em ambiente isolado.
  * `teste_humana_disco2.py`: **29/29 verificações aprovadas**.
  * `teste_auditoria_d2.py`: **59/59 verificações aprovadas**.
  * **Nenhuma tradução ou cena oficial foi alterada durante a correção.**
  * **Atenção:** `exportar` não deve ser executado no projeto real antes de resolver as diferenças de EN, ES e contexto no `pendentes.tsv`, pois pode sobrescrever essas edições.

## 8. Importação preparada (não executada)

* `importacao_preparada/IMPORTACAO_D2_2610_AGUARDANDO.tsv`, gerado por `ferramentas/preparar_importacao_d2.py`:
  * as 25 colunas de `humana_disco2.CAMPOS` (o importador lê `cena`, `idx`, `jp`, `pt`, `estado`, `observacoes`), mais 4 colunas extras que ele ignora;
  * as 2.610 traduções, todas com `estado = AGUARDANDO REVISÃO`. **Nenhuma APROVADA**, então `importar` não grava nada com este arquivo como está.
* Coluna `situacao_integracao`: **2.293 VERIFICADA**, **14 CORRECAO_AGUARDANDO_DECISAO** e **303 SEM_REVISAO_LINGUISTICA**.
* `humana_disco2.py validar … --provisorias` (só leitura): **2.610 linhas, 0 erros**, 20 avisos de caixa (REFORMULAR?).
* Ensaio completo do `importar` numa cópia descartável das cenas no scratchpad (`OREIMO_CENAS_D2`), com uma cópia do arquivo marcada APROVADA só para o ensaio: 2.610/2.610 gravadas corretamente (PT, ST rev1, JP conferido), 0 outras unidades alteradas. Cenas oficiais intactas.
* **Para importar de verdade (depende de você):**
  1. decidir as 18 de `DECISOES_PENDENTES_07NOV.tsv`;
  2. marcar `APROVADA`, linha a linha, só o que você aprovar;
  3. `humana_disco2.py validar ARQ` → `importar ARQ --simular` → `importar ARQ`.

## 9. Arquivos novos e alterados

Novos:
* `ferramentas/reconstruir_origem232_d2.py`
* `ferramentas/gerar_copia_trabalho_d2.py`
* `ferramentas/preparar_importacao_d2.py`
* `traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv`
* `auditoria_pre_integracao/`:
  * `CORRECOES_TRABALHO_07NOV.tsv`, `DECISOES_PENDENTES_07NOV.tsv`, este relatório
  * `CONFERENCIA_232.tsv`, `CONFERENCIA_438.tsv`
  * `reconstrucao_origem232/`, `observacoes_recuperadas/`, `execucao_07nov/`, `importacao_preparada/`, `_anteriores/`

Alterados:
* `ferramentas/auditoria_pre_integracao_d2.py`: sem leitura do arquivo excluído; modo `trabalho`; reconhecimento das correções registradas; comparação da outra versão pelo texto decodificado.
* `testes/teste_auditoria_d2.py`
* `REVISAO_SEMANTICA.tsv`: +98 linhas no final; as 1.837 anteriores estão byte a byte iguais.
* `OCORRENCIAS.tsv`, `COBERTURA_AUDITORIA.tsv` e `ESTATISTICAS.json` oficiais, regenerados; os anteriores estão em `_anteriores/`.

Backups: `build/backup_d2_pendencias_07nov/` contém ferramenta, teste e relatórios oficiais de antes, `SHA256_ANTES`/`SHA256_DEPOIS` e as saídas intermediárias obsoletas desta sessão.
