# Fase 8: testes controlados dos Records (contagem e destino)

Data: 2026-11-09. A referência é a ISO japonesa original do Disco 2.
**Não foi alterado nada permanente:** construtor, cenas, traduções, ISO V4, entrega do Disco 1 e SAVEDATA do projeto estão
como antes (§7). O patch definitivo **não** foi aplicado. A antiga opção A não foi aplicada.

## 1. Respostas

| # | Pergunta | Resposta |
|---|---|---|
| 1 | A interpretação da contagem foi confirmada no jogo? | **Sim, na ISO JP original sem modificação** (prólogo do Disco 2) e na `_GSEN_0024A` JP. A contagem é o **número de falas, a partir do 1301, durante as quais a opção de Record fica disponível**. Blocos que não são fala não entram na contagem. Novo: o salto para o destino acontece **ao fim da janela**, não no momento do □ (§2.2) |
| 2 | A alteração 250 → 251 resolveu o ramo pulado? | **Sim.** Com o Record 54, a ISO experimental mostra o ramo inteiro ("Acalmei a cabeça e resolvi esperar o ataque do Akagi." … "......Isso foi covardia?") e volta ao 288, que equivale ao 286 da JP. Opção 1 e janelas ficaram iguais à V4 (§3) |
| 3 | Comportamento inesperado? | Não houve trava, erro ou gravação no cartão. A única descoberta é o salto adiado até o fim da janela; ela é coerente com as trilhas da Fase 7 e reforça a importância da contagem (§4) |
| 4 | Menor correção no construtor | No 1301, em **todas** as opções: destino remapeado; contagem maior que 0 recontada em falas (falas originais da janela mais as continuações delas); contagem 0 fica 0. Na simulação, muda **1 byte no Disco 2** (o mesmo da ISO experimental) e 1 byte em cada uma de **4 cenas do Disco 1** (§5) |
| 5 | Testes de regressão | R0–R7 (§6) |

## 2. Teste 1: significado da contagem

### 2.1 Ambiente

* **P1–P3:** a **ISO JP original do Disco 2, sem nenhuma modificação**. O prólogo `_AKYO_0000A` é a cena inicial, e o Record 0 ("sim") e o Record 1 ("não") são ganhos nele (blocos 137 e 146).
* **G1/G2 JP:** ISO temporária de inspeção de pasta inteira (`_GSEN_0024A` no lugar do prólogo). O OBJ é **byte a byte o da JP** (conferência `IDENTICO_A_BASE`).
* **Roteiro novo `janela_f8.py`:** avança com ○ em ritmo fixo, também com a janela aberta, e só escolhe onde o plano manda. A cada ~0,3 s registra o bloco em execução (oráculo 0x08B0B1E8) e os ícones laranja dos dois cantos (mesmo detector da Fase 7).
* **Perfil PPSSPP descartável:** `build/ppsspp_f8`, com uma cópia do SAVEDATA; o perfil isolado do projeto não foi usado. O jogo não gravou no cartão descartável em nenhuma execução.

### 2.2 Resultados

| Execução | Janela (contagem) | O que se viu | Conclusão |
|---|---|---|---|
| P1 | @166 (5) | Entre o 1301 e a 1ª fala há 6 blocos que não são fala. Ícones nas **5 falas** 173, 174, 175, 181 e 183 (100% das amostras); sem ícone na 190 | A unidade é **fala**, não bloco: em blocos, a janela acabaria antes da 1ª fala |
| P1 | @215 (1) | Há 2 falas até o salto (217, 218). Ícones **só na 217** (18/18); na 218, 0/9 | A janela dura **a contagem**, não "até o próximo salto" |
| P1 | @166, 2ª passagem, Record 0 na 1ª fala | O ícone usado some, as falas 174–183 continuam e **só depois da 5ª fala** o jogo vai ao destino (185 → 186 「そうそう」) | **O salto acontece ao fim da janela** |
| P2 | @166, Record 0 na **5ª fala** (183) | Aceito: vai a 186 sem repetir o tutorial | A última fala contada ainda está na janela |
| P2 | @215, Record 0 na **218** (2ª fala, fora da contagem) | **Sem efeito**: caminho padrão até 309 | Depois da contagem, o Record não é aceito |
| P3 | @215, Record 0 na **217** (controle positivo) | Vai ao ramo 221 「うんうん、当然だよねー」. A 218 **não aparece** | Com o Record usado, o jogo exibe as falas da janela até a contagem e salta |
| G1 JP | `_GSEN_0024A` @90 (5) e @184 (3), sem escolha | Ícones nas falas 91–95 e 185–187; sem ícone no caminho padrão (157 e 268) | Bate com as contagens |
| G2 JP | `_GSEN_0024A`, direita nas duas janelas | 95 → 147…155 → 181 · 187 → **250** → 251…257 → 265, 266 → 286 | Comportamento de referência (igual à Fase 7) |

**Interpretação confirmada:** para cada opção, a contagem é o número de falas (blocos de texto) seguintes ao 1301 em que o
Record é aceito. Quando ele é dado, o jogo continua exibindo essas falas e, ao fim delas, salta para o destino. Sem Record,
segue o caminho padrão.

### 2.3 As cinco exceções do Disco 1 (análise estrutural da JP)

Nas cinco, a contagem passa do 2º 1301 que aparece no meio da janela. Esse 2º 1301 **repete o mesmo Record com a contagem
restante**, e a soma bate exatamente:

| Janela | Falas antes do 2º 1301 | 2º 1301 | Total = contagem do 1º |
|---|---|---|---|
| `BKIR_0120A`@42, R10 (6) | 4 | @47: R10 = 2 | 6 ✓ |
| `DSAO_0037A`@21, R41 (4) | 3 | @26: R41 = 1 | 4 ✓ |
| `DSAO_0087A`@105, R49 (8) | 6 | @112: R49 = 2 | 8 ✓ |
| `DSAO_0087A`@295, R43 (7) | 5 | @301: R43 = 2 | 7 ✓ (com 5 blocos que não são fala no meio) |
| `AASTARTPOINT`@837, R9 (3), cena de depuração | 2 | @840: R9 = 1 | 3 ✓ |

Conclusão: as exceções confirmam a regra; são janelas sobrepostas, um recurso do jogo original. A regra de correção recontaria
as duas contagens de forma coerente. Na JP, nenhuma janela atravessa um 702, 703 ou condicional, então contar as falas em
ordem de índice é válido.

**Ainda não visto no jogo:** entradas com contagem 0 (provavelmente "Record não oferecido nesta janela"; a correção as mantém
em 0), blocos de texto tipo 104 dentro de janelas, e os casos do Disco 1.

### 2.4 Consequência para as contagens erradas do Disco 1 (prevista, não testada no jogo)

* **Contagem menor que a correta** (`EMAN_0015A`@161: 5 em vez de 6; `EMAN_0041A`@94: 6 em vez de 7): o Record deixa de ser
  aceito na última fala da janela. Quando ele é usado, o salto vem uma fala antes, e essa fala (o fim da fala com
  continuação) não aparece.
* **Contagem maior que a correta** (`CKUR_0178A`@33: 4 em vez de 3): o Record continua aceito numa fala que já pertence ao
  caminho padrão (depois do 702 → 38). Quando ele é usado, essa fala aparece antes do salto para o ramo.

## 3. Teste 2: destino do Record 54 (250 → 251)

ISO experimental: base V4, mesma ferramenta de inspeção de pasta inteira (cópia `iso_inspecao_pasta_d2_f8.py --patch-u32
185:26:250:251`). Conferência: o OBJ difere do da V4 em **1 byte** (offset 18122, 0xFA → 0xFB) e em nada mais (`SO_O_PATCH`).
Mesmo roteiro da Fase 7 (`record_oraculo.py`, sem alteração).

| ISO | 2ª janela, direita (Record 54) | Resultado |
|---|---|---|
| JP (inspeção, OBJ = JP) | 187 → **250** 「俺は心を落ち着け、赤城の攻撃を待つことにした。」 → 251…257 → 265, 266 → **286** | referência |
| V4 sem correção (OBJ = V4) | 188 → **288** "Na cabine que começava a descer devagar…" | ramo pulado (defeito reproduzido de novo) |
| **V4 experimental** | 188 → **251** "Acalmei a cabeça e resolvi esperar o ataque do Akagi." → 252…259 (inclusive a continuação V4@255) → 267 "Guaaah...... s-seu covarde......!!", 268 "......Isso foi covardia?" → **288** | **ramo completo; retorno igual ao JP** |

Correspondência JP → V4 experimental: 250 → 251, 253 → 254 + continuação 255, 257 → 259, 265 → 267, 266 → 268, 286 → 288.

Controles na mesma ISO experimental:
* **Esquerda nas duas janelas:** trilha idêntica à da V4 sem correção na Fase 7 (… 188 → 190 … 249 → 288). A opção 1 não mudou.
* **Sem escolha (G1):** ícones nas falas 91–95 e 186–188 (5 e 3); caminho padrão 158 e 270. As janelas não mudaram.

Capturas: `painel_fase8.png` (os 8 quadros principais) e `testes/inspecao_v4_f8/execucoes/<execução>/q|c/`. As capturas
por segundo do G2 às vezes pegam a fala ainda sendo digitada, porque o roteiro avança com ○. O texto de cada bloco é
confirmado pelo oráculo e pelo OBJ.

## 4. Comportamentos inesperados

* **O salto acontece ao fim da janela, não no □.** Não é defeito. Explica as trilhas da Fase 7 (JP: escolha na 185 →
  186 → 187 → 250) e faz da contagem parte do fluxo da cena: ela decide quais falas aparecem antes do ramo.
* Em P1, na janela de 1 fala @157, os ícones apareceram em 8 de 9 amostras, mas o último quadro antes do ○ já estava sem
  ícone. Na @215 (também contagem 1), o último quadro tinha ícone. Isso foi tratado como questão de tempo da captura. Não
  muda a conclusão (P2/P3 testaram a disponibilidade com □).
* Nenhuma trava; todas as execuções terminaram com rc = 0. O jogo **não** gravou no cartão descartável (o incidente da
  Fase 7 não se repetiu).
* Fora do escopo, já registrado: o nome do Record 54 aparece em inglês ("DEFENDER").
* Durante os testes (13:06–13:09), outro processo criou `traducao/disco2/auditoria_pre_integracao/AUDITORIA_LINGUISTICA_09NOV/`.
  Não foi esta fase. Nada mais em `traducao/`, `ferramentas/` ou `entrega/` mudou, e os 29 arquivos de `HASHES.tsv` conferem.

## 5. Menor correção necessária (proposta; **não aplicada**)

Único ponto de código: o tratamento do 1301 em `oreimo_script.build_obj`.

```python
# substitui o uso de RANGE_FIELDS[1301] em build_obj (o resto de build_obj não muda)
FALA = (100, 104)
...
if b.type == 1301:                       # janela de Record: n opções × (Record +10, destino +14, contagem +18) + 12k
    n = _u32(raw, 6)
    if n < 1 or 22 + 12 * (n - 1) > len(raw):
        raise ValueError(f"1301 com nº de opções inválido: {n}")
    for k in range(n):
        fd, fc = 14 + 12 * k, 18 + 12 * k
        struct.pack_into("<I", raw, fd, m(_u32(raw, fd)))          # destino: remapeado em TODAS as opções
        c = _u32(raw, fc)
        if c:                                                      # contagem 0 fica 0 (particularidade original)
            vistos = novo = 0                                      # c falas originais após o 1301 + continuações delas
            for bj in o.blocks[new_i + 1:]:
                if bj.type not in FALA:
                    continue
                if bj.orig_index is not None:
                    vistos += 1
                    if vistos > c:
                        break
                novo += 1
            struct.pack_into("<I", raw, fc, novo)
```

* A regra antiga da contagem (`m(destino + c) − m(destino)`) **sai**, porque mede um intervalo a partir do destino, e isso
  está errado. A **opção A** da proposta da Fase 7 continua **descartada**: ela mudaria `_GSEN_0024A`@90 de 5 para 6, quando
  o correto é 5.
* Cenas sem caixa inserida continuam no caminho `identity` e não mudam.
* Junto com o código: documentação (FORMATOS §4 e docstring) e os verificadores (`teste_roundtrip_disco1.py` T5 e
  `verificar_recursos_finais.py`), que hoje só olham o +14.

Simulação em memória (`testes/inspecao_v4_f8/ferramentas/simular_correcao_f8.py`; o construtor oficial só é substituído
dentro do processo):

| | Disco 1 | Disco 2 |
|---|---|---|
| Sem PT, com a correção | 300/300 idênticas à JP | 269/269 idênticas à JP |
| Cenas com tradução iguais ao emitido hoje | 296 | 268 |
| Diferenças (1 byte cada) | `BKIR_0107A` 1301@217 opção 2: destino 465 → 466 · `CKUR_0178A`@33: contagem 4 → 3 · `EMAN_0015A`@161: 5 → 6 · `EMAN_0041A`@94: 6 → 7 | `_GSEN_0024A` 1301@185 opção 2: destino 250 → 251 (**exatamente** o byte da ISO experimental) |

Disco 1: aplicar exige nova ISO e decisão explícita. A entrega (md5 53eab298…) não foi tocada.

## 6. Testes de regressão antes de aplicar

| Teste | O que exige |
|---|---|
| R0 identidade | Sem PT, com o construtor corrigido: 300/300 e 269/269 cenas byte a byte iguais à JP |
| R1 formato | Todo 1301 da JP: `n ≥ 1` e tamanho `≥ 22 + 12(n−1)` |
| R2 inserção sintética | Para cada opção de cada 1301 (ambos os discos), uma continuação inserida (a) numa fala da janela → contagem +1; (b) no ramo → contagem igual; (c) antes do destino → destino +1. Mais: (d) contagem 0 continua 0; (e) janelas sobrepostas (`BKIR_0120A`, `DSAO_0037A`, `DSAO_0087A`) mantêm a soma do §2.3. Ao remover a inserção, o OBJ volta byte a byte ao original |
| R3 gabarito EN | Disco 1: nas 7 opções deslocadas pelo patch EN, destino e contagem iguais aos do EN (hoje: destinos 7/7 corretos, contagens 7/7 com a regra nova contra 5/7 com a antiga) |
| R4 verificação do emitido | Em toda ISO de teste: para todas as opções de todos os 1301, destino = mapa(destino JP) e contagem = recontagem; mais 702 e 1400. Entra no pipeline do `verificar_recursos_finais.py` |
| R5 escopo | OBJ reconstruído × OBJ emitido hoje: Disco 2, só o byte de `_GSEN_0024A`; Disco 1, só os 4 bytes da §5 |
| R6 testes existentes | `teste_roundtrip_disco1.py` (35/35, com T5 ampliado), `teste_quebra.py`, `auditar_caixas.py`, `verificar.py` sem regressão |
| R7 aceitação no jogo | Disco 2 (nova ISO de teste, autorizada à parte): `_GSEN_0024A` com direita, esquerda e sem escolha, comparada à JP como nesta fase. Prólogo P1–P3 como referência do roteiro. Disco 1 (só com decisão sua): `BKIR_0107A` (Record 28), `EMAN_0015A` (R50), `EMAN_0041A` (R53) e `CKUR_0178A` (R30), que precisam dos Records de cenas anteriores (teste manual ou save de rota) |

## 7. Conferências

| Item | Resultado |
|---|---|
| ISOs temporárias | 3 geradas (JP, V4, V4 experimental), 3 apagadas (`registro_isos.tsv`); nenhuma `Oreimo_D2_f8_*` restante; as 13 ISOs anteriores intactas |
| ISO V4 | SHA-256 30f39ef4…85d5, 1.499.793.408 bytes (inalterada) |
| Entrega do Disco 1 | md5 53eab2987b900657fc51d702f92518aa (inalterada) |
| Cenas e protegidos | 29/29 iguais a `INTEGRACAO_V4/HASHES.tsv` |
| Construtor e ferramentas oficiais | Não alterados. Ferramentas novas ficaram em `testes/inspecao_v4_f8/`, como cópias: lançador, ferramenta de inspeção e roteiro |
| SAVEDATA do projeto (`build/ppsspp`) | Não usado; conferido depois de cada execução: inalterado (12 arquivos) |
| SAVEDATA descartável (`build/ppsspp_f8`) | Igual ao inicial em todas as execuções |

## 8. Pontos da Fase 7 superados por esta fase (os documentos antigos foram preservados sem edição)

* `DIAGNOSTICO_RECORDS.md`: "significado da contagem não determinado" → determinado (§2). "O EN é inconsistente na
  contagem" → o EN é consistente com a regra das falas (7/7).
* `PROPOSTA_CORRECAO_CONSTRUTOR.md`: a opção A recomendada e a regra de contagem pelo intervalo do destino ficam substituídas
  pela §5.
* `CENAS_PENDENTES.md` §4: em `BKIR_0107A`@217 as duas entradas são o mesmo Record 28 (contagens 0 e 4), e não dois lados
  diferentes.

## 9. Reprodução

`testes/inspecao_v4_f8/`: `rodar_ppsspp_f8.sh` (cópia do lançador; perfil descartável), `executar.sh` (execução +
conferência dos cartões), `iso_e_testes.sh` (gera uma ISO, testa e apaga), `ferramentas/iso_inspecao_pasta_d2_f8.py`,
`roteiros/janela_f8.py`, `ferramentas/excecoes.py`, `ferramentas/simular_correcao_f8.py`, e as execuções em `execucoes/`.
Os relatórios JSON e os registros dos cartões estão copiados nesta pasta.
