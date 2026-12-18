# Rotas, finais e conteúdos desbloqueáveis — D1 e D2 (08/12/2026)

Pedido: `AG/PROMPT_MIKE_08DEZ_ROTAS_FINAIS_DESBLOQUEAVEIS.txt` (item 2: mapa das rotas; item 3: ramo C/`_JDAI`; item 13: matriz).
Tudo nesta pasta é **estático** (lido dos OBJ do JP extraído; a estrutura das ISOs EXP é a mesma, E11 = 0 erro), salvo onde se diz
"no jogo". Nada foi alterado em cena, manifesto, A3, EBOOT ou ISO.

## 1. Como o jogo decide o caminho (lido no código e nos scripts)
Além das janelas de Record (1301) e das réplicas (1400), os scripts usam **variáveis**:
- **tipo 0** = atribuição: `+6` escopo (0 = da partida, gravada no save; 1 = do sistema, vale para todas as partidas), `+10` variável,
  `+14` operação (0 = recebe, 1 = soma), `+18` valor;
- **tipo 1** = condição: `+6` n condições (todas têm de valer); cada uma = (escopo, variável, comparador, 2, valor). Se valem, executa
  o bloco seguinte (em geral um 702/703); se não, pula esse bloco.
- **Comparadores** (rotina do EBOOT do D2 em `0x088354FC`, achada no dump de código da sessão s68 e conferida pelo uso):
  0 `==`, 1 `!=`, 2 `<=`, 3 `<`, 4 `>=`, 5 `>`. Conferência semântica: nas Conversas a Dois a variável 11 soma 1 a cada réplica dada
  e o sucesso é `[11] >= 2` (comparador 4); no D1 a afeição da heroína entra na rota com `[0] >= 12` (comparador 4).
- **1301** (janela de Record): cada opção = (Record, destino, nº de falas em que é aceita). **Contagem 0 = opção exibida, mas não
  aceita.** O lado na tela segue a posição na lista: 1ª opção = ←, 2ª = → (confirmado no jogo, s79b: na janela 920 o Record 5 é a
  2ª opção e o ← não o usa). Sem usar Record, o texto segue adiante.
- **Records 0 e 1** são o "Sim"/"Não" das perguntas (obtidos no tutorial do prólogo do D2, blocos 138 e 147).
- **1300** modo 0 = obtém o Record; os Records ficam na coleção O.R.E. do sistema. No D2 a rota da Tamaki (`_LTAM`) só abre usando, no
  prólogo, o Record 46, que só se obtém na rota da Kanako (`_KIFK_0007A`): ou seja, Records de partidas anteriores valem na seguinte
  (confirmado no jogo em 08/12, s86: Record 46 obtido na partida KIFK e usado num Novo jogo; ao carregar um save antigo, não testado).
- **705** = fim de jogo (volta ao título; o jogo autossalva o sistema). **707** = créditos.
- **1900** (só D2) = consulta de save do jogo anterior (ramo C do tipo 104; `P07/DIAGNOSTICO_P07.md` §9).

Scripts (só leitura), em `AG/scripts/`:
- `rotas_estatico_08dez.py`: simula o interpretador e explora todos os estados. D2 por enumeração exata. D1 por intervalos nos
  contadores de afeição (enumeração exata inviável: ~10⁶ combinações por cena). O método de intervalos foi **validado no D2**: dá as mesmas
  cenas, condições e janelas da enumeração exata. Opção `--iso=` usa a estrutura de uma ISO PT (entrega/EXP do D1).
- `rotas_testemunhas_08dez.py`: para cada fim do D2, a sequência mínima de ações (busca 0-1: usar Record ou dar réplica custa 1).
- `rotas_plano_piloto_08dez.py`: transforma um roteiro em plano do piloto (`ferramentas/ppsspp/piloto.py`).
- `rotas_resumo_08dez.py`: resumo por grupo de cenas e mapa das CGs do Álbum por cena.

Arquivos: `ROTAS_D{1,2}_CENAS.tsv` (cada cena: rota, cenário em que é alcançada, se já na 1ª partida, fim, nó do Fluxograma, Records
obtidos), `ROTAS_D{1,2}_JANELAS.tsv`, `ROTAS_D{1,2}_CONDICOES.tsv`, `ROTAS_D{1,2}_RESUMO.txt`, `ROTAS_RESUMO_D{1,2}.tsv`,
`ROTAS_CG_D{1,2}.tsv`, `ROTAS_D2_ROTEIROS*.tsv`, `D1_ENTREGA/` e `D1_EXP/` (mesma simulação sobre as ISOs do D1).

## 2. Disco 2 — 268 cenas (fora o menu de depuração)
**Ponto de entrada comum:** prólogo `_AKYO_0000A` (tutorial de Records; perguntas da Kiririn e da Kuronyan nas janelas 215, 399,
567 e 623, que decidem quais Records de heroína o jogador recebe). Depois vem a escolha do dia (janelas 915–945, um Record por
heroína). Sem usar nenhum, o Kyousuke vai à livraria (rota `_IYAM`). Cada rota segue linear até o fim, com janelas e réplicas que levam
ao final bom ou aos finais ruins. Os finais ruins (`…E`) terminam no "Teatro Kiririn & Kuronyan" (`…B`).

| rota | entrada (prólogo) | cenas | finais bons (créditos) | finais ruins (teatro) | decisões para o final bom (roteiro mínimo) |
|---|---|---|---|---|---|
| Kirino `_BKIR` | Record 4 @915 | 37 | `_BKIR_0035A` | `_BKIR_0040B` | réplica `_BKIR_0013T`@32 |
| Kuroneko `_CKUR` | @215 Sim, @399 Rec 0, @567 Rec 3 → Record 5 @920 (→) | 30 | `_CKUR_0024E`, `_CKUR_0024F` (6 réplicas) | `_CKUR_0025B` (Rec 20 @`_CKUR_0018B`77) | nenhuma para o 0024E |
| Saori `_DSAO` | Record 6 @925 | 36 | `_DSAO_0034A` (vídeo ED2) | `_DSAO_0060B` | Records 21, 24, 26, 29, 25 nas 5 janelas do `_DSAO_0031A` |
| Manami `_EMAN` | @215 Sim, @399 Rec 0 → Record 7 @930 (→) | 32 | `_EMAN_0029E` | `_EMAN_0026B`, `_EMAN_0030B` | réplicas `_EMAN_0008T`@72, `_EMAN_0023T`@39 e @79 |
| Ayase `_FAYA` | @215, @399, @567 Rec 2 → Record 8 @935 | 40 | `_FAYA_0033E` | `_FAYA_0004B`, `0008B`, `0020B`, `0026B`, `0031B` | Records 41, 40, 42, 43 + 3 réplicas `_FAYA_0025T` |
| Kanako `_KIFK` | @215, @399, @567 Rec 2, @623 Rec 0 → Record 9 @940 (→) | 41 | `_KIFK_0039E` (vídeo ED_KA) | `_KIFK_0038B` | nenhuma (a réplica do `_KIFK_0030T`@46 leva ao ruim) |
| Sena `_GSEN` | Record 10 @945 | 30 | `_GSEN_0029E` | `_GSEN_0027B` | Records 55, 53, 55 (`_GSEN_0024A`@299, `_GSEN_0025A`@57 e @188) |
| livraria `_IYAM` | nenhum Record no dia | 10 | `_IYAM_0008E` | `_IYAM_0007B` | réplica `_IYAM_0003T`@28 |
| Tamaki `_LTAM` | Record 46 @793 (obtido em `_KIFK_0007A`@132 numa partida anterior, **só se as 2 réplicas do `_KIFK_0006T` forem dadas**, parte[122] = 1; a mesma partida tem então de usar o Record 45 no `_KIFK_0022A`, janela que se repete até usar um Record) | 4 | `_LTAM_0003A` (vídeo ED2) | — | só com progresso |
| Cenários extras `_JDAI` | menu Extras | 7 | — | — | ver §4 |

Totais: 23 cenas com fim de jogo (10 finais bons com créditos + 13 teatros). Alcançáveis pelo script: **257/268 já na 1ª partida**,
**261/268** com progresso (as 4 `_LTAM`). Os 7 `_JDAI` só pelo menu. Conversas a Dois: 35 cenas, 103 réplicas. Janelas de Record: 61.
Records obtidos: 56. Álbum: 71 entradas, 230 imagens, 227 exibidas em cena. As 3 restantes (443–445, 「俺妹ファミリーコンプリート！」)
são o prêmio do Álbum completo.
**Desbloqueios por fim** (avisos 302, na 1ª vez): todo fim acrescenta às Opções 「ツーショット弾幕」 e 「ツーショットヒント」
(Conversa a Dois). Cada final bom de heroína acrescenta o cenário extra dela, se o Bônus de conexão (variável de sistema 71) estiver
ativo.

## 3. Disco 1 — 299 cenas
**Estrutura:** rota comum `AKYO` (51 cenas: dias, Conversas a Dois, 27 janelas de Record) com afeição por heroína (variáveis da partida
0–4, somadas nas escolhas). Em `AKYO_0200A` a rota da heroína é decidida por `flag de rota == 1` e `afeição >= limite` (Kirino 12,
Kuroneko 10, Saori 6, Manami 9, Ayase 4). Depois: rotas `BKIR`, `CKUR`, `DSAO`, `EMAN`, `FAYA`, `KIFK` com vários finais cada.
- Fins (705): **34**, dos quais 3 sem sufixo E (`DSAO_0087A`, `FAYA_0044A`, `LAKA_0000`, `MGIM_0000` têm 705 dentro da cena).
- **268 cenas já na 1ª partida; 31 só com progresso**: a rota "if" `GIFG` (25 cenas, 7 finais) exige os **5 finais verdadeiros**
  (variáveis de sistema 0–4, gravadas em `BKIR_0160E`, `CKUR_0210E`, `DSAO_0110E`, `EMAN_0090E`, `FAYA_0120E`); o `FAYA_0120E` (HAPPY END)
  e `FAYA_0045A` também dependem de progresso; `HKYM_0000E`, `IYAN_0000E`, `JROC_0000E`, `MGIM_0000` idem.
- Records carregados para a partida seguinte: avisos 302 em `BKIR_0160E`, `FAYA_0044A`, `LAKA_0000`, `MGIM_0000`.
- **Álbum: 87 entradas, 168 imagens.** 167 aparecem em cena. A 166 「こんぷりーと」 é o prêmio de quem completa o resto. **17 imagens só
  aparecem em cenas que exigem progresso** (`ROTAS_CG_D1.tsv`, coluna so_progresso): GIFG_0050E (17, 18), FAYA_0120E (139–142),
  HKYM_0000E (143), MGIM_0000 (148–152), IYAN_0000E (153, 154), JROC_0000E (160–162).

## 4. Ramo C do tipo 104 e Cenários extras (D2) — o que a gameplay legítima exige
- Condição (P07 §9): save do D1 com **CGs de evento completas** (byte 8 do `SYSTEM.DAT` do NPJH50568), ou o save completo do Portable de
  2011.
- Pelo item 3 do mapa: "CGs completas" = as 86 entradas do Álbum do D1 vistas (167 imagens). Isso exige percorrer, no D1, as cenas de
  todas as rotas que exibem CG, **incluindo a rota if `GIFG` e os finais extras**, que só abrem depois dos 5 finais verdadeiros.
  **Uma rota só não basta**: são, no mínimo, os 5 finais verdadeiros + a rota GIFG até o `GIFG_0050E` + `HKYM`, `IYAN`, `JROC`, `MGIM`
  e o `FAYA_0120E`, além das cenas com CG nos ramos que esses finais não percorrem.
- No D2, os `_JDAI` aparecem no Extras quando a variável de sistema 71 (Bônus de conexão de dados) vale 1 e o final bom da heroína foi
  visto (aviso 302 「おまけに『おまけシナリオ・X編』が追加されました」).
- Estado: **bloqueado**. É viável por gameplay normal com o piloto, mas é longo (estimativa no relatório da etapa). Nenhum save foi
  fabricado.
- **11/12: condição do D1 CUMPRIDA em jogo normal** — Álbum do D1 completo (168/168, entrada 87 "Completo"), aviso 3213 e aviso da
  "Conexão de dados" confirmados e sistema gravado pelo jogo (s98); checkpoint `build/checkpoints/D1_ROTAS_11dez_album_completo`. Próximo: D2.

## 5. AG21 com a semântica nova (D1, `BKIR_0107A`, janela 217)
- As duas entradas são `(Record 28, destino, contagem)`: a 1ª tem **contagem 0** (exibida, nunca aceita, inerte nas 3 versões); a 2ª tem
  contagem 4 (aceita durante as 4 falas seguintes) e **é a que funciona**.
- JP: as duas apontam para o 465 (601 → 466, ramo "それが今の……新しい自分とやらの本音なのか？" até o 615 e o final `BKIR_0150E`).
- **Entrega:** 1ª = 466 (certo, mas inerte), **2ª = 465 = o 703 para `BKIR_0109E` que fecha o ramo do Record 27** → usar o O.R.E. 28 pula direto para o `BKIR_0109E`
  (o destino do Record 27, sem as falas do ramo do Record 28). Nenhuma divergência de tradução; é o remapeamento antigo do 1301.
- **EXP:** 466/466 = equivalentes ao JP.
- Efeito medido (simulação sobre as ISOs): na entrega, **31 das 167 falas do `BKIR_0107A` ficam inalcançáveis**; na EXP 167/167. O
  `BKIR_0150E` continua alcançável por `BKIR_0125A`. **Não há CG do Álbum** nesse ramo, então o AG21 não impede o "CG completo".
- Reprodução no jogo: **EXP reproduzida** em jogo normal (s90r5, 08/12 15h22): O.R.E. 28 usado na janela 217 → PT 467 (= JP @466) → PT 603 →
  `BKIR_0150E`, 74/74 cenas (`AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md` §4). **Entrega reproduzida** (s110, 12/12): O.R.E. 28 na janela 217 → `BKIR_0109E` imediato, como previsto (AG21 §4).

## 6. Jogo normal com o piloto (PPSSPP isolado) — método e separação das evidências
- **Jogo normal** = execução do jogo sem ISO de inspeção, só com botões (○, ←/→, □, R para o modo pular do próprio jogo) e leitura de
  RAM (oráculo do bloco `0x08B0B1E8` e índice da cena `0x08B0B1E4` no D2, achado em 08/12 com `scan32/filter32`). Nada é escrito
  na RAM nem no save. O piloto (`ferramentas/ppsspp/piloto.py`, comando `piloto PLANO.json` do `servidor_comandos.py`) segue o
  roteiro mínimo (`rotas_plano_piloto_08dez.py`). Partidas registradas em **`PARTIDAS_JOGO_NORMAL.tsv`**. Executor em lote:
  `AG/scripts/rotas_sessao/rodar_rotas.sh ISO SLOT PREFIXO PLANOS…`; carga de save: `rotas_sessao/carregar_slot.sh`.
- **Inspeção** (ISO que troca a cena do `AKYO_0000A`) e **teste de função** (telas, Instalar, Extras) ficam fora desse registro. O
  cartão isolado já tinha progresso de sessões anteriores, inclusive de inspeções: **Álbum e Fluxograma do D2 não são numeradores de
  jogo normal** (em 08/12, Fluxograma "Progresso: 22%" e várias CGs de rotas não jogadas em 08/12 já liberadas). Servem para mostrar
  que o progresso é registrado.
- Lições do piloto (todas corrigidas no código):
  1. lado na janela = posição na lista COMPLETA de opções (a de contagem 0 também aparece): na janela 920 o Record 5 é a 2ª (→);
  2. a réplica (1400) abre o balão na 1ª fala depois do bloco (em 92 das 103 réplicas há 1–9 blocos no meio);
  3. depois de um fim (705) o jogo volta ao título e o modo pular/○ inicia um Novo jogo: o piloto para no título (`parar_titulo`);
  4. o modo pular do jogo para em toda fala com janela de Record aberta (escolha do dia do D2: ~35 falas); `parado_seg` 2,5;
  5. **o oráculo mostra o índice do OBJ PT**, que difere do JP onde o PT tem caixas de continuação (`_GSEN_0024A` janela 299 no JP =
     301 na EXP): os planos são gerados com `--iso=` (k-ésimo bloco do mesmo tipo no OBJ PT);
  6. o oráculo fica na última fala durante vídeos (ex. vídeo de encerramento do `_IYAM_0007E`, ~2 min; o ○ não o pula).
  7. janelas que aceitam o Record durante **uma fala só** (`_DSAO_0031A` 110 e 125): na s81 o piloto passou da fala e a rota caiu no
     final ruim; agora ele avança um ○ por vez, esperando o oráculo mudar, e age logo que a janela abre;
  8. a réplica nem sempre entra com um □ só (no `_EMAN_0008T`/`_0023T` e no `_FAYA_0025T`, s82, foi recusada com o balão aberto);
     agora o piloto repete o □ (8 quadros) enquanto o oráculo estiver na fala do balão: 1–3 tentativas bastaram (s84);
  9. o PPSSPP isolado travou 3 vezes (s83, s83b, s84) em fim de vídeo (abertura antes do `_FAYA_0000A`, encerramento do
     `_EMAN_0028A`) com ○ e capturas durante o vídeo; agora o plano leva os blocos 706 de cada cena e o piloto só espera durante o
     vídeo; o executor encerra o emulador isolado se ele não sair com `quit`;
  10. "feita" no log = o piloto apertou os botões; o resultado é a conferência do destino e a captura (ex. Tamaki s82: a janela não
      apareceu porque o cartão nunca obteve o Record 46 — ver 11; a explicação anterior, "o save No. 05 não tem o Record 46", estava
      incompleta).
  11. **Record 46** (s85): só o `_KIFK_0007A`@132 o dá, dentro do ramo que exige parte[122] ≠ 0, gravado no `_KIFK_0006T`@91 só se
      nenhuma réplica faltar (parte[12] = 0: réplicas @34 e @55). A partida KIFK da s81 (mínima, sem réplicas) não o obteve; na s85, um
      Novo jogo também não mostrou a janela @793. Com esse ramo, o `_KIFK_0022A` tem uma janela obrigatória (@30 e @155, laço
      153→155 até usar o Record 44 ou 45; o 44 não é obtido nessa partida → Record 45). Plano: `planos_piloto/rota5_KIFK_0039E_rec46.json`
      (roteiro `ROTAS_D2_ROTEIRO_KIFK_0039E_COM_REC45_46.tsv`, conferido no simulador: termina no `_KIFK_0039E` com os Records 45 e 46).
      **Resultado (s86):** réplicas aceitas (oráculo 40 e 60, ramos "com"), janela @30 com um Record só ("Beijo") usada; `_KIFK_0039E`
      alcançado; no Novo jogo seguinte a janela @793 mostrou o Record 46 ("Lolicon") e a rota foi até o `_LTAM_0003A`.
  12. a regra de vídeo "706 a até 45 blocos" disparou no meio das janelas da escolha do dia (`_AKYO_0000A`@922, s85): o piloto ficou
      6 min sem apertar ○. Agora o plano leva `videos_fala` (falas de onde se chega a um 706 sem outra fala, seguindo saltos e os dois
      lados das condições; `rotas_plano_piloto_08dez.falas_antes_de_video`) e o piloto só espera vídeo nelas (D2: 18 falas em 10 cenas,
      ex. `_EMAN_0028A`@196, `_CKUR_0023A`@102, `_AKYO_0000A`@1012). Planos antigos: `rotas_d1_completar_planos_08dez.py - PLANO`.
  13. nomes de cena do D1 não têm "_" (título `AASTARTPOINT`); o piloto aceita os dois para parar no título.
  14. depois do vídeo final o oráculo fica na mesma fala até o título (707, 302, 705 e o aviso de ficção do reinício, que pede ○).
      A espera de vídeo agora tem limite (`video_max_seg`, padrão 240 s); passado o limite, o piloto volta ao ○ e não espera mais
      nessa fala. Na s86 (KIFK), antes da correção, o piloto ficou parado: um 2º comando `piloto` (plano só com ○, posto na fila de
      comandos do servidor antes do `quit` do executor) levou do aviso ao título, e o jogo gravou o cartão ao chegar nele.
  15. **D1, sistema limpo (s87):** o NPJH50568 antigo (out./2026, com progresso de inspeções) foi copiado para
      `build/checkpoints/D1_CARTAO_ANTES_ROTAS_08dez/` e retirado do cartão. 1ª inicialização: "Não foram encontrados dados salvos…
      Deseja criar novos dados salvos? Sim / Não" → Sim → "Dados salvos criados." (cartão gravado) → aviso da tradução → logotipos →
      título com "Continuar" apagado. Endereços conferidos no jogo: oráculo `0x08B0D1E8` (índice PT do bloco; 1ª fala do
      `AKYO_0000A` = 29) e cena `0x08B0D1E4` (0 = título, 1 = `AKYO_0000A`). Abertura em vídeo (~2 min, ○ não pula).
  16. **D1, modo pular:** com sistema limpo nada está "lido" e o padrão é "Pular com R: Só lido": o R não avança. Configuração do
      jogador (não é progresso): Sistema (START) → Opções → "Pular texto" = Tudo e "Pular com R" = Tudo → **○ Confirmar** (o × volta
      e descarta a mudança — na 1ª tentativa ela se perdeu). Depois disso o R avança ~17 falas/s.
  17. **Travamentos do PPSSPP isolado no D1 (08/12):** 7 entre 11h53 e 14h03 (s89r1–r4, s90r1), quase todos com o piloto apertando ○.
      Causa provável achada no código: com `parado_seg` 1,2 (baixado às 09h para acelerar as falas com janela aberta) o ○ de parado
      vinha antes do limiar de 2 s da espera de vídeo, e o piloto apertava ○ durante o vídeo final (ex. `BKIR_0140E`@248, s90r1) — o
      mesmo gatilho dos travamentos do D2 (s83, s84). Corrigido: limiar do vídeo = min(2 s, 0,6 × `parado_seg`). Outros travamentos
      (ex. `AKYO_0039A`, `AKYO_0043T`, `EMAN_0052A`) não estão perto de vídeo; ficam sem causa conhecida. O executor (`d1_lote.sh` v3)
      reabre o emulador e repete a partida desde o Novo jogo (até 4 tentativas); o cartão só muda nos fins, então nada se perde.
      Tarde de 08/12: mais 5 travamentos sem vídeo (s90r5 `AKYO_0066A`@413, s90r6 `AKYO_0038T`@43, s90r7 `DSAO_0008A`@57, s90r8 no vídeo de
      abertura do `AKYO_0000A` só esperando, s90r9 `AKYO_0137A`@98, s90r10 `CKUR_0110A`@64). O `TimeoutError` vem do pedido ao depurador
      (60 s sem resposta) com a carga da máquina baixa: o PPSSPP para, não fica lento. Hipótese da captura (pausa → leitura do
      framebuffer → retomada) testada nos registros: a última captura veio 1–14 s antes da parada, mas as capturas ocorrem a cada ~13 s
      e o piloto ainda registrou eventos depois delas → **inconclusiva**; nada foi mudado por isso.
  18. **Vídeo no início da cena (D1, 08/12):** `AKYO_0000A` (abertura @20), `AKYO_0010A` (@8/@11) e `BKIR_0130G` (@6/@9) tocam vídeo
      antes da 1ª fala; o oráculo fica no bloco 0 ou 1 e a lista `videos_fala` (falas cujo caminho seguinte chega a um 706) não
      incluía esses blocos → o piloto apertava ○ durante o vídeo (travamento s90r3 em `AKYO_0010A`). Corrigido em
      `scripts/rotas_plano_piloto_08dez.py` (`falas_antes_de_video` parte também do início da cena e acrescenta [0, 1]); planos
      d1_04 em diante regenerados com `scripts/rotas_d1_completar_planos_08dez.py`. Na tentativa seguinte (s90r5) os dois vídeos
      foram esperados sem ○.
  19. **Entrada de contagem 0 = opção exibida, nunca a que funciona (11/12):** as 6 entradas de contagem 0 do D1 (JP) sempre têm o
      mesmo Record e destino com contagem > 0 — na janela seguinte da cena em 4 (`BKIR_0120A`@42 `(11,167,0)` → @47 `(11,167,2)`;
      `DSAO_0037A`@21 → @26; `DSAO_0087A`@105 → @112 e @295 → @301) ou na mesma janela em 2 (`BKIR_0107A`@217 = AG21 e
      `BKIR_0125A`@203: `[(21,288,0),(21,288,3)]`). Guias que mandam "usar X na janela de tal fala" falam da janela de tela
      (os dois blocos); o roteiro tem de mirar o bloco com contagem > 0. A hipótese "contagem 0 aceita" foi refutada (RETOMADA §18).
- Avisos 302 de desbloqueio só aparecem no 1º fim de todos (variável de sistema 2 do D2 = 0); "Jogo salvo." aparece em PT ao fim.

## 7. Disco 1 — roteiros por heroína (`rotas_testemunhas_d1_08dez.py`) e mínimo de partidas
- Busca por heroína: a afeição e a flag de rota das outras 4 são descartadas (condição sobre elas = V ou F); cada roteiro achado é
  **reexecutado de forma exata** com todas as variáveis. Na 1ª partida, os **22 fins** alcançáveis têm roteiro conferido
  (`ROTAS_D1_ROTEIROS_<heroína>.tsv`): Kirino `BKIR_0109E` (16 ações), `0140E` (12), `0150E` (7), `0160E` (14); Kuroneko `CKUR_0190E` (8),
  `0195E` (7), `0200E` (8), `0210E` (22); Saori `DSAO_0087A` (8), `0090E` (12), `0100E` (7), `0102E` (4), `0105E` (7), `0110E` (25); Manami
  `EMAN_0070E` (6), `0080E` (7), `0090E` (21); Ayase `FAYA_0044A` (7), `0100E` (2), `0110E` (5); `KIFK_0003E` (3); `LAKA_0000` (0).
- **Dependências de progresso** (variáveis de sistema; onde são gravadas): 0–4 = finais verdadeiros (`BKIR_0160E`, `CKUR_0210E`,
  `DSAO_0110E`, `EMAN_0090E`, `FAYA_0120E`); 6 = `BKIR_0000A` (2ª entrada na rota Kirino); 7 = `MGIM_0000`; 8 = `EMAN_0070E`; 9 =
  `BKIR_0160E`/`FAYA_0044A`; 10/11 = `LAKA_0000`; 15 = `FAYA_0110E`. No Novo jogo o `AKYO_0000A` concede os Records 63 (sis 9), 61
  (sis 7), 60 (sis 11) e 62 (sis 6). Entradas: GIFG por `AKYO_0025A`@45 (5 finais verdadeiros); HKYM por `AKYO_0160A`@89 (sis 11);
  MGIM por `BKIR_0010A`@145 (sis 6); JROC por `EMAN_0054A` (sis 8 e 3, afeição da Manami < 13); IYAN por `FAYA_0005A`; `FAYA_0120E`
  exige sis 9 e afeição da Ayase ≥ 14 no `FAYA_0044A`.
- **CG completo (condição do ramo C):** limite inferior de **16 partidas** do D1 (`ROTAS_D1_PARTIDAS_CG.txt`: cobertura mínima das 77
  cenas que são as únicas a exibir alguma imagem, sem contar afeição nem ramos dentro das cenas).
- **Detalhes de progresso achados em 08/12 (leitura do script):** a sis 6 só é gravada no `BKIR_0000A`@12-13 se as sis 0–4 (os 5 finais
  verdadeiros) forem todas 1 — "2ª rota Kirino" = rota Kirino depois dos 5 finais verdadeiros. O `AKYO_0000A`@6-11 copia a sis 10 para
  parte[38] a cada Novo jogo, e o `LAKA_0000` tem **3 fins em 3 partidas seguidas**: parte[38] = 0 → fim @367 (sis 10 = 1); = 1 → Record 60
  (@524) e sis 11 (@528), fim @612 (sis 10 = 2); = 2 → fim @856. A HKYM exige a sis 11, ou seja, a **2ª** partida LAKA.
- **Sequência das partidas do D1 (08/12; planos `planos_piloto/d1_*.json`, índices PT da EXP, cena `0x08B0D1E4`):** 1ª fase (sem
  progresso) d1_01 … d1_15 e d1_16 (reprodução do AG21 na EXP: d1_10 + Record 28 no `BKIR_0107A`@217 → `BKIR_0150E` pelo ramo de 31
  falas); 2ª fase d1_17 `FAYA_0110E` (sis 15) → d1_18 `FAYA_0120E` (sis 4) → d1_19 `IYAN_0000E` → d1_20/20b/20c `LAKA_0000` (3 fins) →
  d1_21 `MGIM_0000` (sis 6, 7) → d1_22 `JROC_0000E` → d1_23 `GIFG_0050E` → d1_24 `HKYM_0000E`. A sequência inteira (26 partidas) foi
  reexecutada no simulador com as variáveis de sistema acumuladas: todas chegam ao fim previsto pelas mesmas cenas do roteiro.
  Executor da sessão contínua: `AG/scripts/rotas_sessao/d1_lote.sh` (título → START → ○ Novo jogo → cena = 1 → piloto → separa a partida
  com `rotas_separar_partida_08dez.py` → registra → checkpoint `build/checkpoints/D1_ROTAS_08dez_<plano>`).
