# Fase 10: teste conjunto (construtor experimental + 7 falas restauradas + V4)

Data: 2026-11-09. Autorização: construir e testar **uma ISO temporária do Disco 2**, só a partir de cópias isoladas.
**Nada foi aplicado ao projeto oficial.** Nenhuma ISO definitiva foi gerada e a entrega do Disco 1 não foi tocada.

## Respostas diretas

| Pergunta | Resposta |
|---|---|
| O Record 54 funcionou? | **Sim.** Em `_GSEN_0024A`, 2ª janela (RT@185, JP@184), opção 2: 188 → **251**…259 (com a continuação 255), 267, 268 → **288**. Igual à JP original com a numeração ajustada: 187 → 250…257, 265, 266 → 286. Também igual ao teste da Fase 8. A 1ª opção (Record 53) continua funcionando: 188 → 190…249 → 288. |
| Quantas das 7 falas foram vistas completas? | **6 de 7** (#25, #29, #31, #32, #33 e #34), todas no ramo certo, com texto inteiro, continuidade, locutor e vizinhas conferidos. **#35 não foi conferida**: o ramo depende da variável 15, que nenhuma das rotas testadas produziu. |
| Problemas de renderização | **Nenhum nas 7 falas.** Todas as linhas ficam dentro da caixa (≤ 480 u), acentos corretos, sem marcadores soltos, e a 2ª caixa aparece nas 3 falas de duas caixas. **Fora do patch, já existentes na V4:** unidades vizinhas sem PT aparecem em japonês. Exemplos: `0025A`@157, cuja linha JP passa da largura da caixa; `0013T`@127/128/130; e boa parte da `0003A`. |
| Alterações inesperadas | **Nenhuma.** O build mudou exatamente o previsto: 7 textos, 3 caixas de continuação recriadas, 6 remapeamentos consequentes e 1 campo de Record (`DIFERENCAS_BUILD.tsv`, 17 linhas). |
| Falhas relevantes de teste | **Nenhuma ligada à combinação.** As 5 falhas da suíte (2 em `teste_humana_disco2`, 3 em `teste_auditoria_d2`) são preexistentes e foram comprovadas: saída idêntica à do código e das cenas oficiais; a causa são planilhas de controle não regeneradas depois da integração da V4 (as 43 entradas). |
| A combinação está pronta para aplicação futura? | **Sim, tecnicamente.** Com uma ressalva: a #35 não foi vista no jogo. Ela não bloqueia a aplicação, porque o layout foi conferido em memória (3 linhas, maior 480 u) e o texto repete as duas primeiras linhas da #34, que foi vista. A aplicação depende da sua autorização (§6). |

## 1. Montagem e verificação antes do build

* **Hashes oficiais conferidos antes de começar:** 4.646 arquivos (`hashes/antes.sha256`), ISO V4 30f39ef4…85d5 e entrega
  do Disco 1 com md5 53eab298….
* **Raiz isolada:** `build/fase10/raiz/` com cópias físicas. O patch do construtor foi aplicado **só na cópia**
  (`oreimo_script.py` = `FASE9…/patch/oreimo_script_exp.py`). O patch das 7 falas foi aplicado **só às cópias das 6 cenas**,
  pelo script da outra sessão com `--destino`.
* **Base:** a V4 efetivamente testada. Sem as 302 propostas linguísticas, sem a proposta editorial posterior e sem
  nenhuma outra correção.
* **Controle:** antes dos patches, a raiz isolada reproduziu a ISO V4 byte a byte.

A verificação antes do build (`scripts/verificar_pre_build.py`, saída em `evidencias/verificacao_pre_build.txt`) deu **OK**:

| Pedido | Resultado |
|---|---|
| Exatamente 7 unidades PT restauradas | 18.986 unidades comparadas: **7 alteradas, só no campo PT**, e são as 7 do patch |
| Nenhuma mudança nas outras 2.603 consolidadas | consolidado de 2.610 chaves: 7 alteradas e **2.603 idênticas** |
| Remapeamento correto dos Records | oráculo de 702, 1400 e todas as opções do 1301: V4 com 1 inconsistência (a do 0024A), combinação com **0** |
| Blocos especiais, variáveis, condições e comandos | **36.241 blocos especiais idênticos à JP**; sequência JP preservada; os únicos blocos extras são caixas de continuação |
| Continuidade das caixas | as 7 falas têm o layout do construtor (§3) |
| Índices e saltos das 6 cenas com as 3 caixas recriadas | todos conferidos contra a JP. Não presumi que a lista de bytes fosse a da Fase 9: as 3 caixas recriadas geram 6 remapeamentos novos (`0003A` 702@65 e 702@92; `0013T` 1400@115 +18, 702@131, 702@144 e 702@145), além do campo do Record |
| Nenhuma alteração não documentada | as 17 diferenças V4 → combinação estão todas em `DIFERENCAS_BUILD.tsv`, com a causa de cada uma |

## 2. ISO de teste e conferência depois do build

`build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso`, com SHA-256
`d7de8c5346bee27bb15e82732b5665bfe523e736511ee6a35a5d8d6ff22902a4` e 1.499.793.408 bytes. As entradas exatas estão em
`evidencias/entradas_build.tsv`, e a conferência depois do build (`evidencias/verificacao_pos_build.txt`) deu OK:

* só RES.DAT e first.dat mudam em relação à V4;
* só as 7 cenas previstas mudam;
* OBJ = build em memória em 269/269;
* oráculo com 0 inconsistências.

Detalhes em `INTEGRIDADE_ARQUIVOS.md`.

## 3. Testes no PPSSPP

As condições estão em `INTEGRIDADE_ARQUIVOS.md` §4: perfil e SAVEDATA exclusivos e descartáveis, uma execução por vez e
conferência depois de cada uma.

* **Execuções:** 11, com saída em `testes/inspecao_v4_f10/execucoes/`.
* **ISOs de inspeção:** cada uma tem a pasta inteira de uma cena **da ISO conjunta**, com o OBJ conferido como idêntico.
* **Cadeias reais de cenas:** o jogo troca de cena sozinho (703).

### Grupo A: Records (`RESULTADOS_RECORDS.tsv`, 14 casos, todos OK)

| Caso | Observado no jogo | Conclusão |
|---|---|---|
| `0024A` 2ª janela, Record 54 (opção 2) | 186 187 188 → 251 … 259 267 268 → 288 | **ramo completo e retorno correto, como na JP** (`evidencias/comparacao_trilhas_0024A.json`) |
| `0024A` 2ª janela, Record 53 (opção 1) | 188 → 190 … 249 → 288 | primeira opção intacta |
| `0024A` 1ª janela, Records 54 e 53 | 95 → 147 e 95 → 97 | OK |
| `0024A` 3ª janela, Record 55 | 304 → 306 … 367 → troca para `_GSEN_0025A` | OK |
| `0024A` 3ª janela, sem Record | 304 → 377 … 390 → troca para `_GSEN_0027E` | OK |
| `0025A` janela 57, Record 54 | 58 59 60 → 96 (ramo da #33) | OK |
| `0003A` janela 62, Record 47 (obtido em `0000A`@86) | 63 64 → 66 … 71 (ramo da #25) | OK; em jogo novo, sem o Record, a janela não aparece e o caminho é 63 64 → 93, como na JP |
| `0013T` 1400@115 | com réplica: 117 → 120 … 130 → 142; sem réplica: 117 → 134 … 142 | os 2 destinos remapeados funcionam |

Capturas: `capturas/folha_A_record54_0024A.png` e `capturas/folha_A_record53_0024A_esquerda.png`.

### Grupo B: as 7 falas (`RESULTADOS_7_FALAS.tsv`)

| # | Cena@idx | Como foi alcançada | Caixas | Resultado |
|---|---|---|---|---|
| 25 | `0003A`@69 | **cadeia real** `0000A → 0001T → 0002A → 0003A` + Record 47 | 2 (3+3) | **CONFERIDA**: "Ah, para com isso! … né?!" / "Por que não ensina … passivo!!" |
| 29 | `0013T`@124 | réplica □ no 1400@115 | 2 (3+3) | **CONFERIDA** (inspeção invalidada antes, agora refeita): "Tipo, um cara hétero … menino que," / "por ser bonito, … de mulher..." e retorno ao 142 |
| 31 | `0022A`@28 | caminho padrão | 2 (1+3) | **CONFERIDA** (refeita): "Não, espera, … acabar chorando!" / "Mas aí eu contaria … também é tentadora!" |
| 32 | `0023A`@77 | caminho padrão, sem Record 52 | 1 (3) | **CONFERIDA** (refeita): "Nossa... se você ficar … alvoroçadas, sabia...?" |
| 33 | `0025A`@156 | **cadeia real** `0024A → 0025A` com Records 55 e 54 | 1 (3) | **CONFERIDA**: "Essa é a minha fala! … peitos da Sena-chan!" |
| 34 | `0027E`@13 | **rota real**, duas vezes (com e sem os Records 54/55) | 1 (3) | **CONFERIDA** (refeita na rota real): "No fim das contas, … esse último ponto da contagem." |
| 35 | `0027E`@15 | não alcançada | — | **NÃO CONFERIDA**. O condicional @11 (variável 15 comparada com 4) levou a @13 em todas as rotas. Não foi identificado nos scripts nenhum bloco que grave a variável, então alcançar a #35 exige gameplay real da rota Sena com outro estado. Evidência: `evidencias/var15_0027E.txt` |

Em todas as 6 falas conferidas:

* o texto completo aparece, sem o "..." inicial da versão truncada;
* o locutor está correto (Sena, Akagi ou narração);
* as falas vizinhas e a fala seguinte aparecem, e a cena continua normalmente;
* não há linha fora da caixa.

Capturas 1:1 em `capturas/<grupo>/` e folhas de contato em `capturas/folha_*.png`.

Observações para a revisão editorial (comportamento normal do construtor, não defeitos):

* **#29:** a 1ª caixa termina numa vírgula, no meio da frase ("…um menino que,").
* **#31:** a 1ª caixa tem uma linha só, porque a divisão cai no fim da frase "…acabar chorando!".
* **#25:** a 2ª caixa quebra após "truques" para não deixar "para o" no fim da linha.

## 4. Problemas encontrados

1. **Nenhum problema na combinação.**
2. **Já existentes na V4, fora do escopo:**
   * Unidades sem PT aparecem em japonês nos ramos testados. No total são 2.567 unidades sem PT no Disco 2, iguais na V4
     e na combinação.
   * A `0025A`@157 em japonês ultrapassa a largura da caixa.
   * O nome do Record 54 continua em inglês ("DEFENDER"), enquanto o 53 está em PT ("LUTAR"). Já foi registrado na Fase 8.
3. **Erro meu de roteiro, corrigido:** a 1ª execução da cadeia (C1) usou índices JP (184/299) em vez dos RT (185/301) nas
   janelas 2 e 3, e por isso não deu os Records. Ela ficou registrada como teste do caminho padrão (`RESULTADOS_RECORDS`
   R6) e foi repetida corretamente (C2).

## 5. Integridade e testes

Detalhes em `INTEGRIDADE_ARQUIVOS.md`.

* 4.646/4.646 arquivos protegidos intactos.
* ISO V4 e entrega do Disco 1 inalteradas.
* SAVEDATA do projeto inalterado nas 11 execuções.
* Todas as ISOs temporárias de inspeção foram apagadas.

| Teste | Resultado | Situação |
|---|---|---|
| `verificar_pre_build` | OK | passou |
| `verificar_pos_build` | OK | passou |
| `teste_quebra` | 73.916/73.916 | passou |
| `teste_roundtrip_disco1` | 35/35 | passou |
| `teste_humana_disco2` | 27/29 | falha preexistente comprovada |
| `teste_auditoria_d2` | 3 falhas | falha preexistente comprovada |

## 6. Se a aplicação for autorizada (não feito)

1. Aplicar o patch do construtor como em `FASE9…/RELATORIO_FINAL_FASE9.md` §4: diff, verificadores, teste novo na suíte e
   FORMATOS §4.
2. Aplicar o patch das 7 falas às cenas oficiais com o script da outra sessão (`aplicar_patch7.py`), que confere os
   hashes.
3. Gerar a nova ISO de teste do Disco 2 pelo pipeline oficial e conferir que ela é idêntica à desta fase (SHA-256
   d7de8c53…02a4), já que as entradas seriam as mesmas.
4. Pendências que não bloqueiam:
   * #35 no jogo, quando houver um save da rota Sena com outro estado da contagem;
   * os 4 campos de Record do Disco 1 (Fase 9), só se a entrega for reconstruída;
   * regenerar as planilhas de controle (`pendentes.tsv`, `revisao_humana/`, base da auditoria) depois da integração da
     V4, para eliminar as 5 falhas preexistentes. É uma decisão sua; não foi feito.

## 7. O que ficou no disco (nada apagado antes dos relatórios)

* **`build/fase10/`**, 5,1 GB no total: a raiz isolada (com a cópia da ISO JP e as cópias de ferramentas e traducao),
  a ISO conjunta (1,4 GB, dentro da raiz isolada) e os logs.
  * Há 59 GB livres.
  * Proponho mantê-los até a sua decisão: a ISO conjunta é a que pode ser aberta para conferência manual.
  * Depois, tudo pode ser apagado, porque é reprodutível pelas entradas registradas.
* **Evidências do PPSSPP** em `testes/inspecao_v4_f10/execucoes/`: capturas, trilhas e o SAVEDATA descartável
  (`build/ppsspp_f10`). Devem ser mantidas.

## Entregáveis

| Pedido | Arquivo |
|---|---|
| Relatório final | este arquivo |
| Resultados dos Records | `RESULTADOS_RECORDS.tsv` |
| Resultados das 7 falas | `RESULTADOS_7_FALAS.tsv` |
| Diferenças do build | `DIFERENCAS_BUILD.tsv` |
| Integridade | `INTEGRIDADE_ARQUIVOS.md`, `hashes/` |
| Capturas e evidências | `capturas/`, `evidencias/` (entradas, verificações, trilhas, var15, falhas preexistentes), `resultados_suite/` |
| Scripts (reprodutíveis, somente leitura) | `scripts/verificar_pre_build.py`, `verificar_pos_build.py`, `registrar_entradas.py`, `comparar_trilhas_0024A.py`, `gerar_resultados.py`, `coletar_capturas.py` |
