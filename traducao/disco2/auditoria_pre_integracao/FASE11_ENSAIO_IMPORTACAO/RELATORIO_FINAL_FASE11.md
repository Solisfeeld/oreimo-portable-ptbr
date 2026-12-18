# Fase 11: ensaio seguro da importação das 2.567 traduções (relatório final)

Data: 09/11/2026. Ensaio técnico em ambiente isolado. **Não é aprovação editorial**, e nada foi aplicado ao projeto
oficial.

## Veredito

**O ensaio foi integralmente bem-sucedido.** As 2.567 unidades entraram na cópia de trabalho:
* sem tocar nas 43 integradas;
* sem perder as 7 restauradas;
* sem nenhuma inconsistência de salto, Record ou réplica;
* sem nenhuma alteração fora do previsto.

Todas as verificações obrigatórias passaram. Ficaram pendentes, fora do alcance desta fase:
* teste no PPSSPP das cenas afetadas;
* aprovação humana;
* decisões editoriais já registradas;
* migração das planilhas de controle (proposta pronta, §6).

**Achado decisivo para a importação oficial:** com o construtor oficial atual, a importação criaria um defeito novo de
Record (§4.3). O patch dos Records precisa ser aplicado **antes** da importação.

## 1. Base conferida chave a chave (`evidencias/conferencia_base.txt`, 20/20 OK)

| Item | Resultado |
|---|---|
| Consolidado `COPIA_RESTAURADA_2610.tsv` | 2.610 linhas; SHA-256 `e993ec59…` = o registrado na recuperação; sem chave duplicada; nenhum PT vazio |
| JP de cada chave | = JP do arquivo de cena = texto do bloco no OBJ JP original (2.610/2.610): **nenhuma chave ausente ou deslocada** |
| Base corrigida da Fase 10 (`build/fase10/raiz`) | as 269 cenas com o hash registrado no build da Fase 10; diferem das oficiais só nas 6 cenas do patch das 7 |
| 43 integradas | 43 chaves distintas = exatamente as do consolidado com PT (na base e no oficial); PT da base = cópia restaurada |
| 7 restauradas | dentro das 43; completas na base e na cópia; ainda truncadas no oficial (patch não aplicado) |
| 2.567 | = as chaves do consolidado sem PT na base = **todas** as unidades sem PT nas cenas; 43 + 2.567 = 2.610, sem sobreposição |

Nenhuma divergência a resolver. O `IMPORTACAO_D2_2610_AGUARDANDO.tsv` de 07/11 não foi usado como fonte; só foi lido
para obter a classificação de 07/11 (§7).

## 2. Fonte de importação segura (`IMPORTACAO_SEGURA_2567.tsv`)

* **Chaves:** 2.567, todas distintas; nenhuma das 43.
* **Texto:** o da cópia restaurada, byte a byte, com SHA-256 por chave na coluna `sha256_pt`. Nenhuma das 302 propostas e
  nenhuma decisão editorial pendente (senpai, lolicon, mana, 店員, reticências) foi aplicada.
* **Estado:** **AGUARDANDO REVISÃO** em todas as linhas. **Aprovação humana: NÃO REGISTRADA** em todas.
* **Procedência real** (de `COBERTURA_AUDITORIA.tsv`, coluna `origem`):

  | Origem | Unidades | O que é |
  |---|---|---|
  | Claude2 | 2.094 | devolução de outra instância do Claude (IA) |
  | Codex | 281 | devolução do Codex (IA) |
  | externa | 192 | pasta `AS 232 FALAS`: notebook do Kaggle e planilha "REVISADA"; autoria e método não documentados como humanos |

* **Pré-verificação** (regras do importador e do `verificar.py`, mais a assinatura de truncamento): **0 problemas**.
* Os 6 registros técnicos de 07/11 (4 escapes de CSV, 1 glifo fora da fonte, 1 texto diferente da origem) já estão
  resolvidos no texto atual; ficam anotados em `pendencias`.

## 3. Ensaio isolado

* **Cópia de trabalho:** `build/fase11/raiz`, cópia física da raiz da Fase 10, conferida arquivo a arquivo (15.326
  idênticos). Contém o construtor experimental dos Records, as 7 restauradas e o resto da V4 inalterado.
* **A. Importador oficial** (cópia da raiz isolada), `importar --simular`: "APROVADAS: 0; prontas: 0". Como nenhuma linha
  está APROVADA e o estado não foi falsificado, **o importador não importaria nada**.
* **B. Simulação técnica:** usa as **mesmas conferências do importador** (`humana_disco2._conferir`), com:
  * `sobrescrever=False`;
  * a regra "qualquer erro → nada é gravado" (equivalente a não usar `--parcial`);
  * a mesma gravação do importador.

  Resultado: **0 erros**, **2.567 gravadas**, 130 cenas alteradas, 19 avisos de caixa (não bloqueiam; §5).

  Diferenças assumidas em relação ao importador:
  * o estado das linhas não muda;
  * o NT registra "ensaio técnico Fase 11: importação simulada; aprovação humana NÃO registrada; procedência: …", e não
    "tradução humana".
* **ISO de teste da cópia** (`build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso`): SHA-256 `89d5c7fe…dcf4`,
  1.499.793.408 bytes, `cresceu=0`. Não é definitiva e não substitui nenhuma ISO.

## 4. Verificações obrigatórias (`evidencias/verificacao_ensaio.txt` e `verificacao_iso_ensaio.txt`)

| # | Verificação | Resultado |
|---|---|---|
| 1 | Exatamente 2.567 unidades receberam PT | **OK**: 2.567, e são exatamente as chaves da fonte |
| 2 | 43 integradas idênticas à base da Fase 10 | **OK**: 43/43 com todos os campos idênticos, caixas emitidas idênticas e PT = cópia restaurada (`PROTECAO_43_E_7.tsv`) |
| 3 | 7 restauradas preservadas, com as caixas de continuação | **OK**: 7/7 com texto e caixas idênticos à Fase 10 (`_GSEN_0003A` @69, `_GSEN_0013T` @124 e `_GSEN_0022A` @28 com 2 caixas cada) |
| 4 | Nenhum texto virou resumo com reticências | **OK**: regra anti-truncamento sem ocorrência (as 2 reticências iniciais legítimas, conferidas antes, ficam como exceção) |
| 5 | Marcadores e códigos | **OK**: ｛N：｝, ①, ♪ e 【】 coerentes com o JP; `verificar.py --disco 2` sem problemas |
| 6 | Nenhuma unidade perdeu começo ou fim | **OK**: as palavras emitidas no OBJ = as palavras da fonte, em 2.567/2.567 |
| 7 | Saltos, destinos e contagens dos Records | **OK**: oráculo de todos os 702, 1400 e opções de 1301 com 0 inconsistências (em memória e na ISO); estrutura JP preservada; blocos inseridos são só continuações |
| 7b | Condicionais | **OK**: nenhuma caixa nova entre uma condicional e o bloco que ela controla |
| 8 | Arquivos emitidos = traduções de origem | **OK**: PT gravado = fonte = cópia (hash por chave); emitido = layout da fonte (2.567/2.567); sem fallback para JP; OBJ da ISO = build em memória (269/269) |
| 9 | Nenhuma alteração inesperada | **OK**: nas cenas só mudaram `pt`/`st`/`nt` das 2.567; nos OBJ, só textos da fonte e campos de índice. Na ISO, só RES.DAT (130 cenas e o fluxograma `flowmap/map.dat`, que usa os 32 títulos importados) e `first.dat` |
| 10 | Arquivos oficiais com os hashes anteriores | **OK**: 5.228/5.228 intactos (oficiais, fontes, planilhas de controle, base da Fase 10, SAVEDATA do projeto); ISO V4 `30f39ef4…` e entrega do Disco 1 `53eab298…` inalteradas; as mesmas 13 ISOs em `build/iso_teste` |

**Largura das linhas** (verificação extra):
* 2.512 falas ficam em até 480 u;
* 20 ficam entre 481 e 484 u, dentro da área segura que o próprio construtor usa (a V4 já tem 87 assim);
* 3 linhas com escala ｛N：｝ passam de 484 u (`_FAYA_0006G` @73, `_GSEN_0003A` @52 e @72) e precisam de conferência na
  tela. A V4 já tem 3 casos assim.

### 4.1 Records e réplicas nas cenas afetadas (`ALTERACOES_ESTRUTURAIS.tsv`, 41 linhas)

* **20 caixas de continuação novas**, uma por fala longa importada.
* **21 campos de índice ajustados**, todos conferidos pelo oráculo:
  * 15 destinos de 702;
  * 3 campos de Record (1301);
  * 3 de réplica (1400).
* **Cenas com Record ou réplica remapeados:**

  | Cena | O que mudou |
  |---|---|
  | `_CKUR_0018B` | janela 1301@77: destino 83→85 e **contagem 4→5**, porque a fala @79, dentro da janela, ganhou uma 2ª caixa |
  | `_GSEN_0003A` | janela do Record 47: destino |
  | `_GSEN_0009T` | réplica 1400@161 (+14 e +18) |
  | `_GSEN_0013T` | réplica 1400@115 (+18) |

### 4.2 Testes da suíte na cópia (`resultados_suite/`)

| Teste | Resultado | Leitura |
|---|---|---|
| `teste_quebra` | 73.916/73.916 | passou |
| `verificar.py --disco 2` | 0 problemas, 0 unidades pendentes | passou |
| `auditar_caixas --disco 2` | 47 falas com mais de uma caixa; sinais: 38 REFORMULAR? (19 das importadas, as mesmas dos avisos do importador) e 2 ORFA (já na V4) | nenhum sinal novo além dos 19 avisos |
| `teste_humana_disco2` | 27/29 | as mesmas 2 falhas preexistentes (planilhas de controle antigas) |
| `teste_auditoria_d2` | 4 falhas | as 3 preexistentes, agora com 2.817 ocorrências (= 250 + as 2.567, que o teste ainda espera sem PT), mais `_GSEN_0009T` @184: o texto da cópia já traz a correção de 07/11 ("＝"), que aguarda o seu OK (§7) |

Nenhum teste nem linha de base foi alterado.

### 4.3 Construtor oficial × experimental (`evidencias/construtor_oficial_x_experimental.json`)

Com as mesmas cenas do ensaio:

| Construtor | Inconsistências | Quais |
|---|---|---|
| Oficial (atual) | **2** | a já conhecida (`_GSEN_0024A`, Record 54) e uma **nova, criada pela importação**: `_CKUR_0018B` 1301@77, contagem 4 em vez de 5 |
| Experimental | **0** | — |

## 5. Avisos que não bloqueiam

* 19 falas importadas passam de uma caixa por uma única linha ("REFORMULAR?"), listadas em
  `evidencias/ensaio_B_avisos_de_caixa.tsv`. É a mesma situação de outras 19 falas já integradas.
* 3 linhas com escala ｛N：｝ acima de 484 u (§4).

## 6. Planilhas de controle: proposta de migração (`PROPOSTA_MIGRACAO/`, nada aplicado)

* **O que há de manual em `pendentes.tsv`.**
  * Nas 2.610 linhas, a coluna `observacoes` tem exatamente uma informação: o **motivo da reserva** ("depende de tradução
    humana: …"). 22 células foram salvas por planilha, com escape de CSV.
  * Não há outras notas manuais nem PT provisório.
  * Todas as outras colunas são calculadas a partir das cenas (`COMPARACAO_CAMPOS.tsv`).
* **Risco, demonstrado na cópia.**
  * Hoje o motivo só existe em `pendentes.tsv`, porque `reservadas.tsv` não tem mais a coluna.
  * Depois da importação, `exportar` regenerou o arquivo com **0 linhas**, e os **2.610 motivos se perderam**.
* **Proposta.** `reservadas_com_motivo_PROPOSTA.tsv`: o `reservadas.tsv` oficial no formato que a ferramenta já lê
  (`CAMPOS_RES_ANTIGO`, com `motivo`).
  * Tem os 2.610 motivos (as 22 células escapadas foram decodificadas como a própria ferramenta faz).
  * As outras células ficam idênticas.
  * Na cópia, `humana_disco2._reservadas()` leu os 2.610 motivos desse arquivo.
  * Complemento: `pendentes_registro_manual.tsv`, arquivo integral das observações.
* **Ordem segura (se você autorizar):** primeiro o `reservadas.tsv` com motivo; só depois disso qualquer `exportar` ou
  importação.
* **Bases dos testes.** O `teste_humana_disco2` e o `teste_auditoria_d2` precisarão de atualização autorizada das linhas
  de base depois da importação oficial. Não foi feita.

## 7. Estado editorial das 2.567 (`COBERTURA_EDITORIAL.tsv`)

Classificação pela evidência registrada. **Nenhuma foi marcada como aprovada.** Fontes consultadas:
`COBERTURA_AUDITORIA`, `REVISAO_SEMANTICA`, `REVISAO_FINAL_1122`, `COBERTURA_REVISAO_JP_PT` e `DECISOES_PENDENTES_07NOV`.

| Categoria | Unidades | O que existe |
|---|---|---|
| Com revisão linguística documentada | **17** | nota ou justificativa individual (OK-NOTA, DÚVIDA, DIVERGÊNCIA, ERRO CORRIGIDO) |
| Só verificação técnica ou automática | **0** | todas têm ao menos um veredito de comparação |
| Sem evidência individual suficiente | **2.290** | veredito de IA sem justificativa: 1.479 "OK" na REVISAO_SEMANTICA e 811 "FIEL" na REVISAO_FINAL_1122 |
| Reservadas para revisão humana especializada | **260** | o restante das 303 (conteúdo reservado). 246 têm comparação por IA com evidência específica (203 com uma passagem, 43 com duas) e 14 só justificativa genérica (N0) |
| Com aprovação humana registrada | **0** | nenhuma fonte registra (`aprovacao_para_integracao` = NÃO APROVADA nas 2.567; `aprovacao_humana` = NÃO nas 303; não existe `APROVACOES.tsv`) |

### Relação entre 2.293, 260 e 14

São os valores da coluna `situacao_integracao` de 07/11, que tem um único valor por chave. Por isso **não há
sobreposição**: 2.293 + 260 + 14 = 2.567. Nas 2.610 eram 2.293 + 303 + 14, e as 43 integradas eram todas do grupo das 303.

| Grupo de 07/11 | Unidades | Como se distribui hoje |
|---|---|---|
| VERIFICADA | 2.293 | 2.290 sem evidência individual (veredito sem justificativa) e 3 com nota documentada: `_BKIR_0030T` @73, `_FAYA_0001A` @111, `_KIFK_0039E` @107 |
| SEM_REVISAO_LINGUISTICA | 260 | todas reservadas para revisão humana especializada |
| CORRECAO_AGUARDANDO_DECISAO | 14 | todas com revisão documentada **e decisão sua pendente** (`DECISOES_PENDENTES_07NOV`). O texto importado é o "texto atual auditado" de cada uma |

As 14, pelo tipo de decisão pendente:

| Situação | Chaves |
|---|---|
| **9: a correção já está no texto**, à espera do seu OK | `_BKIR_0026A` @156, `_CKUR_0000A` @139, `_GSEN_0009T` @184, `_GSEN_0025A` @70, `_FAYA_0006G` @38, `_FAYA_0014A` @32, `_LTAM_0002A` @383 e @395, `_KIFK_0021A` @70 |
| 2: dúvida de gênero do 店員 (texto atual "o vendedor") | `_FAYA_0028A` @69 e @74 |
| 3: texto mantido, com nota ou proposta opcional | `_FAYA_0000A` @140, `_KIFK_0012A` @382, `_KIFK_0022A` @98 |

Atenção: das 9 correções, a de `_GSEN_0009T` @184 é a única versão tecnicamente viável. A alternativa usa "=", que não
existe na fonte do jogo.

## 8. O que seria necessário para uma importação oficial futura

1. **Patch dos Records no construtor oficial, antes de tudo.** Sem ele, `_CKUR_0018B` sairia com a janela de Record errada.
2. **Patch das 7 falas nas cenas oficiais**, com conferência de hash. O build dos passos 1 e 2 tem de reproduzir a ISO da
   Fase 10 (`d7de8c53…`).
3. **Migração das planilhas de controle** (§6), antes de qualquer `exportar` ou importação.
4. **Decisões editoriais** sobre as unidades da fonte que dependem de você:
   * as 14 de 07/11;
   * as do consolidado listadas no plano de 09/11: apelido e "senpais" (`_GSEN_0000A` @82, `_GSEN_0009T` @181), lolicon e
     店員 @69/@74.

   Alternativa: deixar essas unidades fora do primeiro lote.
5. **Critério de aprovação**, decisão sua: o que conta como aprovação para as 2.290 com veredito de IA sem justificativa
   e para as 260 reservadas. O importador oficial só aceita APROVADA. A fonte segura já está pronta, mas não há aprovação
   registrada para nenhuma linha.
6. **Repetir este ensaio sobre o oficial antes de gravar**: importar numa cópia, rodar `scripts/verificar_ensaio.py` e
   `verificar_iso_ensaio.py` (basta apontar para a base e o resultado) e só então aplicar.
   * Sem `--sobrescrever` e sem `--parcial`.
   * Por lotes, com o seu aval.
7. **Depois da importação:**
   * `sincronizar_envpsp.py --disco 2` (títulos);
   * build de teste;
   * **PPSSPP** nas 4 cenas com Record ou réplica remapeados (§4.1), nas 20 falas com caixa nova e nas 3 linhas com
     escala acima de 484 u;
   * atualização autorizada das linhas de base dos testes.

## 9. Integridade e o que ficou no disco

* **Nada oficial foi alterado:** 5.228/5.228 intactos.
* **Cópia de trabalho:** `build/fase11/raiz` (5,1 GB, com a ISO de teste). Reprodutível pelos scripts desta pasta. Ainda
  há 54 GB livres; proponho manter até a sua decisão.
* **Execução:**
  * a pasta `build/iso_teste` da cópia foi criada para o build;
  * as planilhas da cópia foram devolvidas ao estado oficial depois da demonstração de migração.

## Entregáveis

| Arquivo | Conteúdo |
|---|---|
| `IMPORTACAO_SEGURA_2567.tsv` | fonte de importação (2.567, AGUARDANDO REVISÃO, procedência, hash) |
| `RESULTADO_ENSAIO.tsv` | verificação por chave (2.567/2.567 OK) |
| `PROTECAO_43_E_7.tsv` | as 43 e as 7, antes × depois (43/43 OK) |
| `COBERTURA_EDITORIAL.tsv` | evidência editorial por chave |
| `ALTERACOES_ESTRUTURAIS.tsv` | 41 mudanças estruturais, todas conferidas |
| `PROPOSTA_MIGRACAO/` | migração das planilhas de controle (não aplicada) |
| `evidencias/`, `resultados_suite/`, `hashes/`, `scripts/` | provas, saídas e scripts reprodutíveis |
