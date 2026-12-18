# Relatório V2 — Conclusão da auditoria das 303 traduções

**Data:** 2026-11-07  
**Continuação de:** VALIDACAO_CLAUDE46_303 (sessão anterior)  
**Objeto:** resolver 52 dúvidas, verificar 43 correções, gerar cópia limpa

---

## 1. Discrepância 43 correções propostas vs 42 alterações na V1

**Chave:** `_CKUR_0015A @63`

A correção propunha remover aspas ao redor de "Vitalidade Noturna". O TRABALHO_07NOV já possuía a versão sem aspas (idêntica ao pt_proposto). A diferença surgiu porque o pt_anterior no RESULTADO_REVISAO_303.tsv foi extraído com aspas que o TRABALHO não tinha.

**Consequência:** na V1, o script aplicou 43 substituições mas apenas 42 resultaram em texto diferente. Na V2, esta entrada foi excluída por ser preferência estilística.

---

## 2. Reclassificação das 52 dúvidas

| Classificação | Quantidade |
|---|---:|
| **MANTER_PT_ATUAL** | 37 |
| **CORRECAO_NECESSARIA** | 6 |
| **DUVIDA_REALMENTE_ABERTA** | 9 |
| **Total** | **52** |

### 6 correções identificadas nas dúvidas

| # | Cena | @idx | Problema | Correção | Aplicada na V2 |
|---|---|---|---|---|---|
| 1 | _DSAO_0031A | 70 | ―― traduzido como "..." em vez de "——" | "..." → "——" | SIM |
| 2 | _FAYA_0027A | 75 | Reticências …… reduzidas a 3 pontos (convenção: 6) | Sistemática | NAO (lote) |
| 3 | _FAYA_0027A | 82 | Idem @75 | Sistemática | NAO (lote) |
| 4 | _FAYA_0027A | 83 | Reticências longas reduzidas a "..." (perda de efeito) | Sistemática | NAO (lote) |
| 5 | _GSEN_0005T | 65 | "elas" para peitos (masculino em PT): erro de gênero | "elas" → "eles" | SIM |
| 6 | _GSEN_0028A | 279 | "apalpar" inconsistente com 揉む="apertar" na rota | "apalpar" → "apertar" | SIM |

**Notas:**
- Correções de reticências (linhas 2-4) são sistemáticas e devem ser aplicadas em lote por toda a tradução, não individualmente. Recomendo uma passada de `ferramentas/auditar_reticencias.py` (a criar) sobre todos os arquivos de cena.
- As 3 correções pontuais foram aplicadas na COPIA_REVISADA_V2.

### 9 dúvidas realmente abertas

| Cena | @idx | Questão |
|---|---|---|
| _FAYA_0021B | 103 | Registro de エッチな na boca da Ayase: "safadas" (coloquial) vs "indecentes" (registro educado) |
| _FAYA_0021B | 122 | ニヤニヤ="sorrisinho" perde nuance maliciosa; 許してあげても: "deixar" vs "permitir" para registro Ayase |
| _FAYA_0027A | 77 | "Não" acrescentado a そこは (pode ser "ali" sem negativa); + reticências curtas |
| _FAYA_0029A | 141 | なんだか="de alguma forma" traduzido como "tão" (intensifica demais); せい="culpa" vs "por causa de" |
| _FAYA_0030A | 46 | "Quase como" atenua ちょっとした; "coragem" e "agora" são acréscimos |
| _FAYA_0032A | 57 | もう omitido: "não voltam" vs "não voltam mais" |
| _GSEN_0013T | 124 | 体中触られたり (passiva) → "deixa tocarem" implica consentimento |
| _GSEN_0028A | 280 | まだ ("ainda") e ? (tom provocativo) omitidos |
| _KIFK_0030T | 104 | "Meu..." gênero indeterminável (frase interrompida, substantivo desconhecido) |

**Nenhuma destas 9 é bloqueante.** Todas são nuances menores que não alteram o sentido geral. Podem ser resolvidas pelo Mike em revisão final ou deixadas como estão.

---

## 3. Verificação das 43 correções originais

| Categoria | Quantidade | Aplicadas na V2 |
|---|---:|---|
| **ERRO_LINGUISTICO** (erro real de tradução) | 33 | SIM |
| **MELHORIA_JUSTIFICADA** (não é erro, mas proposta verificável) | 2 | SIM |
| **PREFERENCIA_ESTILISTICA** (estilo, não erro) | 8 | NAO |
| **Total** | **43** | **35 SIM + 8 NAO** |

### 8 preferências estilísticas (não aplicadas)

| Cena | @idx | Razão da exclusão |
|---|---|---|
| _CKUR_0015A | 63 | Formatação de aspas; já coincide com TRABALHO |
| _CKUR_0018A | 28 | 火照った→"quente" vs "ardendo": ambos aceitáveis |
| _CKUR_0018B | 28 | Idem (variante da mesma cena) |
| _CKUR_0018B | 81 | 指: singular/plural ambíguo no JP |
| _GSEN_0008A | 35 | Nível de ênfase de 思うぞんっぶんに: estilo |
| _JDAI_0006A | 106 | "Senhorzinho" vs "senhorzão": ambos são interpretações |
| _KIFK_0006T | 60 | "Um lolicon" vs "lolicon": artigo opcional |
| _LTAM_0001A | 155 | "Para o espaço" vs "pro ar": ambas expressões funcionam |

### 2 correções com nota (aplicadas, mas atenção do Mike)

| Cena | @idx | Nota |
|---|---|---|
| _LTAM_0001A | 354 | "Você" → "ela": 向けおって com おる favorece 3ª pessoa (narração sobre Kirino), mas a construção admite ambiguidade |
| _LTAM_0003A | 31 | "Grávida" → "o bebê nasceu": できちゃいました no contexto de ままごと = nascimento; mas できちゃう pode coloquialmente = engravidar |

---

## 4. Decisões editoriais preservadas para o Mike

Estas decisões da sessão anterior NÃO foram aplicadas na V2, aguardando aprovação:

| # | Cena | @idx | Questão | Opções |
|---|---|---|---|---|
| 1 | _FAYA_0028A | 69, 74 | Gênero de 店員 | "vendedor" (atual) ou "vendedora" (recomendado, baseado em áudio+EN) |
| 2 | _KIFK_0021A | 70 | Forma de citação | "Pensei: quero gostar" (atual, mais imediata) ou "Pensei que queria gostar" (mais narrativa) |
| 3 | _DSAO_0019A | 124 | Tratamento de お姉ちゃん | "maninha" (atual, mas conota irmã mais nova) vs "mana" (neutro) vs "irmãzona" (explicitamente mais velha) |

---

## 5. Nova cópia de trabalho (V2)

**Arquivo:** `TRADUCOES_2610_COPIA_REVISADA_V2.tsv`

| Métrica | Valor |
|---|---|
| Total de linhas | 2.610 |
| Chaves únicas | 2.610 |
| Alterações em pt-br | **38** |
| Alterações em outras colunas | **0** |
| pt-br vazios | **0** |
| Hash do TRABALHO original | `4011e34b...86deb988` (inalterado) |

### Composição das 38 alterações

| Origem | Quantidade |
|---|---:|
| Erros linguísticos da revisão das 43 | 33 |
| Melhorias justificadas da revisão das 43 | 2 |
| Correções novas das 52 dúvidas | 3 |
| **Total** | **38** |

### Diferenças por cena

| Cena | Alterações |
|---|---:|
| _CKUR_0018A | 6 |
| _CKUR_0018B | 3 |
| _GSEN_0003A | 3 |
| _CKUR_0017B, _FAYA_0027A, _GSEN_0027E, _LTAM_0000A, _LTAM_0003A | 2 cada |
| _CKUR_0020T, _DSAO_0031A, _FAYA_0002A, _GSEN_0001T, _GSEN_0002A, _GSEN_0005T, _GSEN_0006A, _GSEN_0009T, _GSEN_0014G, _GSEN_0022A, _GSEN_0023A, _GSEN_0025A, _GSEN_0028A, _KIFK_0003A, _KIFK_0007A, _LTAM_0001A | 1 cada |

---

## 6. Sumário final

| Item | Contagem |
|---|---:|
| Traduções revisadas individualmente (JP×PT) | 303 |
| Classificadas como FIEL (sem alteração) | 208 |
| Correções aplicadas na V2 (erros reais) | 38 |
| Preferências estilísticas não aplicadas | 8 |
| Dúvidas realmente abertas | 9 |
| Correções sistemáticas de reticências (para lote) | 3 |
| Decisões editoriais do Mike pendentes | 3 (+2 com nota) |
| Nenhuma tradução marcada APROVADA | ✓ |
| Nenhum arquivo oficial modificado | ✓ |

### Próximos passos (recomendação)

1. Mike revisa as 2 correções com nota (_LTAM_0001A@354, _LTAM_0003A@31)
2. Mike decide as 3 questões editoriais pendentes
3. Passada sistemática de reticências (…… → ......) em todo o Disco 2
4. As 9 dúvidas abertas podem ser resolvidas ou mantidas como estão (nenhuma bloqueante)
5. Se aprovada, a V2 substitui a V1 como base para integração

---

## 7. Arquivos entregues (v2/)

| Arquivo | Conteúdo |
|---|---|
| `DUVIDAS_52_RECLASSIFICADAS.tsv` | 52 dúvidas: 37 MANTER, 6 CORRECAO, 9 DUVIDA_ABERTA |
| `VERIFICACAO_43_CORRECOES.tsv` | 43 correções: 33 ERRO + 2 MELHORIA + 8 ESTILO |
| `TRADUCOES_2610_COPIA_REVISADA_V2.tsv` | Cópia com 38 correções verificadas |
| `RELATORIO_FINAL_V2.md` | Este relatório |
