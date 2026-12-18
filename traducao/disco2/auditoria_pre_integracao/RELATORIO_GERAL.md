# Auditoria pré-integração — Disco 2 (07/11/2026)

**Escopo:** as 2.610 traduções consolidadas em `traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv`
(sha256 `1c8d9520…`) e as 438 unidades integradas sinalizadas em `auditoria_fidelidade_revisao.tsv`.

**Nada foi integrado, nenhuma ISO foi construída, nenhum arquivo existente foi alterado.**
- **Disco 1:** `entrega/Oreimo_Disco1_PTBR.iso` confere com o md5 `53eab2987b900657fc51d702f92518aa`.
- **Arquivos protegidos (490):** consolidado, `reservadas.tsv`, `pendentes.tsv`, as 269 cenas do Disco 2, as devoluções Claude 2/Codex e as três fontes das 232. O SHA-256 foi conferido antes e depois de cada execução, sem nenhuma alteração.

> **Ocorrência fora desta auditoria.** `traducao/disco2/humana/censurados.tsv` desapareceu às 14:26 de 07/11, durante a sessão.
> Nada nesta auditoria apaga arquivos. Havia outra sessão aberta no projeto ("Problema 5"). O arquivo **não foi recriado**.
> Os motivos de conteúdo foram lidos de `pendentes.tsv` (campo `observacoes`), que traz os mesmos motivos.
> Os outros 642 arquivos protegidos pela validação anterior estão intactos.

## 1. Como o jogo funciona (o que foi confirmado antes de auditar)

| Elemento | Comportamento real (fonte) | Consequência para o PT |
|---|---|---|
| Nome do falante | Vem do próprio bloco JP (`osc.split_speaker`), traduzido por `nomes.tsv`. O construtor monta `Nome「PT」` (`construir.build_scene`). | O PT **não** pode conter o nome nem 「」: ficariam duplicados. O EN traz `Nome「…」` porque o script inglês guarda o nome no texto. |
| Narração | Bloco sem falante; o construtor não acrescenta nome nem 「」. | — |
| `＿` | Quebra de linha forçada. Em `quebra.Layout.layout`, quando há `＿` as caixas são cortadas **mecanicamente a cada 3 linhas**, sem a escolha por fim de frase. | Opcional. Nas 16.376 integradas, 499 das 585 falas com `＿` no JP **não** o mantêm. As 86 que mantêm usam `＿` em fronteira de frase ou pausa. |
| `¶` | Força caixa nova (só em blocos 100; títulos e avisos não são divididos). | Nenhuma integrada usa. |
| `｛N：texto｝` | Escala de N% (`construir.width` mede ×N/100). O layout dá a cada palavra o próprio comando e depois reagrupa (`_juntar_escala`). | Nas 281 integradas com escala, a sequência dos N é idêntica ao JP. O texto interno é traduzido. |
| `①` `♪` `【】` | `_conferir` exige ① e ♪ do JP; `verificar.py` exige a mesma quantidade de 【】. | — |
| Largura | Quebra a 480 unidades; até 484 é a área segura (`MAX_UMA_LINHA`, 31/10). A caixa vai até ~512. São 3 linhas por caixa; o excedente vira bloco de continuação. | Linha de 481–484 é **normal**. |
| Fonte | Os glifos válidos são os da tabela `fontmap.ADVANCE`, mais `＿¶`. `“ ”` são vetadas. O EBOOT PT remapeia 26 katakana de meia largura para acentos, mas deixou ﾉ ｼ ﾟ ･ fora de propósito, por causa dos emoticons. | — |
| Integração | `humana_disco2.importar` lê um TSV puro com colunas `pt` e `estado=APROVADA`. Erros: JP diferente, 「」, escape CSV e códigos ausentes. Os avisos CURTA/PREP/EXPR bloqueiam em `integrar`. | O consolidado (coluna `pt-br`, sem `estado`) **não** é aceito como está por `importar`. |

## 2. Leitura do TSV (sem perda)

O consolidado foi lido por divisão de tabulação e regravado em memória: o resultado é **idêntico byte a byte** ao arquivo. Cada `pt-br` foi comparada com a fonte verdadeira (devolução Claude 2/Codex ou TSV FRESCURA):

| Forma da célula `pt-br` | Unidades |
|---|---:|
| idêntica à fonte (texto puro) | 2.605 |
| com escape CSV (`"…""…"`); o texto decodificado é igual à fonte | 4 |
| diferente da fonte | 1 |

- **Escape CSV:** `_DSAO_0012A` @160, `_FAYA_0002A` @124, `_FAYA_0027A` @55 e `_LTAM_0002A` @439, todas Codex. Lidas por tabulação, entrariam no jogo com aspas extras. **BLOQUEANTE de formato:** a tradução está certa, mas a célula está codificada errado.
- **Diferente da fonte:** `_FAYA_0014A` @32 (Codex), detalhada na §4.
- **Metadados:** JP, EN, ES, falante, ouvinte e contexto são byte a byte os de `reservadas.tsv`. O JP decodificado é igual ao das cenas nas 2.610 unidades. Nenhuma das 2.610 já tem PT no arquivo de cena.

## 3. Resultado técnico das 2.610

| | Claude 2 | Codex | Externas | Total |
|---|---:|---:|---:|---:|
| Unidades | 2.094 | 284 | 232 | 2.610 |
| Sem nenhuma ocorrência | 1.993 | 255 | 190 | 2.438 |
| Pior ocorrência BLOQUEANTE | 1 | 4 | 0 | 5 |
| Pior ocorrência ALTA | 0 | 1 | 1 | 2 |
| Pior ocorrência MÉDIA | 5 | 9 | 21 | 35 |
| Só BAIXA ou INFO | 95 | 15 | 20 | 130 |

**Bloqueantes (5):**
- os 4 escapes CSV da §2;
- `_GSEN_0009T` @184 (Claude 2, conteúdo restrito): o caractere `=` (U+003D) **não existe na fonte do jogo**.

**Nomes e 「」:** nenhum dos 2.610 PT tem 「」 ou prefixo de falante. Os sinais de nome são heurísticos:
- **14 nas 2.610:** os 9 em unidades revisáveis foram conferidos na leitura JP×PT, e todos são subjetivação ou vocativo legítimo; os 5 em unidades restritas não foram conferidos.
- **3 nas 438:** conferidos, sem problema.

**`＿`:** o JP tem `＿` em 125 unidades e o PT mantém em 8. A ausência nas outras 117 segue o padrão do projeto, e nenhuma delas depende do `＿` para caber.

| Unidade | Situação do `＿` | Correção sugerida |
|---|---|---|
| `_GSEN_0007A` @183 (externa) | no meio da frase, herdado do JP; sem ele, mesmo número de caixas e nenhum sinal | remover o `＿` |
| `_GSEN_0021G` @40 (externa) | em fronteira, mas leva a fala de 1 para 2 caixas e cria caixa CURTA (bloqueia no `integrar`) | remover o `＿`; a fala volta a 1 caixa |
| `_GSEN_0011A` @279 (externa) | 5 linhas: a divisão em caixas fica mecânica e a caixa 1 termina no meio (MEIO) | conferir no PPSSPP; considerar remover |
| 6 unidades | em fronteira de frase ou pausa, sem efeito nas caixas | manter |

**`¶`:** só `_GSEN_0019A` @110 (Claude 2, restrito). É tecnicamente justificado: sem ele, a fala ocupa as mesmas 2 caixas, mas com o sinal REFORMULAR?. Manter e conferir no PPSSPP.

**`｛N：texto｝`:** 87 unidades. Em todas:
- a quantidade, a ordem e os números dos blocos são idênticos aos do JP;
- não há bloco malformado, nem bloco vazio, nem japonês dentro de bloco.

O texto interno foi traduzido em todas. Ele foi conferido JP×PT nas 42 unidades revisáveis (40 Claude 2 e 2 Codex), sem divergência. Exemplo: `_FAYA_0001A` @111, com 25 blocos sílaba a sílaba de 98 a 50%, preserva a sequência. As outras 45 são restritas e não tiveram o texto interno conferido. Quatro têm efeito por sílaba e exigem teste de animação: `_CKUR_0015A` @53, `_CKUR_0018B` @29, `_GSEN_0011A` @279 e `_FAYA_0001A` @111. **As 87 entram na lista de teste visual**, junto com 6 das 438.

**Caixas:** 24 falas criam uma caixa extra cada (22 externas e 2 Claude 2).

| Sinal | Externas | Claude 2 |
|---|---:|---:|
| REFORMULAR? (excede a 3ª linha por 1 linha) | 18 | 1 (`_GSEN_0013T` @126) |
| MEIO (`_GSEN_0011A` @279, `_GSEN_0021G` @40) | 2 | — |
| CURTA (`_GSEN_0021G` @40) | 1 | — |
| sem sinal (divisão em fim de frase) | 2 | — |
| ¶ justificado (`_GSEN_0019A` @110) | — | 1 |

**Largura real:** nenhuma linha passa da caixa (512). Três linhas passam da área segura (484) e podem encostar na 1ª estrelinha:

| Unidade | Largura (unidades) |
|---|---:|
| `_FAYA_0006G` @73 | 496 |
| `_GSEN_0003A` @72 | 487 |
| `_GSEN_0003A` @52 | 485 |
| `_GSEN_0024A` @329 (das 438) | 489 |

Todas têm `｛N：｝` com N>100. **A causa está no `construir.py`**, não nas traduções: o layout mede os espaços entre palavras a 100% e `_juntar_escala` os põe dentro do comando, a N%. Exemplo: em `_FAYA_0006G` @73, o layout mede 484 e a linha final tem 496. Corrigir isso é mexer em ferramenta compartilhada, o que exige autorização. Antes, confirmar no PPSSPP se o motor escala os espaços.

**Pontuação e convenções:**
- `…` (U+2026) aparece em 2 externas; as integradas usam sempre `...`.
- Nenhuma `“ ”`, nenhum U+3000 fora de emoticon e nenhum katakana remapeado.
- Os emoticons `ヽ(\`Д´)ﾉ` e `(´ε｀　)` de `_KIFK_0026A` @135/@146 foram copiados do JP. O ﾉ é seguro (fora do remapeamento).

## 4. Fidelidade ao japonês

O critério de conteúdo é o mesmo das conferências anteriores do projeto. Não fiz revisão semântica das unidades de conteúdo sexual ou sugestivo envolvendo menores, nem das 232 reservadas uma a uma para tradução humana. Elas aparecem nos relatórios só por identificadores e dados técnicos. As demais (romance, namoro, diálogo comum) foram **lidas integralmente, JP × PT, uma a uma**. O registro de cada unidade lida está em `REVISAO_SEMANTICA.tsv`.

| | Claude 2 | Codex | Externas | 438 |
|---|---:|---:|---:|---:|
| No escopo da revisão | 1.417 | 80 | 0 | 340 |
| Lidas e comparadas com o JP | 1.417 | 71 | 0 | 340 |
| Sem divergência | 1.409 | 70 | — | 338 |
| Nota (nuance leve, sem erro de sentido) | 6 | 0 | — | 2 |
| Dúvida (sem base para decidir) | 2 | 0 | — | 0 |
| **Divergência confirmada** | 0 | **1** | — | 0 |
| Fora do escopo, encontrado na leitura (não avaliado) | 0 | 9 | — | 0 |
| Fora do escopo pelo motivo de origem | 677 | 204 | 232 | 98 |

- **Divergência confirmada:** `_FAYA_0014A` @32. わたしは、真面目なんですから significa "sou uma garota séria" (ela não faz aquilo por safadeza). O consolidado diz "Eu estou levando isto a sério", o que muda o sentido. A devolução Codex final diz "Eu sou uma garota séria......", que é a versão fiel. **Corrigir usando o texto da devolução.**
- **Dúvida:** `_FAYA_0028A` @69/@74. O PT dá gênero masculino ao 店員 ("o vendedor... ele"), mas o JP não marca gênero e o EN diz "she". A unidade integrada @55 também usa "o vendedor". Decidir pelo áudio JP e uniformizar @55, @69 e @74.
- **Notas:** `_BKIR_0030T` @73, `_FAYA_0000A` @140, `_FAYA_0001A` @111, `_KIFK_0012A` @382, `_KIFK_0022A` @98 e `_KIFK_0039E` @107; nas 438, `_CKUR_0003A` @197 e `_DSAO_0019A` @124. São pequenos acréscimos, sujeito escolhido sem marca no JP ou nuance de "também"/"maninha". Têm sugestão, mas não exigem correção.
- **Fora do escopo encontrado na leitura:** `_FAYA_0032A` @57/@64/@74 e `_KIFK_0023A` @60/@61/@70/@71/@72/@83, todas Codex.

Não houve erro de pronome, de gênero de particípio, de omissão ou de acréscimo relevante nas unidades lidas, além dos casos acima. O registro de cada personagem também está coerente: a fala arcaica da Saori, o "ｗ"→"k" do Kanako, os honoríficos e o "Mano" da Sena.

## 5. As 232 externas: FRESCURA × Excel

**Ninguém demonstrou que a versão FRESCURA seja linguisticamente superior à do Excel.** A consolidação de 07/11 copiou as 232 do FRESCURA pela prioridade de origem (o notebook), não por avaliação.
- Esta auditoria **não comparou as duas versões com o JP em nenhuma das 232**, porque todas estão fora do escopo de conteúdo.
- A escolha FRESCURA continua **provisória**, e a decisão cabe a um revisor humano de japonês.

**Origem das duas versões:**
- **FRESCURA:** tradução automática (Gemma-4-31B-abliterated, notebook Kaggle), sem revisão documentada.
- **Excel:** origem e revisão não documentadas.

**Relação entre as versões:** 226 textos realmente diferentes e 6 iguais, salvo pela forma.

**Comparação só técnica** (as mesmas ferramentas aplicadas a cada versão):

| | FRESCURA (no consolidado) | Excel |
|---|---:|---:|
| Com bloqueio técnico | 0 | 130 (nome do falante + 「」 copiados do EN; o construtor duplicaria o nome) |
| Que criam caixa extra | 22 | 61 (em parte pelos `＿` copiados do EN) |

Essa tabela mostra que a FRESCURA está **mais pronta tecnicamente**, não que é mais fiel. Para usar uma versão do Excel, primeiro seria preciso tirar o nome e os 「」 e rever os `＿`.

Situação técnica da FRESCURA:
- **códigos:** 0 erros;
- **caixas:** 18 REFORMULAR?, 2 MEIO, 1 CURTA;
- **largura:** 1 linha acima de 484;
- **`＿`:** 3 casos (§3);
- **pontuação:** 2 com `…`.

Detalhe por unidade: `CONFERENCIA_232.tsv`.

## 6. As 438 integradas sinalizadas

São unidades **já integradas**, que fazem parte das 16.376. Foram separadas pelo critério conservador de 04/11 (romance com personagem menor ou entre irmãos) e **não têm relação com as 2.610**.
- **Correspondência:** as 438 existem nas cenas com PT, `pt_atual` é igual ao PT da cena em todas e nenhuma está entre as 2.610.
- **Estrutura:** 0 erros.
- **Apresentação:** 2 `＿` no meio da frase (`_CKUR_0011A` @33 e @43), 3 REFORMULAR? (`_GSEN_0004A` @49, `_GSEN_0007A` @118, `_GSEN_0022A` @52) e 1 linha de 489 unidades (`_GSEN_0024A` @329, efeito da escala).
- **Fidelidade:** 340 lidas JP×PT, com 0 divergências e 2 notas. As 98 com gatilho potencialmente sexual (胸, 水着, 抱, キス etc.) não foram avaliadas.

Qualquer correção nessas unidades altera os scripts oficiais do Disco 2, então nada foi feito. Elas ficam registradas para decisão.

## 7. Respostas diretas

1. **As 2.610 estão estruturalmente corretas?** Quase: 2.605 sim. Ficam pendentes os 4 escapes CSV (formato da célula) e o `=` sem glifo em `_GSEN_0009T` @184. Chaves, JP, metadados e códigos estão íntegros nas 2.610.
2. **Quantas foram comparadas com o japonês?** 1.488 das 2.610 (1.417 Claude 2 e 71 Codex), mais 340 das 438.
3. **Divergências linguísticas confirmadas:** 1 (`_FAYA_0014A` @32). Há também 2 dúvidas e 8 notas.
4. **Ainda precisam de revisão humana:** todas, porque a aprovação é do Mike. Dessas:
   - **1.122 dependem de revisor humano de japonês:** 677 Claude 2, 213 Codex e 232 externas, todas de conteúdo restrito;
   - **4 têm pendência registrada;**
   - **1.484 estão lidas e sem pendência**, aguardando só aprovação.
5. **Nomes duplicados ou omitidos indevidamente?** Nenhum prefixo de falante nem 「」 no PT. Os sinais de nome nas unidades lidas são legítimos; os 5 em unidades restritas não foram conferidos.
6. **「」 indevidos?** Nenhum nas 2.610. Existem em 130 versões do Excel, que não foram usadas.
7. **`＿` ausentes quando necessários?** Nenhum caso encontrado.
8. **`＿` desnecessários?** Sim: `_GSEN_0007A` @183 e `_GSEN_0021G` @40 (remover); `_GSEN_0011A` @279 (avaliar). Nas 438, `_CKUR_0011A` @33 e @43.
9. **Erros relacionados a `¶`?** Não. Há um único uso (`_GSEN_0019A` @110), e é justificado.
10. **Códigos especiais quebrados?** Não: 0 casos de ｛N：｝, ①, ♪ ou 【】 ausentes, fora de ordem ou malformados.
11. **As traduções internas de `｛N：texto｝` estão corretas?** Nas 42 lidas, sim. As 45 restritas não foram conferidas. As 87 precisam de teste visual.
12. **Falas que criam caixa extra:** 24 (22 externas e 2 Claude 2). Ver a §3.
13. **Problemas reais de largura:** nenhuma linha fora da caixa. Há 3 acima da área segura nas 2.610 e 1 nas 438, causadas pela medida da escala no `construir.py`; precisam de teste visual.
14. **A FRESCURA foi melhor que o Excel?** **Não foi verificado em nenhuma das 232.** Ela só é tecnicamente mais limpa.
15. **Quantas das 232 continuam sem comparação linguística?** As 232.
16. **Situação das 438:** íntegras e integradas. Das 340 lidas, nenhuma diverge do JP. As 98 restritas não foram avaliadas, e há 6 pontos de apresentação.
17. **Correções necessárias antes de integrar:** ver `CHECKLIST_INTEGRACAO.md`.
18. **O que pode ser integrado com segurança?** Nada está aprovado; a aprovação é do Mike.
    - **Tecnicamente aptas e revisadas sem pendência:** 1.484 unidades (1.415 Claude 2 e 69 Codex).
    - **Dependem de decisão humana:** as 1.122 restritas, as 4 com pendência e as 5 com bloqueio técnico.

## 8. Arquivos desta auditoria

Todos estão nesta pasta. A ferramenta `ferramentas/auditoria_pre_integracao_d2.py` é somente leitura e reproduz tudo a partir das fontes.

| Arquivo | Conteúdo |
|---|---|
| `OCORRENCIAS.tsv` | uma linha por ocorrência (2.610 + 438), com gravidade, evidência técnica, sugestão, confiança e estado |
| `CONFERENCIA_232.tsv` | uma linha por externa: versões presentes, relação Excel×FRESCURA, situação técnica de cada uma, códigos, quebras e caixas; "melhor versão: não determinada" |
| `COBERTURA_AUDITORIA.tsv` | uma linha por unidade das 2.610: tradução presente, forma no TSV, estrutura, apresentação, verificação linguística, revisão humana e aprovação (sempre "NÃO APROVADA") |
| `CONFERENCIA_438.tsv` | uma linha por integrada sinalizada |
| `REVISAO_SEMANTICA.tsv` | registro da leitura JP×PT (1.837 unidades), com o resultado, a nota e a sugestão de cada uma |
| `ESTATISTICAS.json` | contagens, SHA-256 do consolidado e conferência de imutabilidade |
| `CHECKLIST_INTEGRACAO.md` | o que fazer antes de importar |
