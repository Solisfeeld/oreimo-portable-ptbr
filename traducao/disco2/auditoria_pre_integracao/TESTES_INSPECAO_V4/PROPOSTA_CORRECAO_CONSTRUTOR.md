# Proposta de correção do construtor — 1301 com várias opções

Data: 2026-11-08 · **NÃO APLICADA**: aguarda autorização do Mike. Diagnóstico: `DIAGNOSTICO_RECORDS.md`.

## 1. Menor correção segura

Um único ponto de código em `ferramentas/oreimo_script.py`: remapear **todas** as opções do 1301, com a mesma regra já usada
(e já presente nas ISOs) para a 1ª opção. Blocos sem inserção continuam idênticos, porque o caminho `identity` de `build_obj` não muda.

```diff
 RANGE_FIELDS = {1301: (14, 18)}  # (início, quantidade)
+
+
+def range_fields(btype: int, raw) -> list[tuple[int, int]]:
+    """Pares (campo de destino, campo de contagem) de um bloco com janela.
+    1301: u32 +6 = n opções; opção k: +10+12k id do Record, +14+12k destino, +18+12k contagem
+    (FORMATOS §4; destino da opção 2 em +26 confirmado pelo patch EN do Disco 1, BKIR_0107A@217)."""
+    if btype != 1301:
+        return [RANGE_FIELDS[btype]] if btype in RANGE_FIELDS else []
+    n = _u32(raw, 6)
+    if n < 1 or 22 + 12 * (n - 1) > len(raw):
+        raise ValueError(f"1301 com nº de opções inválido: {n} (bloco de {len(raw)} bytes)")
+    return [(14 + 12 * k, 18 + 12 * k) for k in range(n)]
@@ def build_obj(o: Obj) -> bytes:
             if b.type in RANGE_FIELDS:
-                fs, fc = RANGE_FIELDS[b.type]
-                start, cnt = _u32(raw, fs), _u32(raw, fc)
-                ns = m(start)
-                struct.pack_into("<I", raw, fs, ns)
-                if cnt:
-                    struct.pack_into("<I", raw, fc, m(start + cnt) - ns)
+                for fs, fc in range_fields(b.type, raw):
+                    start, cnt = _u32(raw, fs), _u32(raw, fc)
+                    ns = m(start)
+                    struct.pack_into("<I", raw, fs, ns)
+                    if cnt:
+                        struct.pack_into("<I", raw, fc, m(start + cnt) - ns)
```

`RANGE_FIELDS` continua existindo (compatibilidade com quem o importa), mas todo uso passa por `range_fields()`. A mesma troca
precisa ser feita nos verificadores (§3), senão eles continuam cegos à 2ª opção.

Documentação: FORMATOS §4 (tabela de "blocos que guardam índices": 1301 = n opções × (id, destino, contagem)) e a docstring de
`oreimo_script.py`.

## 2. Decisão pendente: contagem da opção 2

O significado do campo de contagem (+18+12k) não foi determinado. O construtor já ajusta a contagem da 1ª opção quando uma
continuação cai dentro da janela. Há um precedente no Disco 1 entregue: `CKUR_0178A`@33, 3→4, sem registro de teste daquele ramo.

| Opção | Efeito em `_GSEN_0024A`@90 (opção 2) | Recomendação |
|---|---|---|
| A. Mesma regra da 1ª opção (o diff acima) | contagem 5 → 6 | **Recomendada**: coerente com o que já está nas ISOs para a 1ª opção; uma regra só para todas as opções |
| B. Remapear só o destino da opção ≥2 | contagem fica 5 | só se o teste no jogo mostrar que a contagem não deve mudar (e então a 1ª opção também estaria errada) |

Teste de jogo feito na Fase 7 (`DIAGNOSTICO_RECORDS.md` §5): no 1301@90, com a opção 2 e a contagem atual 5, a V4 percorreu o
ramo inteiro (147–156, inclusive a continuação V4@151) e voltou ao ponto equivalente ao JP. **A contagem 5 não teve efeito
visível**, e isso não decide entre A e B. A recomendação continua **A** (uma regra só, igual à da 1ª opção, que já está nas
ISOs). Se o Mike preferir o mínimo absoluto, B também corrige o defeito comprovado (destino do 1301@184). No 1301@184,
o teste de jogo **comprovou** que o destino errado pula o ramo.

## 3. Testes automatizados para impedir regressão (Disco 1 e Disco 2)

| Teste | Onde | O que faz |
|---|---|---|
| **R1** formato | `testes/teste_records_1301.py` (novo) | Para as duas ISOs JP: todo bloco 1301 tem `1 ≤ n` e tamanho `≥ 22+12(n−1)`; `range_fields` devolve n pares |
| **R2** inserção sintética | idem | Para **cada** cena com 1301 de 2+ opções (18 do Disco 1, 8 do Disco 2): insere uma continuação antes do destino de **cada** opção, constrói, confere todos os destinos e contagens pelo mapa e reverte, exigindo resultado byte a byte igual ao original |
| **R3** gabarito EN | idem | Disco 1: com as inserções reais do patch EN, `build_obj` tem de reproduzir os bytes do EN em `BKIR_0107A`@217 (e nos demais 1301 de 1 opção em que o EN é coerente) |
| **R4** dados emitidos | idem (`--iso`) | Lê uma ISO PT, obtém o mapa exato (`mapa_exato.py`: `build_scene` em memória, aceito só se o OBJ for byte a byte o da ISO) e confere **todas** as opções de **todos** os 1301, mais 702 e 1400. Deve rodar no pipeline de cada ISO de teste |
| T5 ampliado | `testes/teste_roundtrip_disco1.py` | A checagem de remapeamento passa a usar `range_fields` (todas as opções). Hoje compara só +14 |
| verificador final | `testes/verificar_recursos_finais.py` | `chave()` zera todos os campos de `range_fields`; `conferir_cena()` confere o alvo de **todas** as opções. Hoje só +14 |

Critério de aceitação: R1–R4 passam nos dois discos; `teste_roundtrip_disco1.py` continua 35/35; nas cenas sem inserção, o
OBJ reconstruído é byte a byte igual ao atual.

## 4. Efeito de aplicar (a autorizar separadamente)

| Disco | O que muda | Observação |
|---|---|---|
| 2 | Só o OBJ de `_GSEN_0024A`: 1301@184 opção 2, destino 250→251 (e, na opção A, 1301@90 opção 2, contagem 5→6). Todas as outras 268 cenas ficam byte a byte iguais (verificável por R4 + comparação de OBJ) | nova ISO de teste do Disco 2 (com autorização) |
| 1 | Só o OBJ de `BKIR_0107A`: 1301@217 opção 2, destino 465→466 | **A entrega (md5 53eab298…) não seria alterada sem decisão explícita.** Corrigir exige nova ISO do Disco 1 e nova conferência |

Teste no jogo depois da correção: dar o Record correto nos três pontos (`_GSEN_0024A`@90 e @184 com Record 54;
`BKIR_0107A`@217 com Record 28) e conferir que o ramo esperado aparece. Instruções em `CENAS_PENDENTES.md`.

## 5. Validação da proposta (simulação em memória; nada gravado)

`evidencias_records/scripts/proposta_teste.py` → `simulacao_correcao.txt`. O `build_obj` corrigido é usado só dentro do script.

| Verificação | Disco 1 | Disco 2 |
|---|---|---|
| Cenas reconstruídas com a correção | 299 | 269 |
| OBJ diferente do emitido hoje | **só BKIR_0107A** | **só _GSEN_0024A** |
| Índices inconsistentes depois da correção (702, 1400, todas as opções do 1301) | 0 | 0 |
| R2 sintético com a correção (inserção antes do destino de cada opção) | 18/18, reversão 18/18 | 8/8, reversão 8/8 |
| R2 sintético com o `build_obj` **atual** | **0/18** | **0/8** (o teste detecta o defeito) |
| Gabarito EN (`gabarito_en_disco1.txt`) | atual 119/124 → corrigido 120/124 (as 4 restantes são inconsistências do EN, §3 do diagnóstico) | — (EN não inseriu blocos) |
