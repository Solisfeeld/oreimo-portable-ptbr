# Diagnóstico — destino de Record (bloco 1301) com várias opções

Data: 2026-11-08 · Fase 7, Etapa B · investigação **não destrutiva** (nada do construtor, das cenas ou das ISOs foi alterado)
Evidências: `evidencias_records/` (TSVs, saídas e scripts somente leitura).

---

## Resumo

| Pergunta | Resposta |
|---|---|
| Defeito confirmado? | **Sim, nos dados emitidos**, nos dois discos. O formato foi confirmado pelo patch EN (§3). **Reproduzido no jogo (PPSSPP) no Disco 2** em `_GSEN_0024A` com controle JP (§5). Disco 1: só nos dados (teste no jogo pendente, manual). |
| Rotina responsável | `ferramentas/oreimo_script.py` → `build_obj()` + `RANGE_FIELDS = {1301: (14, 18)}` |
| Causa | O 1301 foi modelado como uma única janela (início +14, contagem +18). Ele tem **n opções**, e o construtor só remapeia a 1ª. |
| Opções com destino errado hoje | Disco 1 (entrega): **1** · Disco 2 (ISO V4): **1** (+ 1 contagem diferente, de impacto incerto) |
| Potencialmente afetáveis | Disco 1: 28 blocos 1301 com 2 opções em 18 cenas · Disco 2: 23 em 8 cenas |
| Por que os testes não pegaram | `teste_roundtrip_disco1.py` (T5) e `testes/verificar_recursos_finais.py` usam o mesmo `RANGE_FIELDS`: conferem só a 1ª opção. A 2ª opção é tratada como byte que "não pode mudar", e de fato não muda. |

## 1. Rotina e causa

`build_obj()` monta o mapa *índice JP → índice novo* e, para cada bloco com índice, reescreve os campos de `INDEX_FIELDS`
(702 +6; 1400 +14/+18) e de `RANGE_FIELDS` (1301: +14 início, +18 contagem). A docstring e o FORMATOS §4 descrevem o 1301
como "janela: +14 início, +18 quantidade", modelo tirado do Disco 1 com 1301 de 1 opção. O formato real:

| offset | campo |
|---|---|
| +6 | u32 **n** = nº de opções (1 ou 2 nos dois discos) |
| +10 + 12k | u32 id do Record da opção k |
| +14 + 12k | u32 **bloco de destino** da opção k |
| +18 + 12k | u32 **contagem** de blocos da opção k |

Tamanho do bloco: 32 bytes (n=1) ou 48 bytes (n=2). Com n=2, o destino da opção 2 fica em **+26**, campo que o construtor
não conhece.

## 2. Casos encontrados nos dados emitidos

Método: mapa **exato** JP→emitido obtido do próprio construtor (`scripts/mapa_exato.py` roda `construir.build_scene` em memória
e só aceita o mapa se o OBJ gerado for **byte a byte** o OBJ da ISO). Reproduzido em todas as cenas dos dois discos.
Varredura de **todas** as opções de **todos** os 1301: `records_1301_disco1.tsv`, `records_1301_disco2.tsv`.

| Disco | Cena | 1301 JP@→emitido | Opção | Record | Destino JP | Emitido | Correto | Onde cai | Efeito previsto |
|---|---|---|---|---|---|---|---|---|---|
| 1 (entrega, md5 53eab298…) | BKIR_0107A | 217→217 | 2 | 28 | 465 | **465** | 466 | bloco 703 (troca de cena → 94) | com esse Record, o jogo troca de cena **sem passar pelo ramo** (601 + Kyousuke「Então esse é o sentimento verdadeiro desse tal... "novo eu" de agora?」 …) |
| 2 (ISO V4) | _GSEN_0024A | 184→185 | 2 | 54 | 250 | **250** | 251 | bloco 702 → 288 | com o Record 54, o ramo que começa em "Acalmei a cabeça e resolvi esperar o ataque do Akagi." é **pulado inteiro** |
| 2 (ISO V4) | _GSEN_0024A | 90→90 | 2 | 54 | 147 | 147 ✓ | 147 | — | destino certo; a **contagem** ficou 5, mas, pelo critério da 1ª opção, seria 6 (a continuação V4@151, da fala JP@150, cai dentro da janela 147–151). Impacto **incerto**: o significado exato da contagem não foi determinado (§3) |

O resto está correto:
- Disco 1: 126 blocos 1301; dos 28 com 2 opções, 4 estão em cenas com continuação e só 1 tem erro.
- Disco 2: 61 blocos 1301; dos 23 com 2 opções, 2 estão em cenas com continuação (`_GSEN_0024A`), ambos com problema.

Todas as cenas do Disco 2 que contêm as 43 entradas estão corretas. `_DSAO_0031A` (#13) tem seis 1301 de 2 opções, mas nenhuma
continuação, então os índices são idênticos ao JP.

Os dois defeitos de destino **já existiam antes da V4**: `BKIR_0107A` vem do build do Disco 1, e `_GSEN_0024A` aparece igual
nas ISOs `V4_TESTE` e `CANDIDATA_TESTE`. A integração das 43 não os causou nem os agrava.

### Potencialmente afetáveis (2 opções; quebram se uma caixa de continuação for inserida antes do destino da opção 2)

* **Disco 1** (18 cenas, 28 blocos): AASTARTPOINT@825,837,840 (depuração) · AKYO_0039A@140 · AKYO_0045A@162 · AKYO_0066A@93 ·
  AKYO_0083A@50 · AKYO_0145A@198,401 · BKIR_0058A@82 · BKIR_0070A@38 · **BKIR_0107A@217** · BKIR_0120A@42,47 · BKIR_0125A@203 ·
  CKUR_0109A@20 · CKUR_0110A@15,23 · CKUR_0170A@179,190 · DSAO_0015A@130 · DSAO_0024A@236 · DSAO_0037A@21,26 ·
  DSAO_0087A@105,112,295,301. Hoje 3 desses blocos estão em cena com continuação e estão corretos, porque a continuação vem depois do destino.
* **Disco 2** (8 cenas, 23 blocos): _AKYO_0000A@157,166,215,399,567,623,920,930,940 · _DSAO_0016A@120 ·
  _DSAO_0031A@16,69,110,125,140,166 · _EMAN_0004A@191 · _FAYA_0000A@302 · **_GSEN_0024A@90,184** · _GSEN_0025A@57 ·
  _KIFK_0022A@30,155. O prólogo `_AKYO_0000A` (9 blocos) não tem continuação hoje; uma tradução mais longa nele quebraria Records do prólogo.

## 3. Comprovação do formato (independente do projeto)

O patch inglês do Disco 1 inseriu caixas de continuação e remapeou ele mesmo os índices
(`en_disco1_campos_alterados.txt`; 36 cenas comparáveis):
* Os únicos campos alterados fora do texto são 702 +6, 1400 +14/+18 e 1301 **+14, +18 e +26**.
* `BKIR_0107A`@217 (2 opções): o EN mudou **+14 (465→466) e +26 (465→466)**. Essa é a prova de que +26 é um destino de bloco.
* +18 (contagem): o EN somou 1 em 2 dos 6 blocos 1301 que alterou (CKUR_0050A 4→5, EMAN_0015A 5→6), mas a continuação inserida
  estava **antes** da janela. O comportamento do EN para a contagem é inconsistente, então ele **não serve** de gabarito para
  esse campo. O significado da contagem continua **não confirmado**.

Gabarito (`gabarito_en_disco1.txt`): aplicando ao JP o remapeamento com as mesmas inserções do EN e comparando os 124 blocos
702/1301/1400, o modelo **atual** acerta 119 e o **proposto** acerta 120 (corrige exatamente BKIR_0107A@217). As 4 divergências
restantes são iguais nos dois modelos e vêm do próprio EN: nelas, o EN somou ao campo o total de inserções anteriores ao
*bloco*, mesmo quando o destino fica antes da inserção (ex.: CKUR_0175T 1400, 350→352 com uma só inserção antes de 350).
Não indicam falha do modelo por posição.

Outros tipos: 702 e 1400 já estão corretos (o EN confirma só +6 e +14/+18). O tipo 1 (condicional) e o 1500 não guardam índice
(Fase 6 §9.2). Os tipos que só existem no Disco 2 (219, 406, 707, 712, 1900) têm valores de exibição/ids/ms. Não há indício
de índice, mas também não há gabarito EN no Disco 2, porque o EN dele não inseriu blocos.

## 4. Comprovado × hipótese

| Afirmação | Situação |
|---|---|
| +26 é o destino da opção 2 | **Comprovado** pelo EN (BKIR_0107A) e pela estrutura (os destinos caem no início de ramos que terminam em 702 para o mesmo ponto de retorno) |
| O construtor não remapeia +26 | **Comprovado** pelo código e pelos dados emitidos (2 casos) |
| Efeito no jogo, Disco 2 (`_GSEN_0024A`@184, Record 54: ramo pulado) | **Comprovado no PPSSPP** com ISO de inspeção de pasta inteira, V4 × JP original (§5) |
| Efeito no jogo, Disco 1 (`BKIR_0107A`@217, Record 28: troca de cena sem o ramo) | **Previsão** (mesmo mecanismo; não reproduzido no jogo; a entrega do Disco 1 não foi usada para gerar ISO). Teste manual em `CENAS_PENDENTES.md` |
| Significado da contagem (+18+12k) | **Não determinado** |
| Efeito da contagem 5 (em vez de 6) em _GSEN_0024A@90 opção 2 | **Sem efeito visível no teste de jogo** (§5): com a opção 2, a V4 percorreu 147–156 (inclusive a continuação V4@151) e seguiu para 182, exatamente o equivalente ao JP (147–155 → 181). Não prova o significado do campo |

## 5. Reprodução no jogo (Disco 2, Fase 7)

Meio: ISO temporária de inspeção de **pasta inteira** (`testes/inspecao_v4_f7/ferramentas/iso_inspecao_pasta_d2.py`: a pasta
de `_GSEN_0024A` inteira no lugar do prólogo; `--de v4` = RES.DAT/first.dat da ISO V4, conferência "TEXTO IDÊNTICO À V4";
`--de jp` = ISO JP original como controle). PPSSPP isolado, novo jogo, ○ automático, roteiro `record_oraculo.py`
(oráculo do bloco em execução, endereço 0x08B0B1E8). Cada ISO foi apagada após o teste (`registro_isos.tsv`).
Escolha feita com os meios reais do jogo: o ícone "ESCOLHA" e o Record na tela (←/→ + □). Nada foi simulado na memória.

| Execução | 1º pedido (1301 JP@90) | 2º pedido (1301 JP@184 = V4@185) |
|---|---|---|
| JP, opção esquerda | 91 → 95 → 97… | 185 → 186 → 187 → 189… (caminho da opção 1) |
| V4, opção esquerda | 91 → 95 → 97… | 186 → 187 → 188 → 190… (equivalente) |
| **JP, opção direita (Record 54 "ぼうぎょ")** | 95 → **147**…155 → 181 | 187 → **250** 「俺は心を落ち着け、赤城の攻撃を待つことにした。」 → 251…257 → 265, 266 → 286 |
| **V4, opção direita (Record 54 "DEFENDER")** | 95 → **147**…156 → 182 (equivalente) | 188 → **288** "Na cabine que começava a descer devagar, a nossa briga inútil continuava." (= JP 286) |

Conclusão: com o Record 54 no 2º pedido, a V4 **pula o ramo inteiro** (V4 251–267, que começa em "Acalmei a cabeça e resolvi
esperar o ataque do Akagi.") e vai direto ao ponto de retorno. O destino gravado (250) cai no 702 → 288, como previsto pelos dados.
Evidência: `evidencias_records/jogo_GSEN_0024A/` (trilhas `relatorio.json` das 4 execuções e capturas do pedido e do resultado).

Observações à parte, fora do escopo do defeito:
* O nome do Record 54 aparece em inglês na V4 ("DEFENDER"; JP "ぼうぎょ"), e o selo do canto superior direito continua em
  japonês. É pendência de interface do Disco 2, fora das 43 entradas (a integração V4 só mexeu em arquivos de cena), e não foi corrigida.
