# Relatório de Build — ISO de Teste V4 Disco 2

Data: 2026-11-08

---

## 1. Resumo

| Item | Valor |
|---|---|
| ISO | `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` |
| Tamanho | 1.499.793.408 bytes (1,4 GB) |
| SHA-256 | `30f39ef4b5c2662c02e1f8760ad24b8db7a284c6b028b7e690b419e0758485d5` |
| Comando | `python3 ferramentas/construir.py --disco 2 --base-jp --saida build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` |
| Status | **Build concluído com sucesso** |

---

## 2. Pré-requisitos verificados

| Verificação | Resultado |
|---|---|
| 43 traduções nos arquivos de cena | ✓ 43/43 presentes |
| Fonte do texto = cenas (não consolidado) | ✓ `construir.py` lê só de `traducao/disco2/cenas/` |
| Flag `--base-jp` para Disco 2 | ✓ Usada (EBOOT EN não existe) |
| ISO JP original preservada | ✓ Não modificada |
| Arquivos protegidos intactos | ✓ consolidado, pendentes, reservadas — hashes inalterados |
| Fonte tipográfica | ✓ `build/fonte/fonte_aprovada.pgf` (1.476.536 bytes) |

---

## 3. Verificação de conteúdo (pós-build)

Extração e análise do RES.DAT da ISO de teste:

| Item | Resultado |
|---|---|
| Cenas no RES.DAT | 269 |
| 43 traduções presentes no OBJ | **43/43** |
| Match exato por índice | 42/43 |
| Presente com offset (pré-existente) | 1/43 (#27, offset +1) |
| Entradas críticas verificadas | 4/4 |

### Entradas críticas

- **#11** `_CKUR_0018B @85`: marcador `＿` presente e funcional ✓
- **#39** `_KIFK_0007A @120`: tag `｛150：Viva os lolicons!!!｝` intacta ✓
- **#43** `_LTAM_0003A @1`: título `Viva os lolicons!` (minúscula) ✓
- **#24** `_GSEN_0003A @67`: retradução "com meu irmão" correta ✓

---

## 4. O que esta ISO contém

- Todas as traduções existentes do Disco 2 (cenas já traduzidas antes da V4)
- **43 novas traduções da integração V4** nos 26 arquivos de cena modificados
- Textos do sistema (envpsp) em PT-BR
- Fonte tipográfica aprovada com suporte a acentos

## 5. O que esta ISO NÃO é

- **NÃO** é versão final de distribuição
- **NÃO** contém correções das pendências externas (店員, maninha/mana)
- **NÃO** teve validação visual no PPSSPP
- **NÃO** deve ser publicada nem distribuída

---

## 6. Entregáveis desta pasta

| Arquivo | Descrição |
|---|---|
| `RELATORIO_BUILD_V4.md` | Este relatório |
| `HASH_ISO_TESTE.tsv` | SHA-256 e tamanho da ISO |
| `VERIFICACAO_CONTEUDO_ISO.md` | Detalhes da verificação OBJ dentro da ISO |
| `PLANO_TESTES_PPSSPP_43.md` | Plano de testes para as 43 entradas |
| `RESULTADOS_TESTES_PPSSPP.md` | Status dos testes (43/43 pendentes) |

---

## 7. Próximos passos

1. Mike autoriza execução de testes no PPSSPP
2. Testes automáticos (oráculo + capturas) nas 26 cenas
3. Teste visual manual das entradas críticas (#24, #27, #39, #43)
4. Conferência de áudio/sincronia pelo Mike
5. Decisão sobre pendências externas
6. Quando tudo aprovado: build da ISO final de entrega
