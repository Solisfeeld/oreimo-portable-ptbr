# Disco 2: revisão das 303, das 6 antigas e das 18 decisões (07/11/2026, 3ª sessão)

Nada foi importado, aprovado, construído ou publicado. Nenhum arquivo oficial foi alterado: os SHA-256 de
1.031 arquivos protegidos (consolidados, `pendentes.tsv`, `reservadas.tsv`, registros de revisão, cenas do
Disco 1 e do Disco 2, ferramentas e testes) são iguais antes e depois (`SHA256_PROTEGIDOS_ANTES/DEPOIS.txt`).
A ISO do Disco 1 continua com md5 `53eab2987b900657fc51d702f92518aa`. O `exportar` não foi executado.

## 1. As 303 traduções novas

**Identificação.** São 303 chaves `(cena, idx)` sem revisão JP×PT, contadas pelos registros efetivos
(`REVISAO_FINAL_1122.tsv` com `revisada_jp_pt=SIM` mais `REVISAO_SEMANTICA.tsv` do conjunto 2610).
A coluna `observacoes` não entrou na conta. O conjunto coincide exatamente com
`revisao_pendente_revisor_humano.tsv` e com `NAO_ANALISADA` da `COBERTURA_AUDITORIA.tsv`. Por origem:
224 externas, 77 Codex e 2 Claude2. Nenhuma foi revisada depois da última auditoria.

| | quantidade |
|---|---|
| identificadas | 303 |
| comparadas JP×PT pelo Claude | **0** |
| FIEL | 0 |
| CORRIGIDA | 0 |
| DUVIDA | 0 |
| REVISAO_HUMANA_NECESSARIA | **303** |

**Por que nenhuma foi revisada.** Li o JP e o PT das 303 para classificar o conteúdo. Todas pertencem a
cenas que sexualizam personagens menores de idade no cânone. As idades vêm de `personagens.tsv` e do texto:

* Kuroneko (colegial) recebe um afrodisíaco e seduz o Kyousuke (CKUR_0015A–0020T).
* Comentários sobre o corpo da Hinata (primário).
* Medidas e seios da Saori, que "acabou de entrar no ensino médio" (`_DSAO_0008A` @152).
* Insinuação de sexo com a Ayase (fundamental): cena do óleo, convite sexual.
* A "contagem regressiva dos peitos" da Sena (1º ano do colegial).
* Fantasias BL sexuais, inclusive com violência, envolvendo colegas do colegial.
* Kanako (fundamental) e "lolicon".
* O desejo da Kirino pela Tamaki (criança pequena) e pela Hinata, e a insinuação sexual com a Tamaki.

Avaliar a fidelidade desse texto ou reescrevê-lo seria produzir conteúdo sexual com menores. Esse é um
limite meu, não falta de dados ou de contexto, e não tentei contorná-lo. A tradução de cada uma foi
preservada sem alteração (`pt_recomendado = pt_anterior`), e as 303 seguem para o revisor humano de
japonês. O motivo de cada chave está na coluna `justificativa`.

**O que foi feito nas 303 (só técnico, sem avaliar conteúdo):**

* Códigos `｛N：…｝`, marcadores (`①`, `＿`, `¶`), glifos ausentes da fonte do jogo, espaços e escape CSV:
  **303/303 OK**.
* Auditoria da cópia nova (`--consolidado trabalho`, saída fora do projeto): 282 sem sinal,
  19 REFORMULAR? (caixa de continuação sem palavra órfã; o CLAUDE.md não exige mudança), 1 linha acima
  de 484 (`_GSEN_0003A` @72, causa conhecida em `construir.py`) e 1 sinal de quebra. Detalhes na coluna
  `verificacao_tecnica`.
* Observação: a `COBERTURA_AUDITORIA.tsv` oficial mostra a apresentação do texto **FINAL**. Por isso ela
  ainda acusa CURTA/MEIO em `_GSEN_0021G` @40 e `_GSEN_0011A` @279, já resolvidos na cópia TRABALHO.

## 2. As 6 traduções antigas (438, PT já nas cenas)

`_GSEN_0029E` @37/@53 (ameaça de apalpar os seios da Sena) e `_DSAO_0005A` @96/@122 e `_DSAO_0006A`
@116/@132 (insinuações sexuais com a Saori).

| | quantidade |
|---|---|
| revisadas pelo Claude | 0 |
| corretas | — |
| exigem correção | — |
| precisam de conferência humana | **6** |

O motivo é o mesmo das 303. Verificação técnica: 6/6 OK. As cenas não foram tocadas e não há proposta
de correção.

## 3. As 18 decisões (`RESULTADO_18_DECISOES.tsv`)

Todas as 18 receberam recomendação final, conferida contra o JP e o contexto da cena.

| recomendação | chaves |
|---|---|
| **NECESSÁRIA (5)** | `_GSEN_0025A` @70 ("meliante" → "de chamego"); `_FAYA_0006G` @38 (少なくとも); `_FAYA_0014A` @32 (confirmado: "Eu sou uma garota séria"); `_GSEN_0009T` @184 (`=` não existe na fonte, conferido no fontmap; `＝` existe e é o do JP); `_DSAO_0019A` @124 (cena: "maninha" para a irmã **mais velha** → "eu amo a minha mana①", ou "irmãzona") |
| **RECOMENDADA (8)** | `_BKIR_0026A` @156; `_LTAM_0002A` @383/@395 (manter "beijinho", registro infantil); `_FAYA_0028A` @69/@74 ("a vendedora", ver abaixo); `_KIFK_0022A` @98 (tirar "Pai,", que repete o vocativo de @97); cena: `_CKUR_0003A` @197, `_CKUR_0013A` @137 |
| **OPCIONAL (4)** | `_CKUR_0000A` @139 (só naturalidade; a cópia já tem a forma melhor); `_KIFK_0021A` @70 (as duas são fiéis; leve preferência pela original, porque a mudança da 1122 foi de estilo); `_KIFK_0012A` @382 (só tirar o "......" inicial); cena: `_CKUR_0000A` @330 (なんてね → "brincadeira") |
| **NÃO RECOMENDADA (1)** | `_FAYA_0000A` @140: o contexto @133/@134 confirma que quem tem pressa é a Ayase, e o "eu" fica |

Mais duas observações:

* **Sugestões rejeitadas:** 2. Uma é `_FAYA_0000A` @140. A outra é a forma interrogativa de
  `_KIFK_0012A` @382: sem ？, 〜だったでござるか é constatação, e o "Então…" atual a traduz bem.
* **Limite em `_LTAM_0002A` @383/@395:** avaliei só o registro da fala da criança, que é inocente.
  As unidades de insinuação da mesma cena estão entre as 303.

**Atendente de `_FAYA_0028A` (as 2 dúvidas).** Extraí o áudio JP do `voice.awb` da ISO JP do Disco 2,
só leitura, para o scratchpad.

* O mapeamento `msg_id` → índice da AWB foi confirmado pelos dados labiais `F_WA_0000–0003` do voicepack
  da cena.
* Falas: @54 = id 10752, @56 = 10753, @61 = 10754, @73 = 10755.
* A F0 mediana do atendente é de 288 a 410 Hz. Com o mesmo método, a Ayase dá 410–457 Hz e o Kyousuke
  203 Hz. O EN diz "she". Conclusão: **voz feminina**.
* Proposta: "a vendedora" em @69/@74 (já aplicada na cópia nova) e em @55, que está na cena (proposta
  separada em `CORRECOES_CONFIRMADAS.tsv`). As três precisam ser aplicadas juntas.
* Resta uma dúvida baixa: a medição é automática. Para confirmar de ouvido:
  `build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav`.

**Dúvidas abertas:** nenhuma sem recomendação. Pedem confirmação sua: o áudio do atendente e a escolha
entre "mana" e "irmãzona".

**Precisam da sua aprovação: todas as 18.** Em 9 decisões a proposta já é o texto da TRABALHO_07NOV
(7 correções, mais `_CKUR_0000A` @139 e o "manter" de `_FAYA_0000A` @140) e só falta seu OK. Duas
correções são novas (`_FAYA_0028A` @69/@74). Três propostas do consolidado não foram aplicadas por serem
opcionais ou estilísticas (`_KIFK_0012A` @382, `_KIFK_0021A` @70, `_KIFK_0022A` @98). Cinco exigem alterar arquivos de cena: `_DSAO_0019A`
@124, `_CKUR_0003A` @197, `_CKUR_0013A` @137, `_CKUR_0000A` @330 (opcional) e `_FAYA_0028A` @55.

## 4. Validação da cópia nova

`TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_NOVA.tsv` = TRABALHO_07NOV com exatamente **2 células
`pt-br` alteradas** (`_FAYA_0028A` @69/@74).

* 2.610 chaves distintas, na mesma ordem, com o mesmo cabeçalho e as mesmas colunas. Nenhuma outra
  célula muda.
* Auditoria (`--consolidado trabalho` apontado para a cópia nova, saída no scratchpad):
  * caixas, largura e quebra são idênticos aos da TRABALHO;
  * 0 BLOQUEANTE;
  * 2 sinais ALTA de categoria **origem** ("PT difere da devolução"), nas 2 chaves novas. Não são
    técnicos: a ferramenta só reconhece correções registradas em `CORRECOES_TRABALHO_07NOV.tsv`
    (oficial, não alterado). O registro pronto, no mesmo formato, está em
    `CORRECOES_REGISTRO_FORMATO_TRABALHO.tsv`.
* `preparar_importacao_d2.py` com a cópia nova, em pasta descartável: 2.610 linhas AGUARDANDO, 0 APROVADA.
  Depois, `humana_disco2.py validar --provisorias` deu **0 erros** e 20 avisos REFORMULAR?: 19 nas 303 e
  `_GSEN_0013T` @126.
* Testes: `teste_humana_disco2.py` **29/29**; `teste_auditoria_d2.py` **59/59** (0 falhas).
* Problemas técnicos que continuam:
  * 20 REFORMULAR? (não bloqueantes);
  * 3 linhas acima de 484 (`_FAYA_0006G` @73, `_GSEN_0003A` @52/@72); a causa está em `construir.py`,
    ferramenta compartilhada que não foi alterada;
  * 6 MEDIA nas 438.
* **PPSSPP: nenhuma cena aberta.** Conferir qualquer fala no jogo exigiria construir uma ISO (inclusive a
  de inspeção), o que esta missão proíbe. Os avisos REFORMULAR? e de largura continuam sem conferência
  visual.

## 5. Arquivos (`traducao/disco2/auditoria_pre_integracao/REVISAO_FINAL_303_07NOV/`)

| arquivo | conteúdo |
|---|---|
| `RESULTADO_REVISAO_303.tsv` | 303 linhas: colunas pedidas + `origem`, `registro_anterior`, `verificacao_tecnica` |
| `RESULTADO_REVISAO_6_ANTIGAS.tsv` | 6 linhas, mesmo formato |
| `RESULTADO_18_DECISOES.tsv` | 18 linhas com JP, contexto, PT atual, outra versão, proposta, recomendação, motivo, dúvida, áudio, onde aplicar |
| `CORRECOES_CONFIRMADAS.tsv` | 13 correções, uma vez cada: 7 já na TRABALHO, 2 novas, 4 propostas para cenas (incl. `_FAYA_0028A` @55) |
| `TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_NOVA.tsv` | cópia do consolidado com as 2 correções novas |
| `CORRECOES_REGISTRO_FORMATO_TRABALHO.tsv` | as 2 correções no formato de `CORRECOES_TRABALHO_07NOV.tsv` |
| `ESTATISTICAS_AUDITORIA_REVISAO_NOVA.json` | estatísticas da auditoria da cópia nova |
| `SHA256_PROTEGIDOS_ANTES.txt` / `_DEPOIS.txt` | 1.031 arquivos protegidos, idênticos |
| `_gerador_usado.py` | script que gerou os arquivos (só leitura das fontes; recusa sobrescrever a pasta) |

Fora da pasta: `build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav`, 4 WAV para conferência,
dentro de `build/`, que não é versionado.
