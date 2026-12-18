# Fase 9: correção experimental do construtor de Records (relatório final)

Data: 2026-11-09. Autorização: preparar e validar uma correção experimental e isolada. **Não aplicada ao código oficial.**
Nenhuma ISO foi gerada nesta fase, além da temporária do T7 da suíte existente, criada e apagada pelo próprio teste.

## Veredito

**A correção está tecnicamente pronta para aplicação permanente no construtor**, e aplicá-la depende da sua autorização.
* Passou em todos os testes R0–R6.
* O alcance é exatamente o previsto: 5 campos.
* No Disco 2, o OBJ resultante é idêntico ao validado no PPSSPP na Fase 8.

Pendências que não bloqueiam a aplicação ao construtor:
1. **Disco 1:** os 4 campos corrigidos não foram testados no jogo (dependem de Records de cenas anteriores). A entrega
   (md5 53eab298…) só muda se você decidir reconstruí-la. Aplicar o patch ao construtor não altera a entrega.
2. **Ao aplicar:** atualizar também os verificadores, a documentação e incluir o teste novo na suíte (§4).

## 1. O que o patch faz

Arquivos: `patch/oreimo_script_exp.py` (cópia completa) e `patch/records_1301.diff` (diff contra `ferramentas/oreimo_script.py`).

| Ponto | Comportamento |
|---|---|
| Destino (+14+12k) | Remapeado em **todas** as opções, como os outros índices de bloco |
| Contagem 0 | Continua 0 |
| Contagem c > 0 | A janela original termina na c-ésima **fala** original depois do 1301. A contagem nova é o número de falas emitidas até esse ponto: as falas originais da janela mais as caixas de continuação inseridas nelas. Blocos que não são fala não contam |
| Particularidades da JP | Preservadas: Records repetidos, janelas sobrepostas (regra da soma 5/5), contagem 0, destinos especiais, Record 0xFFFFFFFF. Janela além do fim da cena: o excedente original é mantido (não ocorre na JP; proteção) |
| Opção A (Fase 7) | **Não aplicada**; a regra antiga da contagem a partir do destino foi removida |
| Cenas sem inserção | Caminho `identity` inalterado: saem byte a byte iguais |

**Uma decisão de implementação a registrar.** O `parse_obj` experimental guarda em `Obj.orig_types` os tipos dos blocos
lidos (campo novo, com padrão vazio). Isso permite contar as falas da janela pela numeração original também quando blocos
são **removidos**. O pipeline só insere, mas o T5 da suíte existente insere e depois remove continuações, e precisa voltar
byte a byte. Sem esse campo, a contagem com remoção não é possível. Um `Obj` montado sem `parse_obj` usa a regra
"só inserções" e recusa remoções com erro explícito.

## 2. Resultados (detalhes em `RELATORIO_R0_R7.md`)

| Teste | Experimental | Oficial (referência) |
|---|---|---|
| R0 sem PT = JP | 300/300 e 269/269 | 300/300 e 269/269 |
| R1 formato | 0 problemas | — |
| R2 sintético: 1.169 casos com 1 e 2 opções, continuações antes, dentro e depois das janelas e no ramo, contagem 0, Records repetidos e janelas sobrepostas | **1169/1169** byte a byte; reversão 1169/1169 | 226/1169 |
| R3 gabarito EN (1301) | **14/14** | 11/14 |
| R4 todos os 702/1400/1301 emitidos | **0 inconsistências** | 5 (as conhecidas) |
| R5 alcance | **5 campos, todos previstos** | — |
| R6 suíte existente | idêntica ao oficial em todos os testes | roundtrip 35/35 · quebra 73.916/73.916 · recursos finais 17/17 · humana 27/29 e auditoria_d2 com 3 falhas, preexistentes (§3) |
| R7 jogo | Disco 2: OBJ = o validado no PPSSPP (Fase 8) · Disco 1: pendente | — |

## 3. Pontos observados (fora do patch)

* `teste_humana_disco2.py` (2 falhas) e `teste_auditoria_d2.py` (3 falhas) falham **igualmente com o código oficial**.
  Comparam cópias isoladas e bases antigas, e não envolvem o construtor. São o estado atual do repositório, não efeito do
  patch, e merecem verificação separada.
* `verificar_recursos_finais.py` aplicado à entrega precisa de `--base-jp`. Com a opção dá 17/17; sem ela, 15/17 nos dois módulos.
* R3, blocos 1400: `BKIR_0103T`@182 e `CKUR_0175T`@375 diferem do EN **igualmente nos dois construtores**. O EN desloca a
  mais. É inconsistência do EN, fora do escopo dos Records.
* Durante os testes, a outra sessão criou arquivos em `auditoria_pre_integracao/RECUPERACAO_INTEGRIDADE_09NOV/` (e antes em
  `AUDITORIA_LINGUISTICA_09NOV/`). Esses arquivos não foram usados nem modificados. Nenhuma cena oficial mudou, e as entradas
  foram conferidas pela reprodução exata das ISOs de referência.

## 4. Se a aplicação for autorizada (sequência proposta)

1. Aplicar `patch/records_1301.diff` em `ferramentas/oreimo_script.py`.
2. Verificadores, para conferirem todas as opções (hoje só olham +14):
   * `testes/verificar_recursos_finais.py`: `chave()` e a conferência do 1301;
   * `testes/teste_roundtrip_disco1.py`: o T5 passa a conferir destino e contagem de todas as opções.
3. Incluir `testes/teste_records_1301_exp.py` na suíte como `testes/teste_records_1301.py`, apontando para o módulo oficial.
4. Atualizar FORMATOS §4 (formato do 1301 e significado da contagem).
5. Critérios de aceitação: R0–R5 iguais aos desta fase; `teste_roundtrip_disco1` 35/35; `teste_quebra` sem regressão.
6. Disco 2: nova ISO de teste (autorização à parte). Muda só o byte de `_GSEN_0024A`, validado no PPSSPP na Fase 8.
7. Disco 1: decisão sua sobre reconstruir a entrega. Se for reconstruída, testar no jogo `BKIR_0107A` (R28),
   `EMAN_0015A` (R50), `EMAN_0041A` (R53) e `CKUR_0178A` (R30).

## 5. Entregáveis

| Pedido | Arquivo |
|---|---|
| 1. Patch experimental isolado | `patch/oreimo_script_exp.py`, `patch/records_1301.diff` |
| 2. Testes de regressão | `testes/teste_records_1301_exp.py` (R0–R5, R7), `testes/rodar_suite_existente.sh` + `testes/_rodar_com_modulo.py` (R6) |
| 3. Relatório R0–R7 | `RELATORIO_R0_R7.md`; saídas em `resultados/` (`saida_R0_R5_R7.txt`, `resultados_R0_R5_R7.json`, `suite/`, `suite_resumo.txt`) |
| 4. Campos e bytes afetados | `COMPARACAO_CAMPOS_BYTES.md`, `resultados/campos_alterados.tsv` |
| 5. Hashes dos protegidos | `hashes/protegidos.py`, `hashes/antes.sha256`, `hashes/depois.sha256`, `hashes/conferencia.txt`: **4.627/4.627 intactos** |
| 6. Relatório final | este arquivo |

Também conferido no fim: ISO V4 com SHA-256 30f39ef4…85d5; entrega com md5 53eab2987b900657fc51d702f92518aa;
`build/iso_teste` com as mesmas 13 ISOs; nenhum uso do PPSSPP nesta fase.
