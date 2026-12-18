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
| **Janela de Fuga de emergência** (entrada única 0xFFFFFFFF; 26 janelas, todas no D1) | 117 | — | **RESOLVIDO em 13/12, 19h25, pelas capturas da s127 (cob3_d1_02, jogo normal): ALCANÇÁVEL POR ESCOLHA.** Com a janela aberta, o jogo mostra no canto superior esquerdo o ícone ORN99 「CUIDADO!」 (WARNING!, *Fuga de emergência*, 緊急回避, envpsp 2931) e o aviso os_icon 「ESCOLHA」 (SELECT). Numa janela comum aparece o Record oferecido + 「USAR?」. Capturas `testes/visuais/etapaE_08dez/s127_d1cob3r1/capturas/alvo_AKYO_0039A_0025_a.png` e `alvo_AKYO_0139A_0025_a.png` (comparar com `AKYO_0039A_71_record_2usar_a.png`). As Opções do jogo têm 「既読O.R.E.・緊急回避表示」 (envpsp 4370, "Destacar O.R.E. e Fuga já vistos"): as Fugas são conteúdo normal, acompanhado como já visto. Falta: usar a Fuga numa partida (ação `record` com o Record 4294967295) e tratar 0xFFFFFFFF como sempre disponível no planejador e na repetição → §6 |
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

## 6. Fuga de emergência do D1: as 117 falas são alcançáveis (13/12, 19h25–19h45)
- **O que é.** As 26 janelas 1301 com a entrada única 0xFFFFFFFF são a **Fuga de emergência** (緊急回避). Na tela aparecem o ícone ORN99
  「CUIDADO!」 e o aviso os_icon 「ESCOLHA」, nas capturas da s127 (§2).
  - Cada janela vem logo depois de uma Conversa a Dois (cena "T"). Toda cena T zera part[15] no início e põe 1 quando dá certo, e a
    cena seguinte só abre a janela com part[15] ≠ 1. **Ou seja, a Fuga é oferecida quando a Conversa a Dois anterior falhou.**
  - Usar a Fuga mostra o ramo dela e soma +1 à afeição da heroína da cena (part[0..3]).
- **Ferramentas, com backup em `PF/_HISTORICO/*_antes_fuga_13dez.py`.**
  - `rotas_estatico_08dez.py`: constante `FUGA`; a entrada fica sempre disponível na janela, porque não é Record da coleção.
  - `rotas_cobertura_blocos_12dez.py`: a Fuga não depende dos Records da partida.
  - `rotas_cobertura_d1_rotas_13dez.py`: novas opções `--so_fuga=1` e prefixos `cob3_d1_*`.
  - Novo: `rotas_fuga_tronco_13dez.py`, que acrescenta as Fugas do tronco (`AKYO_*`) às partidas e reexecuta cada uma.
- **Plano.** Arquivos em `planejamento_fuga_13dez/` (`ROTAS_D1_FUGA_5_PARTIDAS_13dez.tsv`; log do planejador).
  - **5 partidas cobrem 117/117 falas pela reexecução exata do Novo jogo**: todas as decisões aplicadas e o final previsto alcançado.
  - `EMAN_0070E`: 38 falas, 6 Fugas.
  - `DSAO_0087A`: 42 falas, 10 Fugas.
  - `CKUR_0200E`: 22 falas, 5 Fugas.
  - `BKIR_0150E`: 9 falas, 4 Fugas.
  - `EMAN_0080E`: 6 falas. É o roteiro cob3_d1_01 **sem a réplica `AKYO_0043T`@79** (a Conversa a Dois falha), com a Fuga do
    `AKYO_0045A`@26.
  - Planos do piloto: `planos_piloto/fuga_d1_0{1..5}_*.json`, ação `record` 4294967295 do lado esquerdo.
- **Execução (13/12, noite): lote s128**, posto antes do resto da s127 porque rende ≈ 23 falas por partida, contra ≈ 6,6 da s127.
  - O guarda foi parado à mão, e a s127 para pelo PARAR_LOTE depois da partida em curso.
  - `scripts/rotas_sessao/trocar_s127_por_s128_13dez.sh` lança a s128 e religa o guarda. O resto da s127 (s127b) fica em
    `FILA_LOTES.tsv`.
  - A 1ª partida (fuga_d1_02) usa a 1ª Fuga cedo, no `AKYO_0039A`@24, e confere a mecânica no jogo.
- **Mecânica CONFIRMADA no jogo (s128, fuga_d1_02, 19h54).**
  - No `AKYO_0039A`@24, a ação `record` 4294967295 do lado esquerdo abre o balão com o título 「Fuga de emergência」 e 「USAR?」, e
    depois mostra 「USOU!!」.
  - O jogo seguiu pelo ramo da Fuga (o oráculo leu o bloco 36, dentro de 30–61) e voltou ao tronco (bloco 72).
  - O desvio de +6 entre o destino esperado e o lido é o mesmo da janela comum @71 (77 → 83): atraso de leitura.
  - Capturas: `testes/visuais/etapaE_08dez/s128_d1fugar1/capturas/AKYO_0039A_24_record_2usar_a.png` e `…_3usou_a.png`.

## 7. D1 depois da s127c (14/12, tarde): classificação das 30 previstas pela enumeração exata

Base: lacunas previstas depois das 9 partidas da s127c, pela reexecução exata contra as lacunas reais de 14/12 00h32
(`planejamento_pos_s127c_14dez/lacunas_D1_previstas_pos_s127c.tsv`, 30 falas). O planejador por entrada de rota com `--minimo=3`
não achou nenhuma partida: em nenhuma das 19 entradas o melhor caminho junta 3 falas.

| Falas | Motivo da lacuna | Classificação | Ação |
|---|---|---|---|
| `AKYO_0080A`@18/19/29/35/36 (5) | @4 exige part[18]=1, que só a `AKYO_0078T`@202 grava (Conversa a Dois com sucesso); nenhum roteiro tinha esse sucesso | alcançável pelo TRONCO | **s130**: `cob4_d1_01_DSAO_0102E`, réplicas @38/@82/@181 |
| `DSAO_0029A`@64/70/76/77 (4) | janela @52 exige o Record 14, obtido só em `AKYO_0080A`@23 (mesmo ramo) | alcançável pelo tronco | a mesma partida da s130 (9 no total) |
| `LAKA_0000`@567–571 (5) | variante da 2ª visita ao fim LAKA (part[38]=1 ← sis[10]=1) | **coberta em jogo normal**: s91r3 `d1_20b` | passo 5d da repetição (14/12): sis[79]∈{0,2} combinados |
| GIFG T (13): `GIFG_0005T`@47/51/76, `0014T`@90/94, `0017T`@99/103, `0033T`@209/213, `0038T`@118/123/161/166 | ramos de réplica das Conversas a Dois da GIFG | alcançáveis, **no máximo 2 por partida** | abaixo do limite: registradas |
| `BKIR_0125A`@205/206 (2) | salto de @176 | alcançáveis, no máximo 2 por partida | abaixo do limite: registradas |
| `FAYA_0042A`@208 (1) | salto de @209 | alcançável, 1 por partida | abaixo do limite: registrada |

Provas (scripts em `scripts/`; reexecução e enumeração exatas):
- **GIFG.** A entrada é só pela `AKYO_0025A`@26 (Record 61). Antes dela, a única decisão é a das 3 réplicas da `AKYO_0020T`.
  - As 8 combinações dão o mesmo estado de entrada e o mesmo grafo exato, de 91 estados.
  - O melhor caminho cobre 2 falas (`GIFG_0005T`@47/51, fim GIFG_0009E).
  - Cada uma das 13 falas aparece em algum caminho, mas nunca 3 no mesmo.
- **D1 restante depois da s130: 21 falas, todas alcançáveis e abaixo de 3 por partida.** É o fim da auditoria funcional do D1 pelo
  critério de 13/12, depois que a s127c e a s130 confirmarem no jogo o que a reexecução prevê.

**Caminho mais barato para as 13 GIFG (14/12, 17h): árvore de saves, lote s131 (na fila).**
- Pela enumeração exata, as Conversas a Dois da GIFG formam uma corrente (0005T → 0011T → 0014T → 0017T → 0033T → 0038T). A réplica
  pendente de cada uma leva a um fim curto.
- Tronco: os trechos `arv_GIFG_t1`…`t5` da s108, já validados, que salvam nos espaços 1–5 antes das Conversas a Dois.
- Ramos `planos_piloto/arv2_GIFG_b1…b7_*.json` (roteiros `roteiros/arv2_GIFG_*.tsv`, reexecução exata):

  | Ramo | Início | Réplica | Fim | Falas |
  |---|---|---|---|---|
  | b1 | espaço 1 | `0005T`@43 | 0009E | 2 |
  | b2 | espaço 1 | `0005T`@67 | 0009E | 1 |
  | b3 | espaço 3 | `0014T`@69 | 0015E | 2 |
  | b4 | espaço 4 | `0017T`@83 | 0018E | 2 |
  | b5 | espaço 5 | `0033T`@175 | 0035E | 2 |
  | b6 | continuação do tronco | `0038T`@101 | 0039E | 2 |
  | b7 | espaço 5 | `0038T`@132 | 0039E | 2 |

- O registro de cada ramo é "a partir de save legítimo", nunca partida integral.
- Ficam registradas, abaixo do limite e sem save aproveitável: `BKIR_0125A`@205/206 (2) e `FAYA_0042A`@208 (1).

### 7.1 Estado em 14/12, 21h29 (depois da s127c e da s129b)

| Disco | Cobertas | Lacunas | Destino |
|---|---|---|---|
| D1 | 18.450/18.475 | 25 | 9 → s130 (em execução); 13 GIFG → s131 (árvore, ramos b1–b7); 3 abaixo do limite |
| D2 | 18.427/18.681 | 254 | 251 já fechadas (240 `_JDAI` e 9 tipo 104 por captura; 2 código morto); **3 abaixo do limite** |

* D2, s129b (partida parcial, passo 5e da repetição): +9 = prólogo @174/175/181/183 e `_BKIR_0018A` @178/184/188/190/207.
* **Lacunas do D2 registradas abaixo do limite de 3 falas por partida:** `_DSAO_0031A`@20 (1 fala) e `_IYAM_0003T`@53–56 (2 falas,
  réplica @48). Elas estão em rotas diferentes, então nenhuma partida pega as duas. Pelos critérios de 13/12, **a auditoria
  funcional por fala do D2 está encerrada** (nenhum lote com ganho ≥ 3).
* D1: falta só a confirmação da s130 e da s131. Depois delas, ficam as 3 abaixo do limite (`BKIR_0125A`@205/206, `FAYA_0042A`@208).

### 7.2 Encerramento da auditoria funcional por fala (14/12, 22h34)

Repetição depois da s130 e da s131: 153 partidas, 151 OK (2 inconsistentes, as mesmas de antes), 60.786 posições do traço, 0 fora.
Matriz `AG/COBERTURA_JOGO_D1_D2_v5_12dez.tsv` (PARTE 5).

| Disco | Pela repetição | Fechadas por outro critério | Abaixo do limite (registradas) |
|---|---|---|---|
| D1 | 18.472/18.475 | — | 3: `BKIR_0125A`@205/206 (2 por partida, salto de @176), `FAYA_0042A`@208 (1, salto de @209) |
| D2 | 18.427/18.681 | 251: 240 `_JDAI` e 9 tipo 104 (A/B) por captura; 2 código morto (`_EMAN_0025A`) | 3: `_DSAO_0031A`@20 (1), `_IYAM_0003T`@53–56 (2, réplica @48) |

* s131 (árvore GIFG): 7 **ramificações a partir de saves legítimos** do tronco t1–t5, salvo na mesma sessão. Não são partidas
  integrais. Cobriram as 13 réplicas GIFG previstas.
* s130: 1 partida integral, +9 (`AKYO_0080A` + `DSAO_0029A`, Record 14).
* Pelos critérios de 13/12, nenhuma lacuna alcançável dá um lote com ganho de 3 falas ou mais por partida. **A auditoria
  funcional por fala dos dois discos está encerrada.** As 6 lacunas acima ficam registradas com o motivo.
