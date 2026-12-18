# Disco 2: decisões que faltam antes de uma importação oficial (10/11/2026)

**O que é:** a lista definitiva do que falta você decidir, montada só com análises e testes já concluídos (Fases 10, 11 e 12,
auditoria de 09/11, `DECISOES_EDITORIAIS_09NOV`, `DECISOES_PENDENTES_07NOV`). Nada foi reavaliado do zero.

**O que não foi feito:** nenhuma alteração em cenas, construtor, traduções, planilhas oficiais ou ISOs; nenhum teste, build,
exportação ou importação; nenhuma das 302 propostas foi aplicada; nada foi marcado como APROVADA.

| Arquivo | Conteúdo |
|---|---|
| `TABELA_DECISOES.tsv` | **56 decisões**, uma linha cada, com coluna `DECISAO_MIKE` em branco para você preencher |
| `CLASSIFICACAO_2567.tsv` | as 2.567 por evidência editorial, com a decisão pendente ligada a cada uma |
| `PENDENCIAS_TECNICAS.tsv` | as verificações técnicas que restam (P01–P08) e os arquivos de controle (P09–P11) |
| `_geradores/gerar_decisoes.py` | gerador reprodutível da tabela e da classificação (somente leitura) |

**Textos.** Todos vêm por chave de fontes completas:
* a cópia restaurada das 2.610;
* as cenas;
* as colunas `*_texto_completo` da `DIVERGENCIAS_43`;
* os textos registrados em 07/11;
* o envpsp.

O gerador recusa qualquer texto que comece com "..." sem …… no JP, a marca dos resumos de 08/11. As duas exceções
legítimas já conferidas ficam liberadas. A #25 e a #35 aparecem com o texto completo da cópia restaurada; a cena oficial
ainda tem o trecho truncado até o patch das 7.

**Conteúdo reservado.** A coluna `conteudo_reservado` marca as linhas desse tipo. Nelas, as recomendações registradas se
apoiam só em critérios objetivos, e a redação continua sendo sua.

## 1. As decisões, por efeito

A tabela traz, para cada item: redação atual, alternativa, recomendação já documentada (com a fonte), a decisão provisória
que você registrou em 09/11 (`PLANO_INTEGRACAO_SEGURA` §1), consequência de alterar e necessidade de novo teste.

### 1.1 Só confirmar: nada muda nos arquivos se você seguir a recomendação

| ID | Item | Recomendação = provisória de 09/11 |
|---|---|---|
| E01–E03, E05–E18 | 17 das 18 divergências | manter o texto integrado (já está na ISO V4) |
| E19 | #35 | V4 completa (entra pelo patch das 7) |
| L1 | "lolicon" na fala #39 e no título #43 | "Viva os lolicons!" (opção A) |
| G3 | nome do Record 54 | manter "DEFENDER" |
| K01–K04, K06–K09, K11 | 9 correções de 07/11 cuja correção **já está no texto** do consolidado | aceitar (K03 é necessária: o "=" não existe na fonte do jogo, e o "＝" foi visto desenhado na Fase 12) |
| K05 | `_FAYA_0000A` @140 | manter o texto atual (a sugestão não procede) |

### 1.2 Mudam uma cena: troca condicionada, reconstrução e novo teste

| ID | Item | Observação |
|---|---|---|
| E04 | #6 `_CKUR_0018A` @73 | a única das 18 em que a recomendação é a proposta (ordem do JP; evita leitura ambígua) |
| S00–S07, S10, S11 | 先輩 como substantivo ("senpai" → "veterano") e o apelido "Veterano do Assédio" | **ver a §1.4: a recomendação documentada e a sua decisão provisória divergem** |
| M1 | `_DSAO_0019A` @124: "maninha" → "mana" | recomendação = provisória |
| N1 (@55) | 店員: "o vendedor" → "a vendedora" | depende de você **ouvir** os 4 áudios; @55 é cena; @69/@74 são consolidado |
| K13–K15 | 3 notas do conjunto 438 (PT já na cena) | opcional/recomendado em 07/11; cada uma muda uma cena |
| M2 | vocativo da Sena para o irmão: "maninho" 8, "mano" 8, "irmãozinho" 1, "Onii-chan" 1 | **sem recomendação registrada**; até 16 cenas e 2 linhas do consolidado |

### 1.3 Mudam só o consolidado, antes de gerar o arquivo de importação

| ID | Item |
|---|---|
| S08, S09 | 先輩 em `_GSEN_0000A` @82 (apelido) e `_GSEN_0009T` @181 |
| N1 (@69, @74) | 店員, junto com @55 |
| K10, K12 | propostas opcionais de 07/11 (recomendadas) |
| G4 | 4 pares de variantes (mesmo JP, redação diferente): **só revisão humana**, conteúdo reservado |

### 1.4 Onde a sua decisão provisória e a recomendação documentada divergem: 先輩 (S00)

* **Decisão provisória de 09/11:** seguir o GLOSSARIO l.77, com 先輩 substantivo = "veterano" nas 9 unidades.
* **Recomendação documentada (§3b):** o misto C. "Senpai" fica como substantivo na fala da Sena e da Kuroneko; nas outras
  falas vira "veterano"; o apelido é sempre "Veterano do Assédio".

**A colisão é a #25** (`_GSEN_0003A` @69, S01). É a fala restaurada e **vista completa no jogo nas Fases 10 e 12**. Pela
decisão provisória ela muda ("um senpai" → "um veterano") e perde a validação visual. Pela opção C, ela fica.

| Opção | Cenas que mudam | Linhas do consolidado que mudam | Ficam como estão |
|---|---|---|---|
| A (provisória) | 7, incluindo a #25 e o título `_GSEN_0020T` @1 | 2 | — |
| C (recomendada) | 5 (narração, título e os 2 apelidos) | 1 (apelido) | #25, `_GSEN_0018A` @110, `_GSEN_0009T` @181 |

Junto com S00 decidem-se:
* **S10:** se o apelido sempre leva maiúsculas;
* **S11:** o gênero de "as kouhais" em `_DSAO_0030A` @153, que o JP não define.

### 1.5 Padronizações globais e textos de sistema (adiados em 09/11)

| ID | Item | Recomendação documentada |
|---|---|---|
| G1 | reticências (~91% das cenas do Disco 2 contra a regra) | A: normalizar pelo GLOSSARIO; fazer **depois** da importação, num passo próprio |
| G2 | travessão "——" (379 nas cenas) | junto com G1 |
| L2 | envpsp 2619 tem "a lolicon" (feminino sem base) | tirar o feminino, seguindo L1; a redação do resumo é sua |
| L3 | envpsp 6109 (título de `_LTAM_0003A`) está vazio | o mesmo texto do título #43 |

## 2. Aprovação editorial × validação técnica (`CLASSIFICACAO_2567.tsv`)

| Classe | Unidades | O que existe | Ainda precisa |
|---|---|---|---|
| I. Revisão linguística individual documentada (IA) | **17** | nota ou justificativa por unidade (OK-NOTA, DÚVIDA, DIVERGÊNCIA, ERRO CORRIGIDO); são as 14 de 07/11 e mais 3 notas | sua aprovação; 14 delas estão na tabela de decisões (K01–K12, N1) |
| II. Só veredito de IA, sem justificativa | **2.290** | "OK" (REVISAO_SEMANTICA) ou "FIEL" (REVISAO_FINAL_1122), sem nota | revisão/aprovação humana, com **critério a definir por você** |
| III. Reservada para revisão humana especializada | **260** | algumas têm comparação por IA; não conta como revisão | revisão humana especializada; ficam fora de qualquer lote até lá |
| **Com aprovação humana registrada** | **0** | — | — |

A validação técnica vale para as 2.567, mas **não é aprovação**:
* importação simulada sem erro (Fase 11);
* palavras emitidas iguais às da fonte;
* oráculo de saltos com 0 inconsistências;
* exibição de 21 unidades conferida no PPSSPP pela métrica (Fase 12).

26 das 2.567 têm decisão pendente ligada (coluna `decisao_editorial_pendente_ligada`): as 14 de 07/11, 2 de 先輩, 2 do
vocativo da Sena e os 8 dos pares de variantes. Elas precisam da decisão antes de qualquer aprovação.

As 43 já integradas (V4) também não têm aprovação humana. Para elas, a decisão pendente é a das 18 divergências e da #35.

## 3. Itens que dependem obrigatoriamente de revisão humana

* **N1:** ouvir `build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav`, porque a medição de voz é automática.
* **G4:** escolher a redação dos 4 pares de variantes (conteúdo reservado).
* **As 260 reservadas.**
* **O critério de aprovação das 2.290.**
* **P06:** leitura das 20 falas com caixa nova nas capturas da Fase 12. A verificação geométrica não substitui a leitura.
* **P04/P05:** olhar as capturas de `_FAYA_0006G` @73 e `_GSEN_0003A` @72.
* **Todas as decisões da §1:** são editoriais e só suas.

## 4. Verificações técnicas pendentes (`PENDENCIAS_TECNICAS.tsv`)

| ID | Item | Situação |
|---|---|---|
| P01 | `_GSEN_0013T` 702@145 → 156 | não alcançado (variável 12); o outro ramo foi confirmado |
| P02 | `_GSEN_0009T` 702@216 → 218 | percorrido sem erro; ramo não distinguível pelo oráculo |
| P03 | #35 `_GSEN_0027E` @15 | nunca vista no jogo (variável 15) |
| P04, P05 | capturas de `_FAYA_0006G` @73 e `_GSEN_0003A` @72 | métrica OK; falta o seu olhar |
| P06 | leitura das 20 falas com caixa nova | geometria OK; leitura não feita |
| P07 | #13 e #39 | nunca vistas no jogo (Record/variável) |
| P08 | áudio, vídeo e sincronia (incluindo os encerramentos) | teste manual seu, por regra do projeto |

Nenhuma delas é falha comprovada, e nenhuma é aprovação.

## 5. Arquivos de controle (preservar; nada aplicado)

* **P09: pré-requisito de qualquer `exportar` ou importação oficial.** Aplicar a proposta
  `FASE11_ENSAIO_IMPORTACAO/PROPOSTA_MIGRACAO/reservadas_com_motivo_PROPOSTA.tsv`, que é o `reservadas.tsv` com os 2.610
  motivos no formato que a ferramenta já lê. Sem ela, `exportar` regenera o `pendentes.tsv` com 0 linhas e os 2.610 motivos
  se perdem, como demonstrado na cópia da Fase 11.
* **P10:** as 4 falhas do `teste_auditoria_d2` vêm da linha de base de 07/11, anterior à integração. Atualizar a base só com
  autorização, depois da importação (e da decisão K03).
* **P11:** as 2 falhas do `teste_humana_disco2` saem quando as planilhas forem regeneradas, depois de P09 e da importação.

## 6. Sequência de integração futura (cada passo só com a sua autorização)

1. **Decisões.** Preencher `DECISAO_MIKE` na tabela. Os itens da §1.1 podem ser confirmados de uma vez.
2. **Migração dos motivos de reserva (P09).** Antes de qualquer `exportar` ou importação.
3. **Patch dos Records no construtor oficial.** É o patch da Fase 9, com os verificadores, o teste novo e FORMATOS §4.
4. **Patch das 7 falas.** Aplicar com `aplicar_patch7.py --oficial-autorizado` (confere os hashes).
   * **Controle:** o build oficial dos passos 3 e 4 tem de sair **idêntico à ISO da Fase 10** (SHA-256 `d7de8c53…02a4`).
   * Se sair idêntico, não precisa de teste visual novo. Esse é o único jeito de herdar as validações das Fases 10 e 12.
5. **Edições aprovadas nas cenas (§1.2):** #6, 先輩, mana, 店員 @55, notas 438, vocativo.
   * Feitas por troca condicionada: cada chave com o texto antigo esperado e o hash do arquivo antes; recusa se não bater.
   * Nunca `--sobrescrever`.
   * Depois: reconstruir e testar só as falas alteradas, mais o oráculo nas cenas com Record/réplica.
6. **Edições aprovadas no consolidado (§1.3).** Troca condicionada sobre a `COPIA_RESTAURADA_2610.tsv`, registrada linha a
   linha, gerando uma nova cópia versionada com hash.
7. **Arquivo de importação novo, por script.**
   * Texto por chave da cópia do passo 6.
   * Só as chaves com PT vazio na cena: as 43 e as 7 ficam de fora por construção.
   * APROVADA só nas linhas que você aprovar, por lote. As 260 reservadas ficam fora até a revisão humana.
   * Origem real no NT: Claude2, Codex ou externa, não "tradução humana".
   * O arquivo de 07/11 **não** é usado: ele tem as 43 em versão anterior à V4.
8. **Ensaio numa cópia antes de cada lote.**
   * Usar `humana_disco2.py importar --simular` e depois a gravação na cópia, sem `--sobrescrever` e sem `--parcial`.
   * Rodar `FASE11…/scripts/verificar_ensaio.py` e `verificar_iso_ensaio.py`.
   * Conferir o manifesto de hashes das 43 + 7 e das edições aprovadas.
   * Só então aplicar no oficial.
9. **Depois de cada lote.**
   * `verificar.py`, `auditar_caixas`, `teste_quebra`, `sincronizar_envpsp.py --disco 2` (títulos e L3).
   * Build de teste e oráculo de 702/1400/1301 (0 inconsistências) antes do PPSSPP.
   * PPSSPP por amostragem, mais todas as cenas com caixa nova dentro ou antes de janelas de Record/réplica.
   * `exportar` só depois do passo 2.
   * Atualização autorizada das linhas de base (P10, P11).
10. **Por último, em etapas próprias.**
    * Padronizações globais G1/G2 e envpsp L2.
    * Balões de réplica (91), títulos do Álbum (70), imagens (22 + selo da janela de Record).
    * As pendências P01, P03, P07 quando houver gameplay que alcance os ramos.

## 7. Integridade

A conferência de hashes (`hashes/conferencia.txt`) compara os 9.218 arquivos protegidos com o estado registrado no fim da
Fase 12. Nada fora desta pasta foi gravado.
