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
  prólogo, o Record 46, que só se obtém na rota da Kanako (`_KIFK_0007A`): ou seja, Records de partidas anteriores valem na seguinte.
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
| Tamaki `_LTAM` | Record 46 @793 (obtido em `_KIFK_0007A` numa partida anterior) | 4 | `_LTAM_0003A` (vídeo ED2) | — | só com progresso |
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

## 5. AG21 com a semântica nova (D1, `BKIR_0107A`, janela 217)
- As duas entradas são `(Record 28, destino, contagem)`: a 1ª tem **contagem 0** (exibida, nunca aceita, inerte nas 3 versões); a 2ª tem
  contagem 4 (aceita durante as 4 falas seguintes) e **é a que funciona**.
- JP: as duas apontam para o 465 (601 → 466, ramo "それが今の……新しい自分とやらの本音なのか？" até o 615 e o final `BKIR_0150E`).
- **Entrega:** 1ª = 466 (certo, mas inerte), **2ª = 465 = o 703 para `BKIR_0109E` que fecha o ramo do Record 27** → usar o O.R.E. 28 pula direto para o `BKIR_0109E`
  (o destino do Record 27, sem as falas do ramo do Record 28). Nenhuma divergência de tradução; é o remapeamento antigo do 1301.
- **EXP:** 466/466 = equivalentes ao JP.
- Efeito medido (simulação sobre as ISOs): na entrega, **31 das 167 falas do `BKIR_0107A` ficam inalcançáveis**; na EXP 167/167. O
  `BKIR_0150E` continua alcançável por `BKIR_0125A`. **Não há CG do Álbum** nesse ramo, então o AG21 não impede o "CG completo".
- Reprodução no jogo: rota da Kirino do D1, com o O.R.E. 28 (obtido em `BKIR_0105A`@60) usado na janela 217 do `BKIR_0107A` ainda não
  feita.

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
      apareceu porque o save No. 05 não tem o Record 46).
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
