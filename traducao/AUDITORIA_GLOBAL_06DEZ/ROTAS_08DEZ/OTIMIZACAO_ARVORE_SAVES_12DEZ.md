# Otimização das rotas: árvore de ramificações e recuperação de travamentos (12/12/2026)

Pedido: `AG/PROMPT_MIKE_12DEZ_OTIMIZACAO_ROTAS_SAVESTATES.md` (texto recebido interrompido no meio da §5). Regra: nenhuma perda de
qualidade, cobertura ou rigor. Só se elimina a repetição de trechos já percorridos.

## 1. Estado no momento do pedido (12/12, 02h)
- D2: 30/30 cenas com 705 em partida normal.
- D1: 23/34 na tabela + `CKUR_0190E`, `DSAO_0100E` (s105) + **`DSAO_0105E` (s106r2, 02h11, IGUAL ao roteiro)** = **26/34**.
- `DSAO_0105E` precisou de 6 tentativas (5 travamentos do emulador: s105 r1–r4, s106 r1). Cada travamento custou de 6 a 25 min de
  partida perdida. O s106 parou em segurança depois dele (`PARAR_LOTE`, 02h11) para aplicar o método novo.
- Faltam 8 fins do D1: `FAYA_0044A`, `FAYA_0100E`, `GIFG_0009E`, `GIFG_0013E`, `GIFG_0015E`, `GIFG_0018E`, `GIFG_0035E`, `GIFG_0039E`.

## 2. Save states do PPSSPP: o que a versão instalada permite
- PPSSPP 1.20.4 (flatpak). A API de depuração (WebSocket), que é o canal da automação, **não tem comando para gravar nem carregar
  save state**. `savestate.save`/`savestate.load` no executável são só motivos de pausa da CPU, não comandos. A linha de comando tem
  `--state=ARQ`, que só **carrega** um estado ao iniciar.
- Gravar um estado exige a tecla de atalho (F2) numa janela. As partidas automáticas rodam **sem janela** (SDL offscreen), para não
  disputar o foco nem o teclado do Mike. Não há como mandar a tecla.
- Caminho possível sem instalar nada: o `Xephyr` (servidor X aninhado, já instalado) mais a `libXtst` (via ctypes). A janela do jogo
  ficaria num X próprio, e as teclas mandadas iriam só para ela. Custos: uma janela visível na área de trabalho durante o lote,
  renderização por outro caminho (precisa de nova comparação das capturas) e mudança no lançador isolado. **Não adotado; não testado.**
- **Adotado: o save do PRÓPRIO JOGO** (START → Save → espaço; no título: Continue → espaço). É o nível A do pedido (a referência
  legítima do progresso). Faz o papel dos níveis B (ramificações) e C (recuperação), sem estado artificial do emulador. A sequência
  já estava mapeada e testada (`ferramentas/ppsspp/checkpoint.py`, FORMATOS §10).
- Diferença real em relação a um save state: o save do jogo só pode ser feito numa caixa de texto comum. Não serve durante vídeo,
  janela de Record nem Conversa a Dois (modo automático). Os pontos de save são escolhidos por isso (§4).

## 3. Equivalência de estado (por que a ramificação carregada vale o mesmo que uma partida inteira)
- Variáveis da partida (escopo 0): ficam no save do jogo por definição do próprio jogo. Records do D1: são da partida e também ficam
  no save.
- Variáveis do sistema (escopo 1) atravessam partidas e mudam nos fins. Levantamento no OBJ de todas as cenas das rotas restantes
  (decodificador do `AG/scripts/rotas_estatico_08dez.py`):
  - **nenhuma condição de ramificação** dentro das rotas `GIFG`, `FAYA` e `DSAO` lê variável do sistema;
  - as variáveis do sistema lidas e gravadas nessas cenas (9, 12, 13, 17, 22) já estão no valor final no cartão atual (estado
    acumulado 9:1, 12:1, 13:1, 17:1, 22:1);
  - a 20 ("último fim visto") muda a cada fim, mas não é lida nessas rotas.
- Conclusão: a ordem dos fins dentro da árvore não muda nenhuma condição. Uma ramificação carregada de um save antes da escolha chega
  ao mesmo estado de uma partida inteira com as mesmas escolhas.
- Conferência que continua obrigatória em cada partida: cenas percorridas = cenas esperadas do plano (IGUAL), fim certo, destinos
  das janelas "OK" e cartão do D2 inalterado. Depois de cada carregamento, cena e bloco = os gravados no save.

## 4. Árvores (guias × lógica interna × roteiros)
- **Guia** (`GUIAS_09DEZ/game-kouryaku/disc1_sonota.txt` l.119–161, 「if・極悪桐乃編」): manda salvar (dados C–H) antes de cada uma das 6
  Conversas a Dois, deixar passar com × e depois carregar cada save e escolher □ para cada BAD. É a mesma árvore.
- **Detalhe conciliado**: a tabela do guia lista cada balão de réplica. Na 1ª e na 2ª conversa há um balão obrigatório com □ para
  seguir (「おう！」 = `GIFG_0005T`@88; 「なんだそれ？」 = `GIFG_0011T`@80). Por isso, nos nossos planos, o fim de `0009E` e de `0013E`
  vem de NÃO dar essa réplica, e o dos outros 4 vem de dar a réplica. Os planos foram confirmados pelo replay exato (11/12) e não há
  divergência real com o guia.
- **Árvore GIFG** (6 fins, mais o `GIFG_0050E` já feito no s91). Tronco = Novo jogo → Record 61 (`AKYO_0025A`@26) → … Saves na última
  caixa de texto da cena anterior a cada Conversa a Dois de ramificação:

  | Espaço | Save em | Ramificação | Fim |
  |---|---|---|---|
  | 1 | `GIFG_0000A`@225 | sem réplica no `0005T`@88 | `GIFG_0009E` |
  | 2 | `GIFG_0010A`@240 | sem réplica no `0011T`@80 | `GIFG_0013E` |
  | 3 | `GIFG_0014A`@111 | réplica no `0014T`@39 | `GIFG_0015E` |
  | 4 | `GIFG_0016A`@216 | réplica no `0017T`@36 | `GIFG_0018E` |
  | 5 | `GIFG_0030A`@120 | réplica no `0033T`@45 | `GIFG_0035E` |

  O tronco segue direto até `GIFG_0039E` (réplica no `0038T`@35). Cenas jogadas: ~31 em vez de 85 (6 partidas inteiras).
- **Árvore FAYA**: `FAYA_0044A` e `FAYA_0100E` têm 43 cenas em comum. A divergência é a janela de Record 56 no `FAYA_0035A`@160:
  `0044A` usa o Record, `0100E` não usa. Save no espaço 1 em `FAYA_0035A`@141 (caixa de texto antes da janela; a cena anterior,
  `0034T`, é Conversa a Dois). Cenas jogadas: ~53 em vez de 92.
- **DSAO**: `DSAO_0105E` tem 43 cenas em comum com `DSAO_0100E`. Já tinham sido jogados em partidas inteiras antes deste método.
- Planos dos passos: `planos_piloto/arv_*.json`, gerados dos planos originais. Só mudam ações, parada e campos de início. Cenas,
  vídeos e endereços são os mesmos.

## 5. Recuperação de travamentos (save periódico do jogo)
- `piloto.py` (12/12): `salvar_a_cada_seg` e `slot_salvar` (padrão desligado). O save só é feito numa caixa de texto conhecida (blocos
  de fala do OBJ da ISO), fora de Conversa a Dois, sem ação a menos de 2×margem blocos e sem vídeo próximo. Depois do save, confere
  que o cartão mudou e que cena e bloco não mudaram (`save_jogo` no log; senão `save_jogo_falhou`).
- **Frequência inicial: 600 s.** Custo de cada save ≈ 25 s (menu, gravação, volta), ≈ 4 % do tempo. Perda máxima por travamento
  ≈ 10 min mais ~1,5 min para reabrir e carregar. Antes: 6 a 25 min por travamento (a partida recomeçava do Novo jogo). O save não é
  feito em transição de cena nem em vídeo, que são os pontos onde os travamentos aconteceram (lição 17; s105/s106: sempre no início de
  cena, com tela preta). **A medir**: travamentos por hora com e sem o save.
- `d1_lote.sh` v6 (v5 em `PF/_HISTORICO/d1_lote_v5_12dez.sh`; só D1). Numa falha, repete do último save periódico da tentativa; se não
  houver, do save de que a partida partiu; senão, do Novo jogo. A contagem de 4 falhas recomeça quando há progresso (save novo).
  Campos novos do plano: `inicio` (novo/continuar/carregar), `slot_carregar`, `salvar_no_fim`. Planos sem eles = comportamento da v5.
- Registro: a partida registrada leva o rastro inteiro desde o Novo jogo. Os trechos antes de cada save vêm em
  `<PREFIXO>_estado/slot<k>.tsv`. As linhas "retomada" dizem de que save e de que sessão a partida continuou, e a observação na
  `PARTIDAS_JOGO_NORMAL.tsv` também. Outros apoios: `AG/scripts/rotas_arvore_12dez.py`, `rotas_separar_partida_08dez.py --prefixo`, e
  os comandos `salvar`/`carregar` em `servidor_comandos.py`.

## 6. Validação controlada (§5 do pedido) — lote s107 (árvore FAYA)
Itens: PPSSPP 1.20.4 + ISO EXP D1 (`Oreimo_D1_TESTE_EXP_E5_07dez.iso`); save (cartão mudou, posição igual antes e depois do menu);
carregar (cena e bloco = os do save); variáveis e Records (comportamento: as janelas e réplicas depois do carregamento aceitam as
ações com o destino esperado, e as cenas e o fim batem com o plano); recuperação (teste controlado: o emulador isolado é encerrado 60 s
depois do 1º save periódico, e o lote tem de carregar esse save e terminar o mesmo plano); cartão do D2 inalterado.
### Resultado: **VALIDADO** (12/12, 03h36), depois de 2 defeitos achados e corrigidos

**Defeito 1 (s107r1, 02h23): o jogo ficava preso na tela de save.**
- Depois de gravar, o jogo mostra 「Dados salvos. ○ Pressione um botão」 e espera ○. O × não fecha esse aviso.
- O `checkpoint.salvar` antigo só apertava esse ○ quando o cartão ainda não tinha mudado.
- Sondagem passo a passo (`testes/visuais/etapaE_08dez/s107_sonda_save/`, capturas m1–m8). Sequência real: START → Sistema → Salvar → lista
  (cursor sempre no No.01; conferido de novo depois de salvar no 02, sondagem `s107_sonda_save2`) → ↓×(k−1) → ○ →
  「Salvar? Sim / Não」 (cursor em Não) → ← → ○ → gravação → 「Dados salvos」 → ○ (volta à lista) → × (menu Sistema) → × (jogo,
  caixa visível, mesmo bloco).
- Também falhou o meu 1º "encerramento controlado": o `pgrep -f` pegou o processo `sh` do invólucro, não o emulador. Corrigido para
  `pgrep -x PPSSPPSDL`, conferindo a ISO na linha de comando do processo.

**Defeito 2 (s107b, 02h41 e 02h53): o menu Sistema não abria com o texto ainda surgindo.**
- O START é ignorado nesse estado, e os ○ seguintes da sequência avançavam o texto (FAYA_0000A 88→94; FAYA_0035A 141→164).
- O lote agiu certo: o save não valeu, a partida não seguiu daquele ponto, e o lote repetiu do save anterior.
- Correção em `checkpoint.salvar`:
  - confere pela imagem (amostra dos 2 buffers de vídeo) que o menu abriu antes de qualquer outro botão: diferença > 25; até 3
    tentativas; se não abrir, não aperta mais nada;
  - depois da saída, confere que voltou à mesma tela: diferença < 3.
- Limiares medidos: jogo × menu ≈ 65; caixa oculta ≈ 7; mesma tela 0. Reproduzido na sondagem 2: o 1º START, logo depois de um ○,
  não abriu (0,5); o 2º abriu (35,2); volta 0,1.
- `piloto.py`: se o jogo não andar 60 s depois de um save, o piloto para (`save_preso`) e o lote carrega o save.

**Lote s107c (02h59–03h36), árvore FAYA, retomada do save periódico do s107r1 (AKYO_0045A@262):**

| Item | Resultado |
|---|---|
| PPSSPP 1.20.4 + ISO EXP D1 | OK |
| Saves | 4 de 4 válidos: periódicos FAYA_0000A@87 e FAYA_0020A@240; ramificação FAYA_0035A@141 no espaço 1; mais o periódico do s107r1. Cartão mudou, posição igual, volta 0,1. Num dos saves o menu só abriu na 2ª tentativa (0,2 → 47,3). |
| Carregamentos | 4 de 4 com cena e bloco exatos: AKYO_0045A@262 duas vezes, FAYA_0000A@87 e FAYA_0035A@141 |
| Retomada automática | Encerramento controlado do emulador isolado às 03h11:31, 60 s depois do save FAYA_0000A@87. O lote recarregou o save às 03h12:36 (≈ 1 min) e continuou. |
| `FAYA_0044A` (continuação) | IGUAL ao roteiro (48 cenas), fim certo, 8/8 ações. Depois dos carregamentos, as janelas aceitaram as ações: Record 56 no FAYA_0035A → FAYA_0040A; Record 58 no FAYA_0042A → FAYA_0042A@211 (esperado 210, OK); réplicas no 0043T → fim 0044A. Isso mostra que variáveis e Records da partida se preservaram. |
| `FAYA_0100E` (ramificação carregada do espaço 1) | IGUAL ao roteiro (44 cenas), fim certo |
| Cartão do D2 (NPJH50569) | inalterado (sha256 de antes = depois) |

Os "destino … ?" do log são o avanço de alguns blocos do modo pular, o mesmo das partidas inteiras anteriores. As cenas percorridas
confirmam os caminhos.

## 7. Árvore GIFG — lote s108 (12/12, 03h37–04h39): **6/6 fins IGUAIS ao roteiro**

Log: `testes/visuais/etapaE_08dez/lote_d1_arvore_GIFG_s108.log`; estado da árvore: `testes/visuais/etapaE_08dez/s108_d1_estado/`.
Partida única desde o Novo jogo (Record 61 no AKYO_0025A@26), com o tronco salvo antes de cada Conversa a Dois:

| Espaço | Ponto salvo | Volta à mesma tela | Ramificação carregada | Fim | Cenas | Ações (todas as do plano original) |
|---|---|---|---|---|---|---|
| 1 | GIFG_0000A@225 | 0,0 | arv_d1_35 | GIFG_0009E | 7 | Record 61 (sem □ no 0005T) |
| 2 | GIFG_0010A@240 | 0,0 | arv_d1_36 | GIFG_0013E | 10 | + □ 0005T@88 |
| 3 | GIFG_0014A@111 | 0,2 | arv_d1_37 | GIFG_0015E | 13 | + □ 0011T@80, □ 0014T@39 |
| 4 | GIFG_0016A@216 | 0,1 | arv_d1_38 | GIFG_0018E | 15 | + □ 0011T@80, □ 0017T@36 |
| 5 | GIFG_0030A@120 | 0,2 | arv_d1_39 | GIFG_0035E | 19 | + □ 0011T@80, □ 0033T@45 |
| — | (continuação do tronco) | — | arv_d1_40 | GIFG_0039E | 21 | + □ 0011T@80, □ 0038T@35 |

- Os 10 carregamentos (5 ramificações + 5 retomadas) deram cena e bloco exatos (esperado = obtido).
- Checkpoints: `build/checkpoints/D1_ROTAS_08dez_arv_d1_35_GIFG_0009E` … `_arv_d1_40_GIFG_0039E`. O cartão do D2 não mudou (sha256).
- **Travamentos do emulador isolado:** 3 (`TimeoutError`: no t5, no d1_36 e no d1_39). Cada um custou só o trecho desde o último save
  do jogo (≈ 1 a 5 min), não uma partida inteira.
- **Saves recusados por precaução:** 3 (t3 no s108_d1r1; t4 no s108_d1r2 e no s108_d1r3).
  - O cartão mudou, e o oráculo deu cena e bloco iguais antes e depois. Só a imagem de volta passou do limiar: 12,0, 5,2 e 5,1 (limiar 3).
  - A captura depois do save recusado do t3 é idêntica, a olho, à do save aceito no s108_d1r2: Kirino em GIFG_0014A@111, mesma fala.
    O mais provável é animação do sprite (piscar/boca) ou uma transição ainda em curso no instante da amostra.
  - O lote agiu do jeito seguro: não seguiu daquele ponto e repetiu desde o save anterior.
  - Custo: ≈ 2 a 4 min por recusa. Não houve risco de qualidade.
  - **Melhoria possível (NÃO aplicada; a ferramenta validada ficou como está):** antes de recusar, repetir a medida da volta 3 a 4 vezes
    em ≈ 3 s e usar o menor valor. Continuaria exigindo a mesma tela (um menu nunca fica abaixo de 3). Aplicar só junto com uma nova
    validação, se houver outra árvore de saves.
- **Tempo:** 62 min de relógio para 6 fins, incluindo os 3 travamentos e as 3 recusas. Estimativa pelos tempos medidos dos trechos:
  - sem falhas, a árvore levaria ≈ 40 min;
  - 6 partidas inteiras levariam ≈ 60 min, e cada travamento recomeçaria uma partida desde o Novo jogo.
  - O ganho no GIFG é moderado porque o tronco comum é curto (≈ 3,3 min até GIFG_0000A). Os fins consomem a maior parte do tempo
    (≈ 4,7 min cada, com os créditos).
  - Onde mais rende é na recuperação de travamentos.
- **Contador de fins corrigido** (`scripts/rotas_finais_guias_x_grafo_11dez.py`, backup em `PF/_HISTORICO/`):
  - o script descartava qualquer linha com "interrompida" em qualquer coluna;
  - a do s106 (DSAO_0105E, concluída) cita "4 tentativas interrompidas" no início e ficava de fora;
  - agora só a coluna `fim` decide, e todas as exclusões legítimas continuam iguais (conferido linha a linha).
- **Resultado:** `FINAIS_GUIAS_x_GRAFO.tsv` → **D1 34/34 e D2 30/30 cenas de fim em partida normal.**

## 8. Complemento de 12/12 (§5–§14): adaptações, incidentes e cobertura por fala

- **§5 (save state × save do jogo):** a metodologia em uso é o save do PRÓPRIO jogo, validado no s107c. O pedido dispensa insistir no
  save state do PPSSPP, que a versão 1.20.4 não oferece pela API. Cada save fica associado a: ISO (nome e md5 no registro da
  partida), emulador (PPSSPP 1.20.4, config isolada, software 1×) e estado do cartão (checkpoint `build/checkpoints/<KPRE>_<plano>`
  + `SHA256SUMS.txt`).
  - Espaços: os de exploração (1–4 numa árvore) ficam separados do espaço 5 (periódico).
  - O cartão consolidado só muda nos fins e é guardado por checkpoint depois de cada partida.
- **§6 — `d1_lote.sh` v7 (instalado 12/12, 12h52; v6 em `PF/_HISTORICO/d1_lote_v6_12dez.sh`):**
  - Rota que falha 4 vezes fica **BLOQUEADA** temporariamente e é registrada em `<PRE>_estado/bloqueadas.tsv`; o lote segue com as
    rotas independentes.
  - As dependentes são puladas e registradas: `continuar` depois dela, ou `carregar` de um espaço que ela devia gravar.
  - No fim: "lote concluído com rotas bloqueadas…" e saída 1.
  - Validado por teste com simulações (pasta temporária) em 4 planos: tronco que falha, dependente `continuar`, independente que falha,
    dependente `carregar`. Bloqueios, pulos, registro e resumo corretos.
- **Incidente 1 (12/12, 12h42), causado por mim:**
  - O teste com simulações copiou a função `encerrar` do lote. Ela procura o emulador pelo nome no sistema inteiro
    (`pgrep -x PPSSPPSDL`; `pkill` do `servidor_comandos`) e encerrou o emulador da partida real s111 (1,5 min depois do Novo jogo).
  - O próprio lote registrou a falha e reabriu. O cartão do D2 não mudou (6/6 sha256). Custo: ≈ 3,5 min.
  - **Lição:** teste de lote nunca roda enquanto há partida real em andamento, ou roda com `encerrar` simulado também.
- **Incidente 2 (12/12, 12h50):**
  - O plano `rota7_EMAN_0029E_sem_oculos` saiu do `rotas_plano_piloto_08dez.py` sem `cena_addr`: o gerador só o preenche com
    `--cena-addr`. O piloto não via a cena (`None`), e as ações não disparariam.
  - Detectado no 1º minuto do r3. Parado com `PARAR_PILOTO` + `PARAR_LOTE` no prólogo (@190), sem fim, com o cartão inalterado (6/6).
  - Corrigido o plano; partida refeita como **s112**. Os planos `cob_d1_*` já têm `cena_addr` (copiado do plano validado d1_32).
- **Cobertura por fala (item B):** `ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/LEIA-ME.md`. Os 64 fins não cobrem todo o texto:
  - D1 86,3 % e D2 83,9 % das falas exibidas em jogo normal;
  - validação pelo traço: 37.816 posições, 0 fora;
  - 24 partidas planejadas para cobrir as lacunas alcançáveis (11 D1, 13 D2).

## 9. Travamentos (§7), limpeza (§10) e eficiência (§13) — 12/12, tarde
- **Travamentos:** `ROTAS_08DEZ/TRAVAMENTOS_12DEZ/LEIA-ME.md`. 37 travamentos em 130 sessões de piloto (D1 0,98 por hora de jogo, D2 0,63
  por hora, com só 4 casos), em 34 posições diferentes, nenhuma reprodutível. São falhas aleatórias do emulador isolado. Com o save
  periódico e a retomada, cada um custa no máximo ≈ 10 min de jogo refeito, por isso não houve investigação de configuração. O teste de
  uma variável está descrito para o caso de a taxa subir.
- **Limpeza:** nada novo a apagar com segurança. Os `_b.png` idênticos já foram avaliados e preservados em 11/12. Os checkpoints
  (616 MB) e os saves de ramificação estão protegidos pelo §15. Os estados dos lotes (`s1xx_*_estado`) têm de 4 a 160 KB. As ISOs que
  dependem do Mike estão listadas no §5 do inventário (`INDICE_PENDENCIAS_01DEZ.md`, topo). Livre: 22 GiB.
- **Eficiência, só com números medidos:**
  - s108: 62 min de relógio para 6 fins, com 3 travamentos (§7).
  - Validação da cobertura por script: 75 partidas repetidas sobre os OBJ e 37.816 posições do traço conferidas, devolvendo só o resumo.
  - As comparações do §7 (≈ 40 min sem falhas × ≈ 60 min em partidas inteiras) são estimativas montadas com os tempos medidos dos trechos,
    não partidas inteiras cronometradas nas mesmas condições. Por isso nenhum percentual geral de economia é declarado (§13).
- **Ferramentas novas para o restante (12/12, tarde):**
  - `ferramentas/ppsspp/piloto.py`: nova opção `shot_blocos` {cena: [blocos do OBJ em execução]}. Backup
    `PF/_HISTORICO/piloto_antes_shot_blocos_12dez.py`. Perto do alvo, solta o modo pular e avança um ○ por vez, como numa ação; no
    alvo espera 2,5 s e grava `alvo_<cena>_<bloco>.png`. Planos sem a chave funcionam como antes. Serve para ver em jogo normal as caixas
    do AG22 que só tinham sido medidas (`_CKUR_0017B`@84, `_GSEN_0016A`@58, `_FAYA_0030A`@130), sem partida extra. Compilado; o
    primeiro uso real será no lote de cobertura do D2.
  - `scripts/rotas_sessao/d2_plano_novo.sh ROTEIROS FIM NOME`: par do `d1_plano_novo.sh` para o D2. Gera o plano já com `cena_addr`
    (evita o incidente 2), os parâmetros do rota7 e o `shot_blocos` do AG22 quando a rota passa pela cena. Testado a seco
    (cob_d2_04: 24 ações, 31 cenas, alvo `_FAYA_0030A`@130).
  - `scripts/rotas_matriz_v5_12dez.py SAIDA`: matriz v5 = v4 (parte 4 recalculada) + parte 5 (cobertura por fala por rota e motivos
    das lacunas). Vai ser gerada depois das partidas de cobertura.

## 10. Lote s124–s125 (13/12, 03h42–11h04): 11/11 partidas registradas, 0 rota bloqueada
Cadeia pelo `lote_destacado.sh` (log `testes/visuais/etapaE_08dez/cadeia_s124_s125.log`): s124 = cob_d2_01 (laço do prólogo do D2,
piloto corrigido) e s125 = as 10 cob2_d1 (entrada de rota, sem Records herdados). Todos os números abaixo foram medidos nos logs.
- **Duração:** 7 h 22 min 36 s de relógio (26.556 s). Todas as partidas terminaram no fim planejado: `_GSEN_0027B`, DSAO_0087A ×2,
  CKUR_0190E, BKIR_0150E, EMAN_0070E ×2, LAKA_0000, DSAO_0100E, BKIR_0140E e CKUR_0200E. Cada uma tem checkpoint do cartão em
  `build/checkpoints/D{1,2}_ROTAS_*cob*`.
- **Travamentos:** 7, todos do emulador. O piloto ficou sem resposta (TimeoutError) em pontos diferentes, sem relação com a rota:
  - DSAO_0087A@421 (créditos), AKYO_0010A@1 (vídeo), CKUR_0103A@70, AKYO_0139A@83, DSAO_0080T@61, AKYO_0039A@95 e AKYO_0025A@137;
  - 3 recuperados do save periódico do jogo (espaço 5), com o estado carregado conferido contra o roteiro: DSAO_0037A@106, AKYO_0160A@72
    e DSAO_0055A@24;
  - 4 repetidos do Novo jogo: antes do 1º save periódico, ou sem ponto seguro para salvar.
- **Tempo perdido:** ≈ 4.430 s (≈ 74 min, 17 % do lote). Conta o trecho depois do último save até o travamento, mais reabrir e
  carregar; nas falhas sem save, a tentativa inteira:
  - 01: 1.005 s;
  - 02: 224 + 613 s;
  - 06: 1.084 s;
  - 09: 546 s;
  - 10: 580 + 380 s.
- **Tempo produtivo:** ≈ 6 h 08 min.
- **Ociosidade depois do lote:** 11h04–16h20 (≈ 5 h 15 min), por um defeito meu no vigia de fim. O laço esperava também
  `! pgrep -f d1_lote.sh`, e o próprio vigia tem "d1_lote.sh" na linha de comando, então nunca terminava. Lição: esperar só a marca de
  fim no log ("CADEIA CONCLUÍDA" / "lote concluído" / "PARAR_LOTE: lote interrompido"), sem `pgrep -f` com texto que aparece no vigia.
- **Registro:** o piloto não amostrou a AKYO_0200A (1–6 s) na cob2_d1_09, e a repetição deu INCONSISTENTE. A cena entrou no registro como
  inferida, com a justificativa na coluna `fonte_das_cenas`: é a única cena do OBJ que salta para DSAO_0000A. Backup:
  `PF/_HISTORICO/PARTIDAS_JOGO_NORMAL_antes_AKYO0200A_inferida_13dez.tsv`.
