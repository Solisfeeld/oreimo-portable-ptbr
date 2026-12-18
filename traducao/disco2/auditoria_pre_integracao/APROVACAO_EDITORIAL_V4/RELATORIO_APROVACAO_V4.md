# Relatório de Aprovação Editorial — V4 (Disco 2)

Data: 2026-11-08

---

## 1. Inventário verificado

O TSV `DIFERENCAS_V4_VS_TRABALHO.tsv` contém exatamente **43 alterações distintas**, distribuídas em **26 cenas**.

| Origem | Quantidade |
|---|---:|
| V3_HERDADA (revisão anterior) | 37 |
| V4_NOVA (correções adicionais) | 6 |
| **Total** | **43** |

### Divergência resolvida: contagem de cenas não testadas

O resumo anterior indicava "18 cenas para as 30 alterações pendentes" mas listava 22 identificadores. A contagem correta, verificada chave a chave:

- **3 cenas testadas visualmente** (CKUR_0018A, FAYA_0027A, GSEN_0028A): **13 alterações**
- **23 cenas não testadas visualmente**: **30 alterações**
- **Total: 26 cenas, 43 alterações**

O erro vinha de uma contagem que confundia "cenas afetadas" com "cenas não testadas" e omitia CKUR_0017B, CKUR_0018B e outras da lista.

---

## 2. Classificação editorial das 43 alterações

Cada alteração foi analisada comparando o japonês original, o PT anterior, o PT proposto e o contexto das falas adjacentes.

| Classificação | Quantidade | Descrição |
|---|---:|---|
| **INDISPENSÁVEL** | 21 | Corrige erro demonstrável de significado, referência, gramática ou convenção do projeto |
| **RECOMENDADA** | 18 | Melhora claramente a fidelidade ou naturalidade sem ser indispensável |
| **OPCIONAL** | 4 | Preferência de estilo, com a versão anterior também aceitável |
| **NÃO RECOMENDADA** | 0 | |
| **CONFERÊNCIA HUMANA** | 0 | |
| **Total** | **43** | |

### Verificação visual no PPSSPP

| Situação | Alterações |
|---|---:|
| Confirmadas visualmente (capturas OK) | 13 |
| Não testadas (cenas inacessíveis pelo prólogo) | 30 |
| Com problemas técnicos (largura, linhas, acentos) | 0 |

---

## 3. Detalhamento das 21 alterações indispensáveis

Estas corrigem erros verificáveis — significado alterado, gramática errada, convenção do projeto violada ou sujeito incorreto.

| # | Cena | @idx | Tipo de erro | Resumo |
|---|---|---:|---|---|
| 1 | _CKUR_0017B | 75 | significado | うけた (recebeu) traduzido como "possuía" |
| 3 | _CKUR_0018A | 64 | significado | 理性 (autocontrole) traduzido como "sanidade" |
| 8 | _CKUR_0018A | 92 | omissão | も (também) omitido — reciprocidade perdida |
| 14 | _FAYA_0002A | 121 | omissão | でござるか (marca registrada da Saori) omitido |
| 16 | _FAYA_0027A | 75 | convenção | Reticências: 4 chars JP → 3 pontos PT (regra: 6 pontos) |
| 17 | _FAYA_0027A | 77 | acréscimo | "não" acrescentado — negativa ausente no JP |
| 18 | _FAYA_0027A | 81 | gramática + acréscimo | "costa" (litoral) em vez de "costas" (corpo) + "Que distração!" inexistente |
| 19 | _FAYA_0027A | 83 | convenção | Reticências: 8 chars JP → 3 pontos PT (regra: 6 pontos) |
| 20 | _FAYA_0032A | 57 | omissão | もう (mais) omitido — nuance temporal perdida |
| 21 | _GSEN_0001T | 54 | omissão | Negativa ません omitida — sentido invertido |
| 23 | _GSEN_0003A | 55 | erro de tradução | 部長 (presidente de clube) traduzido como "Diretor" |
| 25 | _GSEN_0005T | 65 | gramática | "elas" para referente masculino (peitos = eles) |
| 29 | _GSEN_0009T | 163 | convenção | ｗｗｗ → "rsrs" (regra GLOSSÁRIO: kkk) |
| 30 | _GSEN_0013T | 124 | significado | Passiva (触られたり) traduzida como consentimento ("deixa tocarem") |
| 31 | _GSEN_0014G | 1 | omissão | 肉欲 (desejo carnal) → "Desejo Sincero" — "carnal" omitido |
| 34 | _GSEN_0025A | 156 | acréscimo | 見てる (olhando) → "secando" (gíria BR inexistente no JP) |
| 37 | _GSEN_0028A | 280 | omissão | まだ (ainda) e ？ (tom) omitidos — contraste temporal perdido |
| 38 | _KIFK_0003A | 86 | significado | ドキドキ (nervoso) traduzido como "excitado" |
| 39 | _KIFK_0007A | 120 | gramática | ロリコン (conceito singular) → "as lolicons" (plural pessoas) |
| 41 | _LTAM_0001A | 354 | sujeito errado | Sujeito = Kirino (ela), traduzido como "você" |
| 43 | _LTAM_0003A | 1 | gramática | Mesmo que #39 — consistência ロリコン万歳 |

### Categorias dos erros indispensáveis

| Tipo | Qtd | Exemplos |
|---|---:|---|
| Significado alterado | 5 | うけた, 理性, 触られたり, ドキドキ, 見てる |
| Omissão de elemento JP | 6 | も, でござる, もう, ません, 肉, まだ/？ |
| Gramática PT-BR | 3 | costa→costas, elas→eles, lolicons→lolicon |
| Acréscimo inexistente no JP | 3 | "não", "Que distração!", "secando" |
| Convenção GLOSSÁRIO violada | 3 | reticências ×2, ｗｗｗ→rsrs |
| Sujeito errado | 1 | Kirino→você |

---

## 4. Detalhamento das 18 alterações recomendadas

Melhoram a fidelidade ou a naturalidade sem corrigir um erro absoluto.

| # | Cena | @idx | Resumo |
|---|---|---:|---|
| 4 | _CKUR_0018A | 65 | このまま→"Assim..." (reordenação + いい→bom, não ótimo) |
| 5 | _CKUR_0018A | 70 | 見て？→"olha para cá?" (pedido direto, não pergunta indireta) |
| 6 | _CKUR_0018A | 73 | Reordenação sintática para fluxo natural |
| 7 | _CKUR_0018A | 78 | Remoção de causalidade acrescentada ("então") |
| 9 | _CKUR_0018B | 73 | Mesma frase que #4, coerência entre cenas paralelas |
| 10 | _CKUR_0018B | 80 | Mesma frase que #5, coerência |
| 11 | _CKUR_0018B | 85 | "sentia vindo"→"vinha" + "quase perdia" (concisão) |
| 13 | _DSAO_0031A | 70 | Reticências→travessão (pontuação JP = ――, não ……) |
| 15 | _FAYA_0027A | 65 | 手つき→"mãos se movem" + Onii-san restaurado |
| 22 | _GSEN_0002A | 51 | 手取り足とり→"passo a passo" (não "mão na massa") |
| 24 | _GSEN_0003A | 67 | "veterano Kosaka"→"Kousaka-senpai" + plural |
| 26 | _GSEN_0003A | 69 | "veterano"→"senpai" (consistência terminológica) |
| 27 | _GSEN_0006A | 93 | "a gente se atrapalhou"→"tropecei" + "ecchi" |
| 32 | _GSEN_0022A | 28 | "meu irmão"→"maninho" (precedente em cena vizinha) |
| 33 | _GSEN_0023A | 77 | 色めき立つ→"alvoroçadas" (não "excitadas") |
| 35 | _GSEN_0027E | 13 | "cronômetro"→"contagem" (カウント ≠ cronômetro) |
| 36 | _GSEN_0028A | 279 | 揉む→"apertar" (consistência com @280) |
| 40 | _LTAM_0000A | 164 | "irmãs dela"→"irmãzinhas" (consistência com @162) |

---

## 5. Detalhamento das 4 alterações opcionais

Preferência de estilo, ambas as versões aceitáveis.

| # | Cena | @idx | Resumo |
|---|---|---:|---|
| 2 | _CKUR_0017B | 88 | Remove "a única coisa" — acréscimo interpretativo menor |
| 12 | _CKUR_0020T | 67 | Remove "quer dizer que" e artigo — simplificação mínima |
| 28 | _LTAM_0000A | 138 | Remove artigo "A" antes de nomes — ambos aceitáveis |
| 36 | _GSEN_0027E | 15 | "nem mais um número"→"a contagem" — simplificação mínima |

---

## 6. Pendências separadas (fora das 43)

### 6a. 店員 — gênero do atendente (_FAYA_0028A)

**Esclarecimento:** o documento de transferência indicava incorretamente que a questão de 店員 estava em `_GSEN_0003A @55` e `_GSEN_0027E @13`. Essas são mudanças V4 normais (部長→Presidente e カウント→contagem). A pendência real de 店員 está em **`_FAYA_0028A @54/@55/@56/@61/@69/@73/@74`**.

| Dado | Conteúdo |
|---|---|
| JP | 店員 / 店員さん — sem marcador de gênero |
| EN @74 | "as she retreated" — usa "she" |
| Fala @56 | ねぇ — inconclusivo |
| Fala @61 | かい — inconclusivo |
| PT atual | "o vendedor" / "ele" (masculino) |
| Falante no consolidado | "Atendente (GENERO NAO DETERMINADO)" |
| Áudio | Voice IDs 10752-10755 — dentro do RES.DAT, não extraídos |

**Situação:** sem acesso ao áudio, a questão permanece em aberto. O EN escolheu "she" mas pode ser interpretação do tradutor. O JP não fornece marcadores definitivos. A decisão cabe ao Mike, idealmente ouvindo o áudio no PPSSPP (ISO JP, cena _FAYA_0028A, blocos @54-@73).

**Esta pendência não faz parte das 43 correções V4 e não é necessária para aprovar a V4.**

### 6b. "mana" vs "maninha" (_DSAO_0019A @124)

| Dado | Conteúdo |
|---|---|
| JP | お姉ちゃん大好き (amo a minha onee-chan) |
| Falante | Kaori (irmã mais velha) pede para Saori dizer que ama a irmã mais velha |
| PT atual | "eu amo a minha maninha" |
| PT proposto | "eu amo a minha mana" |
| Justificativa | "Maninha" pode conotar irmã mais nova (diminutivo); "mana" é neutro |

**Situação:** a correção está em `CORRECAO_SEPARADA_DSAO_0019A.tsv`, fora do consolidado de 2610 linhas. A unidade já está integrada no arquivo de cena com "maninha" (ST: rev1). A decisão é do Mike.

**Análise adicional:** em PT-BR, "maninha" pode ser diminutivo carinhoso sem implicação de idade (ex.: "oi, maninha" entre amigas de qualquer idade). No entanto, na hierarquia familiar, "maninha" pode sugerir irmã menor, enquanto o JP se refere explicitamente a お姉ちゃん (irmã mais velha). "Mana" evita a ambiguidade. A classificação seria **RECOMENDADA** — não é erro, mas "mana" é mais seguro.

---

## 7. Decisões que o Mike precisa tomar

### Bloco A — As 43 correções V4

O Mike pode aprovar em bloco ou individualmente:

**Opção 1 — Aprovar todas as 43.** Nenhuma foi classificada como NÃO RECOMENDADA. As 21 indispensáveis corrigem erros verificáveis; as 18 recomendadas melhoram a fidelidade; as 4 opcionais são neutras.

**Opção 2 — Aprovar por categoria.** Aceitar as 21 indispensáveis (mínimo recomendado), depois decidir sobre as 18 recomendadas e as 4 opcionais separadamente.

**Opção 3 — Revisar individualmente.** A tabela `TABELA_APROVACAO_43.tsv` permite avaliar cada alteração com JP, PT anterior, PT proposto e justificativa lado a lado.

### Bloco B — Pendências separadas

| # | Decisão | Ação se aprovada |
|---|---|---|
| 1 | 店員: masculino, feminino ou neutro? | Alterar @55, @69, @74 em _FAYA_0028A |
| 2 | "maninha" → "mana" em _DSAO_0019A @124? | Aplicar `CORRECAO_SEPARADA_DSAO_0019A.tsv` |

### Bloco C — Próximos passos após aprovação

1. Integrar as correções aprovadas nos arquivos de cena oficiais
2. Testar visualmente as 30 alterações não conferidas (via checkpoints ou ISOs de inspeção adicionais)
3. Build da ISO final do Disco 2
4. Verificação completa pelo Mike no PPSSPP

---

## 8. Arquivos entregues

| Arquivo | Conteúdo |
|---|---|
| `TABELA_APROVACAO_43.tsv` | 43 linhas: JP, PT anterior, PT V4, classificação, justificativa, origem, visual |
| `CORRECOES_INDISPENSAVEIS.tsv` | 21 alterações indispensáveis |
| `MELHORIAS_OPCIONAIS.tsv` | 22 alterações recomendadas + opcionais |
| `CORRECOES_NAO_RECOMENDADAS.tsv` | 0 (arquivo vazio com cabeçalho) |
| `PENDENCIAS_HUMANAS.tsv` | 0 (arquivo vazio com cabeçalho) |
| `RELATORIO_APROVACAO_V4.md` | Este relatório |
