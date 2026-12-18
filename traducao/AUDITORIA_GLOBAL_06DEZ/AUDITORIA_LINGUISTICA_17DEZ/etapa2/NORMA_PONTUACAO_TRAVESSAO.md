# Proposta de norma editorial: travessão, reticências e pontuação final (D1 + D2) — 17/12/2026

**Estado: PROPOSTA para decisão do Mike. Nada foi aplicado.** Pedidos 5 e 6 de `PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`.

Universo medido: todos os diálogos (tipos 100 e 104) dos dois discos, 37.156 unidades (D1 18.475; D2 18.681), nos arquivos de cena
oficiais de 17/12 (depois do T-5). Scripts (somente leitura):
- `AG/scripts/auditoria_ling_travessao_17dez.py` → `TRAVESSAO_OCORRENCIAS.tsv` (2.429 travessões, um por linha);
- `AG/scripts/auditoria_ling_pontuacao_final_17dez.py` → `PONTUACAO_FINAL_CLASSIFICADA.tsv` (310 falas, uma por linha).

O jogo mostra o nome de quem fala fora da caixa. Por isso o travessão **nunca** é usado como marca de início de diálogo (o uso
dos romances brasileiros). No jogo ele só marca o ritmo da fala.

---

## 1. Travessão

### 1.1 Norma proposta (seis usos distintos)

| Regra | Uso | Forma | Exemplo do jogo |
|---|---|---|---|
| **T1 Interrupção** | A fala é cortada por outra pessoa, por um acontecimento ou abandonada no meio | travessão simples **colado** à última palavra, no fim. Pode vir `!` ou `?` se o JP tiver entonação (「――っ！」). Nunca vem ponto depois | "Senão—" · "sua peste—!!" |
| **T2 Retomada** | A mesma pessoa retoma a fala depois de uma interrupção, de uma pausa longa ou na caixa seguinte | travessão **colado** no início. Minúscula se continua a mesma frase | "—e virei universitária." · "Cala a boca. —E aí, como é?" |
| **T3 Autointerrupção / correção** | Quem fala corta a própria frase e muda de rumo ou corrige o termo | travessão **colado** à palavra cortada, **espaço**, e a continuação. Maiúscula se começa frase nova; minúscula se só troca o termo | "do meu— peraí, não tá perto demais?" · "um beijo— uma \"maldição\"" |
| **T4 Pausa** | Suspense ou hesitação dentro da mesma frase, sem corte sintático (JP ―― no meio) | travessão **colado dos dois lados** | "no verão—essa é a proposta deste jogo." · "Me diz uma coisa—você tem namorada?" |
| **T5 Inserção explicativa** | Aposto, comentário ou explicação intercalada ou final | travessão **com espaço dos dois lados**. Se a frase continua, fecha com " —" (com vírgula, quando a sintaxe pede) | "se assim — e tomara que exista —, tenho certeza…" · "montanha de jogos de irmãzinha — uma otaku." |
| **T6 Prolongamento** | Grito ou som esticado (JP ――― longo) | travessão **duplo** "——", colado | "vai me desonraaar——!" |
| **T7 Silêncio** | Caixa só com traços (JP ――――) | "————", como no JP | "————" |

Também fica valendo:
- o caractere é sempre "—" (U+2014), nunca "─" (U+2500, desenho de caixa copiado do JP);
- não se põe espaço entre o travessão e o `!` ou o `?` final (o L10, "né—— !", é o único caso desse tipo).

**Pausa × reticências:** quando o JP tem 「……」, a pausa é marcada com reticências (§2), não com travessão. O travessão de
pausa (T4) só corresponde a 「――」. Isso já é o que o jogo faz: no D1, 「――」 no fim → "—" em 444 falas; no D2, "—"/"——"
em 500.

### 1.2 Situação atual: as 2.429 ocorrências classificadas pela forma

A classificação abaixo é **por padrão tipográfico** (posição e espaços). A função real de cada caso (interrupção, pausa ou
inserção) só é confirmada fala a fala na aplicação, depois que a norma for aprovada. Nenhuma troca em massa.

| Regra | D1 conforme | D1 fora da norma | D1 a revisar | D2 conforme | D2 fora da norma | D2 a revisar |
|---|---|---|---|---|---|---|
| T1 interrupção (fim) | 477 | 1 (espaço antes) | — | 418 | 1 (espaço antes) | — |
| T2 retomada (início) | 300 | 1 (espaço depois) | — | 240 | **58** (espaço depois: "— e virei…") | — |
| T2 retomada depois de frase | 25 | — | — | 21 | — | — |
| T3 autointerrupção | 7 | — | **91** ("palavra— minúscula") | 5 | — | 9 |
| T3/T4 maiúscula depois de "—" colado | — | — | — | — | — | 9 (quase todos nomes próprios = pausa conforme; o único erro real é o L32) |
| T4 pausa (colado) | 9 | — | — | 309 | — | — |
| T5 inserção ( — ) e fechamento " —," | 79 | — | — | 105 | 1 (" —X" no meio) | — |
| T6 prolongamento | 21 | **9** ("─" U+2500) | — | 183 | **16** (retomada com "——" depois de frase: " ——Não, não é isso!") | — |
| T7 silêncio | 3 | 2 ("────") | — | 29 | — | — |
| **Total** | 921 | 13 | 91 | 1.310 | 76 | 18 |

**Leitura.**
- Os dois discos já seguem a norma na grande maioria dos casos: D1 921 de 1.025, D2 1.310 de 1.404.
- A diferença real entre eles está em dois pontos:
  - **pausa e autocorreção:** o D1 escreve quase sempre "palavra— continuação", com espaço depois (91 casos). O D2 escreve
    "palavra—continuação", colado (309 casos). Pela norma, o espaço fica só quando há corte com mudança de rumo (T3); a
    pausa sem corte (T4) fica colada. Cada um dos 91 casos do D1 precisa ser lido para decidir. Exemplos que já ficam
    como estão (T3): "do meu— peraí", "seu hob— uaa!?". Exemplos que perderiam o espaço (T4): "Na verdade— eu preciso",
    "Saori é, para mim— uma amiga".
  - **retomada no início com espaço:** são as 58 do D2 ("— e virei universitária.", "— Hã?"). Pela norma ficam coladas.
- Também saem da norma:
  - o "─" do D1 (11 casos);
  - os 16 "——" do D2 que abrem uma retomada no meio da caixa (pela norma, a retomada usa travessão simples, e o "——" fica
    para o prolongamento).

### 1.3 Decisões do Mike

1. Aprovar a norma T1–T7 como está, ou indicar ajustes (por exemplo, aceitar a pausa com espaço do D1 em vez da colada do D2).
2. Depois de aprovada a norma, autorizar a conferência fala a fala dos casos fora da norma e a revisar. São 198: D1 104,
   D2 94. A lista está no TSV (coluna `situacao`).

---

## 2. Reticências (achado da etapa 2: divergência entre os discos)

Regra vigente no `GLOSSARIO.md` (linha 22):
- 「……」 → "..." no meio e no fim da fala;
- 「…………」 → "......";
- no **início** da fala (silêncio antes de falar), 「……」 → "......".

| Posição | D1 "..." | D1 "......" | D2 "..." | D2 "......" |
|---|---|---|---|---|
| início | 24 | 1.854 | 15 | 1.744 |
| meio | 2.618 | 188 | 481 | **1.900** |
| fim | 3.035 | 126 | 550 | **1.949** |

- O **D1 segue o glossário**. O **D2 não segue**: no meio e no fim usa "......" em cerca de 3.850 lugares, contra 1.031 "...".
- A tradução do D2 foi feita em outra fase e adotou 「……」 → "......" em toda posição. Não é erro de sentido, mas os dois
  discos ficam com aparência diferente. Os casos do D1 com "......" no meio e no fim podem ser 「…………」 legítimos.
- O caractere "…" largo da fonte (L11, L12) é um caso à parte: está fora do padrão nos dois discos.

**Alternativas (decisão do Mike):**
- **R-A**: o D2 passa a seguir o glossário. Isso dá cerca de 3.850 trocas de "......" por "...", cada uma conferida contra
  o JP, porque 「…………」 continua "......".
  - O texto fica mais curto, sem risco de diagramação.
  - Exige uma regressão nova e uma revisão por amostra das capturas.
- **R-B**: o glossário passa a aceitar "......" no meio e no fim para o D2. Nenhuma troca; os discos ficam com padrões diferentes.
- **R-C**: um padrão novo único para os dois discos ("......" em toda posição). Exige cerca de 5.650 trocas no D1, que é o disco
  entregue. Não é recomendada.

Recomendação: **R-A**. É o padrão já aprovado e o único que não mexe no D1 entregue. Pode ser feita por cena, com
backup, registro e teste, como os itens T-1 a T-5.

---

## 3. Pontuação final: as 310 falas sem pontuação no fim, conferidas uma a uma

Origem: `SEM_PONTUACAO_FINAL.tsv` da etapa 1 (D1 46, D2 264). Das 60 propostas, 3 são do D1 e 57 do D2. Cada fala foi lida com o JP, a fala seguinte e o contexto. A
decisão e o motivo estão em `PONTUACAO_FINAL_CLASSIFICADA.tsv`.

| Categoria | Falas | Ação |
|---|---|---|
| Continuação na caixa seguinte (minúscula, ou o outro completa a frase; inclui 1 enumeração cortada por letreiro) | 86 | manter |
| Termina em ① ou ♪ (funcionam como pontuação, como no JP) | 74 | manter |
| Risada de internet (k/kk) ou emoticon no fim (regra de 19/10) | 29 | manter |
| Onomatopeia ou interjeição (ZZZZZ, Pfff, Hihihi, bocejo) | 31 | manter |
| Rótulo, cabeçalho ou autoria de citação ("DE: Saori", "—Albert Einstein", BAD END) | 14 | manter |
| Mensagens de celular (_KIFK_0026A: sem ponto, como numa mensagem real e no JP) | 9 | manter |
| Narração que desemboca na fala seguinte (como no JP) | 7 | manter |
| **Fala suspensa sem marca** (hesitação: "Bom, é...... é que") | 24 | **propor "......"/"..."** |
| **Frase completa sem ponto** (quase todas eram falas com ｛N：｝: a ampliação dava a ênfase e o ponto ficava de fora) | 20 | **propor "." ou "!"** |
| **Fala interrompida sem marca** (JP cortado: 「……なっ」, 「過ぎな」) | 11 | **propor "—"** (T1) |
| "Mas" no ar, com a fala seguinte de outra pessoa | 5 | **propor "......"** |
| **Total** | **310** | **60 propostas, 250 mantidas** |

- Nada foi trocado por regra geral. As 60 propostas estão uma a uma no TSV, com o texto proposto e a simulação do layout
  (0 caixa nova, 0 linha acima de 480 u).
- 4 delas estão em unidades reservadas a revisão externa ou humana (D1 FORA DO ESCOPO 2, D2 G2 2); ali a proposta é só
  tipográfica.

**Regra proposta para a pontuação final (para o glossário):**
- frase completa termina em ".", "!", "?" ou "?!" conforme a entonação do JP, mesmo quando o JP não tem 「。」;
- fala suspensa termina em reticências: "..." no D1 e, depois da decisão R-A, também no D2;
- fala cortada termina em "—" (T1);
- dispensam pontuação: continuação na caixa seguinte, ① ou ♪ final, risada de internet ou emoticon, onomatopeia, rótulo,
  mensagem de celular.

**Exclamação cortada (「……なっ」).** O jogo usa hoje cinco formas: "O quê—", "O quê...", "O quê?", "O quê." e sem marca. A
proposta é "O quê—" quando a fala é cortada pelo que acontece em seguida. Os casos sem marca estão entre as 11 propostas
de interrupção.
