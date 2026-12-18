# Verificação de Conteúdo — ISO de Teste V4 Disco 2

Data: 2026-11-08
ISO: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`
SHA-256: `30f39ef4b5c2662c02e1f8760ad24b8db7a284c6b028b7e690b419e0758485d5`

---

## 1. Método

Extraiu-se o RES.DAT da ISO de teste via `isofs.read_file`, carregou-se com `ResDat()`, e para cada uma das 43 entradas:
1. Obteve-se o OBJ da cena (`res.obj(scene_name)`)
2. Fez-se parse (`parse_obj`)
3. Comparou-se o texto no bloco `@idx` com `traducao_final_proposta` (normalizado: `＿`→espaço, speaker `Nome「...」` removido)

## 2. Resultado Geral

| Item | Valor |
|---|---|
| Entradas verificadas | **43** |
| Texto correto (match exato) | **42** |
| Texto presente com offset | **1** |
| Texto ausente ou errado | **0** |

**Todas as 43 traduções estão presentes na ISO.**

## 3. Entradas Críticas (verificação individual)

| # | Cena | @idx | Verificação | Detalhe |
|---|---|---|---|---|
| 11 | _CKUR_0018B | 85 | ✓ | Marcador `＿` presente (quebra de linha forçada) |
| 39 | _KIFK_0007A | 120 | ✓ | Tag `｛150：Viva os lolicons!!!｝` intacta |
| 43 | _LTAM_0003A | 1 | ✓ | Título `Viva os lolicons!` (minúscula) |
| 24 | _GSEN_0003A | 67 | ✓ | Retradução com `meu irmão` presente |

## 4. Nota sobre #27 (_GSEN_0006A @93)

O OBJ da ISO de teste tem 148 blocos (vs 147 no JP original). A tradução da entrada #27 está no bloco @94 do OBJ (em vez de @93), deslocada +1 por um bloco extra pré-existente na cena. Causa: a tradução do bloco JP @92 (「それにしても、俺と瀬菜って...」→ "Mesmo assim, sinto que entre mim e a Sena...") criou um bloco adicional no OBJ PT.

**Isto é comportamento normal do pipeline de build**, não um erro da integração V4. O texto da entrada #27 está correto e presente:
- Esperado: "Outro dia tropecei e rolou aquele evento meio ecchi, e hoje fui falar com ela quando ela estava preocupada."
- No OBJ @94: ✓ (texto idêntico, com `＿` de quebra automática)

A exibição no jogo segue a sequência dos blocos, então o texto aparece no momento correto. Confirmar no PPSSPP.

## 5. Verificação de fontes do build

| Item | Status |
|---|---|
| Fonte dos textos | Arquivos de cena (`traducao/disco2/cenas/`) ✓ |
| Consolidado (TSV) NÃO usado | Confirmado (construir.py lê só cenas) ✓ |
| Flag `--base-jp` | Usada (Disco 2 não tem EBOOT EN) ✓ |
| ISO JP original | Preservada (não modificada) ✓ |
| Fonte tipográfica | `build/fonte/fonte_aprovada.pgf` (1.476.536 bytes) ✓ |

## 6. Cenas na ISO

Total de cenas no RES.DAT: **269**
