# Fase 9: resultados dos testes de regressão R0–R7 (patch experimental do 1301)

Data: 2026-11-09. Os testes comparam o construtor **oficial** (`ferramentas/oreimo_script.py`, sem alteração) com a
**cópia experimental** (`patch/oreimo_script_exp.py`). Tudo roda em memória; nenhum arquivo do projeto foi alterado (§R8).

**Fontes usadas nos testes:**
* `build/extraido/disco{1,2}_{jp,en}`, iguais às ISOs originais (conferido na Fase 8 e pelos hashes).
* As cenas oficiais `traducao/disco{1,2}/cenas`, só lidas. Elas só entram depois de o construtor oficial reproduzir **byte a
  byte** o OBJ das ISOs de referência da Fase 8: Disco 1 = entrega; Disco 2 = V4. Isso garante que são as mesmas entradas
  da Fase 8.
* Nada da sessão "Pendências Oreimo Disco 2" foi usado (`AUDITORIA_LINGUISTICA_09NOV/`, `RECUPERACAO_INTEGRIDADE_09NOV/`).

**Oráculo:** a saída esperada é montada byte a byte a partir do OBJ japonês por fórmulas declarativas, sem usar o código
experimental:
* destino = posição nova do bloco;
* contagem = c + continuações das c primeiras falas depois do 1301 (0 continua 0);
* demais bytes inalterados.

Como reproduzir: `python3 testes/teste_records_1301_exp.py` (R0–R5 e R7) e `testes/rodar_suite_existente.sh` (R6).
Saídas: `resultados/saida_R0_R5_R7.txt`, `resultados/resultados_R0_R5_R7.json`, `resultados/suite/`.

## Resumo

| Teste | Oficial | Experimental |
|---|---|---|
| R0 reconstrução sem PT idêntica à JP | Disco 1: 300/300 · Disco 2: 269/269 | **300/300 · 269/269** |
| R1 formato do 1301 | 0 problemas | 0 problemas (mesmo teste; independe do construtor) |
| R2 inserções sintéticas (1.169 casos), byte a byte | 226/1169 | **1169/1169** |
| R2 reversão (remover as inserções devolve a JP) | 1169/1169 | **1169/1169** |
| R3 gabarito EN, Disco 1 (1301) | 11/14 | **14/14** |
| R4 conferência de todos os 1301/702/1400 emitidos | 5 inconsistências (as já conhecidas) | **0** |
| R5 alcance da mudança × emitido hoje | — | **exatamente os 5 campos previstos**; nenhum a mais |
| R6 suíte existente | ver §R6 | **resultado idêntico ao oficial em todos os testes** |
| R7 aceitação no jogo | — | Disco 2: OBJ **idêntico** ao testado no PPSSPP na Fase 8 · Disco 1: pendente (§R7) |

## R0: reconstrução sem PT

Cada cena dos dois discos passou por dois caminhos:
1. `build_obj(parse_obj(JP))`;
2. `construir.build_scene` com o PT removido em memória e sem EN (`SEM_INGLES`).

Os dois caminhos deram 300/300 (Disco 1) e 269/269 (Disco 2) cenas idênticas à JP, com o oficial e com o experimental.

## R1: formato

| | Disco 1 | Disco 2 |
|---|---|---|
| 1301 com 1 opção (32 bytes) | 98 | 38 |
| 1301 com 2 opções (48 bytes) | 28 | 23 |
| Opções com contagem > 0 / contagem 0 | 147 / 7 | 81 / 3 |
| Problemas | 0 | 0 |

O que foi conferido em cada 1301:
* `n ≥ 1`;
* campos dentro do bloco (`10 + 12n ≤ tamanho`);
* preenchimento depois do último campo todo zero;
* destinos dentro da cena;
* bytes no OBJ iguais aos do bloco lido.

Posição real dos campos: opção k em +10+12k (Record), +14+12k (destino) e +18+12k (contagem), cada um u32 *little-endian*
**sem alinhamento a 4 bytes** (+14 e +26, por exemplo). Por isso o R5 compara os 4 bytes de cada campo, não um byte isolado.

## R2: inserções sintéticas (todos os 1301 da JP, dos dois discos)

Para cada 1301 foram montados os cenários abaixo. A verificação de cada caso é dupla: a saída inteira é comparada ao oráculo
byte a byte, e a remoção das caixas inseridas tem de devolver a JP byte a byte.

| Cenário | Onde entra a caixa de continuação | Oficial | Experimental |
|---|---|---|---|
| antes_da_janela | depois da última fala antes do 1301 | 115/180 | **180/180** |
| dentro_inicio | depois da 1ª fala da janela | 0/187 | **187/187** |
| dentro_fim | depois da última fala da maior janela | 0/187 | **187/187** |
| logo_apos_janela | depois da 1ª fala fora da maior janela | 65/186 | **186/186** |
| no_ramo | depois da 1ª fala de cada destino | 43/237 | **237/237** |
| sobreposicao | dentro da parte comum de duas janelas sobrepostas | 0/5 | **5/5** |
| combinado | todas as anteriores ao mesmo tempo | 3/187 | **187/187** |

| Recorte | Oficial | Experimental |
|---|---|---|
| 1301 com 1 opção | 188/809 | **809/809** |
| 1301 com 2 opções | 38/360 | **360/360** |
| Com opção de contagem 0 (a contagem continua 0) | 10/75 | **75/75** |
| Record repetido no mesmo 1301 (`BKIR_0107A`@217, `BKIR_0125A`@203, `_AKYO_0000A`@920/930/940) | 4/14 | **14/14** |
| Janelas sobrepostas (`BKIR_0120A`@42/47, `DSAO_0037A`@21/26, `DSAO_0087A`@105/112 e @295/301, `AASTARTPOINT`@837/840) | 4/40 | **40/40** |
| Regra da soma nas sobreposições (contagem do 1º = falas até o 2º + contagem do 2º) | — | **5/5** |
| Reversão | 1169/1169 | **1169/1169** |

Também preservados, por construção e confirmados pelo oráculo: destinos especiais, Record 0xFFFFFFFF, ramos que voltam a
pontos diferentes do caminho padrão, e a cena de depuração `AASTARTPOINT`.

## R3: gabarito inglês (Disco 1)

Comparação feita nas 36 cenas em que o patch EN só inseriu continuações. As 9 que o EN reestruturou ficaram fora. As
inserções do EN são aplicadas à JP, o OBJ é construído e os blocos 702/1301/1400 são comparados com os do EN.

| | 702 | 1301 | 1400 |
|---|---|---|---|
| Oficial | 91/91 | 11/14 | 17/19 |
| Experimental | 91/91 | **14/14** | 17/19 |

* 1301: o experimental bate com o EN em todos. Os 3 que o oficial erra são `BKIR_0107A`@217 opção 2 (destino) e
  `CKUR_0050A`@56 e `EMAN_0015A`@161 (contagem).
* 1400: a diferença é **igual nos dois construtores**, e o patch não toca o 1400. Em `BKIR_0103T`@182 (JP 148; nós 148;
  EN 150) e `CKUR_0175T`@375 (JP 350; nós 351; EN 352), o EN desloca mais que o número de caixas inseridas antes do
  destino. É inconsistência do próprio EN, já vista na Fase 7, e fica fora do escopo dos Records.

## R4: conferência de todos os blocos emitidos

* **Cenas que entram:** só as que o construtor oficial reproduz byte a byte em relação às ISOs de referência. Disco 1:
  299 de 299 com arquivo (a única sem arquivo é igual à JP). Disco 2: 269 de 269.
* **Construção:** cada cena foi construída com o oficial e com o experimental. A lista de blocos (posições e inserções) é
  **idêntica** nos dois.
* **Campos conferidos pelo oráculo:**

| | 702 | 1400 | Opções de 1301 | Inconsistências no oficial (= ISOs atuais) | Inconsistências no experimental |
|---|---|---|---|---|---|
| Disco 1 | 1.011 | 292 | 148 | 4: `BKIR_0107A`@217 op2 destino 465 (esperado 466) · `CKUR_0178A`@33 contagem 4 (3) · `EMAN_0015A`@161 contagem 5 (6) · `EMAN_0041A`@94 contagem 6 (7) | **0** |
| Disco 2 | 458 | 103 | 84 | 1: `_GSEN_0024A`@184 op2 destino 250 (esperado 251) | **0** |

## R5: alcance

Alcance confirmado, com a posição real de cada campo: veja `COMPARACAO_CAMPOS_BYTES.md` e `resultados/campos_alterados.tsv`.
São **5 campos**, todos previstos. Cada campo tem 4 bytes, dos quais 1 muda. Não há nenhuma alteração adicional.

## R6: suíte existente do projeto

Cada teste rodou duas vezes: com o módulo oficial e com o experimental injetado em memória no lugar de `oreimo_script`
(`testes/_rodar_com_modulo.py`).

| Teste | Oficial | Experimental | Observação |
|---|---|---|---|
| `teste_roundtrip_disco1.py` (com T7: ISO temporária criada e apagada) | 35/35 | **35/35** | O T5 insere e remove continuações em cenas com 702/1301/1400 |
| `teste_quebra.py` | 73.916/73.916 | **73.916/73.916** | |
| `verificar_recursos_finais.py entrega/… --base-jp` | 17/17 | **17/17** | Sem `--base-jp` dá 15/17 nos dois módulos (G1/M1: EBOOT e voicepack mudam de propósito numa ISO sobre a base JP) |
| `teste_humana_disco2.py` | 27/29 | 27/29 (mesmas 2 falhas) | Falhas preexistentes, **idênticas com o código oficial**: "exportar" e "revisao --todas" da cópia isolada. Não envolvem o construtor |
| `teste_auditoria_d2.py` | 3 falhas | 3 falhas (as mesmas) | Preexistentes e **idênticas com o código oficial**: comparação com a base `testes/auditoria_d2/base_original`. Não envolvem o construtor |
| `verificar_iso_final.py`, `comparar_resdat_d2.py`, `comparar_vozes.py` | não aplicáveis | não aplicáveis | Exigem a saída de um build (`build/saida*`) ou gravações; nenhum build foi feito nesta fase |

Entre a passagem oficial (14:02) e a experimental (14:10), o `teste_humana_disco2` contou 750 e depois 758 arquivos TSV
oficiais do Disco 2. A diferença são TSVs novos da outra sessão em
`traducao/disco2/auditoria_pre_integracao/RECUPERACAO_INTEGRIDADE_09NOV/`, que o teste conta de forma recursiva.
Nenhuma cena oficial mudou (§R8).

## R7: aceitação no jogo

* **Disco 2:** o OBJ de `_GSEN_0024A` produzido pelo construtor experimental é **byte a byte igual** ao da ISO experimental
  testada no PPSSPP na Fase 8 (V4 com o byte 18122 trocado de 0xFA para 0xFB). Naquele teste o Record 54 mostrou o ramo
  inteiro e voltou ao 288, e a opção 1 e as janelas (5 e 3 falas) ficaram iguais. Por isso **não repeti** o teste no
  PPSSPP: a evidência da Fase 8 vale para este OBJ.
* **Disco 1:** sem teste no jogo. Os 4 casos dependem de Records ganhos em cenas anteriores. A janela não abre em jogo novo,
  então o teste exigiria gameplay manual ou save de rota. Além disso, o Disco 1 só seria reconstruído com decisão sua. Fica
  como teste de aceitação caso a correção seja aplicada ao Disco 1.

## R8: arquivos protegidos

Ver `hashes/conferencia.txt`. Resultado: 4.627 de 4.627 arquivos protegidos e compartilhados **intactos**:
* ISOs originais, entrega do Disco 1 (md5 53eab298…) e ISO V4 (SHA-256 30f39ef4…);
* CSVs e zips da raiz, `extrair_oreimo_gpda.py` e `oreimo-es-main/`;
* cenas oficiais dos dois discos, `humana/` (consolidado, pendentes e reservadas), `sistema/` e TSVs de `traducao/`;
* `ferramentas/` e `testes/*.py`;
* entradas do pipeline em `build/extraido`;
* SAVEDATA do projeto.

Nenhuma ISO temporária restou: o T7 criou e apagou a sua, e `build/iso_teste` tem as mesmas 13 ISOs de antes.
