# Disco 2: recuperação dos truncamentos e integridade editorial (09/11/2026)

**Nada foi aplicado.** Cenas, consolidados, V3, V4, PROPOSTA_FINAL_43, `pendentes.tsv`, ferramentas, ISOs, SAVEDATA e
entrega estão intactos (§8). Não houve build, teste no PPSSPP nem importação. A ISO V4 foi lida só para extrair o
RES.DAT para o scratchpad. Aguardo sua autorização.

## 1. Diagnóstico em uma frase

Em 08/11 às 14:00, a `TABELA_APROVACAO_43.tsv` mostrou, para 7 chaves, só o trecho alterado da fala, com "...".
Os arquivos seguintes (proposta final, parecer independente, reavaliação crítica) copiaram esse trecho como se
fosse a fala inteira, e a integração das 19:25 o gravou nas cenas oficiais. Daí ele passou para a ISO V4.
As versões consolidadas das 2.610 nunca foram afetadas.

## 2. As truncadas: 7 chaves (não 8)

`TRUNCAMENTOS_CONFIRMADOS.tsv`

| n | chave | o que a ISO mostra | o que se perdeu | caixas (ISO → completo) | teste visual |
|---|---|---|---|---|---|
| 25 | `_GSEN_0003A` @69 | "...Como um senpai especialista em ser o passivo!!" | começo (2 frases e a pergunta) | 1 → 2 | não testado |
| 29 | `_GSEN_0013T` @124 | "...acaba tendo o corpo todo tocado…" | começo (1ª metade) | 1 → 2 | **aprovado → INVALIDADO** |
| 31 | `_GSEN_0022A` @28 | "...Mas aí eu contaria pro maninho…!..." | começo **e** fim | 1 → 2 | **aprovado → INVALIDADO** |
| 32 | `_GSEN_0023A` @77 | "...as fujoshis ao redor…" | começo da frase | 1 → 1 | **aprovado → INVALIDADO** |
| 33 | `_GSEN_0025A` @156 | "...apareceu um monte de fotos…" | começo | 1 → 1 | não testado |
| 34 | `_GSEN_0027E` @13 | "...não consegui avançar esse último ponto da contagem." | 1ª frase | 1 → 1 | **aprovado → INVALIDADO** |
| 35 | `_GSEN_0027E` @15 | "...não consegui avançar a contagem." | 1ª frase | 1 → 1 | não testado |

* **Quantidade.** São 7 chaves. O "8" do relatório de hoje cedo foi erro de contagem meu (`ERRATA_…md`). Varri
  todos os TSVs das 43 e as 11 versões das 2.610 em busca de PT que comece com "..." sem reticências no JP. Fora
  essas 7, só apareceram `_FAYA_0009T` @127 (「っ！」 → "...!") e `_KIFK_0012A` @382 (decisão opcional antiga). Os
  dois são idênticos em todas as versões e têm a fala inteira. São reticências legítimas, não truncamento.
* **Prova.** Em cada uma, o texto truncado é trecho literal do texto completo da V4. A V4 completa coincide com a
  `CANDIDATA_PROPOSTA_FINAL` (15:34), com `DIFERENCAS_V4_VS_TRABALHO` e, em 6 das 7, com a `TABELA_37_DIFERENCAS`.
  Nenhum texto foi inventado.
* **Recuperação.** Para #25, 29 e 31–34, a proposta e a reavaliação queriam a mesma V4, então o texto recuperado é
  a V4 completa. O **#35** também é divergente: a proposta decide MANTER_ANTERIOR ("…nem mais um número."), e a
  reavaliação e a integração ficaram com a V4. A cópia devolve o texto **integrado** completo (V4) e deixa a
  escolha pendente. Isso corrige a proposta de restauração da auditoria de hoje cedo, que já aplicava o anterior.
* **Caixas de continuação.** #25, #29 e #31 precisam de 2 caixas. A ISO só tem 1: o truncamento apagou a
  continuação. Restauradas, as 7 cabem no limite de 480u (três ficam em exatamente 480u).
* **Testes.** As 4 aprovações visuais (#29, 31, 32, 34) confirmaram o texto truncado, então ficam
  **invalidadas**. As 7 precisam de teste depois da restauração.

## 3. Integridade das 2.610 e da ISO

* **11 versões** (2610 → RECUPERADAS → FINAL → REVISAO_FINAL → TRABALHO_07NOV → REVISAO_NOVA / CLAUDE46 → V2 → V3
  → V4 → CANDIDATA):
  * todas têm 2.610 chaves, a mesma ordem, o mesmo cabeçalho e os campos não-PT idênticos;
  * as **605 diferenças** de PT entre versões consecutivas estão **todas documentadas** (`OCORRENCIAS_VERSOES_2610.tsv`).
    São 456 preenchimentos de célula vazia (224 Codex recuperadas + 232 externas) e as revisões registradas
    (8 + 3 + 2 + 42 + 38 + 1 + 6 + 43 + 6);
  * a partir da FINAL:
    * nenhum PT vazio;
    * nenhum truncamento;
    * nenhum código ｛N：｝ ausente ou desbalanceado em relação ao JP;
    * nenhum marcador ①–⑳ divergente.
  * As únicas mudanças de marcador são as duas remoções de ＿ documentadas (`_GSEN_0011A` @279, `_GSEN_0021G` @40).
    O único caractere japonês em PT é o emoticon do original em `_KIFK_0026A` @135.
* **ISO V4 × cenas.** Para cada uma das 269 cenas, reconstruí o OBJ em memória com o construtor e conferi que é
  byte a byte o da ISO (mesmo método da Fase 7). Comparei então as **18.986 unidades**:
  * 16.419 em PT iguais às cenas;
  * 2.567 em JP iguais ao original;
  * 41 diferem só porque o construtor reabre o código de escala ｛N：…｝ em cada linha (o texto é o mesmo);
  * 24 usam caixa de continuação (`ISO_V4_x_CENAS_EXCECOES.tsv`).

  Conclusão: **os únicos textos incompletos no jogo são os 7.**

## 4. As 43: seis versões lado a lado

`DIVERGENCIAS_43.tsv` traz, para cada chave: anterior, V4 original, proposta (registrada e completa), reavaliação
(registrada e completa), cena oficial, RES.DAT da ISO, validade do teste e versão íntegra recomendada.

| categoria | chaves | versão íntegra recomendada |
|---|---|---|
| IGUAL: proposta = texto integrado | 18 | o próprio texto |
| TRUNCADA: proposta = reavaliação | 6 (#25, 29, 31–34) | V4 completa |
| TRUNCADA E DIVERGENTE | 1 (#35) | decisão pendente: anterior (proposta) × V4 (integrada) |
| DIVERGENTE | 18 (#2, 4, 5, 6, 7, 9, 10, 12, 13, 18, 20, 22, 24, 27, 28, 38, 39, 43) | **decisão editorial pendente**; as duas opções estão completas, com as fundamentações da proposta e da reavaliação |

* As 18 divergências **não foram revertidas**. Nenhuma das duas versões de cada uma é escolha minha.
* As 3 terceiras versões da proposta (#5, 10, 22) nunca estiveram em cena nem foram testadas. No #6, a reavaliação
  devolveu a ordem do texto anterior.
* **Lolicon (#39, #43):** a decisão é sua. Nenhum documento registra preferência por "os lolicons" ou
  "o lolicon". A afirmação da reavaliação de que existe essa preferência não tem fonte.
* **Testes visuais da Fase 7:** não são aprovação linguística.
  * 33 valem só como verificação técnica (o texto integrado aparece e cabe);
  * 4 estão invalidadas;
  * 6 nunca foram testadas;
  * se a decisão nas divergentes for pela proposta, essas chaves precisam de novo teste.

## 5. Cópia restaurada

`COPIA_RESTAURADA_2610.tsv` tem SHA-256 `e993ec59…`. Conferência completa em `COPIA_RESTAURADA_2610_VERIFICACAO.json`.

* **Base.** É a TRABALHO_07NOV com as 43 chaves no estado integrado nas cenas (o que está na ISO testada, integração
  autorizada em 08/11). Só as 7 truncadas foram trocadas pelo texto completo. Não entrou nenhuma correção opcional,
  de estilo ou pendente: nada das 302 propostas, nem pontuação, nem as decisões D01–D12.
* **Verificações:**
  * 2.610 chaves, ordem e cabeçalho iguais aos da TRABALHO;
  * campos não-PT idênticos;
  * 2.568 linhas byte a byte iguais;
  * 42 linhas com PT diferente, todas dentro das 43 (o #6 integrado é igual ao anterior);
  * nenhuma alteração fora das 43;
  * 0 PT vazio, 0 código ou marcador divergente do JP.
* **Cuidado.** Nas 18 divergentes, a cópia traz o texto integrado como estado atual, não como escolha
  (`COPIA_RESTAURADA_2610_ALTERACOES.tsv`). Para aplicar a restauração ao jogo, bastam as 7 linhas
  correspondentes das cenas.

## 6. As 303 + 6: o que cada tipo de conferência cobre

`COBERTURA_REVISAO_JP_PT.tsv` (309 linhas) e `COBERTURA_438_RECONCILIACAO.tsv` (438 linhas).

| tipo | 303 novas | 6 antigas |
|---|---|---|
| revisão automatizada (scripts: códigos, marcadores, glifos, truncamento) | 303 | 6 |
| revisão linguística documentada por IA, com evidência individual | **289**: 43 com 4 passagens, 43 com 2, 203 com 1 | 6 (Claude 4.6) |
| idem, declarada sem evidência individual | 14 (tratar como não feita) | 0 |
| verificação técnica no jogo | 43 na ISO; visual válido 33, invalidado 4, não testado 6. As outras 260 não estão no jogo | sem teste específico |
| **aprovação humana** | **0** | **0** |

* Os números de hoje cedo se confirmam chave a chave. Das 289, 272 citam termo do JP da unidade, 10 são remissões
  conferidas e 7 descrevem a escolha.
* **Não fiz análise de sentido das 303.** Pelo critério de conteúdo do projeto, elas ficam para revisão humana
  especializada. As 14 N0 são a prioridade.
* **438 antigas (correção do relatório anterior):** 432 têm veredito de IA na `REVISAO_SEMANTICA`, mas só 5 com
  justificativa individual (427 são apenas "OK"). As 6 foram conferidas pelo Claude 4.6. Nenhuma tem aprovação humana.

## 7. Inventário de textos sem PT: preservado, nada aplicado

Continua em `AUDITORIA_LINGUISTICA_09NOV/`, sem alteração. As 302 propostas não foram aplicadas.

| item | quantos | situação |
|---|---:|---|
| balões de réplica | 91 | 59 com proposta; 32 dependem de decisão humana (28 reservados + 4) |
| títulos do álbum | 70 | 24 com proposta; 46 dependem de decisão humana (41 reservados + 5) |
| títulos do envpsp | 232 | 200 sincronizáveis; 32 dependem das 2.610 |
| imagens com texto | 22 + selo do Record | revisão visual suspensa |

As 7 restaurações das propostas agora estão confirmadas aqui, com o #35 corrigido (errata 3). O resto
(12 pontuações, balões, álbum, títulos) fica para uma etapa posterior.

## 8. Coordenação e integridade

* A outra sessão criou `FASE9_PATCH_RECORD_EXPERIMENTAL/` durante este trabalho. Não li nem alterei nada lá, e a
  pasta ficou fora da minha conferência de hashes.
* **Fontes.**
  * Nenhuma das 495 que li mudou durante o trabalho: cenas, consolidados, sistema, ferramentas e TSV/MD/JSON de
    `auditoria_pre_integracao`, fora as pastas das Fases 8/9 e a minha. Hashes antes e depois em `SHA256_*.txt`.
  * A ISO V4 tem o mesmo SHA-256 da Fase 6 (`30f39ef4…`).
  * A entrega do Disco 1 continua com md5 `53eab298…`.
* **Arquivos novos.** Esta pasta. O RES.DAT extraído e os scripts estão no scratchpad e em `_geradores/`. O
  `mapa_exato.py` é cópia do da Fase 7, sem alteração.

## 9. O que preciso que você decida

1. **Autorizar a restauração das 7 falas nas cenas oficiais** (texto de `TRUNCAMENTOS_CONFIRMADOS.tsv`) e,
   depois, o novo teste dessas chaves.
2. **#35:** texto anterior (proposta) ou V4 (integrado)?
3. **As 18 divergentes:** proposta ou texto integrado, chave a chave (`DIVERGENCIAS_43.tsv`).
4. **Lolicon (#39, #43):** "os lolicons", "o lolicon" ou outra forma. Isso vale também para o envpsp 2619/6109.
