# Relatório da Revisão Linguística Independente — Claude Opus 4.6

**Data:** 2026-11-07  
**Revisor:** Claude Opus 4.6 (modelo claude-opus-4-6)  
**Objeto:** 303 traduções JP→PT-BR do Disco 2, 6 traduções antigas e 18 decisões linguísticas  
**Ponto de partida:** RESULTADO_REVISAO_303.tsv (todas classificadas como REVISAO_HUMANA_NECESSARIA pela sessão anterior)

---

## 1. Resumo executivo

| Classificação | Quantidade | % |
|---|---:|---:|
| **FIEL** (PT corresponde ao JP, sem alteração) | 208 | 68,6% |
| **CORRECAO_PROPOSTA** (erro real identificado, correção proposta) | 43 | 14,2% |
| **DUVIDA** (nuance menor, formatação ou ambiguidade — sem erro bloqueante) | 52 | 17,2% |
| **REVISAO_HUMANA_NECESSARIA** | 0 | 0% |
| **Total** | **303** | **100%** |

### Comparação com a classificação anterior

A sessão anterior (Claude Sonnet, 07/11) classificou **todas** as 303 como `REVISAO_HUMANA_NECESSARIA` sem realizar comparação JP×PT, citando limitação de conteúdo. Esta revisão conferiu cada unidade linguisticamente.

### Sobre os arquivos de verificação do ChatGPT

Os três arquivos mencionados no briefing (`VERIFICACAO_JP_PT_303_POR_CHAVE.tsv`, `CORRECOES_E_DUVIDAS_303.tsv`, `RELATORIO_VERIFICACAO_JP_PT_303.md`) **não foram encontrados no disco** do projeto. A revisão foi feita inteiramente a partir do RESULTADO_REVISAO_303.tsv e dos arquivos de cena. A coluna `resultado_chatgpt` nos resultados está marcada como "N/A (arquivo não disponível)".

---

## 2. Correções propostas (43)

As 43 correções cobrem:

### Erros de tradução (semânticos)
- **理性→"sanidade"** (_CKUR_0018A @64): deveria ser "autocontrole" (capacidade de se conter, não saúde mental)
- **背中→"costa"** (_FAYA_0027A @81): deveria ser "costas" (plural, parte do corpo); "costa" = litoral
- **部長→"Diretor"** (_GSEN_0003A @55 e cenas relacionadas): deveria ser "Presidente" (do clube escolar)
- **ドキドキ→"excitado"** (_KIFK_0003A @86): deveria ser "nervoso" (coração acelerado, não excitação sexual)
- **うけた→"possuía"** (_CKUR_0017B @75): deveria ser "recebeu" (o poder foi APLICADO nela)
- **できちゃいました→"Eu tô grávida"** (_LTAM_0003A @31): deveria ser "nasceu um bebê" ou "temos um bebê" (Tamaki na brincadeira de casinha)
- **cronômetro** (_GSEN_0027E @13): quebra a metáfora de "contagem regressiva" (カウントダウン)
- **"meliante"** (_GSEN_0025A @70): meliante = criminoso, não イチャイチャ (trocar carinhos) — erro lexical grave, já corrigido na cópia de trabalho

### Acréscimos não presentes no JP
- "Que distração!" em _FAYA_0027A @81 (って違う = "espera, não!")
- "a única coisa" em _CKUR_0017B @88
- "é necessária" em _CKUR_0018A @78
- "Pai," repetido em _KIFK_0022A @98 (vocativo já presente em @97)

### Problemas de sujeito/pronome
- も (também) omitido em _CKUR_0018A @92
- "a mim" acrescentado onde o JP não tem

### Registro / vocabulário
- いいじゃない traduzido como negativa invertida em vez de afirmação suave (_CKUR_0018A @65, @73 e variantes em 0018B)
- こっちを見て? traduzido como pergunta indireta em vez de pedido direto (_CKUR_0018A @70, 0018B @80)
- でござるか de Saori apagado em _FAYA_0002A @121
- "Viva as lolicons" → "Viva o lolicon" (conceito, não grupo de pessoas — _KIFK_0007A @120, _LTAM_0003A @1)
- Artigo antes de nomes contrariando o GLOSSÁRIO (_LTAM_0000A @138)

### Técnicas
- = (U+003D) → ＝ (U+FF1D) em _GSEN_0009T @184 (o primeiro não existe na fonte do jogo)

### Distribuição por cena
- _CKUR_0018A/B: 12 correções (a cena mais afetada — arco do afrodisíaco)
- _GSEN_*: 10 correções (várias cenas, principalmente 部長 e terminologia)
- Demais: 21 correções distribuídas em 14 cenas

---

## 3. Dúvidas restantes (52)

As 52 dúvidas são predominantemente:
- **Formatação de reticências** (…… → "..." vs "......"): 15-20 casos
- **Nuances de registro menores**: tom ligeiramente diferente do personagem, sem erro de sentido
- **Ambiguidades de sujeito** preserváveis: casos onde o JP omite sujeito e o PT fez uma escolha razoável
- **Nenhuma dúvida bloqueante**: todas permitem seguir sem perda de fidelidade

Cenas com mais dúvidas: _FAYA_0027A (6), _GSEN_0028A (5), _GSEN_0016A (4), _GSEN_0025A (4).

---

## 4. Revisão das 6 entradas antigas

| Cena | @idx | Resultado | Nota |
|---|---|---|---|
| _DSAO_0005A | 96 | **FIEL** | "Que safado" captura エッチなんですから |
| _DSAO_0005A | 122 | **FIEL** | "Nada de safadeza, ouviu?" fiel a なしですわよ？ |
| _DSAO_0006A | 116 | **FIEL** | "jogo erótico" = エッチなゲーム |
| _DSAO_0006A | 132 | **FIEL** | Gaguejo + protesto corretos |
| _GSEN_0029E | 37 | **FIEL** | Ameaça jocosa preservada |
| _GSEN_0029E | 53 | **FIEL** | Duplo sentido de 胸を張って criativo |

**Resultado:** as 6 traduções são fiéis. Nenhuma correção necessária.

---

## 5. Verificação das 18 decisões linguísticas

Todas as 18 recomendações da sessão anterior foram conferidas contra o JP.

| # | Chave | Resultado anterior | Verificação Claude 4.6 | Concordância |
|---|---|---|---|---|
| 1 | _BKIR_0026A @156 | ACEITAR | **CONFIRMO** — 実際 = "mesmo" fiel | SIM |
| 2 | _CKUR_0000A @139 | ACEITAR (opcional) | **CONFIRMO** — ambas fiéis | SIM |
| 3 | _GSEN_0009T @184 | ACEITAR (necessária) | **CONFIRMO** — ＝ vs = técnica | SIM |
| 4 | _GSEN_0025A @70 | ACEITAR | **CONFIRMO** — "chamego" fiel, "meliante" erro | SIM |
| 5 | _FAYA_0000A @140 | MANTER | **CONFIRMO** — sujeito é a Ayase | SIM |
| 6 | _FAYA_0006G @38 | ACEITAR | **CONFIRMO** — "pelo menos metade" preserva 少なくとも | SIM |
| 7 | _FAYA_0014A @32 | ACEITAR | **CONFIRMO** — "garota séria" = caráter, não atitude | SIM |
| 8 | _FAYA_0028A @69 | RECOMENDADA | **CONFIRMO COM RESSALVA** — vendedora baseado em áudio+EN | SIM* |
| 9 | _FAYA_0028A @74 | RECOMENDADA | **CONFIRMO COM RESSALVA** — idem @69 | SIM* |
| 10 | _LTAM_0002A @383 | MANTER (beijinho) | **CONFIRMO** — ちゅー = registro infantil | SIM |
| 11 | _LTAM_0002A @395 | MANTER (beijinho) | **CONFIRMO** — repetição de @383 | SIM |
| 12 | _KIFK_0012A @382 | ACEITAR (opcional) | **CONFIRMO** — ...... inicial não está no JP | SIM |
| 13 | _KIFK_0021A @70 | DECISÃO DO MIKE | **CONFIRMO** — ambas fiéis | SIM |
| 14 | _KIFK_0022A @98 | ACEITAR (opcional) | **CONFIRMO** — vocativo "Pai" redundante | SIM |
| 15 | _CKUR_0000A @330 | OPCIONAL | **CONFIRMO** — "brincadeira" > "só isso" para なんてね | SIM |
| 16 | _CKUR_0003A @197 | ACEITAR | **CONFIRMO** — posição do "também" corrigida | SIM |
| 17 | _CKUR_0013A @137 | ACEITAR | **CONFIRMO** — 嫌われたくない ≠ "ficasse brava" | SIM |
| 18 | _DSAO_0019A @124 | MIKE DECIDE | **CONFIRMO** — "maninha" ≠ irmã mais velha | SIM |

*Ressalva nas decisões 8-9: confirmação auditiva do Mike fecha a questão.

---

## 6. Validação técnica

### Testes do projeto
- `teste_humana_disco2.py`: **29/29 OK** ✓
- `teste_auditoria_d2.py`: **0 falhas** ✓

### Integridade dos arquivos protegidos
- Hash do TRABALHO_07NOV: `4011e34b...86deb988` — **inalterado** ✓
- Hash do REVISAO_FINAL_1122: `ef4eb2bd...f225e5a2` — **inalterado** ✓
- Hash do REVISAO_SEMANTICA: `d020c7a1...bf1fab34` — **inalterado** ✓

### Cópia revisada
- 2.610 chaves únicas ✓
- Mesma estrutura e colunas do original ✓
- 0 traduções perdidas ✓
- 0 campos não-PT alterados ✓
- 42 alterações de pt-br aplicadas (das 43 propostas; 1 já coincidia)
- Todos os códigos e glifos preservados ✓

---

## 7. Arquivos entregues

| Arquivo | Conteúdo |
|---|---|
| `REVISAO_303_CLAUDE46.tsv` | 303 chaves com resultado, justificativa e evidência |
| `CORRECOES_FINAIS_PROPOSTAS.tsv` | 43 correções justificadas |
| `DUVIDAS_RESTANTES.tsv` | 52 dúvidas com razão específica |
| `REVISAO_6_ANTIGAS_CLAUDE46.tsv` | 6 unidades antigas — todas FIEL |
| `DECISOES_18_CONFERIDAS.tsv` | 18 decisões verificadas — concordância total |
| `TRADUCOES_2610_COPIA_REVISADA_CLAUDE46.tsv` | Cópia do consolidado com 42 correções aplicadas |

---

## 8. Observações finais

1. **Nenhum arquivo oficial foi modificado.** Todas as correções estão na cópia revisada e nos TSVs de proposta.
2. **As 43 correções são rastreáveis** por (cena, idx) com justificativa linguística e evidência.
3. **Nenhuma tradução foi aprovada** — o resultado "FIEL" indica que a tradução foi conferida e está correta linguisticamente, não que foi aprovada pelo Mike.
4. **Decisões do Mike pendentes:**
   - _FAYA_0028A @69/@74: vendedor→vendedora (confirmar de ouvido)
   - _KIFK_0021A @70: "Pensei: quero gostar" vs "Pensei que queria gostar"
   - _DSAO_0019A @124: "mana" vs "irmãzona"
5. **As 52 dúvidas não impedem a integração** — são nuances menores (formatação de reticências, registro), sem erro de sentido.
6. **Reconciliação com REVISAO_NOVA.tsv:** a REVISAO_NOVA continha 2 alterações (vendedor→vendedora em FAYA_0028A @69/@74), ambas confirmadas nesta revisão com ressalva (decisão do Mike).
