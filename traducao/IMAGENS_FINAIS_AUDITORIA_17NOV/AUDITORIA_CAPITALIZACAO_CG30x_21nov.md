# Auditoria de capitalização — CG301A–CG311A (21/11)

Só auditoria e estudos isolados. **Nenhum arquivo aprovado foi alterado.** As 10 aprovadas foram conferidas por md5 contra
`REGISTRO_APROVACOES_CG30x.tsv` e continuam somente leitura.

* Folha: `folhas/AUDITORIA_capitalizacao_CG30x.png`
* Estudos: `candidatas/_testes_CG30x/maiusculas/` (`estudo.json`), gerados por `scripts/cg30x_estudo_maiusculas.py`
* Folha do CG301A: `folhas/CG301A_estudo_glifos_composicao.png`

## 1. Tabela

O texto JP é o texto gravado na própria textura JP. Nesses cartões o JP já é em inglês, exceto o nome dos personagens.

| CG | JP (textura) | EN (textura) | PT aprovado / proposto | Caixa no original | Caixa no PT | Diferença | Recomendação |
|---|---|---|---|---|---|---|---|
| **faixa superior** (CG302A–CG311A, comum aos 10) | Changing Perspective | Changing Perspective | Mudança de perspectiva | Título: C, P maiúsculas | só a 1ª maiúscula | **sim: P → p** | **alterar → "Mudança de Perspectiva"** ("de" minúsculo) |
| CG301A (sem uso no jogo) | Another Story ‖ if route | = JP | História alternativa (proposto, não aprovado) | "Another Story" em título; "if route" todo em minúsculas, como rótulo separado | só a 1ª maiúscula | **sim: S → a** | **alterar → "História Alternativa"** |
| CG302A | Another Story if route | = JP | História alternativa | idem: o título e o rótulo em minúsculas na mesma linha | só a 1ª maiúscula | **sim** | **alterar → "História Alternativa"** |
| CG303A | 京介 View | Kyousuke View | Visão do Kyousuke | View maiúsculo; o nome é próprio | V maiúsculo, "do" minúsculo, nome maiúsculo | não | manter |
| CG304A | 桐乃 View | Kirino View | Visão da Kirino | idem | idem | não | manter |
| CG305A | 黒猫 View | Kuroneko View | Visão da Kuroneko | idem | idem | não | manter |
| CG306A (sem uso no jogo) | 沙織 View | Saori View | Visão da Saori | idem | idem | não | manter |
| CG307A | an intermission | an intermission | um interlúdio | **tudo em minúsculas, inclusive a 1ª letra** | tudo em minúsculas | não | **manter** (espelha a escolha deliberada do original) |
| CG308A | 麻奈実 View | Manami View | Visão da Manami | título | título | não | manter |
| CG309A | あやせ View (nome em hiragana) | Ayase View | Visão da Ayase | título | título | não | manter |
| CG310A | 加奈子 View | Kanako View | Visão da Kanako | título | título | não | manter |
| CG311A | 瀬菜 View | Sena View | Visão da Sena | título | título | não | manter |

## 2. O padrão do original

O JP, escrito em inglês pela equipe japonesa, usa **dois registros gráficos deliberados**:

1. **Maiúsculas de título** nos títulos: "Changing Perspective", "Another Story", "<Nome> View".
2. **Tudo em minúsculas** nos rótulos secundários, com tom de subtítulo: "if route" e "an intermission".

A prova de que a diferença é intencional está no CG302A: "Another Story if route" põe os dois registros lado a lado na mesma
linha. No CG307A, "an intermission" começa com minúscula mesmo sendo o único texto da faixa.

Hoje o PT mistura os dois registros:
* **O mesmo cartão sai incoerente.** No CG303A, "Mudança de perspectiva" está em caixa de frase e "Visão do Kyousuke" em caixa de
  título.
* **"História alternativa" vira o registro errado.** Fica com a aparência do registro em minúsculas ("um interlúdio"), embora o
  original seja um título com maiúsculas.

Precedente do projeto (Disco 1, `imagens_qa.tsv`): o texto gráfico espelha a caixa do original.
* "■push start button" → "■pressione start" e "■skip mode" → "■modo pular" (minúsculas mantidas).
* "NEW" → "NOVO" e "WARNING!" → "CUIDADO!" (maiúsculas mantidas).

Os dois itens do CG30x são as únicas exceções a esse padrão.

## 3. Gramática × fidelidade visual

Em português as duas formas são corretas em títulos. O Acordo Ortográfico (Base XIX) deixa facultativa a maiúscula nas palavras
de um título depois da primeira, e preposições e artigos ficam em minúsculas.
* **O que pesa é a fidelidade:** a escolha não é de correção gramatical, e sim de reproduzir o registro gráfico de cada recurso.
* **Onde fica a regra do GLOSSARIO:** "Títulos de cena (700): só a 1ª letra maiúscula" vale para o texto das cenas (fonte do
  sistema). Não vale para a arte gráfica, que segue o original.

Recomendação, recurso por recurso (sem regra cega):
* **"Mudança de Perspectiva"**: substantivos com maiúscula, "de" em minúscula.
* **"História Alternativa"** no CG301A e no CG302A.
* **"Visão do/da <Nome>"**: manter. Já está em caixa de título, com o artigo e a preposição em minúsculas.
* **"um interlúdio"**: manter tudo em minúsculas, porque o original é minúsculo de propósito. Pôr maiúscula aqui seria o erro
  inverso.

## 4. Impacto técnico (medido nos estudos, sobre a aprovada vigente do CG302A)

As maiúsculas usadas são glifos **autênticos da mesma composição JP do disco**: o "A" de "Another" e o "P" de "Perspective".
Nenhum desenho novo foi necessário.
* **Pipeline conferido:** reproduz byte a byte os glifos gravados na aprovação ("a", "P", "e" e "n" idênticos).
* **Espaço entre palavras:** segue a regra aprovada (vão visual de 5 px).
* **Par novo:** usa o par original análogo ("A-l" = "An" = 1 px; "P-e" = "Pe" do próprio "Perspective" = 1 px).
* **Ajustes aprovados preservados:** i-a +1, n-a +1, s-ã, u-d −1 e d-e +1 ficam como estão. O bloco seguinte só desliza.

| Alteração | Arquivos atingidos | Geometria | Pixels | Fora da região | Paleta | Ciclo GIM |
|---|---|---|---|---|---|---|
| p → P (superior) | **os 10** (CG302A–CG311A; mesma composição e mesmas posições em todos) | alinhada à direita: o fim fica em x 249 e o início vai de x 89 para 88 (−1 px); tinta 167 → 168 px; o P sobe à altura de maiúscula (= M) e some a descendente do p (e a sombra dela) | 791 no CG302A (região x 88–184, y 217–230) | idêntico à aprovada | 0 cores novas (253 = 253); quantização máx 9,0 / média 0,71 | 0 px |
| a → A (inferior, CG302A) | só o CG302A | alinhada à esquerda: começo fixo em x 321; o A começa em x 378 (o a começava em 379; o pé diagonal do A conta no vão visual); "lternativa" desliza +2 px; tinta 130 → 132 px, fim em x 452 (folga até a borda mantida) | 706 (x 378–453, y 234–245) | idêntico | 0 cores novas; quantização máx 11,2 / média 0,63 | 0 px |
| a → A (CG301A, ainda em estudo) | só o CG301A | começo fixo em x 89; 270 → 274 px; A de "Another" exato; A-l 1 px (efetivo 4,63 contra 4,68 do "An" original) | — | — | — | — |

Riscos e pontos a observar:
* **Faixa superior em 7 arquivos com silhueta** (303, 304, 306, 308–311): o redesenho usa o fundo limpo aprovado de cada um e a
  sombra K de cada arquivo (0,347 no CG307A). Mesmo assim, cada arquivo terá de ser conferido na folha antes de aprovar.
* **Os ajustes u-d e d-e da faixa superior** não mudam: "Mudança de" inteiro desliza 1 px para a esquerda.
* **Aprovação:** cada alteração exige nova aprovação e uma linha nova no registro. A versão atual vai para o histórico como
  "…ANTERIOR_ao_…", protegida.

## 5. Próxima decisão (Mike)

1. Faixa superior: "Mudança de **P**erspectiva"? Se sim, aplico aos 10, cada um a partir da sua vigente, para avaliação arquivo
   por arquivo.
2. CG302A: "História **A**lternativa"?
3. CG301A: seguir com "História **A**lternativa" (como na imagem de referência)?
4. Confirmar que "Visão do/da …" e "um interlúdio" ficam como estão.
