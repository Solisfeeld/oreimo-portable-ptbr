# Relatório V3 — Verificação final e correção de erro introduzido

**Data:** 2026-11-07  
**Continuação de:** V2  
**Objeto:** verificar 2 chaves sinalizadas pelo Mike, conferir 38 alterações da V2 contra o JP, gerar V3 limpa

---

## 1. Parecer: `_LTAM_0003A @31` — `あかちゃん、できちゃいました`

### Significado de `赤ちゃんできちゃいました`

`赤ちゃんができる` é o **eufemismo padrão** em japonês para gravidez/concepção. Literalmente: "um bebê veio a existir" (できる = ser feito, surgir). A forma `できちゃいました` (= できてしまいました) acrescenta a nuance de "acabou acontecendo" (～てしまう).

**Não significa "nasceu".** O nascimento seria `赤ちゃんが生まれた` / `生まれちゃいました`.

### Contexto da cena

- Tamaki (criança do jardim) está brincando de casinha (ままごと) com Kyousuke
- @29: Kyousuke acorda, surpreso
- @30: Tamaki: "Onii-chan."
- **@31: Tamaki: `えへへ……あかちゃん、できちゃいました①`**
- @33: Kyousuke: `｛150：ぶっ｝` (cuspe de choque)
- @35: Kyousuke: `ゲホッゲホッ！　な、ななな、な――` (tosse, gaguejo)
- @37: Kirino aparece: `……なにやってんの` (O que você tá fazendo?)

A piada é: uma criança anuncia "gravidez" ao Kyousuke dentro da brincadeira de casinha. O choque dele (cuspe + tosse) é reação ao conteúdo inapropriado da "brincadeira", não a um nascimento.

### Veredicto

| | PT anterior (TRABALHO) | PT V2 (errado) |
|---|---|---|
| Texto | `Ehehe... Eu tô grávida!①` | `Ehehe... o bebê nasceu!①` |
| Fidelidade ao JP | **Fiel** — できちゃいました = concepção/gravidez | **Infiel** — "nasceu" = 生まれた, não できた |
| Coerência com a cena | A reação de choque do Kyousuke faz sentido | A reação de choque seria desproporcional para um "nascimento" de brincadeira |

**A V2 introduziu um erro. A V3 reverte para o PT original do TRABALHO.**

---

## 2. Parecer: `_LTAM_0001A @354` — `向けおって`

### JP: `日向ちゃんにまで、いかがわしい目を向けおって。`

### Análise gramatical

- `向けおって` = `向ける` (direcionar) + `おる` (auxiliar depreciativo) + `て` (continuativo)
- `おる` usado sobre terceiros marca **desaprovação em 3ª pessoa** — Kyousuke narrando sobre Kirino

### Evidência contextual

| Bloco | JP | Sentido | Sujeito |
|---|---|---|---|
| @353 (narração) | `……キモ。` | "Nojenta." | Kyousuke → sobre Kirino |
| **@354 (narração)** | `日向ちゃんにまで、いかがわしい目を向けおって。` | "Até para a Hinata-chan **ela** lança olhares indecentes." | Kyousuke → **sobre Kirino** |
| @355 (narração) | `もう駄目だな、こいつの病気は。` | "A doença **dela** não tem cura." | **こいつの** = 3ª pessoa |

O `こいつの` em @355 confirma que o sujeito de toda a sequência @353-@355 é Kirino (3ª pessoa).

O EN usa "You're" — possível como monólogo interno dirigido, mas o JP com `おる` e `こいつの` é inequivocamente 3ª pessoa.

### Veredicto

| | PT anterior (TRABALHO) | PT V3 (mantido da V2) |
|---|---|---|
| Texto | `...você lança esses olhares indecentes.` | `...ela lança esses olhares indecentes.` |
| Fidelidade | "Você" sugere fala dirigida; é narração | **"Ela" é correto**: narração sobre Kirino |

**A correção está correta.** Nota: o EN usa "you", mas o JP é claro com `おる` + `こいつの`.

---

## 3. Verificação das 37 alterações contra o JP

Cada uma das 37 alterações da V3 foi conferida individualmente contra o japonês original. Resultado:

| Status | Quantidade |
|---|---:|
| **CONFIRMADA** (erro real, correção fiel ao JP) | 36 |
| **CONFIRMADA com nota** (_LTAM_0001A @354 — Mike verifica) | 1 |
| Erro de tradução introduzido pela revisão | 0 |
| **Total** | **37** |

Detalhes em `VERIFICACAO_37_ALTERACOES.tsv`.

### Categorias dos 37 erros corrigidos

| Tipo de erro | Qtd | Exemplos |
|---|---:|---|
| Palavra/sentido errado | 9 | 理性→autocontrole, 部長→Presidente, ドキドキ→nervoso |
| Conteúdo acrescentado (não existe no JP) | 7 | "Que distração!", "a única coisa", "mão na massa" |
| Omissão de elemento do JP | 6 | も (também), negativa, お兄さん, でござるか |
| Construção invertida/reformulada | 5 | いいじゃない, こっちを見て, ませんでしたか |
| Convenção/glossário violado | 6 | -senpai, maninho, artigo antes de nomes, ｗ→k |
| Consistência interna | 2 | "apertar" (toda a rota), "o lolicon" (conceito) |
| Gênero gramatical | 1 | "elas"→"eles" (peitos) |
| Pontuação/técnico | 1 | ――→"——" |

---

## 4. Diferença entre V2 e V3

| Chave | PT V2 | PT V3 | Ação |
|---|---|---|---|
| _LTAM_0003A @31 | `Ehehe... o bebê nasceu!①` | `Ehehe... Eu tô grávida!①` | **REVERTIDA** — できちゃいました = gravidez, não nascimento |

Nenhuma outra alteração entre V2 e V3. As 37 correções restantes são idênticas.

---

## 5. Decisões pendentes para o Mike

| # | Chave | Questão | Status na V3 |
|---|---|---|---|
| 1 | _FAYA_0028A @69/@74 | Gênero de 店員 (vendedor/vendedora) | NÃO APLICADA — aguarda confirmação auditiva |
| 2 | _KIFK_0021A @70 | "Pensei: quero gostar" vs "Pensei que queria gostar" | NÃO APLICADA — decisão estilística |
| 3 | _DSAO_0019A @124 | "maninha"→"mana" ou "irmãzona" | NÃO APLICADA — decisão de termo |
| 4 | _LTAM_0001A @354 | "Você"→"ela" (向けおって) | APLICADA — mas com nota para revisão do Mike |

---

## 6. Itens não aplicados na V3

| Item | Razão |
|---|---|
| 8 preferências estilísticas da V2 | Não são erros (ver V2 relatório) |
| 3 correções de reticências (FAYA_0027A @75/@82/@83) | Correção sistemática — recomendo passada em lote |
| 9 dúvidas realmente abertas | Nuances menores, nenhuma bloqueante |
| _LTAM_0003A @31 "bebê nasceu" | **Revertida** — era erro da revisão |

---

## 7. Validação técnica

| Métrica | Valor |
|---|---|
| Total de linhas | 2.610 |
| Chaves únicas | 2.610 |
| Alterações em pt-br (V3 vs TRABALHO) | **37** |
| Alterações em outras colunas | **0** |
| pt-br vazios | **0** |
| Hash do TRABALHO | `4011e34b...86deb988` (inalterado) |
| Nenhum arquivo oficial modificado | Confirmado |
| Nenhuma tradução marcada APROVADA | Confirmado |

---

## 8. Arquivos entregues (v3/)

| Arquivo | Conteúdo |
|---|---|
| `TRADUCOES_2610_COPIA_REVISADA_V3.tsv` | Cópia com 37 correções verificadas |
| `VERIFICACAO_37_ALTERACOES.tsv` | Cada alteração conferida contra o JP |
| `DIFERENCAS_V3_VS_TRABALHO.tsv` | 37 diferenças rastreáveis por (cena, idx) |
| `DIFERENCAS_V2_VS_V3.tsv` | 1 diferença: reversão de @31 |
| `RELATORIO_V3.md` | Este relatório |
