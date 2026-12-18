# Erros Identificados nas Auditorias Anteriores

Data: 2026-11-08
Escopo: Reavaliação crítica das 43 alterações V4 — Disco 2

---

## 1. Erros da Auditoria Original (TABELA_APROVACAO_43.tsv / RELATORIO_APROVACAO_V4.md)

### 1.1 — ロリコン万歳: tratamento como conceito exclusivo (#39, #43)

**Entradas:** _KIFK_0007A @120, _LTAM_0003A @1
**Erro:** A auditoria original classificou ロリコン como "conceito/fetiche singular" e aprovou "Viva o lolicon!" (V4) sem considerar que ロリコン em Oreimo designa frequentemente **pessoas** (quem tem atração por mais jovens), não apenas o conceito abstrato.
**Evidência:** (1) No jogo, personagens são chamados e se identificam como ロリコン; (2) Kanata provoca Kyousuke especificamente como lolicon (pessoa); (3) ばんざい como celebração de grupo é mais natural que de conceito abstrato.
**Impacto:** A tradução "Viva o lolicon!" trata a expressão como elogio a um conceito, quando o contexto é zombaria/celebração de pessoas lolicons.
**Correção proposta:** "Viva os lolicons!" (plural masculino).

### 1.2 — お兄ちゃんとしてるとき: parsing errado não detectado (#24)

**Entrada:** _GSEN_0003A @67
**Erro:** A auditoria original classificou a V4 como "melhoria de fidelidade" sem detectar que tanto a versão anterior quanto a V4 mantêm um erro de parsing do japonês. A segmentação correta é お兄ちゃんと + してるとき ("quando está fazendo [aquilo] com meu irmão"), NÃO お兄ちゃんとして + いるとき ("quando está no papel de irmãozinho").
**Evidência:** (1) Sena é fujoshi que fantasia BL entre Kyousuke e Akagi; (2) @68 Kyousuke protesta "a gente só estuda!"; (3) @69 Sena diz "como senpai passivo"; (4) paredes finas = ela ouve; (5) o EN errou a mesma segmentação e as traduções PT herdaram o erro.
**Impacto:** Erro semântico fundamental: a pergunta muda de "o que faz no papel de irmãozinho" para "o que faz com meu irmão" — a insinuação BL da cena se perde.
**Correção proposta:** Retradução: "Kousaka-senpai, o que você costuma fazer com meu irmão?"

### 1.3 — 心の目: metáfora visual reduzida a "mente" (#7)

**Entrada:** _CKUR_0018A @78
**Erro:** Nem a auditoria original nem a V4 notaram que 心の目 ("olhos da mente" / "mind's eye") foi traduzido simplesmente como "mente". No contexto, Kyousuke está **vendado** — a metáfora dos "olhos da mente" é central.
**Impacto:** Perde-se a imagem visual que conecta a venda nos olhos ao ato de "ver" com os olhos internos.
**Correção proposta:** "Grave essa imagem nos olhos da mente."

### 1.4 — "já não está bom?": ambiguidade não detectada (#4, #9)

**Entradas:** _CKUR_0018A @65, _CKUR_0018B @73
**Erro:** A auditoria original aprovou "já não está bom?" sem notar que em PT-BR essa construção pode significar "deixou de estar bom" (leitura temporal negativa), invertendo o sentido de いいじゃない ("está bom, não é?").
**Impacto:** Ambiguidade que pode inverter o sentido da fala sedutora de Kuroneko.
**Correção proposta:** Remover "já": "Assim... não está bom?"

### 1.5 — 学んでる invertido para "ensinando" (#22)

**Entrada:** _GSEN_0002A @51
**Erro:** A auditoria original não notou que a V4 trocou 学んでるんですか ("o que estão aprendendo?") por "ensinando passo a passo". O JP usa o verbo aprender (学ぶ), não ensinar (教える). A V4 inverteu o verbo.
**Impacto:** Muda quem faz o quê na insinuação da Sena.

### 1.6 — ３サイズ: "3" omitido pela V4 (#13)

**Entrada:** _DSAO_0031A @70
**Erro:** A auditoria original não notou que a V4 omitiu "3" de ３サイズ. "Três medidas" (busto/cintura/quadril) é termo específico japonês.
**Impacto:** Menor — "medidas" comunica o sentido geral, mas perde a referência cultural específica.

---

## 2. Erros da Revisão Independente (PARECER_INDEPENDENTE_43.tsv / RELATORIO_REVISAO_INDEPENDENTE_V4.md)

### 2.1 — ロリコン万歳: mesmo viés conceitual (#39, #43)

**Erro:** A revisão independente aprovou "Viva o lolicon!" sem questionar a leitura conceitual, repetindo o mesmo viés da auditoria original. Afirmou que "ロリコン não designa um grupo de garotas" (correto para 'as lolicons', errado para 'os lolicons').
**Impacto:** Não identificou a solução correta (plural masculino).

### 2.2 — もう帰ってこない: MANTER_ANTERIOR conservador demais (#20)

**Entrada:** _FAYA_0032A @57
**Erro:** Classificou como MANTER_ANTERIOR argumentando que "mais" sugere ausência permanente. Porém もう tem função semântica real (não voltam MAIS pelo resto da noite) e, com "hoje" qualificando, a ambiguidade é administrável com reordenação.
**Impacto:** Teria descartado uma melhoria genuína da V4.

### 2.3 — Acertos exclusivos da revisão independente

A revisão independente detectou corretamente erros que a auditoria original não viu:
- お兄ちゃんとしてるとき (#24): parsing correto identificado, classificação RETRADUZIR correta.
- 心の目 (#7): sugeriu "olhos da mente".
- "já não está bom?" (#4, #9): identificou ambiguidade.
- Sujeito de "escorrendo todo" em ツユだく (#28): detectou ambiguidade.
- Sujeito de "estava preocupada" (#27): detectou ambiguidade.

---

## 3. Resumo comparativo

| Aspecto | Auditoria Original | Revisão Independente | Esta Reavaliação |
|---|---|---|---|
| ロリコン万歳 | Conceito (erro) | Conceito (erro) | Pessoas (plural) |
| お兄ちゃんと parsing | Não detectou | Detectou (acerto) | Confirma retradução |
| 心の目 | Não detectou | Detectou (acerto) | Confirma ajuste |
| "já não está bom" | Não detectou | Detectou (acerto) | Confirma ajuste |
| もう (FAYA_0032A) | Aprovou V4 | MANTER (conservador) | Ajustar V4 |
| 学ぶ→ensinando | Não detectou | Detectou sujeito confuso | Confirma ajuste |
| ツユだく sujeito | Não detectou | Detectou (acerto) | Confirma ajuste |
