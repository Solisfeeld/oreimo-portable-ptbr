# Fase 13: revisão e decisões editoriais autônomas (relatório final)

Data: 10/11/2026.

**Quem revisou e o que não foi feito.**
* Toda a revisão e todas as decisões aqui são do **Claude (IA)**. Nenhuma é revisão humana, e nenhuma tradução foi marcada como
  APROVADA.
* Nada foi aplicado ao projeto oficial: as cenas, o consolidado, o envpsp, o construtor, o `pendentes.tsv`, as ISOs e a
  proposta de migração estão intactos (§8).

## Resumo

| Pergunta | Resposta |
|---|---|
| As 56 decisões | **55 resolvidas, 1 não**. O par de variantes reservado (G4) exige revisão humana especializada. **17 mudam arquivo e 38 confirmam o que já está.** Duas divergem da recomendação anterior por motivo novo documentado: S00 (先輩/後輩) e M2 (vocativo da Sena) |
| Revisão individual | **1.628 unidades examinadas JP × PT** (as 1.625 do escopo de leitura e K10–K12). Resultado: 1.616 sem divergência, 7 correções e 5 notas. As 2.610 passaram por **verificações objetivas automáticas** |
| Não examinadas semanticamente | **982 unidades**: 665 fora do escopo de leitura pelo conteúdo, as 260 reservadas, as 43 da V4 (só as decisões) e 14 com revisão documentada de 07/11. Todas com verificação objetiva |
| Alterações editoriais | **30 trocas em 29 unidades** (13 no consolidado e 16 em cenas já traduzidas) **e 3 no envpsp**. Nenhuma muda o número de caixas, então nenhum índice de salto, Record ou réplica muda |
| Candidata | `CANDIDATA_EDITORIAL/`: 269 cenas, o consolidado candidato, o envpsp candidato, manifesto e proposta de GLOSSARIO |
| ISO experimental | Construída em ambiente isolado e conferida contra a ISO da Fase 11: só as 19 cenas e as 2 strings do envpsp previstas mudam; oráculo de saltos, Records e réplicas com **0 inconsistências**; suíte OK |
| Teste no PPSSPP | 16 execuções, só nas cenas alteradas. **28 das 29 falas alteradas vistas completas**. A 29ª (`_KIFK_0022A` @98) depende de um Record que exige uma cadeia de ~15 cenas e não foi alcançada |
| O Disco 2 está totalmente traduzido? | **Não.** Faltam 91 balões, 70 títulos do Álbum, títulos do envpsp (32 dependem da importação), 22 imagens e o selo da janela de Record (§6). Além disso, há 982 unidades sem revisão semântica, nenhuma com aprovação humana |

## 1. As 56 decisões (`DECISOES_56_RESOLVIDAS.tsv`)

Cada linha traz a decisão, o texto escolhido completo, se muda arquivo, se pede teste, a confiança, a justificativa com
evidências e se diverge da recomendação documentada.

### Critérios que você indicou (adotados)

* **E01–E18:** mantidas as 17 versões integradas; na #6 (E04), adotada a proposta, que segue a ordem do JP e desfaz uma leitura ambígua.
* **E19 (#35):** V4 completa.
* **L1–L3 (lolicon):** a fala e o título ficam "Viva os lolicons!".
  * No **resumo 2619 do envpsp**: "despertei para a lolicon" → "despertei como um lolicon"; "Viva a lolicon!!" → "Viva os lolicons!!". Redistribuí a quebra manual `_` para o maior trecho ficar em 547 u, o mesmo de antes.
  * No **título 6109**, que estava vazio e aparecia em japonês: "Viva os lolicons!".
* **G3:** "DEFENDER" mantido.
* **G1/G2 (reticências e travessões):** adiadas para uma operação separada.

### 先輩 × veterano (S00–S11): solução mista refinada, com motivo novo

* **O que mudou em relação a 10/11.**
  * O Disco 2 usa o par **senpai/kouhai como papéis**: 13 usos de "kouhai" e nenhum de "caloura". Isso inclui a narração do Kyousuke e a série de títulos da rota Sena ("Kouhai envergonhada × senpai frouxo", "Senpai atencioso × kouhai preocupada", "O que a fujoshi sente × o senpai lerdo").
  * Trocar só parte dos usos por "veterano", como pediam as opções A e C, quebraria o par e a série.
* **Decisão.**
  * "Senpai/kouhai" ficam na rota Sena, **incluindo a #25**, que é fala da Sena, continua adequada e está validada no jogo.
  * O **apelido passa a ser sempre "Veterano do Assédio"**, em 4 unidades.
  * **S11:** "as kouhais" → "os kouhais", porque o JP não marca gênero.
* A exceção do Disco 2 está proposta em `CANDIDATA_EDITORIAL/GLOSSARIO_PROPOSTA.md`.

### Mana (M1) e vocativo da Sena (M2)

* **M1:** "eu amo a minha **mana**①".
* **M2:** o irmão da Sena é o **mais velho**.
  * **Erro de sentido corrigido:** "irmãozinho" (`_GSEN_0012A` @114).
  * **Forma unificada:** a mesma Sena alternava "maninho" (`_GSEN_0016A`/`0017T`) e "mano" (`_GSEN_0025A`) para a mesma palavra. Unifiquei o vocativo em **"mano"**, que é o registro já reconhecido dela, a forma da GLOSSARIO §1b e não carrega a leitura "mais novo", coerente com M1.
  * **Usos referenciais:** "o Onii-chan" e "o maninho" viraram **"meu irmão"**, o padrão dela em 61 usos.
  * **Não troquei tudo:** "meu irmão" e "mano" ficam; a #31 restaurada ("pro maninho") fica, para não perder a validação no jogo, e está registrada como pendência.

### 店員 (N1): feminino, com confiança média-alta

* **Evidências** (`_trabalho/analise_voz_tenin.json`):
  * dois métodos independentes de F0, autocorrelação (284–372 Hz) e cepstro (291–364 Hz), medidos em falas **calmas** (いらっしゃい, 仲がいいねぇ), acima da Kirino (248–331 Hz) e muito acima de fala calma masculina;
  * o EN, que é uma tradução humana independente, diz "she".
* **Limites registrados:**
  * os formantes não separaram as vozes nesta amostra;
  * as referências masculinas disponíveis são gritos curtos;
  * o texto JP é neutro.
* **Resultado:** "a vendedora" e "ela" (@55, @69, @74). O locutor continua "Atendente", que é neutro.
* Na @73, "Opa, com licença." virou "Opa, me desculpem.": おや、これは失礼 é um pedido de desculpas, e a forma não marca gênero.

### K01–K15 × "as 14 de 07/11"

* **As 14 de 07/11** são as 14 linhas do conjunto 2.610 em `DECISOES_PENDENTES_07NOV.tsv`.
  * Na tabela, 12 viraram **K01–K12**.
  * As 2 do 店員 (@69/@74) foram para **N1**.
* **K13–K15** são 3 das 4 notas do **conjunto 438**, cujo PT já está na cena. A 4ª, `_DSAO_0019A` @124, é **M1**.
* **Sobreposições:** só N1 e M1.

**Como ficaram:**
* **K01–K04 e K06–K09:** aceitas; a correção já estava no texto.
* **K05 e K11:** mantidas como estão.
* **K10:** pergunta, sem o "......" inicial, que não está no JP.
* **K12:** sai o "Pai," repetido; a fala anterior já tem o vocativo.
* **K13–K15:** aceitas: "brincadeira" para なんてね; o "também" passa a recair sobre "esse seu lado"; e "deixasse de gostar" no lugar de "ficasse brava".

## 2. Revisão individual automatizada (`REVISAO_INDIVIDUAL.tsv`)

* **Escopo de leitura.** O critério do projeto (RELATORIO_GERAL §4) exclui de revisão semântica pelo Claude o conteúdo sexual ou sugestivo envolvendo menores. Por isso, das 2.290 com veredito genérico:
  * **1.479** já estavam no escopo de leitura;
  * **146** com motivo de origem só de romance foram incluídas.
  * Total: **1.625**, lidas em **15 lotes rastreáveis** (`_trabalho/lotes/`).
  * As **665** restantes, cujo motivo é sexual, sugestivo, nudez, droga ou erótico, ficaram só com verificação objetiva.
* **Como cada unidade foi examinada.** Li JP × PT conferindo sentido, omissões e acréscimos, sujeito, negação, tempo, relações, naturalidade e registro do personagem. Usei o EN quando havia sinal objetivo e conferi o contexto das falas vizinhas quando o sujeito era omitido. Cada unidade traz também a evidência objetiva automática dela.
* **Resultado.**
  * **4 correções reais** na leitura:
    * pontuação de pergunta (`_FAYA_0000A` @265);
    * sentido de おや、これは失礼 (`_FAYA_0028A` @73);
    * crase (`_FAYA_0032A` @67);
    * o "Kyousuke-shi" perdido no registro da Saori (`_KIFK_0012A` @410).
  * **1 harmonização** de variante paralela (`_KIFK_0007A` @159 = @98).
  * **2 correções de decisão** (K10, K12).
  * **5 notas** sem mudança, entre elas o padrão global "hihi" × "Fufu" para ふふ (13 unidades) e "kouhai" × GLOSSARIO.
* **Verificações objetivas nas 2.610** (`_trabalho/verificacoes_2610.tsv`): códigos ｛N：｝/①/♪/【】, glifos na fonte, marca de truncamento, nomes, honoríficos, negação, pergunta, números, risada ｗ→k, termos do GLOSSARIO e variantes.
  * 286 unidades tiveram algum sinal: no escopo de leitura, todos foram conferidos; nas outras, ficam listados.
  * Das 316 variantes divergentes, 6 pares são longos: 1 harmonizado e 5 de conteúdo reservado (pendentes).

## 3. Alterações editoriais (`ALTERACOES_EDITORIAIS.tsv`)

* **O que cada linha registra:** origem, texto anterior e texto escolhido **completos**, justificativa, fontes, onde está, caixas antes e depois, maior linha, códigos e impacto.
* **Troca condicionada:** o trecho antigo tem de existir exatamente uma vez no texto atual, senão o gerador aborta. Nenhum texto com cara de resumo é aceito.
* **Caixas e índices:** todas as 30 mantêm o número de caixas, então nenhum índice de 702, 1301 ou 1400 muda.
* **Códigos ｛N：｝/①/♪:** iguais ao JP em todas.
* **Teste:** nenhuma tinha sido exibida no jogo antes desta fase; o resultado está na §5.

## 4. Candidata e verificações (`CANDIDATA_EDITORIAL/`, `evidencias/`)

* **Base:** raiz isolada da Fase 11, que é a ISO validada nas Fases 11 e 12, com as 2.567 importadas, as 43, as 7 restauradas e o construtor com o patch dos Records.
* **Diferenças em relação a essa base:** só as 19 cenas alteradas (e só a linha `PT:` das unidades) e o envpsp.
* **Raiz `build/fase13/raiz`:**
  * `verificar.py`: 0 problemas;
  * `teste_quebra`: 73.916/73.916;
  * `auditar_caixas`: os mesmos sinais da Fase 11 (38 `REFORMULAR?`, 2 ORFA).
* **ISO** `F13_candidata_editorial.iso` (SHA-256 `a25a8bba…73f7`, 1.499.793.408 bytes):
  * em relação à F11, só mudam RES.DAT, first.dat e envpsp.dat;
  * só as 19 cenas alteradas mudam, cada uma com os mesmos blocos e tipos, e só os 29 blocos de texto das unidades editadas diferem;
  * OBJ igual ao build em memória em 269/269;
  * **oráculo com 0 inconsistências**;
  * envpsp: só as strings 2619 e 6109 mudam.

## 5. Teste no PPSSPP (`TESTES_PPSSPP_F13.tsv`, `capturas/`)

* **Execuções:** 16, só nas cenas alteradas, com perfil descartável `build/ppsspp_f13`. O SAVEDATA descartável é restaurado antes de cada execução, e o SAVEDATA do projeto ficou **inalterado** nas 16.
* **ISOs de inspeção:** 16, todas idênticas à base no OBJ e todas apagadas.
* **28 de 29 falas vistas completas:**
  * **25 pela medição:** linhas, fim de linha e espaços, a mesma usada na Fase 12;
  * **3 por conferência visual** de falas fora do conteúdo reservado, porque o desvio vinha do glifo final ou do cenário atrás da caixa semitransparente.
* **Placas de nome** (`capturas/painel_placas_f13.png`): todas conferem com o OBJ.
* **K13:** a captura estável pegou o quadro no meio do desenho, com texto cortado que alterna com o texto completo sem nenhum botão; outro quadro da mesma fala mostra as 3 linhas completas.
* **Não alcançada:** `_KIFK_0022A` @98 (K12). Fica no ramo do Record 45, que só é obtido em `_KIFK_0007A` @81, num ramo condicional diferente do que o jogo novo toma. A alteração só tira o "Pai," repetido, e o layout foi conferido em memória.
* **Ramo do `_KIFK_0007A` em jogo novo:** a condicional @44 levou ao ramo 139–185, onde está a @159. A #39 (@120) continua nunca vista.

## 6. Recursos ainda sem PT (`PROXIMA_RODADA_RECURSOS.tsv`)

O Disco 2 **não** está totalmente traduzido. Ordem proposta para a próxima rodada, aproveitando as propostas de 09/11:

1. **Títulos de cena no envpsp:** 200 sincronizáveis já; os 32 restantes entram com a importação (`sincronizar_envpsp.py`).
2. **Balões de réplica:**
   * 59 propostas, mais "Lolicon" em `KIFK_0006TB`, cuja dependência foi resolvida por L1;
   * 28 dependem de falas reservadas e 4 de decisão;
   * aplicar exige adaptar `tukkomi.py` ao Disco 2, o que precisa de autorização à parte.
3. **Álbum:** 24 propostas; 41 reservados; 5 decisões; 2 títulos longos.
4. **Metadados do envpsp:** não são traduzíveis; só registrar.
5. **Imagens:** 22 itens e o selo, pelo padrão de qualidade de imagens.

## 7. Pendências reais (`PENDENCIAS_NAO_VERIFICADAS.tsv`)

* **982 unidades sem revisão semântica do Claude:**
  * 665 fora do escopo pelo conteúdo;
  * 260 reservadas;
  * 43 da V4;
  * 14 de 07/11 sem reexame além da decisão.

  Todas têm verificação objetiva. Fechá-las exige **revisão humana especializada** ou um critério de aprovação que você defina; não estão sendo devolvidas como tarefa sua.
* **Pares de variantes reservados:** 4 de G4 e mais 1 novo (`_KIFK_0022A` @48 × @108).
* **Técnicas:**
  * `_GSEN_0013T` 702@145, que depende da variável 12;
  * `_GSEN_0009T` 702@216, com ramo não distinguível;
  * #35, #13 e #39, nunca vistas no jogo;
  * `_KIFK_0022A` @98;
  * leitura humana das capturas de conteúdo reservado (20 falas com caixa nova, `_FAYA_0006G` @73, `_GSEN_0003A` @72);
  * áudio e vídeo, que são teste manual.
* **Rodada de padronizações globais:**
  * reticências (G1) e travessões (G2);
  * risada "hihi" → "Fufu" (13 unidades);
  * "pro maninho" na #31, junto com um novo teste da fala.

## 8. Integridade

* **Arquivos protegidos:** 9.218/9.218 intactos em relação a 10/11 (`hashes/conferencia.txt`). Isso inclui cenas, consolidados, envpsp, construtor, ferramentas, `pendentes.tsv`, a proposta de migração, as pastas das Fases 9 a 12, a raiz da Fase 11 e a ISO de ensaio.
* **ISOs:** V4 `30f39ef4…`; entrega do Disco 1 com md5 `53eab298…`.
* **SAVEDATA do projeto:** inalterado.
* **Gravado fora desta pasta (tudo de teste, reprodutível):**
  * `build/fase13/` (~3,7 GB, mais a ISO de 1,4 GB);
  * `testes/inspecao_f13/`;
  * `build/ppsspp_f13/`.

  48 GB livres. Proponho manter até a sua decisão.

## 9. Próximos passos (cada um só com a sua autorização)

1. **Migração dos 2.610 motivos de reserva** (`FASE11…/PROPOSTA_MIGRACAO`), antes de qualquer `exportar` ou importação.
2. **Patch dos Records** no construtor oficial, com verificadores e teste.
3. **Patch das 7 falas:** o build oficial dos passos 2 e 3 tem de reproduzir a ISO da Fase 10.
4. **Alterações editoriais nas cenas já traduzidas:** 16 unidades de `ALTERACOES_EDITORIAIS.tsv`, por troca condicionada, sem `--sobrescrever`.
5. **Arquivo de importação das 2.567:** gerado do `CONSOLIDADO_CANDIDATO_2610.tsv`, com as 13 alterações do consolidado já embutidas; só chaves vazias na cena; APROVADA só pelo critério de aprovação que você definir; origem real no NT.
6. **Ensaio numa cópia antes de cada lote:** verificadores da Fase 11 e manifesto das 43 + 7 + 29.
7. **Depois de importar:**
   * `sincronizar_envpsp.py`;
   * build;
   * oráculo;
   * PPSSPP por amostragem;
   * a ISO resultante deve coincidir com `F13_candidata_editorial.iso` se as entradas forem as mesmas;
   * atualização autorizada das linhas de base dos testes.
8. **Depois:** rodada de padronizações globais e rodada de recursos (§6).

## Entregáveis

| Arquivo | Conteúdo |
|---|---|
| `DECISOES_56_RESOLVIDAS.tsv` | as 56 decisões com justificativa |
| `REVISAO_INDIVIDUAL.tsv` | 1.628 unidades examinadas, com evidência por unidade |
| `ALTERACOES_EDITORIAIS.tsv` | as 30 trocas e as 3 do envpsp, com textos completos e impacto |
| `CANDIDATA_EDITORIAL/` | cenas, consolidado e envpsp candidatos, manifesto, proposta de GLOSSARIO, LEIA-ME |
| `PENDENCIAS_NAO_VERIFICADAS.tsv` | 982 unidades e 14 itens não fechados |
| `TESTES_PPSSPP_F13.tsv`, `capturas/` | teste no jogo das falas alteradas, quadros e placas |
| `PROXIMA_RODADA_RECURSOS.tsv` | plano dos recursos sem PT |
| `evidencias/`, `_trabalho/`, `scripts/` | verificação da ISO, alvos, execuções, trilhas, logs, lotes de leitura, análise de voz e geradores |
