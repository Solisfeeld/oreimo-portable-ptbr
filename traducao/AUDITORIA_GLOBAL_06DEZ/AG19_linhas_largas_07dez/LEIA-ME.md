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

## 6. APLICAÇÃO OFICIAL (07/12, noite — autorização do Mike, item 1)
- **Aplicadas nas cenas oficiais do D2** as 3 quebras da §4, exatamente como na candidata: só a linha `PT:` de cada unidade mudou.
  Palavras, caracteres, alongamento, escalas ｛N：｝, pontuação, NT e ST (rev1) preservados. Script
  `AG/scripts/ag19_aplicar_quebras_07dez.py`: confere que o PT novo sem o ＿ inserido é o antigo (no @73, o ＿ ocupa o espaço entre
  "Angel" e "Ayase-tan") e que JP/EN/ES/HB/NT/ST e todas as demais unidades ficaram idênticos. Backup das 3 cenas:
  `PF/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ/`; relatório `aplicacao_oficial/APLICACAO_AG19.tsv` (sha256 antes/depois) e
  `aplicacao_oficial/DIFF_ANTES_DEPOIS.txt` (3 linhas).
- Larguras: @108 627 → 168/457/189 u; @111 519 → 231/306 u; @73 496 → 350/156 u. Todas na mesma caixa.
- **Validadas no jogo as 3** (ISOs de inspeção montadas das cenas OFICIAIS, software 1×; mecanismo de inspeção = a cena no lugar do
  prólogo, não é execução normal): s39 (`_KIFK_0015A`@108), s40 (`_BKIR_0018A`@111), s41/s41b (`_FAYA_0006G`@73). Caixa e
  Histórico completos, texto antes das estrelas. Folha: `aplicacao_oficial/FOLHA_AG19_3_UNIDADES_OFICIAIS_jogo_sw1x.png`.
  (A 1ª captura da s41 pegou a caixa ainda sem texto; a s41b repetiu com capturas em série.)
- A ISO de inspeção do @108 montada das cenas oficiais tem **o mesmo md5 da candidata testada na s37** (60c50f52…): a aplicação
  reproduz exatamente o que foi testado. As 2 ISOs de inspeção antigas foram removidas depois de reproduzidas byte a byte
  (`aplicacao_oficial/REMOCAO_ISOS_INSPECAO_AG19_07DEZ.md`). As 3 ISOs de inspeção oficiais, criadas nesta etapa, também foram
  apagadas depois dos testes (reprodutíveis pelo mesmo comando; md5 em `MD5_ISOS_INSPECAO_OFICIAIS.txt`).
- O mecanismo de quebra (`quebra.Layout`) e o EBOOT **não** foram alterados: as 3 correções localizadas resolvem os 3 casos.

## 7. Regressão permanente: `testes/teste_area_segura_caixas.py`
- Por que as 3 passaram despercebidas: o `teste_quebra.py` só audita o **Disco 1** e o **tipo 100**. O teste novo cobre D1 + D2,
  tipos 100 e 104, montando cada fala com o mesmo layout do construtor; com `--iso X.iso` lê as falas **dentro do RES.DAT** de uma ISO
  construída (verificação de futuras construções).
- Testes negativos embutidos: as 3 versões anteriores (do backup) TÊM de ser acusadas, uma palavra sintética de 66 caracteres e um
  bloco OBJ sintético também; as 3 corrigidas e uma fala comum não podem ser acusadas.
- **Correção do meu relatório anterior:** eu tinha escrito que "só 3 passam da área segura". Na verdade, 7 linhas passam de 484 u:
  as 3 do AG19 (496–627) e **4 marginais de 485–489 u**, todas no D2 e com escala ｛N：｝ (o `quebra.Layout` estima a escala palavra a
  palavra; a linha remontada sai 1–5 u mais larga). Elas ficam em x≈428–431, dentro da caixa. Atenção: o FORMATOS.md §6 põe as
  estrelas em x≈448, mas o comentário do `construir.py` (31/10) põe a 1ª estrelinha em x≈426. Por isso as 4 precisam de conferência
  no jogo (ocorrência **AG19b**). Por ora ficam registradas como **exceções** em `testes/area_segura_excecoes.tsv` (texto exato, motivo,
  ocorrência). O teste as mostra como AVISO, e qualquer outra linha larga reprova. Exceção que deixar de ocorrer é listada para ser retirada.
  - `_GSEN_0003A`@52 (485 u) ｛125：Mas eu tenho certeza de que tem público!｝
  - `_GSEN_0003A`@72 (487 u) Ei, já chega, Sena. ｛150：Se não calar a boca, eu｝
  - `_GSEN_0024A`@329 (489 u) ｛130：Aaaaaaaaaah!!!!! Um dia a Kirino também｝
  - `_KIFK_0032A`@183 (486 u) ｛150：P-pera! O-o que você disse agora!?｝
  Também registradas: 2 linhas JP da cena de depuração `AASTARTPOINT` do D1 (nunca exibidas no jogo).

## 8. AG19b no jogo (07/12/2026, noite 2) — 4 linhas marginais (485–489 u)
ISOs de inspeção (`construir.py --disco 2 --base-jp --inspecao CENA`, cenas oficiais), PPSSPP software 1×; md5 em
`AG19b_inspecao/MD5_ISOS_INSPECAO_AG19b.txt`; rotas `AG19b_inspecao/rota_*.txt`; folha `AG19b_inspecao/FOLHA_AG19b_jogo_sw1x.png`
(capturas reais 2×, régua separada em x=429, onde começa a decoração de corações da caixa).

| linha | resultado | sessão (`testes/visuais/etapaE_07dez/`) |
|---|---|---|
| `_KIFK_0032A` "P-pera! O-o que você disse agora!?" (486 u) | **vista**: termina em x≈421 (com o 」); a decoração começa em x≈429; sem contato | s5x_INSPECAO_d2_KIFK0032A_AG19b_sw1x |
| `_GSEN_0003A`@52 "Mas eu tenho certeza de que tem público!" (485 u) | **vista**: termina em x≈405; ~24 px de folga | s5x_INSPECAO_d2_GSEN0003A_AG19b_sw1x |
| `_GSEN_0003A`@72 "Ei, já chega, Sena. Se não calar a boca, eu…" (487 u) | **não alcançada**: 60 capturas em série pelo caminho padrão (○) não passam por ela; fica num trecho que o ○ não percorre (ramificação ou réplica) | s5y_INSPECAO_d2_GSEN0003A_linha2_serie_sw1x (e a 1ª tentativa, `…_TENTATIVA1_passou_da_linha`) |
| `_GSEN_0024A` "Aaaaaaaaaah!!!!! Um dia a Kirino também…" (489 u) | **INCONCLUSIVO**: nas 2 tentativas o emulador para com "Bad execution access" ~2 min depois do início da cena. Hipótese: efeito da inspeção, que troca só o OBJ e deixa faltar os recursos da pasta da cena. **Não** é registrado como defeito da tradução | s5x_…_TENTATIVA1_erro_emulador, s5y_INSPECAO_d2_GSEN0024A_AG19b_sw1x (`ppsspp_stdout.log`) |

Leitura: nas duas linhas vistas, a medida em unidades superestima a posição real na tela (a 485 u termina em x≈405, não em ≈428).
As duas restantes têm 487 e 489 u, a mesma ordem de grandeza. Fica como **exceção registrada** no teste
(`testes/area_segura_excecoes.tsv`), sem correção proposta. Para fechar as 2 restantes: jogar até elas ou fazer uma inspeção com a
pasta inteira da cena (`ferramentas/iso_gravacao_jp.py --base`).
As 3 ISOs de inspeção do AG19b foram apagadas depois das sessões. Elas são saída determinística do comando acima sobre as cenas
oficiais, e os md5 estão registrados.

## 9. AG19b — continuação (07/12/2026, pedido "continuidade pós-ISO EXP do D1", item 4)
**`_GSEN_0003A`@72: o caminho foi achado no OBJ (D2 JP; a estrutura é a mesma no PT).**
- O bloco 62 é uma janela de Record (tipo 1301) com uma opção: o O.R.E. de id 47 (0x2f), destino o bloco 66, campo de contagem 2.
- Sem usar o Record, a cena segue por 63–64 e o bloco 65 (tipo 702) salta para o bloco 92. As falas 66–73, com a @72, só aparecem
  quando o jogador **usa o O.R.E. 47** nessa janela. É por isso que o ○ pelo caminho padrão nunca passou por ela (§8).
- O O.R.E. 47 é obtido em `_GSEN_0000A`: cut-in no bloco 85 (tipo 1000, parâmetro 47) e registro no bloco 86 (tipo 1300). Ele também
  aparece como registro em `_GSEN_0003A`@114 e `_GSEN_0006A`@134.
- Uma inspeção com a cena no lugar do prólogo, em jogo novo, não tem esse O.R.E. Para ver a @72 sem fabricar save, é preciso jogar
  de `_GSEN_0000A` (obtém o O.R.E.) até `_GSEN_0003A` e usá-lo na janela. Isso fica registrado como caminho de teste, e não foi
  executado nesta etapa.
- **Medida:** 487 u. As duas linhas vistas no jogo (485 e 486 u) terminam em x≈405 e x≈421, antes da decoração (x≈429).
- **Estado:** exceção registrada, sem correção proposta (a fala não foi alterada) e **INCONCLUSIVO no jogo**, por não ter sido
  alcançada, e não por defeito.

**`_GSEN_0024A`:** a hipótese do §8 é que a inspeção trocava só o OBJ. Para testá-la existe agora o
`AG/scripts/iso_inspecao_pasta_07dez.py`, que copia a pasta inteira da cena (OBJ, voicepack, cut-ins, balões) para o lugar do prólogo
sobre qualquer ISO base, e o seekmap é refeito. O resultado da nova tentativa vem abaixo.

## 10. `_GSEN_0024A` com a pasta inteira (07/12/2026, noite 3) — sessões s64–s67 (`testes/visuais/etapaE_07dez/`)
ISOs de inspeção com a pasta inteira, sobre a EXP do D2 e sobre o JP: md5 em `AG19b_inspecao/MD5_INSP_PASTA_GSEN0024A.txt`;
foram apagadas depois do uso (`AG19b_inspecao/REMOCAO_ISOS_INSP_PASTA_GSEN0024A.txt`; reconstrução = md5 igual).
- **"Bad execution access" não se repetiu** em nenhuma das 6 execuções: s64 EXP e JP, s65 EXP e JP, s66 e s67.
  - O erro do §8 vinha da inspeção que trocava só o OBJ. É limitação daquele método, **não defeito da tradução**.
- **s64 (`until`, ○ a cada 2,5 s):**
  - EXP: ficou 15 min na fala @28, com o jogo respondendo (só o indicador piscava).
  - JP: chegou à @50 no mesmo tempo.
  - **Não se repetiu:** na série com captura (s65), EXP e JP percorrem a cena inteira, sem parar, até o mesmo final
    (`_GSEN_0027E`, "Não tem como eu entrar na Bandai Namco Games / FIM!!"), etapa por etapa no mesmo número de passos.
  - Fica registrado como efeito do modo `until` nesta cena. A causa não foi determinada, e não há indício de defeito do PT.
- **Caminho da @329:**
  - A cena tem 3 janelas de Record (blocos 90, 184 e 299). A @329 fica no ramo da janela **299** (O.R.E. 55 → bloco 304).
  - O O.R.E. 55 é obtido **na própria cena** (bloco 292, cut-in "GOLPE ESPECIAL / Pegou!" visto na s66).
  - Na s66, na janela, ← abriu a lista e □ usou o O.R.E. ("USOU!!"); a cena seguiu pelo ramo @304–@331.
- **@329 vista no jogo (s67):** "｛130：Aaaaaaaaaah!!!!! Um dia a Kirino também｝ ／ ｛130：vai ter namoradooooo!!!!｝".
  - A 1ª linha termina em **x≈412**; a decoração começa em x≈429. Sem contato. A fala não foi alterada.
  - Captura: `AG19b_inspecao/AG19b_GSEN0024A_329_EXP_sw1x_x2.png`.
- **Saldo do AG19b:** 3 das 4 linhas foram vistas no jogo sem contato:
  - `_KIFK_0032A`: x≈421;
  - `_GSEN_0003A`@52: x≈405;
  - `_GSEN_0024A`@329: x≈412.
  - A @72 do `_GSEN_0003A` continua INCONCLUSIVA no jogo, pelo ramo de Record com O.R.E. de outra cena.
  - As 4 continuam como exceção individual em `testes/area_segura_excecoes.tsv`, com o resultado de cada uma. O teste deu
    37.166/37.166, com 4 avisos.
- **Achado novo nas mesmas sessões: AG22** (texto ampliado que passa do pé da caixa). Ver `AG/AG22_altura_escala_07dez/LEIA-ME.md`.
- **Cartão isolado:**
  - A s64 (base JP) gravou o save do D2 (`NPJH50569`, autossalvamento do jogo) às 21:09.
  - O cartão foi restaurado a partir do checkpoint `D2_22NOV_ap_slot05_…`: os 6 arquivos são idênticos à referência, e o cartão ficou
    12/12.
  - Os arquivos alterados foram guardados em `build/checkpoints/_CARTAO_ALTERADO_s64_07dez_NPJH50569/`.
  - As s65–s67 rodaram com o cartão alterado. Isso não afeta a cena inspecionada, que é o prólogo em jogo novo.

## 11. `_GSEN_0003A`@72 vista no jogo (07/12/2026, noite 4) — sessão s70, AG19b fechado 4/4
- ISO de inspeção com a pasta inteira de `_GSEN_0000A` no lugar do prólogo, sobre a ISO EXP do D2 (`Oreimo_D2_insp_pasta_GSEN0000A_EXP_07dez.iso`,
  md5 em `AG19b_inspecao/MD5_INSP_PASTA_GSEN0000A.txt`; log de construção no mesmo lugar).
- Jogo novo, ○ em série (`AG19b_inspecao/rota_GSEN0000A_ate_0003A_s70.sh`): `_GSEN_0000A` → `_GSEN_0001T` (Conversa a Dois) →
  `_GSEN_0002A` → `_GSEN_0003A`. As cenas se encadearam sozinhas pelos saltos 703, e o O.R.E. 47 foi obtido no caminho, sem save
  fabricado nem escrita na RAM.
  - A parada foi feita por busca do texto da @60 na RAM, no passo 146.
- Na janela do bloco 62: ← selecionou o Record "Veterano do Assédio" (aparece "USAR?") e □ o usou ("USOU!!"). A cena seguiu pelo ramo
  @66–@73.
  - Folha: `AG19b_inspecao/FOLHA_GSEN0003A_record47_USOU_66a73_EXP_sw1x.png`.
  - Detalhe da @72: `AG19b_inspecao/AG19b_GSEN0003A_72_EXP_sw1x_x2.png`.
- **@72 (487 u):** "Ei, já chega, Sena. ｛150：Se não calar a boca, eu｝" termina em **x≈415**. A decoração começa em x≈429, então
  **não há contato**. A 2ª linha termina em x≈347, e as 2 linhas cabem na altura da caixa.
- **AG19b: 4/4 linhas vistas no jogo sem contato.** Nenhuma fala foi alterada. As exceções continuam documentadas, agora com o
  resultado no jogo, e o teste de regressão dá 37166/37166.
- Cartão isolado: 12/12 depois da sessão. A ISO de inspeção foi apagada depois da prova de reprodutibilidade (md5 idêntico; `AG19b_inspecao/REMOCAO_ISO_INSP_PASTA_GSEN0000A.txt`).
