# Níveis escolares japoneses × brasileiros em D1 e D2 (17/12/2026)

**Estado: análise e proposta para decisão do Mike. Nada foi aplicado.** Pedido 3 de
`PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`.

Universo:
- todos os diálogos dos dois discos com 小学/中学/高校 (incluindo 中二, 高三, 女子高生 etc.): 123 unidades (D1 45, D2 78), uma por
  linha em `NIVEIS_ESCOLARES_DIALOGOS.tsv`;
- os textos de interface (`envpsp.tsv`: Records, Dicas, O.R.E.), com 8 textos encontrados (lista no §3).

## 1. Equivalência

| Japão | Duração | Idade | Brasil (LDB, hoje) | Termo usado no jogo |
|---|---|---|---|---|
| 小学校 (shōgakkō) — 小学生 | 6 anos | 6–12 | ensino fundamental, anos iniciais (1º–5º ano) e começo dos anos finais | **primário** |
| 中学校 (chūgakkō) — 中学生 | 3 anos | 12–15 | ensino fundamental, anos finais (7º–9º ano) | **fundamental** |
| 高校 (kōkō) — 高校生 | 3 anos | 15–18 | ensino médio (1º–3º ano) | **ensino médio**; como substantivo, **colegial**; a escola, **colégio** |

- As fronteiras não coincidem: o 小学校 tem 6 anos e o 1º ciclo brasileiro tem 5. Para série exata:
  - 中1 / 中2 / 中3 = 7º / 8º / 9º ano;
  - 高1 / 高2 / 高3 = 1º / 2º / 3º ano do ensino médio;
  - 小n = nº ano (小学二年生 = 2º ano, idade 7–8).
- Personagens: a Kirino está no 中2 (14 anos) = 8º ano; o Kyousuke está no 高3 (18 anos) = 3º ano do ensino médio.
- O jogo traduz isso certo: D1 AKYO_0030A@106 「俺は中二じゃなくて高三だぜ？」 → "Eu não sou nenhum chuuni do oitavo ano, tô no
  terceiro do ensino médio, viu?".

## 2. Uso atual (medido)

| JP | D1 | D2 | Tradução |
|---|---|---|---|
| 小学（生） | 5 | 26 | "primário" em todas as 31 ("aluna do primário", "criança do primário", "segundo ano do primário") |
| 中学（生） | 26 | 23 | "fundamental" 43; "oitavo ano" 1 (D1, 中二); "oitava série" 1 (D2, piada de 中学生); "ginasianos" 1 (D2); 中二病 → "chuuni" 3 (termo do glossário, não é nível escolar) |
| 高校（生） | 15 | 35 | "ensino médio" 28; "colegial" 19 (substantivo: "uma colegial", "a vida colegial", "no colegial"); "colégio" 3 (a escola: "um colégio aqui do bairro", "largar o colégio", "o mesmo colégio") |

Não há nenhum 中学 traduzido como "ensino médio", nem 高校 como "fundamental". Na etapa 1 apareceu 1 caso suspeito: é o
AKYO_0030A@106, que tem 中二 e 高三 na mesma fala, os dois certos.

## 3. Records, Dicas e O.R.E.

| Disco | Token | Tipo | JP | PT atual |
|---|---|---|---|---|
| D2 | 2590 | nome de Record | 中学生 | **Aluna do fundamental** |
| D2 | 2593 | nome de Record | 高校生 | **Aluna do ensino médio** |
| D2 | 2592 | texto de Record | …中学生だから好きになったんじゃなくて、好きになったやつが、偶然中学生だった… | "…do fundamental; quem eu passei a gostar é que, por acaso, era do fundamental…" |
| D2 | 2654 | texto de Record | 現役小学生 … 高校生の姉 | "uma legítima aluna do primário … a irmã do ensino médio" |
| D2 | 2610 | texto | 高校生最後の夏 | "O último verão do ensino médio" |
| D2 | 2618 | texto | 高校三年 | "terceiro ano do ensino médio" |
| D1 | 2533 | Dica (T-8, aprovada) | 高校三年間 | "dos três anos do colegial" |
| D1 | 2642 | Dica | 中学の同級生 | "um colega do fundamental" |

Os Records e as Dicas usam o mesmo sistema dos diálogos. A cena que concede os dois Records (`_AKYO_0000A`) pergunta "do
fundamental? do ensino médio?", com as propostas L01 e L02, e o nome do Record responde com o mesmo termo.

## 4. Há contradição?

**Não há contradição de fato.** Nenhuma fala atribui a um personagem um nível diferente do JP, e os mesmos termos aparecem
nas falas, nos Records e nas Dicas. Ficam três pontos de atenção:

1. **"Fundamental" engloba o "primário".** Na lei brasileira, o ensino fundamental vai do 1º ao 9º ano. Na fala comum,
   "estar no fundamental" designa normalmente os anos finais (12–14 anos). As cenas que contrastam os níveis são as que
   pedem cuidado:
   - D2 `_CKUR_0013A`@51 「中学生どころか小学生以下」 → "pior que aluno do primário, quanto mais do fundamental!";
   - `_DSAO_0014A`@163 「小学生……いいとこ中学生」 → "parece aluna do primário...... no máximo do fundamental";
   - `_GSEN_0024A`@150: jardim de infância → primário → fundamental;
   - `_AKYO_0000A`: primário? fundamental? ensino médio?

   Nas quatro, a ordem primário → fundamental → ensino médio deixa claro que "fundamental" é a etapa do meio. Ninguém lê
   ali "fundamental" como "primário".
2. **Três nomes para 高校** ("ensino médio", "colegial", "colégio"): todos designam só o 高校, e cada um tem uma função:
   - "ensino médio" para o nível explícito e os Records;
   - "colegial" como substantivo natural de quem estuda nele (女子高生 → "colegial");
   - "colégio" para a escola.

   Não há ambiguidade entre níveis. O D1 entregue usa "colegial" 11 vezes, e a Dica 2533 (T-8) também.
3. **Termos isolados:**
   - "ginasianos" (`_CKUR_0001T`@181, 「付き合い始めたばっかの中学生みたいな会話」): termo antigo, o único do jogo;
   - "oitava série" (`_IYAM_0002A`@170, 「この人まで中学生に戻ってるよ！」, a Fate em pose de 中二病): ecoa a piada brasileira "humor
     de quinta série"; o nível equivalente seria "fundamental".

## 5. Alternativas

| Alternativa | O que muda | Alterações | Avaliação |
|---|---|---|---|
| **A — manter o sistema atual e registrá-lo no glossário** (recomendada) | primário / fundamental / ensino médio; colegial como substantivo; colégio para a escola; séries exatas pela tabela do §1 | 0 obrigatória; 2 opcionais (abaixo) | Coerente com o D1 entregue, com os Records (2590/2593) e com a Dica aprovada no T-8. Natural na fala. |
| B — "fundamental I / fundamental II" | 中学 → "fundamental II"; 小学 → "fundamental I" ou "primário" | cerca de 43 falas + Records 2590/2592 + Dica 2642 (D1 entregue) | Mais preciso no papel, mas artificial na fala ("aluna do fundamental II") e mexe no D1 entregue. |
| C — primário / ginásio / colegial | 中学 → "ginásio" | cerca de 43 falas + Records + Dica 2642 | Sem ambiguidade, mas "ginásio" é termo extinto em 1971 e soa antiquado na boca de adolescentes de 2010. Mexe no D1. |

**Opcionais dentro da alternativa A** (só se o Mike quiser a uniformidade total; nenhuma é erro):
- `_CKUR_0001T`@181: "conversa de casal de ginasianos que acabaram de começar a namorar" → "conversa de casalzinho do
  fundamental que acabou de começar a namorar";
- `_IYAM_0002A`@170: manter "oitava série" (equivalente cultural da piada do 中二病) ou "Até essa mulher voltou pro fundamental!".

**Se a A for aprovada, o glossário passa a ter**:

| JP | PT |
|---|---|
| 小学校 / 小学生 | primário / aluno(a) do primário |
| 中学校 / 中学生 | fundamental / aluno(a) do fundamental |
| 中n | nº ano: 中1 = 7º, 中2 = 8º, 中3 = 9º |
| 高校 / 高校生 / 女子高生 | ensino médio / aluno(a) do ensino médio; "colegial" como substantivo na fala; "colégio" = a escola |
| 高n | nº ano do ensino médio |

A linha 275 do glossário (Records) fica como está.
