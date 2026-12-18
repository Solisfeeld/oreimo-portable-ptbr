# Auditoria linguística geral dos diálogos D1 + D2 — 1ª etapa (17/12/2026)

* **Pedido:** `AG/PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md` §2.
* **Nada foi aplicado.** As propostas aguardam conferência; nenhuma tradução, construtor, envpsp ou ISO foi alterado por esta
  auditoria.
* **Documentação atualizada** (não é texto do jogo):
  * `GLOSSARIO.md`: regra do T-5; linha dos Records da abertura corrigida de "小学生 / 中学生" para "中学生 / 高校生".
  * `FORMATOS.md`: nota sobre o T-5.
  * Backups em `PF/_HISTORICO/*_antes_T5_17dez.md`.

## 1. Cobertura efetiva — o que já tinha sido conferido e o que esta etapa cobriu

Não é possível afirmar que todos os diálogos estão corretos, naturais e fiéis: a maior parte ainda não teve revisão de naturalidade
dedicada (ver "Falta").

**Já existia, antes desta etapa (reaproveitado, não refeito):**

| Disco | Revisão anterior | Abrangência | Limite |
|---|---|---|---|
| D1 (18.475 diálogos; 18.852 unidades no registro) | Auditoria de **fidelidade** JP × PT, 06/11 (`traducao/disco1/auditoria_fidelidade/`) | 14.749 unidades VERIFICADAS (fiéis) | Mediu fidelidade, não naturalidade em PT-BR (adaptação natural contava como fiel). **4.095 unidades "FORA DO ESCOPO"** não tiveram análise semântica (romance com personagem menor ou entre irmãos; conferência externa nunca feita). **7 divergências CONFIRMADAS + 1 SUSPEITA**: 7 continuam no texto (L23–L26 abaixo). |
| D2 (18.681 diálogos) | Tradução direta do JP com revisão na integração ("revisada e integrada", NT em ≈15,6 mil); Fase 13 (revisão editorial autônoma, 1.637 NT F13); auditoria pré-integração das 2.610 (`COBERTURA_AUDITORIA.tsv`: 2.290 REVISADA_FIEL, 6 com nota, 9 CORRECAO_PENDENTE, 2 DUVIDA_PENDENTE, 303 NAO_ANALISADA) | todas traduzidas e revisadas na integração | ST rev1 em 18.679: **falta a revisão editorial humana** (T-11). Nenhuma passada dedicada de naturalidade no disco inteiro. |

**Coberto nesta etapa (medido):**

1. **Varredura automática de 100 %** dos 37.156 diálogos (D1 18.475; D2 18.681), em
   `AG/scripts/auditoria_linguistica_varredura_17dez.py` → `varredura/`. Classes cobertas:
   * gramática: mim + infinitivo, crase, haver/fazer, "a gente vamos", por que/porquê, mau/mal, Mais/Mas…;
   * concordância de gênero em 1ª pessoa pelo locutor;
   * pontuação e espaçamento;
   * palavras repetidas;
   * ortografia (dicionário pt_BR do sistema + aspell);
   * nomes e honoríficos;
   * termos escolares;
   * decalques comuns ("Como esperado de", "Mais importante,", "Eu me pergunto"…).

   **Ocorrências conferidas uma a uma contra o JP:**
   * todas as 79 ocorrências fora da classe "travessão" (a maioria era falso positivo: os femininos na narração, por exemplo, eram
     monólogos da Manami e da Sena ou tinham outro sujeito);
   * as 105 de travessão, tratadas como item de norma (§4);
   * as 975 palavras raras (≤ 2 ocorrências, minúsculas) fora do dicionário. As outras 1.913 palavras fora do dicionário (nomes,
     termos JP, onomatopeias, formas frequentes) **não** foram conferidas uma a uma;
   * as 614 falas com termo escolar, tabuladas JP → PT;
   * 19 decalques.
2. **Leitura manual JP × PT de 572 falas do D2** (lista em `COBERTURA_LEITURA_MANUAL_17DEZ.tsv`):
   * a cena inteira do exemplo (`_AKYO_0000A`, 204 falas, inclusive as 18 do tipo 104 do T-6);
   * as 368 falas do T-5, espalhadas por 135 cenas e todas as rotas do D2.

   O EN e as falas vizinhas foram consultados nos casos suspeitos.
3. **Pendências da auditoria de fidelidade do D1** (06/11) reabertas com proposta (L23–L26).

**Falta** (próximas etapas, só com autorização):

* Leitura manual de naturalidade dos outros ≈18.100 diálogos do D2. Prioridade: as 2.567 da A6 e as 303 NAO_ANALISADA, com o T-11.
* Leitura manual de naturalidade dos 18.475 do D1, além da fidelidade já medida. Prioridade: as 4.095 nunca analisadas
  semanticamente.
* As 1.913 palavras fora do dicionário não conferidas.
* A norma do travessão (§4) e da pontuação final (§5).

## 2. Resultado

* **70 propostas** em `PROPOSTAS.md` e `PROPOSTAS.tsv`.
* **Conteúdo de cada uma:** disco, cena@fala, locutor, JP, EN, PT vigente, PT proposto, contexto e justificativa, mais a simulação do
  layout do proposto com o construtor oficial. Em todas: nenhuma caixa nova, largura ≤ 480, até 3 linhas por caixa.

| Prioridade | Itens |
|---|---|
| **ALTA** (sentido) | **L01** (o exemplo), **L23** (D1 `AKYO_0038T`@140: 「ええ」 a uma pergunta negativa virou "Tem.", o que inverte a resposta), **L24** (D1 `BKIR_0107A`@328: "pra se masturbar" sem base no JP), **L28** (D2 `_DSAO_0012A`@108: "não tem jeito de eu ter ficado fascinado" lê como o contrário do JP) |
| MÉDIA | sentido ou naturalidade (L02, L03, L10, L17, L18, L29); coerência (artigo e verbo no menu da abertura, L06–L08; 姉貴 da Kanako "Aneki" × "Mana", L27; "Initial start" → "Novo jogo" em 4 avisos do D1, L26); decalques do inglês "Como esperado de" (9, L21) e "Mais importante," (10, L22); reticências com o glifo largo (L11, L12) |
| BAIXA | ajustes menores de naturalidade, pontuação, gagueira, quebra de linha e alongamento (os "opcionais" estão marcados) |

**Exemplo do Mike (L01, `_AKYO_0000A`@795):**

| | Texto |
|---|---|
| JP | 「あんたの彼女――中学生でも高校生でもないって……」 |
| EN | "Your girlfriend is neither a middle nor high school student..." |
| PT vigente | A sua namorada—não é nem do fundamental nem do ensino médio... |
| PT proposto | **Quer dizer que a sua namorada... não é do fundamental nem do ensino médio...?** |

* **O que estava errado:** o 「って……」 (a Kiririn repetindo, incrédula, o que ouviu) se perdeu, e o EN também o perdeu. A fala
  virou uma afirmação seca, com o travessão colado, que parece hífen.
* **Contexto:**
  * @585 "A sua namorada é—do fundamental? Ou do ensino médio?" (L02);
  * Records "Aluna do fundamental" e "Aluna do ensino médio";
  * @804/@810/@812 "Pri…", "do primário", "uma menina do primário".

## 3. Terminologia escolar (pedida no exemplo)

* **Tabela JP → PT nos dois discos:**
  * 中学 → "fundamental": 36 falas; 女子中学生 → "do fundamental": 16;
  * 小学 → "primário": 28;
  * 高校 → "ensino médio" (24), "colegial" (12 + 6 de 女子高生) e "colégio" (3);
  * 大学 → "faculdade" (12).
* **Coerência:** coerente com o glossário (中学 = fundamental, 小学 = primário) e com os nomes dos Records (envpsp 2590/2593).
  Adaptações idiomáticas isoladas, consideradas corretas: "ginasianos" (`_CKUR_0001T`@181) e "oitava série" (`_IYAM_0002A`@170).
* **Ponto de atenção, sem proposta de mudança:** no sistema brasileiro, o "fundamental" inclui o antigo primário. Onde o JP contrasta
  中学 × 小学 (a abertura do D2, `_CKUR_0013A`@51, `_DSAO_0014A`@163), "do fundamental… → do primário" é levemente sobreposto. A
  piada funciona, porque "primário" evoca crianças pequenas.
* **Alternativas** ("fundamental II", "ginásio") seriam mais pesadas ou datadas e exigiriam mudar o glossário, os Records e ≈50
  falas. **Recomendação:** manter a terminologia e corrigir só a construção (L01, L02).

## 4. Norma do travessão — decisão do Mike (não proposta fala a fala)

O travessão (glossário: `—` para os `──` do JP) está inconsistente no meio da frase:

| | colado entre palavras ("namorada—não") | colado só à esquerda ("Kirino— por que") | espaçado ("a — b") |
|---|---|---|---|
| D1 | 4 | 92 | 61 |
| D2 | **317** | 13 | 99 |

Colado entre palavras ele parece hífen, e foi o que causou estranhamento no exemplo.

**Proposta de norma:**
* pausa ou aposto entre orações: " — " espaçado, ou reticências quando o JP é hesitação;
* fala que se interrompe e recomeça: "Eu— eu quero";
* interrupção dentro da palavra fica colada ("du—as");
* interrupção no fim fica colada ("…agora——").

Se aprovada, a aplicação seria fala a fala (classificar as ≈590 ocorrências: D1 157, D2 429; nada automático), com o layout conferido.

## 5. Pontuação final

`SEM_PONTUACAO_FINAL.tsv` lista as falas que terminam sem pontuação:

| Disco | Continuam na fala seguinte | Classificadas como fim sem ponto |
|---|---|---|
| D1 | 12 | 34 |
| D2 | 51 | 213 |

* No D2 isso é bem mais frequente que no D1, que tem 99,8 % com pontuação.
* A lista inclui casos legítimos: onomatopeias, "DE: Kuroneko", risos, falas com ①.
* **Proposta de norma:** fala que encerra frase recebe ponto, exceto onomatopeias, cabeçalhos e risos. Aplicação fala a fala, só
  com aprovação.

## 6. T-6 (18 falas do tipo 104, `_AKYO_0000A`@240–@304)

* Lidas integralmente nesta etapa (JP × PT): **nenhum problema encontrado.**
* Estado: continuam ST rev1. A passagem para "ok" depende só da sua aprovação editorial (`C7/12_18_falas_tipo104/`).
* Os ramos A, B e C já foram vistos no jogo (18/18).

## 7. Arquivos

* `PROPOSTAS.md` e `PROPOSTAS.tsv`: as 70 propostas.
* `COBERTURA_LEITURA_MANUAL_17DEZ.tsv`: as 572 falas lidas.
* `SEM_PONTUACAO_FINAL.tsv`
* `varredura/`: `ACHADOS.tsv`, `ESCOLA.tsv`, `ORTOGRAFIA.tsv`, `NOMES.tsv`, `RESUMO.json`.
* Scripts: `AG/scripts/auditoria_linguistica_varredura_17dez.py` e `AG/scripts/auditoria_linguistica_propostas_17dez.py`.
* `SHA256SUMS.txt`

## Etapa 2 (17/12, noite)

Resposta aos 10 pontos do Mike em `etapa2/LEIA-ME.md`: propostas v2 por gravidade (80), pontuação final (60 de 310), norma do travessão, reticências, níveis escolares, T-6, plano. As propostas desta etapa 1 continuam aqui só para comparação; a lista vigente para conferência é `etapa2/PROPOSTAS_v2.md`.
