# Disco 1 — o que foi recuperado da auditoria interrompida (13/11/2026)

Escrito para: você (Mike) e sessões futuras. Reconstruído dos arquivos; nada aqui depende da conversa perdida.

## 1. Havia duas auditorias, não uma

| Auditoria | Pasta | Data | Situação encontrada |
|---|---|---|---|
| **Fidelidade** (leitura JP × PT de todo o disco) | `traducao/disco1/auditoria_fidelidade/` | 06/11 | **Concluída**, com relatório (`LEIA-ME.md`), registro por unidade e 114 lotes |
| **Final de integridade** (a que você chamou "auditoria completa iniciada") | `traducao/disco1/auditoria_final_integridade/` | 10/11, 14:17–14:37 | **Interrompida** depois do build da candidata; sem relatório |

### 1.1 Auditoria de fidelidade de 06/11 (concluída)

* `registro_auditoria.tsv`: 18.852 linhas = todas as unidades das 299 cenas, 0 duplicadas, 0 faltando.
* Resultado: **14.749 VERIFICADAS** (JP e PT lidos e comparados), **4.095 FORA DO ESCOPO** (romance/intimidade com
  personagem menor ou entre irmãos — só triagem mecânica), **7 CONFIRMADAS**, **1 SUSPEITA**, 0 não examinadas.
* Evidência: um arquivo por lote em `lotes/` (001–112), com as notas de cada cena. É a evidência que aproveito como
  "documentada": não reli as 14.749 unidades.

### 1.2 Auditoria final de 10/11 (interrompida) — o que cada arquivo prova

Linha do tempo pelos carimbos dos arquivos:

| Hora | Passo | Arquivo | Concluído? |
|---|---|---|---|
| 14:17–14:18 | manifesto de 18.819 arquivos protegidos | `hashes/protegidos.py`, `hashes/antes.sha256` | sim (só o "antes"; **não há `depois.sha256` nem `conferencia.txt`**) |
| 14:21 | inventário de 18.852 unidades + verificações objetivas da Fase 13 do Disco 2 | `_trabalho/inventario_d1.tsv`, `variantes_d1.tsv` | sim |
| 14:23 | fila de releitura: 1.625 unidades dentro do escopo (962 com sinal objetivo, 91 variantes, 8 CONFIRMADA/SUSPEITA, amostra aleatória de 4 % por rota) | `_trabalho/fila_revisao.tsv` | sim |
| 14:23–14:28 | 14 lotes lidos e registrados | `_trabalho/lotes/registro.tsv` (1.625 linhas), `achados_01–14.py`, `lote_02/04–13.txt` | sim (faltam os `.txt` impressos dos lotes 1, 3 e 14; os achados e o registro existem) |
| 14:26 | reprodução da ISO de entrega a partir das fontes oficiais | `evidencias/reproducao_iso_entrega.txt` | sim: **byte a byte igual** (md5 53eab298…) |
| 14:30–14:33 | triagem das 4.095 FORA: 3.199 ROMANCE × 896 SUGESTIVO; releitura de 451 ROMANCE (todos com sinal + 5 % por rota) | `triagem_fora/classificacao_fora.tsv`, `fila_romance.tsv`, `registro_romance.tsv`, `achados_r01–r04.py` | sim |
| 14:34 | conferência independente de 1.931 campos de índice (702, 1400, 1301) da entrega | `records/records_entrega_d1.tsv`, `evidencia_4_records.txt` | sim: exatamente as 4 divergências conhecidas |
| 14:35 | 10 correções aplicadas por troca condicionada numa cópia | `CANDIDATA_DISCO1/correcoes_aplicadas.tsv` (10 APLICADA) | sim |
| 14:37 | build da candidata com o construtor do patch dos Records | `CANDIDATA_DISCO1/build_candidata.log`, `build/d1final/raiz_candidata/build/iso_teste/D1_candidata_final.iso` | build sim; **verificação da ISO, teste no PPSSPP e relatório: não** |

Resultado da releitura de 10/11: fila geral 1.625 → 1.609 sem divergência, 8 correções, 8 notas; ROMANCE 451 → 444 sem
divergência, 2 correções, 5 notas. As 10 correções: 6 das 7 CONFIRMADAS de 06/11 (AKYO_0038T @140, BKIR_0107A @328 e as
4 de interface "Initial start" → "Novo jogo"), a SUSPEITA de 06/11 (FAYA_0035A @288) e 3 novas (CKUR_0085G @12 na fila
geral; AKYO_0160A @35 e DSAO_0026T @431 na releitura ROMANCE). A 7ª CONFIRMADA de 06/11 (AKYO_0030A @32, glosa entre
parênteses) foi rebaixada para NOTA em 10/11 (compensação do título em kanji, como no EN) e não mudou. Detalhes em
`CORRECOES_DISCO1.tsv`.

### 1.3 Sobre a profundidade das leituras anteriores

Os lotes de 06/11 e de 10/11 foram registrados em ritmo rápido (lotes de 120 unidades a cada 15–30 s em 10/11). Não há
como provar, pelos arquivos, quanto cada leitura foi minuciosa; o que existe é o registro por unidade e os achados com
fundamento. Tratei esses resultados como **documentados** e não os declarei reproduzidos. A amostra aleatória de 10/11
(≈ 650 unidades VERIFICADAS sem sinal) achou 1 erro novo (CKUR_0085G @12), o que sugere taxa residual baixa, mas não zero,
nas 14.749 de 06/11.

## 2. O que estava em execução, o que foi só planejado

* **Em execução quando parou**: o build da candidata tinha acabado (log completo, ISO de 1.494.616.064 bytes,
  md5 `48a25a1c…`). Não havia processo rodando nesta sessão (conferido com `ps`).
* **Não feito**: verificação da ISO candidata; `hashes/depois.sha256`; teste no PPSSPP; leitura das outras **2.748
  ROMANCE** (só 451 das 3.199 tinham sido lidas); relatório final; documentação das 33 unidades que, lidas, se mostram
  sugestivas.
* **Planejado (pelos nomes dos scripts)**: `records_evidencia_d1.py` e `aplicar_correcoes_d1.py` foram usados;
  nenhum script de teste no PPSSPP foi escrito para o Disco 1 nessa sessão.

## 3. Ponto seguro de retomada (o que fiz)

Preservei tudo o que a sessão de 10/11 gerou (nada em `auditoria_final_integridade/` foi alterado; está no manifesto
desta sessão) e continuei a partir dela:

1. **Revalidei** a candidata de 10/11: estrutura conferida contra a JP com um verificador novo e independente
   (`scripts/estrutura_d1.py`): 300 cenas, 50 continuações, 1.189 saltos + 588 campos de réplica + 308 campos de Record
   corretos, 0 divergências; em relação à entrega, só os 10 textos corrigidos diferem. A entrega, no mesmo verificador,
   tem as 4 divergências de Record conhecidas e nada mais.
2. **Li as 2.748 ROMANCE restantes** (14 lotes de até 200, com a fala anterior como contexto): 2.712 sem divergência,
   1 correção, 2 notas e 33 reclassificadas como sugestivas (cena do banho de EMAN_0050G).
3. **Nova candidata** numa raiz nova (`build/d1retomada/raiz`, cópia da raiz de 10/11 sem a ISO): as 10 correções de
   10/11 + 1 nova, construtor com o patch dos Records.
4. **Testes no PPSSPP** com perfil e SAVEDATA descartáveis próprios (`build/ppsspp_d1r`, `testes/inspecao_d1r`).

A raiz e a ISO de 10/11 (`build/d1final/`) continuam intactas, como registro.
