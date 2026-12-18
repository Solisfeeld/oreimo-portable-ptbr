# AG19 — falas com palavra alongada que ultrapassam a caixa (07/12/2026)

Pedido do Mike (07/12, item 5). **Nenhum arquivo oficial alterado**: a candidata foi testada numa raiz temporária
(`build/ag19_raiz_07dez/`, cópia só das 3 cenas) e em ISOs de inspeção.

## 1. Unidade de medida
A largura do construtor (`construir.width`) é dada em **unidades da tabela da fonte** (`fontmap.py`), já multiplicadas pela escala
｛N：｝. Calibração em FORMATOS.md §6:
- 1 u ≈ 0,75 px de tela (480×272);
- o texto começa em x≈64; área segura até 484 u (x≈427); estrelas da caixa em x≈448 (≈512 u); borda da tela em 480 px (≈555 u).

O "linha mais larga=627px" do log do construtor está, na verdade, em **unidades**: 627 u ≈ x 534 px.

## 2. Por que acontece
- **No original JP**, o motor quebra a linha **por caractere** a 470 u. As falas alongadas do JP também passam da largura e o
  jogo as continua na linha seguinte: "ちっくしょ～×16っ！！" em escala 130 ≈ 561 u; "ラブリーマイエンジェルあやせたんキター！！" em 140 ≈ 504 u.
- **No PT (D1 e D2)**, essa quebra automática do EBOOT está desligada, como no EN (`ferramentas/eboot_pt.py`: 6× 470 → 1280). Quem
  quebra é o construtor (`quebra.Layout`), por palavra. **Uma palavra maior que a linha não é partida**: a função antiga
  `wrap_words`, que partia por caractere, não é mais usada.

## 3. Ocorrências nos dois discos (`LINHAS_ACIMA_480.tsv`, script `AG/scripts/ag19_linhas_largas_07dez.py`)
Há 229 linhas acima de 480 u. 226 ficam em 481–484 u, a tolerância de projeto (até x≈427, antes das estrelas). **Só 3 passam da área
segura, todas no D2; o D1 não tem nenhuma:**

| unidade | JP | PT vigente | largura | na tela | no jogo |
|---|---|---|---|---|---|
| `_KIFK_0015A`@108 (Kanako) | ｛130：だ――――っ！＿ちっくしょ～～…っ！！｝ | ｛130：Aaaaaah——!＿Drooooooooooooooga～×14!｝ | 627 u | x≈534 | **CORTADA** (s36): os ～ cobrem as estrelas e somem na borda da tela; "!」" não aparece. No Histórico ela aparece inteira |
| `_BKIR_0018A`@111 (Ayase) | しねしね…ェ――！！！！ | Morramorra…morraaa——!!!! | 519 u | x≈453 | não visto; passa sobre as estrelas (x≈448) |
| `_FAYA_0006G`@73 (Kyousuke) | ｛140：ラブリーマイエンジェルあやせたんキター！！｝ | ｛140：Chegou a Lovely My Angel Ayase-tan!!｝ | 496 u | x≈436 | não visto; passa da área segura, antes das estrelas |

## 4. Candidata (preserva texto, entonação, códigos e escala; só acrescenta ＿, como a quebra por caractere do JP)
| unidade | candidata | linhas resultantes |
|---|---|---|
| `_KIFK_0015A`@108 | ｛130：Aaaaaah——!＿Drooooooooooooooga～～～～～～～**＿**～～～～～～～!｝ | 168 / 457 / 189 u (3 linhas, 1 caixa) |
| `_BKIR_0018A`@111 | Morramorramorramorra**＿**morramorramorramorraaa——!!!! | 231 / 306 u |
| `_FAYA_0006G`@73 | ｛140：Chegou a Lovely My Angel**＿**Ayase-tan!!｝ | 350 / 156 u |

- O alongamento (14 ～, 8× "morra") é a entonação do original (16 ～, 8× しね). Ele fica **integral**: nenhum caractere removido.
- **Teste no jogo da candidata do @108** (s37, ISO de inspeção, software 1×): 3 linhas dentro da caixa, antes das estrelas, com
  "～～～～～～～!」" completo. Histórico também completo. Folha: `FOLHA_AG19_KIFK0015A_108_jogo_sw1x_x2.png`.
- **Alternativa de ferramenta** (não preparada): fazer o `quebra.Layout` partir por caractere as palavras maiores que a linha, como
  o JP. Só afetaria essas 3 unidades, mas o ponto de corte ficaria automático (por exemplo, no meio de "Drooo…ga"). A candidata
  manual escolhe o corte dentro do alongamento.

## 5. Decisão do Mike
Aplicar as 3 quebras nos arquivos de cena oficiais do D2, com backup e ST mantido (rev1). O defeito do @108 está comprovado no jogo;
o do @111 e o do @73 só por medida. ISOs de inspeção (só teste, reprodutíveis):
- `build/iso_teste/Oreimo_D2_INSPECAO_KIFK0015A_AG19_07dez.iso`;
- `build/iso_teste/Oreimo_D2_INSPECAO_KIFK0015A_AG19_CANDIDATA_07dez.iso`.
