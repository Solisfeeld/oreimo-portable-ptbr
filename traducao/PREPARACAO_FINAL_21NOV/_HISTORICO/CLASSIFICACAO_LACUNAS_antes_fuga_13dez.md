# Classificação das lacunas de cobertura e critérios de encerramento (13/12/2026; pedido do Mike de 13/12, §6)

Fonte dos números: `lacunas_D1.tsv` / `lacunas_D2.tsv`, regenerados por `scripts/rotas_cobertura_blocos_12dez.py` (13/12 tarde, antes
das s126/s127). "Estático" = prova pelo mapa (OBJ) ou pela condição; não é gameplay. "Jogo" = partida normal, validada pelo traço.

## 1. Universo
| | falas do JP (sem `_AASTARTPOINT`) | cobertas em jogo | fora |
|---|---|---|---|
| D1 | 18.475 | 18.195 | 280 = 163 alcançáveis + 117 fora do mapa do Novo jogo |
| D2 | 18.681 | 18.339 | 342 = 100 alcançáveis + 240 `_JDAI` + 2 fora do mapa |

**Atualização 13/12 (noite), só estática e documental, sem partida nova:** 20 falas do D2 saíram da lista de pendentes. São as 18 do tipo 104, já vistas no jogo (critério 2), e as 2 do `_EMAN_0025A`, código morto (critério 3). Ver §2. Pendentes do D2 antes da repetição pós-s126: 82 alcançáveis (100 − 18), contando as 4 sem escolha. As 2 do `_EMAN_0025A` eram das "fora do mapa".

As 2 falas do `_AASTARTPOINT` (cena de depuração) ficam fora do denominador. São o item T-7 do `DECISOES_MIKE_13DEZ`: aparecem só
nessa cena, que nenhum caminho do jogo normal abre.

## 2. Classes
| classe | D1 | D2 | prova / situação |
|---|---|---|---|
| **Alcançável por escolhas** (Records, réplicas, rotas): lotes s126/s127 | 163 (133 planejadas) | 100 (95 planejadas; **incluem** as 18 do prólogo condicionadas a save e as 4 sem escolha, das linhas abaixo) | planejador exato + reexecução do Novo jogo; o jogo confirma |
| **Só pelos Extras** (Cenários extras) | — | 240 | fora do mapa do Novo jogo; **vistas por captura em jogo normal: 998/998 caixas** (encerrado) |
| **Condicionado a save de jogo anterior** (consulta 1900 no prólogo do D2, `_AKYO_0000A`@224/225) = as 18 falas do tipo 104 | — | 18 (@240–304) | **ENCERRADO pelo critério 2: as 18 foram vistas por captura no jogo** (`AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §6, §7 e §10). Ramo C (9 falas: 271…304): s103 (11/12), com Novo jogo, captura na caixa e no Histórico, e de novo na s126 (`shot_alvo`). Ramo B (3 falas: 261, 263, 266): s18 e s32. Ramo A (6 falas: 240…258): s42 (07/12), save No.05 do D2 carregado pelo menu; o save do D1 foi retirado do cartão isolado só durante a sessão, com autorização do Mike, o que reproduz o estado de um jogador sem o D1; as 6 aparecem no Histórico e 5 também na caixa; o cartão voltou 12/12. Nenhuma escrita na RAM. Repetição pelo traço: só o ramo C, que é o do cartão atual |
| **Condicionado a não escolher** (deixar a explicação da janela @166 do prólogo do D2 correr sem usar Record) | — | 4 (@174–183) | normal para um jogador; o piloto escolhe sempre na 1ª fala → §3 |
| **Janela de Record com entrada única 0xFFFFFFFF** (26 janelas, todas no D1, cada uma só com essa entrada) | 117 | — | **INCONCLUSIVO**: pode ser uma entrada desativada (conteúdo inacessível) ou um curinga ("qualquer Record"). O conteúdo é diálogo comum, com voz (ex.: `AKYO_0039A`@30 「無駄な労力使わせて悪かったよ」). Prova marcada: capturas passivas dessas janelas abertas na s127 (cob3_d1_02 e cob3_d1_01, 13 janelas); com Record oferecido na tela = alcançável; sem nenhum = inacessível na lógica original |
| **Inacessível de fato (código morto)**: `_EMAN_0025A`@46 e @355 | — | 2 | **PROVADO no OBJ JP (13/12, noite).** Em todo o D2, part[85] só recebe atribuição direta no `_EMAN_0004A`: @236 = 1 e @247 = 0. Não há soma em lugar nenhum, e o valor inicial é 0. No `_EMAN_0025A`: @20 `part[85]==1` → @21 salta para 330, senão → 23. O trecho 23–329 termina no 703 @329 sem saltar para além de 329. **@46**: fica depois de @44 `part[85]==0` (verdadeiro → 45 salta para 48). Só é executada com part[85] ∉ {0,1}, valor que o jogo nunca atribui. **@355**: só se chega a 351 pelo ramo part[85]==1, e @351 `part[85]==0` é falso, então vai para 353, e 354 salta para 356. Seria preciso part[85] valer 1 e 0 ao mesmo tempo. Coberturas @48 (part[85]=0) e @353 (=1): coerentes, não há contradição |
| **Depuração** | — (`_AASTARTPOINT`) | — | fora do denominador (acima) |

## 3. O que falta fazer (do mais barato para o mais caro)
1. **Depois da s126/s127:** repetir a cobertura. Entram as 9 falas do ramo 268 do prólogo (traço `shot_alvo`) e o que as partidas
   cobrirem.
2. **Janelas 0xFFFFFFFF:** ver as capturas da s127.
   - Se aparecer Record oferecido: planejar o uso (uma ação por janela, nas rotas que já passam por elas). São 117 falas, distribuídas
     em poucas partidas.
   - Se nada aparecer: classificar as 117 como inacessíveis na lógica original e encerrar.
3. **Prólogo do D2, @174–183 (4 falas):** PREPARADO em 13/12 (noite), não executado.
   - Caminho lido no OBJ: @157 Record 1 → 164 → janela @166. Na 1ª passagem sem Record, 167–183 → 184 → 188 → 191 → 166, e na 2ª
     passagem Record 0 → 185.
   - Patch do piloto: `AG/scripts/rotas_sessao/patches_pendentes/piloto_pular_passagens_14dez.diff`. Campo `pular_passagens` na ação;
     compila; só pode ser aplicado com nenhum lote rodando (backup do `piloto.py` antes).
   - Plano: `ROTAS_08DEZ/planos_piloto/d2_prologo_166_sem_escolha_14dez.json`, com Novo jogo, `shot_blocos` 157…186 e parada em 187.
   - Partida curta como a `scripts/rotas_sessao/d2_ramoC.sh`, com o cartão conferido por sha256 antes e depois.
   - As capturas das 4 falas fecham pelo critério 2.
4. ~~Prólogo do D2, ramos 260/239~~: **encerrado em 13/12 (noite) sem partida nova.** As 9 falas já tinham sido vistas no jogo nas s42 (A) e s18/s32 (B); ver §2.
5. ~~`_EMAN_0025A`@46/@355~~: **encerrado em 13/12 (noite).** Código morto provado no OBJ (§2), e as 2 falas saem da lista de pendentes pelo critério 3.

## 4. Critérios objetivos de encerramento da auditoria funcional (registrados também no CLAUDE.md)
Uma fala sai da lista de pendentes quando acontece um destes casos:
1. foi coberta em jogo normal, pela repetição validada pelo traço; ou
2. foi vista por captura em jogo normal; ou
3. foi classificada com prova como inalcançável a partir do Novo jogo, condicionada a save anterior, só dos Extras ou de depuração.
   A prova é estática, registrada com o motivo, e não conta como gameplay.

Um lote novo só é planejado se render **≥ 3 falas por partida** e não houver caminho mais barato (checkpoint ou ramificação).
**A auditoria funcional termina quando não houver mais lote com ganho ≥ 3.** O que sobrar fica como lacuna registrada, com o motivo.

## 5. Estado em 13/12, 19h20: s126 completa, s127 em andamento
**Repetição** (`scripts/rotas_cobertura_blocos_12dez.py`, saída oficial regenerada): 122 partidas, 120 OK, 50.255 posições do traço conferidas,
**0 fora**. Duas correções na própria repetição, com backup em `PF/_HISTORICO/`:
- **5c:** combina as consultas 1900 sem valor fixado. O ramo 268 do prólogo exige que *qualquer* das duas consultas valha 2, por isso
  nenhuma ficava fixada sozinha. Agora as 9 falas do ramo C entram pelo traço da cob2_d2_03.
- **Curto-circuito do E:** um termo conhecido falso decide a condição. No `_BKIR_0018A`@55, part[20]=1 (Record 13 no `_BKIR_0014A`)
  já torna a condição falsa, qualquer que seja sis[76]. Ganham as partidas com part[20]=1 (+5 falas do ramo 58). Na s107c caem só os
  estados e as bifurcações espúrias; a cobertura não muda.

| | cobertas | fora | já fechadas por critério | **pendentes reais** |
|---|---|---|---|---|
| D2 | **18.413 → 18.418** de 18.681 (era 18.339 antes da s126) | 263 | 240 `_JDAI` (captura), 9 dos ramos A/B do prólogo (captura), 2 de código morto | **12** |
| D1 | 18.210 de 18.475 (s127 em andamento) | 265 | — | 148 alcançáveis + 117 das janelas 0xFFFFFFFF (aguardam a s127) |

**As 12 do D2:**
- **9 numa só partida curta, PREPARADA:** `planos_piloto/d2_curta_prologo166_BKIR0018A_14dez.json`.
  - Prólogo @174–183 (4 falas): exige o patch `patches_pendentes/piloto_pular_passagens_14dez.diff`.
  - Ramo 160 do `_BKIR_0018A` (5 falas): sem o Record 13, part[20]=0; o ramo só aparece se sis[76]=1 no cartão (final da Ayase já
    alcançado).
  - Duração estimada: ≈ 7–8 min até o `_BKIR_0018A`. A cob2_d2_05 chegou a essa cena em 346 s.
- **`_DSAO_0031A`@20 (1 fala):** só aparece se a janela @16 não for usada. Rende menos de 3 falas por partida e nenhuma partida
  planejada passa por ali sem precisar dessa janela, então fica como lacuna registrada pelo critério do §4.
- **`_IYAM_0003T`@53–56 (2 falas, réplica @48 dada):** rende menos de 3 falas por partida, fica como lacuna registrada pelo critério
  do §4.
