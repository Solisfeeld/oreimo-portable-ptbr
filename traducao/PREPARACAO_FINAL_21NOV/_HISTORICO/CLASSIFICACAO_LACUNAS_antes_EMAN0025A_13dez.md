# Classificação das lacunas de cobertura e critérios de encerramento (13/12/2026; pedido do Mike de 13/12, §6)

Fonte dos números: `lacunas_D1.tsv` / `lacunas_D2.tsv`, regenerados por `scripts/rotas_cobertura_blocos_12dez.py` (13/12 tarde, antes
das s126/s127). "Estático" = prova pelo mapa (OBJ) ou pela condição; não é gameplay. "Jogo" = partida normal, validada pelo traço.

## 1. Universo
| | falas do JP (sem `_AASTARTPOINT`) | cobertas em jogo | fora |
|---|---|---|---|
| D1 | 18.475 | 18.195 | 280 = 163 alcançáveis + 117 fora do mapa do Novo jogo |
| D2 | 18.681 | 18.339 | 342 = 100 alcançáveis + 240 `_JDAI` + 2 fora do mapa |

As 2 falas do `_AASTARTPOINT` (cena de depuração) ficam fora do denominador. São o item T-7 do `DECISOES_MIKE_13DEZ`: aparecem só
nessa cena, que nenhum caminho do jogo normal abre.

## 2. Classes
| classe | D1 | D2 | prova / situação |
|---|---|---|---|
| **Alcançável por escolhas** (Records, réplicas, rotas): lotes s126/s127 | 163 (133 planejadas) | 100 (95 planejadas) | planejador exato + reexecução do Novo jogo; o jogo confirma |
| **Só pelos Extras** (Cenários extras) | — | 240 | fora do mapa do Novo jogo; **vistas por captura em jogo normal: 998/998 caixas** (encerrado) |
| **Condicionado a save de jogo anterior** (consulta 1900 no prólogo do D2, `_AKYO_0000A`@224/225) | — | 18 (@240–304) | ramo 268 (9 falas) visto no jogo em 13/12: s126, cob2_d2_03, capturas `shot_alvo` @271…@302, com o cartão atual. Ramos 260 (3) e 239 (6): exigem cartão com save anterior "não completo" ou sem save anterior → §3 |
| **Condicionado a não escolher** (deixar a explicação da janela @166 do prólogo do D2 correr sem usar Record) | — | 4 (@174–183) | normal para um jogador; o piloto escolhe sempre na 1ª fala → §3 |
| **Janela de Record com entrada única 0xFFFFFFFF** (26 janelas, todas no D1, cada uma só com essa entrada) | 117 | — | **INCONCLUSIVO**: pode ser uma entrada desativada (conteúdo inacessível) ou um curinga ("qualquer Record"). O conteúdo é diálogo comum, com voz (ex.: `AKYO_0039A`@30 「無駄な労力使わせて悪かったよ」). Prova marcada: capturas passivas dessas janelas abertas na s127 (cob3_d1_02 e cob3_d1_01, 13 janelas); com Record oferecido na tela = alcançável; sem nenhum = inacessível na lógica original |
| **Inconsistência aparente** (`_EMAN_0025A`@46 e @355: as duas saídas de part[85]) | — | 2 | o mapa diz que nenhuma é alcançável, mas os lados opostos (@48 e @353) foram cobertos. **INCONCLUSIVO**, a investigar (2 falas; sem lote) |
| **Depuração** | — (`_AASTARTPOINT`) | — | fora do denominador (acima) |

## 3. O que falta fazer (do mais barato para o mais caro)
1. **Depois da s126/s127:** repetir a cobertura. Entram as 9 falas do ramo 268 do prólogo (traço `shot_alvo`) e o que as partidas
   cobrirem.
2. **Janelas 0xFFFFFFFF:** ver as capturas da s127.
   - Se aparecer Record oferecido: planejar o uso (uma ação por janela, nas rotas que já passam por elas). São 117 falas, distribuídas
     em poucas partidas.
   - Se nada aparecer: classificar as 117 como inacessíveis na lógica original e encerrar.
3. **Prólogo do D2, @174–183 (4 falas):** acrescentar ao `piloto.py` o campo de ação `pular_passagens` (deixa a 1ª passagem pela
   janela correr sem escolher; reaproveita o bloqueio `janela_usada`). Só com nenhum lote rodando. Partida curta: só o prólogo, que
   para em `_GSEN_0000A`.
4. **Prólogo do D2, ramos 260/239 (9 falas):** a mesma partida curta, com cartões anteriores legítimos do próprio cartão isolado,
   produzidos em jogo normal, sem fabricar nada:
   - um sem o save do D1 (NPJH50568): ramo 239, se também não houver save do Portable 2011;
   - um com o save do D1 ainda incompleto: ramo 260.
   - O cartão atual é guardado antes e restaurado depois, com conferência sha256.
   - Antes, conferir em `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §9 o que a consulta 1900 devolve (0/1/2). Esta classificação não
     encontrou o "byte 8" como indicador: o valor varia entre checkpoints do mesmo estado.
5. **`_EMAN_0025A`@46/@355:** conferir a semântica no OBJ e, se forem alcançáveis, ver se alguma rota já planejada passa por elas.

## 4. Critérios objetivos de encerramento da auditoria funcional (registrados também no CLAUDE.md)
Uma fala sai da lista de pendentes quando acontece um destes casos:
1. foi coberta em jogo normal, pela repetição validada pelo traço; ou
2. foi vista por captura em jogo normal; ou
3. foi classificada com prova como inalcançável a partir do Novo jogo, condicionada a save anterior, só dos Extras ou de depuração.
   A prova é estática, registrada com o motivo, e não conta como gameplay.

Um lote novo só é planejado se render **≥ 3 falas por partida** e não houver caminho mais barato (checkpoint ou ramificação).
**A auditoria funcional termina quando não houver mais lote com ganho ≥ 3.** O que sobrar fica como lacuna registrada, com o motivo.
