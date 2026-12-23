# RETOMADA PÓS-LIMITE SEMANAL — 08/12/2026 (20h45)

Pedido do Mike de 08/12 (noite), "PRESERVAÇÃO DO PROGRESSO, LIMITE SEMANAL E OTIMIZAÇÃO DAS ROTAS COM GUIAS EXISTENTES":
`AG/PROMPT_MIKE_08DEZ_PRESERVACAO_LIMITE_SEMANAL.txt`. Pedido anterior em execução: `AG/PROMPT_MIKE_08DEZ_ROTAS_FINAIS_DESBLOQUEAVEIS.txt`
(itens 1–14). AG = `traducao/AUDITORIA_GLOBAL_06DEZ`, RT = `AG/ROTAS_08DEZ`, PF = `traducao/PREPARACAO_FINAL_21NOV`.
Este documento basta para retomar; os detalhes técnicos estão em `RT/LEIA-ME.md` (§1 semântica, §6 método e lições 1–18, §7 D1).

## 1. Estado exato do projeto
- Nenhuma ISO oficial, manifesto (22NOV_ap), A3, executável ou tradução foi alterado em 08/12. Nada promovido, nada publicado.
- 08/12 foi só **jogo normal** no PPSSPP isolado (piloto automático) sobre as ISOs EXPERIMENTAIS:
  D2 `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso`, D1 `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`.
- Cobertura (jogo normal; matriz `AG/COBERTURA_JOGO_D1_D2_v4_08dez.tsv`, gerada por `AG/scripts/rotas_matriz_v4_08dez.py`; só
  partidas que chegaram a um fim contam):

| disco | cenas percorridas / existentes | fins (bloco 705) vistos / existentes | janelas de Record usadas / existentes | réplicas dadas / existentes |
|---|---|---|---|---|
| D2 | 242 / 268 | 15 / 23 | 27 / 61 | 16 / 103 |
| D1 | 251 / 299 | 13 / 34 | 48 / 123 | 64 / 292 |

  Imagens do Álbum do D1 em cenas percorridas: 148 / 168 (cálculo pela tabela `RT/ROTAS_CG_D1.tsv`, não é leitura do Álbum no jogo).
- **Atenção à contagem de finais:** o pedido fala em 30 finais do D1 e 17 do D2. O mapa interno conta **blocos 705** (fim de partida):
  34 no D1 e 23 no D2 (inclui maus finais e os 3 fins do `LAKA_0000`). Conciliar com os guias (classificação dos guias × 705) é tarefa
  da próxima sessão (§10); não foi feito.

## 2. Última sessão executada
- Lote do D1 `s90` (log `testes/visuais/etapaE_08dez/lote_d1_s90.log`; executor `AG/scripts/rotas_sessao/d1_lote.sh` v3).
- **s90r11**: 4ª tentativa do `d1_15_CKUR_0195E_via_0106G` — **CONCLUÍDA** às 20h26 em `CKUR_0195E`, 79/79 cenas do roteiro (o estado
  `CKUR_0061A` citado no pedido era intermediário). Checkpoint `build/checkpoints/D1_ROTAS_08dez_d1_15_CKUR_0195E_via_0106G`.
- Na mesma sessão começou às 20h26 o **`d1_17_FAYA_0110E`** (1º da 2ª fase); às 20h40 estava em `AKYO_0137A`.
- **Parada segura programada:** às 20h40 foi criado `testes/visuais/etapaE_08dez/PARAR_LOTE`. O lote só lê esse arquivo entre partidas
  e entre tentativas: termina o `d1_17` (se chegar ao fim, separa, registra e grava o checkpoint `D1_ROTAS_08dez_d1_17_FAYA_0110E`)
  e então encerra o emulador e sai, sem iniciar o `d1_18`. Se o `d1_17` travar, o lote sai sem repetir. Nada é perdido: o cartão
  só muda nos fins de partida (o jogo grava o sistema ao chegar ao título).

## 3. Última cena confirmada / como conferir na retomada
**Desfecho (21h04, conferido):** o `d1_17` travou em `FAYA_0031A`@1 (36 min de partida); o lote leu o `PARAR_LOTE` e saiu sem repetir;
emulador fechado. **Cartão isolado = checkpoint `D1_ROTAS_08dez_d1_15_CKUR_0195E_via_0106G` (12/12 sha256).** A tentativa está no
`PARTIDAS_JOGO_NORMAL.tsv` como INTERROMPIDA (17 no total). **Próximo plano: `d1_17_FAYA_0110E`** (pôr na frente da lista do §12).

```bash
cd /home/mike/Documentos/Oreimo
tail -5 testes/visuais/etapaE_08dez/lote_d1_s90.log      # procurar "d1_17_FAYA_0110E checkpoint" ou "PARAR_LOTE"/"falhou"
pgrep -x PPSSPPSDL || echo "emulador isolado fechado"     # se ainda rodar, esperar o fim do d1_17 (não matar)
ls build/checkpoints | grep D1_ROTAS_08dez_d1_17          # existe = d1_17 concluído
```
- Se o checkpoint `d1_17` existe: o cartão isolado está no estado pós-`FAYA_0110E` (variável de sistema 15 = 1). Próximo plano: `d1_18`.
- Se não existe: o cartão está no estado do checkpoint `d1_15` (conferir com
  `cd build/ppsspp/config/ppsspp/PSP/SAVEDATA && sha256sum -c /home/mike/Documentos/Oreimo/build/checkpoints/D1_ROTAS_08dez_d1_15_CKUR_0195E_via_0106G/SHA256SUMS.txt`).
  Próximo plano: `d1_17`. A tentativa interrompida é registrada como INTERROMPIDA no `PARTIDAS_JOGO_NORMAL.tsv` (modelo: linhas s90r5…s90r10).
- Apagar `testes/visuais/etapaE_08dez/PARAR_LOTE` antes de relançar o lote.

## 4. Saves e checkpoints
- **Só saves legítimos do jogo** (pasta `SAVEDATA`, gravada pelo próprio jogo no PPSSPP isolado). **Não há save state do PPSSPP
  (.ppst)** em uso: nenhum foi criado em 08/12 (busca em `build/` vazia). Save state não conta como progresso de jogo; se for usado no
  futuro, só como atalho de inspeção, registrado como tal.
- Cartão isolado em uso: `build/ppsspp/config/ppsspp/PSP/SAVEDATA` (D1 = `NPJH50568`, sistema + slots; o `SYSTEM.DAT` fica cifrado no
  disco). Cada checkpoint = cópia do cartão + `SHA256SUMS.txt` + `META.md`.
- D1 (ordem cronológica, todos de jogo normal na EXP do D1): `D1_CARTAO_ANTES_ROTAS_08dez` (antes de tudo; o NPJH50568 antigo de
  out./2026 está guardado nele), `D1_ROTAS_08dez_01_pos_BKIR_0160E`, `D1_ROTAS_08dez_d1_02_EMAN_0070E_via_0050G`, `…d1_03_KIFK_0003E`,
  `…d1_04_CKUR_0195E_via_0165G`, `…d1_05_DSAO_0110E`, `…d1_06_BKIR_0150E_via_0085G`, `…d1_07_CKUR_0210E`, `…d1_08_EMAN_0090E`,
  `…d1_09_EMAN_0080E`, `…d1_10_BKIR_0140E`, `…d1_16_AG21_EXP_BKIR_0107A_rec28`, `…d1_11_DSAO_0102E_via_0009G`,
  `…d1_12_BKIR_0150E_via_0002G`, `…d1_13_CKUR_0200E`, `…d1_14_DSAO_0090E_via_0088G`, `…d1_15_CKUR_0195E_via_0106G` (o mais recente).
- D2 (jogo normal na EXP do D2): `D2_ROTAS_08dez_01_pos_BKIR_0040B` … `D2_ROTAS_08dez_09_pos_LTAM_0003A` (o mais recente); base dos
  maus finais = slot No.05 do checkpoint `D2_22NOV_ap_slot05_*` (save do jogo, ponto anterior às escolhas de rota).
- Capturas e registros de cada partida: `testes/visuais/etapaE_08dez/<sessão>_<plano>/` (plano, `piloto_log.tsv` da partida, ORIGEM)
  e `testes/visuais/etapaE_08dez/<sessão>/capturas/`. Vídeos do PPSSPP isolado (`build/ppsspp/config/ppsspp/PSP/VIDEO/`) preservados.

## 5. Rotas e finais concluídos em jogo normal (registro: `RT/PARTIDAS_JOGO_NORMAL.tsv`)
- **D2 (15/23 fins):** bons — `BKIR_0035A`, `CKUR_0024E`, `CKUR_0024F`, `DSAO_0034A`, `EMAN_0029E`, `FAYA_0033E`, `GSEN_0029E`,
  `IYAM_0008E`, `KIFK_0039E` (com Records 45/46), `LTAM_0003A` (exige Record 46 de partida anterior); maus — `BKIR_0040B`, `IYAM_0007B`,
  `DSAO_0060B`, `EMAN_0026B`, `FAYA_0026B`.
- **D1 (13/34 fins), todas as partidas iguais ao roteiro (0 cena fora):** `BKIR_0160E` (80 cenas), `EMAN_0070E` (52), `KIFK_0003E` (46),
  `CKUR_0195E` (79, 2×: via 0165G e via 0106G), `DSAO_0110E` (63), `BKIR_0150E` (77/78/74: via 0085G, via 0002G e via o Record 28 do
  AG21), `CKUR_0210E` (82), `EMAN_0090E` (56), `EMAN_0080E` (46), `BKIR_0140E` (74), `DSAO_0102E` (42), `CKUR_0200E` (74), `DSAO_0090E` (64).
- Records usados e réplicas dadas: coluna `acoes_feitas` do mesmo TSV (cada partida lista `cena@bloco Record N` e `réplica cena@bloco`).
- Progresso de sistema do D1 já gravado no cartão: finais verdadeiros de Kirino, Kuroneko, Saori e Manami (sis 0–3), `EMAN_0070E`
  (sis 8), `BKIR_0160E` (sis 9). Falta a Ayase (`FAYA_0120E`, sis 4) para abrir GIFG/2ª rota Kirino.
- **AG21 na EXP reproduzido** (s90r5): O.R.E. 28 em `BKIR_0107A`@217 → ramo JP @466 → `BKIR_0150E` (`AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md` §4).

## 6. Roteiros já preparados (em `RT/planos_piloto/`, conferidos no simulador com as variáveis acumuladas)
- D1 2ª fase, nesta ordem (cada um depende do progresso do anterior): `d1_17_FAYA_0110E` (sis 15) → `d1_18_FAYA_0120E` (sis 4) →
  `d1_19_IYAN_0000E` → `d1_20_LAKA_0000` → `d1_20b_LAKA_0000` → `d1_20c_LAKA_0000` (3 fins em 3 partidas seguidas; a 2ª dá o Record 60
  e a sis 11) → `d1_21_MGIM_0000` (sis 6, 7) → `d1_22_JROC_0000E` → `d1_23_GIFG_0050E` → `d1_24_HKYM_0000E`. Plano de CG
  (`RT/ROTAS_D1_PLANO_CG.txt`): com isso as 167 imagens com cena ficam cobertas (a 166 é prêmio sem cena).
- D1 entrega (AG21, só leitura): `d1_AG21_ENTREGA_BKIR_0107A_rec28.json` sobre `entrega/Oreimo_Disco1_PTBR.iso` (mesmo EBOOT da EXP,
  md5 15b9e026…; esperado: salto ao `BKIR_0109E`). Rodar DEPOIS da 2ª fase e restaurar o cartão do último checkpoint (não misturar o
  progresso da entrega com o da EXP).
- D2 maus finais (a partir do slot No.05): `rota6__CKUR_0025B`, `rota6__EMAN_0030B`, `rota6__FAYA_0004B`, `rota6__FAYA_0008B`,
  `rota6__FAYA_0020B`, `rota6__FAYA_0031B`, `rota6__GSEN_0027B`, `rota6__KIFK_0038B` (executor `AG/scripts/rotas_sessao/rodar_rotas.sh`).

## 7. Problemas ainda abertos
- **Travamentos do PPSSPP isolado** (o emulador para de responder ao depurador por 60 s, com a máquina ociosa): causa desconhecida;
  hipótese da captura testada e inconclusiva (`RT/LEIA-ME.md` §6 lição 17). Contorno: o lote repete a partida (até 4×).
- "CG completo" do D1 ainda não alcançado (falta a 2ª fase) → ramo C do tipo 104 e `_JDAI` (D2) continuam bloqueados.
- AG21 na entrega: reprodução ainda não feita. AG20, AG22, texto 4623: documentados, aguardam o Mike.
- Fluxograma e Álbum: conferência no jogo (Extras) ainda não feita para o D1 depois das partidas.
- Conciliação 30/17 (guias) × 34/23 (blocos 705) — §1.

## 8. Por que houve tentativas malsucedidas (inclusive as 4 do `d1_15`)
- **Nenhuma foi caminho errado, Record ausente, escolha errada, condição não cumprida ou defeito da tradução/ISO:** toda partida
  que chegou ao fim casou 100 % com o roteiro (cenas e ordem).
- 16 tentativas interrompidas registradas no `PARTIDAS_JOGO_NORMAL.tsv` (fim = "interrompida…"): 3 paradas intencionais para corrigir
  a automação (s85 no D2, s90r2, s90r4) e 13 travamentos do emulador no D1. Destes, 2 tinham causa na automação e foram **corrigidos**
  (○ apertado durante vídeo: limiar do vídeo = min(2 s, 0,6 × `parado_seg`) — lição 17; vídeo antes da 1ª fala da cena — lição 18);
  os demais (inclusive os 3 do `d1_15`: abertura do `AKYO_0000A` só esperando, `AKYO_0137A`@98, `CKUR_0110A`@64) não têm causa
  conhecida. Não repetir indefinidamente: se a taxa continuar alta, investigar primeiro (§10, item 4).

## 9. Guias a consultar (não feito — prioridade da próxima sessão)
- Indicados pelo Mike: https://game-kouryaku.info/oreimo_tuduku/ · https://w.atwiki.jp/psp_oreimop2/ (páginas 38 e 17) ·
  https://latilen.wordpress.com/2014/05/16/oreimo/
- Termos: 俺の妹がこんなに可愛いわけがない ポータブルが続くわけがない 攻略 · 俺妹 ポータブル 続 攻略 / ルート / エンディング /
  CG 回収 / ORE / フローチャート / 黒猫 攻略.
- Distinguir rigorosamente: Portable de 2011 (ULJS00358) × Tsuzuku 2012 Disco 1 (NPJH50568, refaz o 1º jogo com rotas novas) ×
  Tsuzuku 2012 Disco 2. Guia de uma edição não vale para outra sem conferir com o grafo.
- Uso: os guias orientam; os OBJ/grafo (`RT/ROTAS_D*_CENAS.tsv`, `_JANELAS.tsv`, `_CONDICOES.tsv`, roteiros) confirmam; o PPSSPP comprova.

## 10. Estratégia para otimizar a exploração
1. Ler os guias (pouco texto: tabelas de finais e de CG) e montar `RT/FINAIS_GUIAS_x_GRAFO.tsv`: final do guia ↔ bloco 705/cena,
   personagem, nome, requisitos, Records/escolhas do guia ↔ `cena@bloco` do roteiro, estado (catalogado / estruturalmente alcançável /
   inspecionado / alcançado em jogo normal / validado), evidência. Conciliar 30/17 × 34/23.
2. Concluir a 2ª fase do D1 com os planos prontos (§6) — eles já cobrem o CG completo segundo o grafo; o guia serve para conferir.
3. **Checkpoints de ramificação** (para não refazer a rota comum, ~15–25 min por partida): salvar num slot do jogo, em jogo normal,
   antes das grandes divisões (fim da rota comum do D1, por heroína) e começar as partidas seguintes carregando o slot (como no D2:
   `rotas_sessao/carregar_slot.sh`). Precisa adaptar o `d1_lote.sh` (opção "carregar slot N" no lugar do Novo jogo). Atenção: no D1 o
   Novo jogo concede Records conforme as variáveis de sistema (`RT/LEIA-ME.md` §7) — um slot salvo antes disso pode não ter o Record.
4. Travamentos: antes de nova bateria longa, testar 1 hipótese barata por vez (ex.: capturas sem pausar a CPU; `shot_parado_seg` maior;
   reiniciar o emulador a cada partida em vez de manter a sessão) e medir a taxa.
5. Depois: Fluxograma/Álbum do D1 no jogo → Conexão de dados no D2 (ramo C, `_JDAI`) → AG21 na entrega → maus finais do D2.

## 11. Próxima ação concreta
Conferir o estado (§3). Depois, **com o limite renovado**: consultar os guias (§9, §10.1) e, em seguida, relançar a 2ª fase do D1 a
partir do primeiro plano ainda não concluído.

## 12. Comandos e caminhos
```bash
cd /home/mike/Documentos/Oreimo
rm -f testes/visuais/etapaE_08dez/PARAR_LOTE
P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto; L=""
for n in d1_18_FAYA_0120E d1_19_IYAN_0000E d1_20_LAKA_0000 d1_20b_LAKA_0000 d1_20c_LAKA_0000 d1_21_MGIM_0000 d1_22_JROC_0000E d1_23_GIFG_0050E d1_24_HKYM_0000E; do L="$L $P/$n.json"; done
# (pôr d1_17_FAYA_0110E na frente se o checkpoint d1_17 não existir)
bash traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/d1_lote.sh "$(realpath build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso)" s91 \
  "Novo jogo (com o progresso das partidas anteriores do D1 de 08/12)" $L > testes/visuais/etapaE_08dez/lote_d1_s91.log 2>&1
# (rodar em segundo plano; um PPSSPP por vez; acompanhar o log: "checkpoint" = partida concluída, "falhou" = travamento)
```
- Conferência de cada partida concluída: a linha "registrada: … N cenas" do log + `PARTIDAS_JOGO_NORMAL.tsv`; matriz:
  `python3 AG/scripts/rotas_matriz_v4_08dez.py AG/COBERTURA_JOGO_D1_D2_v4_08dez.tsv`.
- Ferramentas: `ferramentas/ppsspp/piloto.py` (piloto; backups em PF/_HISTORICO), `AG/scripts/rotas_plano_piloto_08dez.py` (gera
  planos), `rotas_d1_completar_planos_08dez.py`, `rotas_separar_partida_08dez.py`, `rotas_registrar_partidas_08dez.py`,
  `rotas_testemunhas_d1_08dez.py` (roteiros do D1), `rotas_estatico_08dez.py` (grafo/simulador).

## 13. Decisões que dependem do Mike
- Revisão editorial das unidades A6 e das 18 falas do tipo 104 (ST rev1); aprovação da candidata AG20 (ISO
  `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso` — **não apagar**); AG22 (`AG/AG22_altura_escala_07dez/LEIA-ME.md` §5); texto 4623
  (`AG/TEXTO_4623_08DEZ/LEIA-ME.md`); correções E5; E4/AG06 Dicas; escopo de um build do D1 (inclui AG21 e as 119 correções do anel);
  lista para as próximas ISOs consolidadas: `AG/PROXIMA_CONSTRUCAO_D2_07DEZ.md` (acréscimos de 08/12).

## 14. Autorizações vigentes
- Jogo normal no PPSSPP isolado sobre as ISOs EXP do D1 e do D2, com saves e checkpoints legítimos no cartão isolado.
- Leitura (nunca escrita) da entrega do D1 para reproduzir o AG21.
- Pesquisa externa como fonte complementar (CLAUDE.md, 19/10) — inclui os guias do §9.

## 15. Restrições e arquivos protegidos
- Não fabricar saves nem alterar indicadores de progresso; não tocar nos saves pessoais do Mike nem na config pessoal do PPSSPP.
- Não alterar ISOs oficiais (`entrega/`), manifesto 22NOV_ap, A3, traduções aprovadas; não promover candidatas; não publicar nada.
- Não executar as camadas 3 e 4 da limpeza; preservar ISOs EXP, ISO do AG20, vídeos do PPSSPP, Ollama, backups, checkpoints,
  pacote de conferência (ZIP v2 + complementos N3/N4).
- Não reabrir: A6, regularização das 43, AG19, AG19b, USOU!!, auditorias gerais de transparência, testes já comprovados.
- Um PPSSPP por vez (trava `flock`); espaço livre ≈ 8,6 GiB (08/12 20h40; cada partida do D1 gera ~0,1–0,2 GB de capturas).

## 16. Acréscimo 09/12/2026 (pedido "APROVEITAR OS 3% RESTANTES") — registro incremental
- **Lote s91 LANÇADO** (log `testes/visuais/etapaE_08dez/lote_d1_s91.log`, sessões `s91r*`), cartão de partida = checkpoint d1_15
  (12/12 sha256), planos d1_17 → d1_24 (2ª fase completa, na ordem do §6). Sem `PARAR_LOTE`. Ao retomar: `tail` do log; cada
  "checkpoint" = partida concluída (registrada sozinha no `PARTIDAS_JOGO_NORMAL.tsv`); o 1º plano sem checkpoint é o próximo.
- **Experimento contra os travamentos (só nos planos, sem mudar código):** `shot_parado_seg` = 300 (era 20) nos planos d1_17…d1_24 →
  ~1 captura "parado" a cada 5 min em vez de 20 s (menos pausas da CPU pelo depurador). Medir: travamentos por hora no s91 × s90
  (s90: 13 travamentos em ~12 h de partidas). As capturas de início de cena (`shot_cena`) e de Record continuam.
- Espaço livre no lançamento: 6,4 GiB.
- **Guias (item 2):** as 21 páginas do game-kouryaku foram baixadas e decodificadas para `AG/GUIAS_09DEZ/game-kouryaku/` (ver
  `AG/GUIAS_09DEZ/LEIA-ME.md`; a leitura pela web veio com a codificação quebrada). Confirmado pelo guia: Álbum do D1 completo → "データ連動"
  na tela de título do D2 → 「おまけシナリオ」 (`_JDAI`). Próximo: montar `ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv` a partir de
  `disc*_scene.txt`/páginas de heroína × `ROTAS_D*_CENAS.tsv`; depois atwiki e latilen.
- **Save states do PPSSPP (item 4) — avaliação, NÃO adotado:** um save state congela a emulação inteira (RAM + estado do jogo) no ponto
  em que a partida normal estava; recarregá-lo depois de um travamento continua a mesma partida, sem criar progresso que não houve.
  Riscos/limitações: (1) depende da mesma versão do PPSSPP e da mesma ISO (a EXP); (2) não grava o cartão — o progresso legítimo
  continua sendo o save do jogo gravado nos fins; (3) se o estado foi salvo já num estado ruim (pouco antes de travar), pode travar de
  novo; (4) o registro tem de marcar a partida como "retomada de save state em <cena@bloco>". Para adotar: criar o save state pelo
  depurador a cada início de cena (ou a cada N min), guardar só o último, e o `d1_lote.sh` recarregá-lo em vez de refazer o Novo jogo.
  Alternativa 100 % legítima: salvar num slot do jogo nos pontos de ramificação (§10.3). Decisão de adotar: depois de medir o s91.
- **Travamentos (item 3) — investigação feita até aqui:** `RT/LEIA-ME.md` §6 lição 17 (pedido ao depurador sem resposta por 60 s com
  carga baixa = emulador parado; hipótese da captura inconclusiva; experimento s91 acima). Ainda não feito: comparar com a ISO JP nas
  mesmas condições e pesquisar problemas conhecidos do PPSSPP em sessões longas de depuração.
- **09/12, 20h21 — 2ª FASE DO D1 CONCLUÍDA (lote s91, 13h43–20h21):** 10/10 partidas no fim previsto e **iguais ao roteiro** (cenas e
  ordem): `FAYA_0110E` (48 cenas), `FAYA_0120E` (50), `IYAN_0000E` (30), `LAKA_0000` ×3 (24 cada; os 3 fins em 3 partidas seguidas),
  `MGIM_0000` (42), `JROC_0000E` (47), `GIFG_0050E` (23), `HKYM_0000E` (21). Checkpoints `build/checkpoints/D1_ROTAS_08dez_d1_17…d1_24_*`
  (o mais recente = `D1_ROTAS_08dez_d1_24_HKYM_0000E` = estado atual do cartão isolado). 4 tentativas interrompidas registradas
  (s91r1 `FAYA_0013A`@1, s91r2 `FAYA_0120E`@92, s91r3 `EMAN_0045A`@83, s91r4 `EMAN_0041A`@80).
- **Travamentos no s91:** 4 em ~6,6 h (≈ 0,6/h) × s90 13 em ~12 h (≈ 1,1/h) com `shot_parado_seg` 300 — melhora, mas amostra pequena:
  **indício, não prova**. Manter 300 nos próximos lotes e continuar medindo.
- **Matriz v4 atualizada** (`AG/COBERTURA_JOGO_D1_D2_v4_08dez.tsv`): D1 **284/299 cenas**, **21/34 fins (cenas 705)**, imagens do Álbum
  em cenas percorridas **167/168** (a que falta é a 166, prêmio sem cena). D2 sem mudança (242/268, 15/23).
- **Próxima ação concreta (atualizada):** (1) teste de função no D1 EXP com o cartão atual: Extras → Álbum (contagem, prêmio 166,
  comentários "その２") e Fluxograma; procurar a mensagem 3213 「イベントＣＧをコンプリートしたので…」 (se não apareceu ao fim da
  última partida, ver o Álbum) — é a prova de "CG completo"; (2) se completo: D2 EXP → título → "Conexão de dados" (lê o NPJH50568 do
  mesmo cartão isolado) → ramo C do tipo 104 e `_JDAI` (registrar como jogo normal/teste de função, sem fabricar nada); (3) 8 maus finais
  do D2 (`rota6_*`); (4) AG21 na entrega; (5) as 15 cenas do D1 ainda não percorridas e os 13 fins restantes (tabela guias × grafo).

## 17. 09/12/2026 (noite) — pedido "RETOMADA APÓS SUSPENSÃO DO NOTEBOOK" — registro incremental
- **Estado conferido às 21h45:** nenhum processo do PPSSPP/piloto/lote ativo; o lote s91 tinha terminado normalmente às 20h21
  ("lote concluído") — a tampa fechada depois disso não interrompeu nada. Cartão isolado = checkpoint `D1_ROTAS_08dez_d1_24_HKYM_0000E`
  (12/12 sha256, conferido antes e depois da sessão do Álbum). Espaço livre 5,7 GiB.
- **Suspensão pela tampa (item 2):** ambiente Ubuntu GNOME; tampa → `suspend` (gsettings), suspensão por inatividade na tomada = 'nothing',
  na bateria = 'suspend'; logind com o padrão `LidSwitchIgnoreInhibited=yes` (ignora inibidores "sleep" na tampa, mas SEMPRE respeita o
  inibidor de baixo nível `handle-lid-switch`). Teste real: o usuário mike consegue tomar `--what=handle-lid-switch --mode=block` sem
  senha (aparece em `systemd-inhibit --list` e some ao terminar). **Solução sem mudar configuração:**
  `AG/scripts/rotas_sessao/lote_destacado.sh LOG comando…` — roda o lote em sessão própria (`setsid`, independente do Claude e do
  terminal) segurando `handle-lid-switch:idle` só enquanto o lote roda; tela pode apagar; suspensão manual, desligamento e bateria
  crítica não são bloqueados. Uso recomendado: notebook **na tomada**, tampa pode ser fechada durante o lote; conferir com
  `systemd-inhibit --list | grep Oreimo`. (Comportamento da tampa fechada com o inibidor ainda não observado num lote real.)
- **Álbum do D1 no jogo (s92, teste de função, `testes/visuais/etapaE_09dez/s92_d1_album/`; folha `grade/_folha.png`):** Extras → Álbum
  abre; todas as entradas visíveis desbloqueadas (marcadas NOVO), **exceto a última (87ª) "-----", bloqueada** = 「こんぷりーと」, cuja
  condição no guia é "他のＣＧを全回収（差分含む）" (`GUIAS_09DEZ/game-kouryaku/disc1_album.txt` l.107). **CG completo NÃO alcançado.**
- **Causa achada (reexecução exata das 26 partidas, bloco a bloco: `AG/scripts/rotas_d1_cg_vistas_09dez.py` →
  `RT/ROTAS_D1_CG_VISTAS_09DEZ.tsv`; as 26 reexecuções chegam ao mesmo fim do jogo):** 160/168 imagens exibidas; faltam **7 variações**
  dentro de cenas já percorridas + o prêmio 166: 13 e 156 (`BKIR_0070A`, janela @38 com Record 1), 26 e 27 (`BKIR_0107A`@214 Record 27 →
  ramo do `BKIR_0109E`), 63 (`CKUR_0170A`@190 Record 37), 72 (`BKIR_0120A`@42 Record 11), 83 (`DSAO_0087A`@105 Record 44, com parte[15]=1).
  Onde se obtêm: Record 27 `BKIR_0090A`@28 (parte[15]=1), 11 `AKYO_0068A`@308 (parte[7]≠1), 37 `CKUR_0103A`@209 (Record 31 em @43),
  44 `DSAO_0020A`@105. Roteiro já conferido para 13+156: `d1_01` + Record 1 em `BKIR_0070A`@38 (`rotas_d1_cg_faltantes_09dez.py`).
  Busca dos outros em andamento: `rotas_d1_cg_busca_09dez.py` → `RT/ROTAS_D1_ROTEIROS_CG_BUSCA_09DEZ.tsv`.
- **21h56 — lote s93 LANÇADO** pelo `lote_destacado.sh` (inibidor ativo, independente do Claude): plano novo
  `planos_piloto/d1_25_cg_BKIR_0160E_0070A_rec1.json` (= d1_01 + Record 1 em `BKIR_0070A`@38; fim `BKIR_0160E`; imagens esperadas 13 e 156),
  cartão de partida = checkpoint d1_24. Log `testes/visuais/etapaE_08dez/lote_d1_s93.log`; ao concluir grava o checkpoint
  `D1_ROTAS_08dez_d1_25_cg_BKIR_0160E_0070A_rec1` e registra no TSV sozinho.
- Espaço (item 10): a queda de 6,4 → 5,7 GiB veio de FORA do projeto (Downloads pessoais ~1,5 GB, extensões do VS Code, cache do
  indexador do GNOME); capturas do s91 ≈ 60 MB (efeito do `shot_parado_seg` 300). Nada apagado. Margem: não lançar lote com < 3 GiB livres.

## 18. 11/12/2026 — pedido "RETOMADA INTEGRAL, OTIMIZAÇÃO DE TOKENS, AUTOMAÇÃO E LIMPEZA PROFUNDA" — registro incremental
- **Estado às 14h32:** nenhum processo ativo; inibidor liberado; cartão = checkpoint d1_24 (12/12). O s93 (d1_25) foi parado sem fim
  (s93r1 parada intencional; s93r2 reaberta pelo lote apesar do PARAR_LOTE — corrigido no `d1_lote.sh` v4) — 2 linhas INTERROMPIDA no TSV.
- **Método permanente** registrado no `CLAUDE.md` (seção "Método de trabalho: eficiência sem perda de rigor").
- **Ferramentas:** `d1_lote.sh` v4 (PARAR_LOTE antes de reabrir; para com < 3 GiB livres); `rotas_sessao/d1_plano_novo.sh ROTEIROS FIM NOME`
  (plano do D1 em 1 comando); `lote_destacado.sh` (sessão própria + inibidor da tampa).
- **Limpeza (registro `AG/ESPACO_06DEZ/EXECUCAO_11DEZ/REGISTRO.tsv`, sha256 de cada arquivo):** G1 = 3 ISOs de teste do D2 de 08/11
  (`cand_insp_CKUR0018A`, `CANDIDATA_TESTE`, `V4_TESTE`; 4,2 GB); G2 = 9 ISOs de teste gráfico de 13/11 (`build/grafica/T_*`; 12,9 GB).
  Protegidas conferidas depois (md5): entrega D1 53eab298, EXP D1 1ea0b2ba, EXP D2 0f8c3adc, ORN149 0bd94f1d. **Livre: 6,2 → 24 GiB.**
  Mantidas por decisão: `V4_INTEG_TESTE` (base das ferramentas de inspeção do D2), `TESTE_04` (testes_a3), `estavel_92831eb6`
  (referência da `bateria_encerramento.sh`), `sem_ingles` + `base_jp_fonte_aprovada` (registro de decisão), e os 4 `estavel_*`
  restantes = **versões anteriores da ENTREGA do D1** (histórico de lançamentos; decisão do Mike — 5,2 GB).
- **CG do D1 — lote s94 em curso** (`lote_d1_s94.log`, desacoplado, inibidor ativo): `d1_26_cg_BKIR_0109E_rec27_0070A_rec1`
  (fim novo `BKIR_0109E`; imagens 13, 156, 26, 27) e `d1_27_cg_CKUR_0195E_0170A_rec37` (imagem 63). Roteiros de
  `RT/ROTAS_D1_ROTEIROS_CG_BUSCA_09DEZ.tsv` (reexecução exata ok). Faltarão 72 (Record 11 em `BKIR_0120A`@42) e 83 (Record 44 em
  `DSAO_0087A`@105): busca com o progresso atual não achou (espaço de estados esgotado); busca sem progresso em curso para comparar.
- **Imagens 72 e 83 — causa da busca vazia esclarecida (11/12, 14h50):** as janelas-alvo `BKIR_0120A`@42 e `DSAO_0087A`@105 têm o
  Record-alvo com **contagem 0**; a janela SEGUINTE da mesma cena repete a entrada com contagem > 0 (`BKIR_0120A`@47
  `[(10,112,2),(11,167,2)]`; `DSAO_0087A`@112 `[(49,157,2),(44,181,3)]`). A entrada de contagem 0 é só a opção exibida antes de
  ficar ativa (as 6 entradas de contagem 0 do D1 têm par com contagem > 0: na janela seguinte em 4, na mesma janela em 2 — `BKIR_0107A`@217 = AG21 e `BKIR_0125A`@203; lição 19 do `RT/LEIA-ME.md`) — o guia ("電波ソング" na janela de しすしす) fala da janela de tela, que no script são os dois blocos. A semântica antiga
  (contagem 0 nunca aceita) está certa; a hipótese "contagem 0 aceita" (flag provisória no `rotas_estatico_08dez.py`) foi **refutada e
  retirada** (arquivo restaurado; cópia com a flag em `PF/_HISTORICO/rotas_estatico_08dez_com_flag_contagem0_refutada_11dez.py`;
  saída `RT/ROTAS_D1_ROTEIROS_CG_CONTAGEM0_REFUTADA_11DEZ.tsv` só como registro). AG21: conclusão de §5 do `RT/LEIA-ME.md` mantida.
- **Roteiros novos** (`RT/ROTAS_D1_ROTEIROS_CG_BUSCA_JANELA_SEGUINTE_11DEZ.tsv`, progresso atual, reexecução exata ok):
  `d1_28_cg_BKIR_0150E_0120A_rec11` (8 ações, 77 cenas, imagem 72) e `d1_29_cg_DSAO_0087A_0087A_rec44` (8 ações, 60 cenas, imagem 83
  e **fim novo `DSAO_0087A`** — 705 dentro da cena, @276). Planos gerados por `d1_plano_novo.sh`; rodam depois do s94, após reconferir
  os roteiros com o progresso acumulado pelas partidas d1_26/d1_27.
- **Conciliação dos finais (11/12)** — `RT/FINAIS_GUIAS_x_GRAFO.tsv` (script `scripts/rotas_finais_guias_x_grafo_11dez.py`; colunas: cena
  com 705, blocos, título JP, nº na lista de cenas do guia, menção de final nas páginas do guia, partidas normais, contagem "47"):
  - **Origem dos "47" (30 D1 + 17 D2):** é a contagem do próprio E11 de 07/12 (`E11_COBERTURA_07DEZ/LEIA-ME.md` §1), que tomou como
    final toda cena com **sufixo E**. Ela deixa de fora 10 fins reais (com 705): D1 `DSAO_0087A` (2 maus finais dentro da cena),
    `FAYA_0044A` (修羅場編), `LAKA_0000` (3 fins), `MGIM_0000`; D2 `_BKIR_0035A` (BEST Kirino), `_BKIR_0040B` (BAD 「一番の強敵、そして――」),
    `_CKUR_0024F` (BEST 「新しい居場所？」), `_DSAO_0034A` (BEST Saori), `_DSAO_0060B` (BAD 「クイズクイズクイズ！」), `_LTAM_0003A`
    (「ロリコン万歳！」). No D2, 11 das 17 cenas E só levam por 703 à cena B que tem o 705.
  - **Universo adotado (completo):** D1 = **34 cenas / 37 blocos 705**; D2 = **23 cenas / 23 blocos** + 7 `_JDAI` (8 blocos, extras
    da Conexão de dados). Os guias nomeiam 20 fins do D2 (8 BEST + 12 BAD; todos os maus finais do D2 têm o título de cena
    「きりりん＆くろにゃん劇場」, nº 255 da lista) e poucos do D1 por nome (as páginas descrevem os passos).
  - **Estado:** D1 21/34 cenas em jogo normal (+ `BKIR_0109E` no s94 em curso — o d1_27 repete `CKUR_0195E` só pela imagem 63; `DSAO_0087A` no plano d1_29); D2 15/23.
- **Lote s94 concluído (16h14):** d1_26 → **`BKIR_0109E` (fim novo, 74 cenas)** e d1_27 → `CKUR_0195E` (76 cenas), ambos **IGUAIS** ao
  roteiro; checkpoints `build/checkpoints/D1_ROTAS_08dez_d1_26_*` e `_d1_27_*`. 1 travamento (s94r1, 14h46, `AKYO_0136T`@66, ~11 min;
  linha INTERROMPIDA) — o lote repetiu o plano sozinho em s94r2. Reexecução de todas as partidas (`RT/ROTAS_D1_CG_VISTAS_11DEZ.tsv`):
  **165/168 imagens**; faltam 72, 83 e o prêmio 166. Variáveis de sistema acumuladas = `G_ATUAL` da busca, exceto sis 20 (1 → 6, gravada
  por atribuição nos fins); busca repetida com o G acumulado → roteiros d1_28/d1_29 **idênticos** (`RT/ROTAS_D1_ROTEIROS_CG_BUSCA_POS_S94_11DEZ.tsv`).
  `d1_lote.sh` v4.1 (só a contagem do `piloto_log` sem mensagem de erro; backup `PF/_HISTORICO/d1_lote_v4_11dez.sh`).
- **Lote s95 lançado (16h20):** d1_28 (imagem 72) e d1_29 (imagem 83 + fim `DSAO_0087A`); log `testes/visuais/etapaE_08dez/lote_d1_s95.log`.
  Depois: Álbum do D1 no jogo (entrada 87 / prêmio) → checkpoint → Conexão de dados no D2.
- **Lote s95 concluído (17h42), 0 travamento:** d1_28 → `BKIR_0150E` (77 cenas, imagem 72) e d1_29 → **`DSAO_0087A` (fim novo, 60 cenas,
  imagem 83)**, ambos **IGUAIS** ao roteiro; checkpoints `D1_ROTAS_08dez_d1_28_*`/`_d1_29_*`. Reexecução: **167/168** (falta só o prêmio).
  D1 em jogo normal: **23/34 cenas de fim** (+`BKIR_0109E`, `DSAO_0087A`).
- **ÁLBUM DO D1 COMPLETO NO JOGO (EXP, cartão isolado, jogo normal):**
  - s96 (`testes/visuais/etapaE_09dez/s96_d1_album/`, só leitura, cartão inalterado): ao abrir o Álbum aparece a **mensagem 3213**
    「イベントＣＧをコンプリートしたので『ＣＧコメンタリーその２』が開放されました。」 (PT: "Você completou as CGs de evento: 'Comentários
    das CGs 2' foi liberado.").
  - s97 (descoberta da sequência): depois da 3213 vem um 2º aviso ("Ao ver uma CG de evento, aperte □ para reproduzir. ※Fazendo a
    'Conexão de dados' com o Disc 2 neste estado, o 'Bônus de Integração' é liberado."); ao sair, o jogo pergunta "Salvar os dados do
    sistema?" — o s97 saiu sem responder (cartão inalterado).
  - **s98** (`s98_d1_album_salvar/`, `d1_album.sh --confirmar`): avisos confirmados com ○, grade até o fim — **entrada 87 "Completo"
    liberada e aberta** (ilustração do prêmio) —, × até o menu, "Salvar os dados do sistema?" **Sim** → "Jogo salvo.". O jogo regravou
    `NPJH50568/{SYSTEM,SAVE0,SAVE1}.DAT` e `PARAM.SFO` (o D2 `NPJH50569` não mudou). **Checkpoint `build/checkpoints/D1_ROTAS_11dez_album_completo`.**
    Nenhum save fabricado nem indicador alterado: tudo por 29 partidas normais + o próprio menu do jogo. (O byte 8 do `SYSTEM.DAT` não é
    legível no disco — arquivo cifrado; a prova funcional é a Conexão de dados no D2.)
  - Observações de texto para o Mike (nada alterado): o 2º aviso (msg 3214) diz "Disc 2" — o JP também escreve 「Ｄｉｓｃ２」, então pode ser escolha deliberada; os avisos usam "Aperte um botão." e o
    "Jogo salvo." usa "Pressione um botão" — conferir a padronização.
- `d1_album.sh` v2 (`--confirmar`; v1 em `PF/_HISTORICO/d1_album_v1_11dez.sh`).
- **CONEXÃO DE DADOS NO D2 FEITA EM JOGO NORMAL (11/12, ~18h10; D2 EXP, cartão = checkpoint `D1_ROTAS_11dez_album_completo`; sessão
  `testes/visuais/etapaE_09dez/s99_d2_conexao/`, capturas c0–c8, e0–e5):** título → "Conexão de dados" → tela 4757 ("Sobre a conexão
  de dados salvos", opções Disc 1 / Jogo anterior / Voltar) → **Disc 1** → "Dados salvos." (4740) → **4765/4767** "Transferência de
  dados salvos concluída. 'Bônus de conexão de dados' 'Comentários de CG 2' foi liberado…" → **4768** "'Cenários extras' foi
  liberado… ※Ao ver o GOOD END de cada heroína, é possível ver o conselho de vida de cada uma." O jogo regravou só o D2
  (`NPJH50569/{SYSTEM,SAVE0,SAVE1}.DAT`, `PARAM.SFO`; os slots D2 antigos continuam nos checkpoints `D2_22NOV_ap_slot*`).
  **Prova funcional de que o D1 ficou com "CG completo".** Extras ganhou o ícone **"CENÁRIOS EXTRAS"** (arte com 「人生相談室」 em
  kanji — conferir com o JP); o menu mostra as 7 heroínas; Kirino abre `_JDAI_0000A` (cartaz "Kousaka Daisuke, NA PORRADA — SALA DE
  CONSELHOS DE VIDA").
  - Observação de texto (nada alterado): D1 3213 "Comentários **das CGs** 2" × D2 4765/4767 "Comentários **de CG** 2".
  - Lógica (JP): no fim bom de cada heroína com sis[71] = 1 (conexão) aparece o 302 「おまけに『おまけシナリオ・X編』が追加されました」
    (Manami: `_EMAN_0029E`@113–119, sis[75]); `_JDAI_0003A` tem 2 variantes (sis[5] = part[85] do último fim bom da Manami: 5–278 ou 279–552).
  - Planos `RT/planos_piloto/d2_jdai_JDAI_000{0,1,2,3,4,6,7}A.json` (sem decisões; param no 705; Manami para ao sair da cena).
- **Cenários extras (`_JDAI`) no jogo — em curso (11/12, 17h55–):** todas as 7 heroínas abrem (nenhuma bloqueada, apesar do aviso 4768).
  - Passe 1 (`s99_d2_conexao/capturas_passe1/`): as 7 cenas percorridas até o 705 em jogo normal; Manami = **variante 1** (sis[5] ≠ 1;
    a variante 2, blocos 279–552, exige o fim bom da Manami com part[85] = 1 depois da conexão). Capturas por caixa: 786/878 — o
    **modo auto** do jogo (ligado no cartão: "■modo auto" na caixa) avança caixas durante a espera do piloto.
  - Passe 2 (`capturas_passe2/`, piloto v2 com consulta a cada 0,2 s): 835/878; união dos 2 passes 841/878 (37 nunca capturadas:
    linhas curtas/lentas, ex. `_JDAI_0000A`@112 "「........" ainda sendo digitada e @113 avançada junto).
  - Passe 3 (piloto v3, opção **`observar`**: sem ○, o modo auto avança e a captura é refeita a cada 1,5 s na mesma caixa, ficando a
    última antes do avanço): Kirino **113/114** (falta só @201). Travamento do PPSSPP no Kuroneko (19h08, ~10 min; cartão inalterado,
    conferido) → `d2_jdai.sh` v2 (abre a própria sessão, navega título → Extras → Cenários extras, trava de segurança: aborta se a cena
    não for 0 depois de Extras — o 1º ensaio da v2 iniciou um Novo jogo por falta de um START e foi encerrado sem gravar nada; repete a
    heroína depois de travamento, até 3 vezes). Lote s102 (heroínas 1–6) lançado às 19h15 com `lote_destacado.sh`.
  - Ferramentas: `ferramentas/ppsspp/piloto.py` opções `shot_falas` e `observar` (backups `PF/_HISTORICO/piloto_antes_shot_falas_11dez.py`,
    `piloto_shot_falas_v2_11dez.py`); `scripts/d2_jdai_cobertura_11dez.py PASTA SAIDA.tsv` (falas × capturas).
  - Travamentos: o do passe 3 ocorreu com capturas a cada 1,5 s (~19 min de sessão); o s95 do D1 (85 min, captura de espera a cada
    300 s) não travou — indício a mais (não prova) para a hipótese das capturas.
* **11/12, 20h18 — `_JDAI` CONCLUÍDOS EM JOGO NORMAL (D2 EXP, cartão pós-Conexão):** lote s102 (`scripts/rotas_sessao/d2_jdai.sh` v2,
  sessão `testes/visuais/etapaE_09dez/s102_d2_jdair1/`) percorreu Kuroneko, Saori, Manami, Ayase, Kanako e Sena até o bloco 705, 1 tentativa
  cada, **sem travamento** (586–739 s por cena); Kirino já fora percorrida no passe 3 (s99). Cartão: 12/12 arquivos idênticos a
  `s99_d2_conexao/cartao_pos_conexao.sha256` (os Cenários extras não gravam nada). Registrado em `ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv`.
  - Cobertura por captura (`s102_d2_jdair1/cobertura_passe3_final.tsv`: passe 3 = 844/878; `cobertura_uniao_passes1a3.tsv`: união dos
    3 passes = **859/878**). As 19 nunca capturadas são todas falas curtas (2–6 caracteres JP: 「くっ……！！」, 「なに……？」, 「……？」 etc.)
    que o modo auto passa em menos de ~1,5 s — limitação do método de captura, não rota não percorrida (o oráculo atravessa a cena
    inteira). Lista: 0000A@201; 0001A@62 158 169 184; 0002A@103 108 125 131 140; 0003A@122 154; 0004A@97; 0006A@79 86 117 291;
    0007A@88 96. Completar a prova visual dessas 19 exige um passe dirigido (ex.: modo auto desligado + `shot_falas`): PENDENTE, opcional.
  - Manami: só a **variante 1** (blocos 5–278, sis[5]≠1). Variante 2 (279–552) continua pendente: exige o GOOD END da Manami no D2 com
    part[85]=1 (rota do Record 「メガネ無しの麻奈実」) depois da Conexão — não fabricar.
  - **Achado textual (nada alterado; decisão do Mike):** `_JDAI_0001A`@169 JP 「誰に？」 (Daisuke, resposta a 「この戦いは知られては
    ならない」) está como PT "Ninguém quem?" (rev1) — eco truncado de "ninguém pode saber"; sentido do JP = "Por quem?"/"Quem não pode
    saber?". EN "Who might that be?".
  - Próximo: ramo C do tipo 104 (`_AKYO_0000A`, 18 falas) por Novo jogo do D2 com a Conexão feita.
* **11/12, 20h28 — RAMO C DO TIPO 104 VISTO NO JOGO (D2 EXP, Novo jogo, jogo normal):** sessão `testes/visuais/etapaE_09dez/s103_d2_ramoC/`
  (`scripts/rotas_sessao/d2_ramoC.sh` + planos `d2_ramoC_A_ate_janela215.json`/`d2_ramoC_B_observar.json`). Janela 215 → SIM → @221 →
  @223 → @271 "Caramba!? Você completou tudo!!" … @304, as 9 falas em PT com placas em PT, na caixa e no Histórico. Ramos A+B+C = 18/18
  falas vistas (ST rev1, revisão do Mike pendente). Cartão idêntico antes/depois; saída sem salvar. Antes da sessão: checkpoint do cartão
  inteiro `build/checkpoints/D1D2_11dez_album_completo_pos_conexao/` (D1 Álbum completo + D2 pós-Conexão). Registro: `P07_falas_tipo104/
  DIAGNOSTICO_P07.md` §10. Bloqueio do ramo C (07/12) ENCERRADO. Sequência do pedido de 11/12: item 2 (Conexão → ramo C → 7 `_JDAI`)
  concluído, salvo a variante 2 da Manami (pendente, exige GOOD END da Manami com 「メガネ無しの麻奈実」).
  - Próximo: item 3 (finais e cenas restantes; `ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv`), item 4 (bad ends do D2 e AG21 na entrega).
* **11/12, 20h30 — Lote s104 (D2, 8 maus finais `rota6_*`) LANÇADO, em andamento:** `DISCO=2 scripts/rotas_sessao/d1_lote.sh` (v5: o
  mesmo lote do D1 com `DISCO=2` = oráculo de cena do D2, boot do `novo_jogo.sh`, registro disco 2, checkpoints
  `build/checkpoints/D2_ROTAS_11dez_<plano>`; v4.1 em `PF/_HISTORICO/d1_lote_v4.1_11dez.sh`), log `testes/visuais/etapaE_08dez/
  lote_d2_maus_finais_s104.log`, sessões `s104_d2r<k>`. Começa por Novo jogo (não depende do slot No.05). Parar: `PARAR_LOTE` em
  `testes/visuais/etapaE_08dez/`. Restaurar o cartão de antes do lote: `build/checkpoints/D1D2_11dez_album_completo_pos_conexao/`.
  - Tabela `ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv` regenerada: D1 23/34 cenas de fim em jogo normal; D2 22/30 (inclui os 7 `_JDAI`).
* **11/12, ~20h45 — 11 fins restantes do D1: roteiros CONFERIDOS e planos prontos; lote s105 encadeado (começa sozinho quando o s104 do
  D2 terminar):** busca `scripts/rotas_testemunhas_d1_08dez.py` (kuroneko, saori, ayase, kirino) com o progresso de sistema acumulado
  atual (reexecução das partidas: `0:1 … 10:2 … 17:1, 20:10, 21–24:1`), saída `ROTAS_08DEZ/busca_fins_restantes_11dez/`. Os 11 fins têm
  roteiro com reexecução exata "conferido"; escolhido o de menor custo por fim → `ROTAS_08DEZ/ROTAS_D1_ROTEIROS_FINS_RESTANTES_11DEZ.tsv`
  (heroína da busca em `busca_fins_restantes_11dez/escolha_heroina_por_fim.tsv`). Planos (`d1_plano_novo.sh`): d1_30_CKUR_0190E (8 ações),
  d1_31_DSAO_0100E (7), d1_32_DSAO_0105E (7), d1_33_FAYA_0044A (8), d1_34_FAYA_0100E (3), d1_35…d1_40 GIFG_0009E/0013E/0015E/0018E/
  0035E/0039E (1–4 ações; Record 61 em AKYO_0025A@26 + réplicas). Lote `d1_lote.sh` (DISCO 1), log
  `testes/visuais/etapaE_08dez/lote_d1_fins_restantes_s105.log`, sessões `s105_d1r<k>`. PARAR_LOTE impede o lançamento e para o lote.
* **11/12, ~21h — Limpeza G3 (registro `ESPACO_06DEZ/EXECUCAO_11DEZ/REGISTRO.tsv`, 16 linhas G3):** binários de saídas do construir que
  eram cópias byte a byte (sha256 completo conferido antes de apagar) de outra cópia mantida: `build/saida_d2_posA6_repro07dez/*` (= 
  `saida_d2_posA6_exp07dez`), RES.DAT/first.dat de `saida_{D_escala075,E_largura520,F_078_520,G_x60_520,semnum}` (= `saida21`, que guarda
  os gráficos únicos de outubro), e `saida_d1_exp/*` (= arquivos dentro da ISO protegida `Oreimo_D1_exp_base_07dez.iso`). Mantidos
  `relatorio_construcao.json` e os `envpsp.dat` únicos; nota `REMOVIDOS_11DEZ.txt` em cada pasta. **1,32 GiB.** Protegidas conferidas
  depois (md5): entrega D1 53eab298, EXP D1 1ea0b2ba, EXP D2 0f8c3adc, ORN149 0bd94f1d, AG20 19c23a39. Livre ≈ 24 GiB.
  - Avaliado e NÃO apagado: `_b.png` idênticos ao `_a.png` em `testes/visuais` (4.658 arquivos, 0,38 GiB: ganho pequeno e quebra
    referências de captura); o restante de `testes/visuais` (11,4 GiB, 103 mil arquivos) é conteúdo PNG único — exige julgamento por sessão.
  - Inventário `ESPACO_06DEZ/EXECUCAO_11DEZ/INVENTARIO_VISUAIS_11DEZ.tsv` (554 sessões, 11,44 GiB; referências em docs/código): só
    1,69 GiB sem citação textual, e a maior parte são sessões de partidas normais (s80–s87, evidência de fins; o PARTIDAS as cita como
    "s81/BKIR" etc.). As sessões grandes de outubro (v31–v50, ~276 MB cada) são citadas. Conclusão: nenhuma exclusão segura por critério
    automático em `testes/visuais`; preservado.
- **s104 (D2, 8 maus finais, 20h31–22h36) CONCLUÍDO:** 8/8 finais alcançados em jogo normal na EXP D2 (CKUR_0025B, EMAN_0030B,
  FAYA_0004B, FAYA_0008B, FAYA_0020B, FAYA_0031B, GSEN_0027B, KIFK_0038B). As 8 partidas são IGUAIS ao roteiro: `cenas_percorridas` =
  `_AKYO_0000A` + `cenas_esperadas` do plano, e o fim confere. Houve 3 timeouts do piloto (CKUR_0025B, FAYA_0004B, GSEN_0027B), todos
  resolvidos na 2ª tentativa depois de reabrir o emulador; não houve travamento do jogo. Checkpoints em
  `build/checkpoints/D2_ROTAS_11dez_rota6_*` (8). `FINAIS_GUIAS_x_GRAFO.tsv` regenerado: **D2 30/30 cenas com 705 em partida normal**;
  D1 continua 23/34. Às 22h37 a cadeia lançou o s105 (D1, 11 fins restantes; log `testes/visuais/etapaE_08dez/lote_d1_fins_restantes_s105.log`).
- **s105 (D1, 22h37 de 11/12 – 01h31 de 12/12) PARADO pelo limite de tentativas:** d1_30 → `CKUR_0190E` (77 cenas) e d1_31 →
  `DSAO_0100E` (61 cenas) OK e IGUAIS ao roteiro, com checkpoints `D1_ROTAS_08dez_d1_30_*` e `_d1_31_*`. O d1_32 (`DSAO_0105E`) teve 4 timeouts do piloto
  seguidos, e o emulador parou em pontos diferentes: r1 `AKYO_0170A`@1 (1197 s), r2 e r3 `AKYO_0080A`@1 (619/622 s), r4 `DSAO_0023A`@1
  (1508 s). As capturas mostram tela preta de transição. O d1_30 e o d1_31 passaram por `AKYO_0080A` sem problema. Conclusão: são os
  travamentos aleatórios já conhecidos (lição 17), não um defeito da rota. Os d1_33…d1_40 não foram tentados.
- **s106 (D1) lançado às 01h32 de 12/12:** d1_32…d1_40 (9 planos), mesma ISO EXP D1; log
  `testes/visuais/etapaE_08dez/lote_d1_fins_restantes_s106.log`.
- **12/12, 02h11 — s106: `DSAO_0105E` OK** (s106r2, 44 cenas, IGUAL ao roteiro; checkpoint `D1_ROTAS_08dez_d1_32_DSAO_0105E`). Antes disso,
  5 travamentos seguidos (s105 r1–r4, s106 r1). **D1 = 26/34.** O lote parou em segurança (`PARAR_LOTE`) antes do d1_33.
- **12/12 — PEDIDO NOVO DO MIKE** "otimização da validação das rotas" (`AG/PROMPT_MIKE_12DEZ_OTIMIZACAO_ROTAS_SAVESTATES.md`; o texto
  chegou interrompido na §5). Método e decisões: `RT/OTIMIZACAO_ARVORE_SAVES_12DEZ.md`.
  - Save states do PPSSPP: inviáveis no modo sem janela (sem comando na API).
  - Adotado: save do próprio jogo para a árvore e para a recuperação de travamentos.
  - `d1_lote.sh` v6, `piloto.py` com save periódico, comandos `salvar`/`carregar` e `rotas_arvore_12dez.py`. Backups:
    `PF/_HISTORICO/*_12dez*`.
  - Planos `arv_*` das árvores FAYA (3 passos) e GIFG (11 passos).
  - **Lote s107 (validação na árvore FAYA, com teste controlado de retomada) lançado às 02h12**; log
    `testes/visuais/etapaE_08dez/lote_d1_arvore_FAYA_s107.log`. A árvore GIFG só roda depois de validado o s107.
- **12/12, 03h36 — árvore FAYA VALIDADA e concluída** (s107c): `FAYA_0044A` e `FAYA_0100E` em jogo normal, IGUAIS ao roteiro, com
  checkpoints `D1_ROTAS_08dez_arv_d1_33_FAYA_0044A` e `_arv_d1_34_FAYA_0100E`. **D1 = 28/34.**
  - Corrigidos dois defeitos do save do jogo: o aviso 「Dados salvos」 pede ○; e o START não abre o menu com o texto surgindo.
  - Agora o menu é conferido pela imagem.
  - A retomada automática foi provada com um encerramento controlado do emulador isolado. Cartão do D2 inalterado.
  - Detalhes: `RT/OTIMIZACAO_ARVORE_SAVES_12DEZ.md` §6.
  - **s108 (árvore GIFG, 11 passos, 6 fins) lançado às 03h37**; log `testes/visuais/etapaE_08dez/lote_d1_arvore_GIFG_s108.log`.
- **12/12, 04h39 — árvore GIFG concluída** (s108): os 6 fins `GIFG_0009E/0013E/0015E/0018E/0035E/0039E` em jogo normal, todos IGUAIS ao roteiro.
  - 5 saves de ramificação válidos e 10 carregamentos com a posição exata.
  - 3 travamentos e 3 saves recusados por precaução (imagem da volta acima do limiar; falso alarme); todos recuperados pelo save anterior.
  - Cartão do D2 inalterado.
  - Contador de fins corrigido (a linha do s106 era descartada por citar "interrompidas"). **D1 34/34, D2 30/30.**
  - Detalhes: `RT/OTIMIZACAO_ARVORE_SAVES_12DEZ.md` §7.
  - Próximo: AG21 na ENTREGA, depois os opcionais (19 falas curtas `_JDAI`, Manami variante 2) e a limpeza.
- **12/12, ≈ 04h50 — s109 lançado (EM ANDAMENTO):** AG21 na ENTREGA do D1 (`entrega/Oreimo_Disco1_PTBR.iso`, só leitura; md5 53eab298…
  conferido antes), plano `RT/planos_piloto/d1_AG21_ENTREGA_BKIR_0107A_rec28.json`; log
  `testes/visuais/etapaE_08dez/lote_d1_AG21_entrega_s109.log`. Depois: conferir o md5 da entrega e restaurar o cartão do D1 do checkpoint
  `D1_ROTAS_08dez_arv_d1_39_GIFG_0035E`.
- **12/12, 05h25 — s109 parado (4 travamentos aleatórios do emulador isolado):**
  - r1 travou em BKIR_0000A@79, aos 19 min; r2 e r4 na entrada de AKYO_0035A@1; r3 no vídeo inicial.
  - O r1 passou pelo mesmo AKYO_0035A@1 sem travar: é o travamento aleatório no início de cena já conhecido, não defeito da entrega.
  - Cartão inalterado (sha256 = checkpoint `arv_d1_39`).
  - **s110 lançado (EM ANDAMENTO)** com o plano `arv_d1_AG21_ENTREGA_BKIR_0107A_rec28.json`: mesma rota, ações e parada, mais o save
    periódico do jogo (600 s, espaço 5). Log `testes/visuais/etapaE_08dez/lote_d1_AG21_entrega_s110.log`.
- **12/12, 06h01 — AG21 REPRODUZIDO NA ENTREGA** (s110, sem travamento, 3 saves periódicos válidos).
  - O.R.E. 28 em `BKIR_0107A`@217 → `BKIR_0109E` em < 1 s, sem o ramo de 31 falas, como previsto. As 73 cenas anteriores são iguais
    ao roteiro.
  - Entrega intacta (md5 53eab298… antes = depois). Cartão do D1 restaurado do `arv_d1_39` (sha256 12/12); D2 inalterado.
  - Detalhes: `AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md` §4. A correção continua dependendo da decisão do Mike sobre reconstruir o D1.
  - **Pedido de rotas de 08/12: itens 3 e 4 concluídos** (D1 34/34, D2 30/30, bad ends do D2, AG21 na EXP e na entrega).
  - Restam os opcionais (19 falas curtas `_JDAI`, Manami variante 2) e a limpeza.
- **12/12 (manhã/tarde) — COMPLEMENTO §5–§14 + reta final** (`AG/PROMPT_MIKE_12DEZ_COMPLEMENTO_S5_S14_RETA_FINAL.md`, salvo na íntegra):
  - **Cobertura por fala** (`RT/COBERTURA_FALAS_12DEZ/LEIA-ME.md`): as partidas normais exibiram 86,3 % das falas do D1 e 83,9 % das
    do D2 (validação pelo traço: 37.816 posições, 0 fora).
  - Plano de cobertura: 11 partidas no D1 (`RT/planos_piloto/cob_d1_01…11_*.json`) e 13 no D2 (roteiros em
    `RT/COBERTURA_FALAS_12DEZ/roteiros/`; os planos do D2 saem depois do s112).
  - **s112 EM ANDAMENTO:** GOOD END da Manami no D2, variante sem óculos (Record 32 no `_EMAN_0004A`@191). Cobre ≈ 1.100 falas
    inéditas e grava sis[5] = 1, o que abre a variante 2 do `_JDAI_0003A`.
    - Log: `testes/visuais/etapaE_08dez/lote_d2_manami_sem_oculos_s112.log`.
    - O s111 foi interrompido de propósito, sem efeito no cartão (incidentes 1 e 2 em `RT/OTIMIZACAO_ARVORE_SAVES_12DEZ.md` §8).
  - `d1_lote.sh` **v7** instalado: rota bloqueada não para o lote.
  - `d2_jdai.sh` **v3**: `SUF=_falas` = passe dirigido fala a fala, com os planos `d2_jdai_JDAI_000?A_falas.json`.
  - Pacote de conferência editorial: `AG/CONFERENCIA_MIKE_12DEZ_EDITORIAL/LEIA-ME.md` (5 itens + 6º achado: "Bônus de Integração" no D1 3214).
  - **Sequência depois do s112:**
    1. repetir a cobertura (`rotas_cobertura_blocos_12dez.py`) e replanejar o D2 (`rotas_cobertura_max_12dez.py 2`);
    2. `SUF=_falas d2_jdai.sh` nas 7 heroínas (Manami = variante 2);
    3. a variante 1 do `_JDAI_0003A` (falas @122/154) quando sis[5] voltar a 0 (uma partida de cobertura do D2 que termine no
       GOOD END da Manami com óculos), sem restaurar cartão;
    4. lote D1 de cobertura (`cob_d1_*`, v7, save periódico);
    5. lote D2 de cobertura (planos com `--cena-addr 0x08B0B1E4`).
- **12/12 (tarde), durante o s112:**
  - **Inventário de fechamento (item E)** escrito no topo do `PF/INDICE_PENDENCIAS_01DEZ.md`, em 8 partes: concluído, defeitos, correções
    experimentais, verificações, decisões do Mike, build final, regressões e o que falta em cada disco. Não há documento novo.
  - **Travamentos (§7):** `RT/TRAVAMENTOS_12DEZ/LEIA-ME.md`. São aleatórios: ≈ 1 por hora de jogo no D1, em 34 posições diferentes,
    nenhuma reprodutível. O save periódico limita a perda, então não houve investigação de configuração.
  - **Limpeza (§10):** nada novo a apagar com segurança (`RT/OTIMIZACAO_ARVORE_SAVES_12DEZ.md` §9).
- **12/12, 13h23 — s112 CONCLUÍDO:** GOOD END da Manami, variante sem óculos, em jogo normal na EXP do D2.
  - Partida IGUAL ao roteiro: 29 cenas; as 8 ações foram feitas, inclusive o Record 32 no `_EMAN_0004A`@191 → @224 = variante
    part[85]=1. A tentativa 1 travou (aleatório) e a 2 concluiu em 17 min.
  - Checkpoint `build/checkpoints/D2_ROTAS_11dez_rota7_EMAN_0029E_sem_oculos`. O cartão do D1 está igual ao `arv_d1_39` (8/8); o do D2
    avançou legitimamente.
  - **Cobertura do D2: 15.670 → 16.784 falas (89,8 %)**, +1.114. As cenas `_EMAN` passam a ter só 488 falas não exibidas. Traço: 38.015
    posições, 0 fora.
  - Replanejamento do D2: 12 partidas cobririam 1.585 das 1.655 alcançáveis (estimativa do mapa). Roteiros novos em
    `RT/COBERTURA_FALAS_12DEZ/roteiros/cob_d2_01…12`; os 13 anteriores ao s112 foram substituídos (reprodutíveis, nunca usados). Planos
    `RT/planos_piloto/cob_d2_01…12_*.json` (`d2_plano_novo.sh`; 01/10, 03 e 07 com `shot_blocos` do AG22).
  - **s113 lançado:** passe dirigido dos 7 `_JDAI` (`SUF=_falas`; Manami = variante 2), log
    `testes/visuais/etapaE_09dez/lote_d2_jdai_falas_s113.log`.
  - Depois: lote do D2 (cob_d2) → Manami variante 1 (`d2_jdai.sh … 3 3`, depois da partida 5 com óculos) → lote do D1 (cob_d1).
- **12/12, 13h49 — s113 (passe `_falas` dos 7 `_JDAI`) concluído, 7/7 sem travamento; Manami na variante 2 (blocos 279–552).**
  - Sozinho, o passe capturou 808 das 878 caixas da lista. As falas curtas continuaram faltando.
  - Causa vista na captura: os `_JDAI` rodam com o **modo auto forçado pela cena** ("■modo auto" na caixa). Nas cenas comuns o
    indicador não aparece (ex.: `s112_d2r2` `_EMAN_0013A`). O bloco 1500 só existe nas cenas T (Conversa a Dois) e nos `_JDAI`. As
    falas curtas avançam em ≈ 1 s, antes do ○ + espera do piloto. A nota de 11/12 ("modo auto ligado no cartão") estava errada.
  - **Denominador corrigido: 998 caixas** = 878 (6 heroínas + Manami variante 1) + 120 (Manami variante 2). A união das 5 pastas de
    captura dá **976/998**. Faltam 22: 18 das 19 curtas (`_JDAI_0006A`@117 foi capturada pelo s113) e 4 da variante 2 (@340 396 404 428).
  - Próximo: passe `_rapido` (planos `d2_jdai_JDAI_000?A_rapido.json` = observar de 11/12 com só `obs_shot_seg` 1,5 → 0,3). Ele tem de
    rodar ANTES do cob_d2_05 (Manami com óculos grava sis[5]=0). Por isso foi criado o `PARAR_LOTE` às 13h57: a cadeia para depois do
    cob_d2_01, sem interromper a partida. Depois disso, a cadeia volta com cob_d2_02…12 → Manami `_rapido` (variante 1, @122/154) → D1.
- **12/12, 14h56 — s114 (cob_d2_01) NÃO concluído; a cadeia parou pelo PARAR_LOTE.**
  - A janela de Record do prólogo `_AKYO_0000A`@157 aceita só até @159. O piloto, saindo da rajada de modo pular do início, só a viu em
    @165, e o Record caiu na janela seguinte. O prólogo ficou no laço 173→190 até o prazo (65 min, `s114_d2cobr1/piloto_log.tsv`).
  - Histórico: a @157 foi vista a tempo 2 de 3 vezes; as janelas 215 e 399 (igualmente estreitas) deram certo 34 e 33 vezes, sem folga.
  - Cartão do D2 inalterado (12/12 = checkpoint do s112). Não é defeito do jogo nem da tradução.
  - **Correção (uma variável):** `piloto.py` aceita `margem` por ação (backup `PF/_HISTORICO/piloto_antes_margem_por_acao_12dez.py`).
    `d2_plano_novo.sh` v2 põe margem 40 em toda janela que aceita por ≤ 3 blocos (backup `d2_plano_novo_v1_12dez.sh`). Os 12 planos
    cob_d2 foram regenerados. Os planos do D1 continuam como estavam (método validado em 34 fins).
  - `cadeia_cobertura_12dez.sh` foi parametrizado (prefixos, planos do D2, `SUF`). Relançamento depois do s115.
- **s115 lançado (14h58):** passe `_rapido` dos 7 `_JDAI` (log `testes/visuais/etapaE_09dez/lote_d2_jdai_rapido_s115.log`).
- **12/12, 15h43 — s115 (passe `_rapido`, captura a cada 0,3 s) parcial:** 0000A, 0001A e 0002A completas. **União: 987/998.**
  - Conferidas na imagem: `_JDAI_0001A`@169 "Ninguém quem?" e @158 "Por quê......?" (Daisuke).
  - 3 travamentos (o s113, com captura a cada caixa, não teve nenhum).
  - **Defeito do `d2_jdai.sh`:** `encerrar`/`abrir` usavam `for i` sem `local` e sobrescreviam o índice da heroína. Depois de um
    travamento, a repetição abria a heroína seguinte; o lote rodou 0002A no lugar de 0001A/0003A e deu 0004A/0006A/0007A como
    "bloqueadas". Corrigido na v4 (backup `PF/_HISTORICO/d2_jdai_v3_12dez.sh`). O `d1_lote.sh` não usa `$i` no laço principal (sem
    efeito). Cartão do D2 inalterado (12/12).
  - **s117 lançado (15h46):** `_rapido` nas heroínas 3–6. Faltam 0003A v2 @396 404 428, 0004A@97, 0006A@79 86 291, 0007A@88 96, mais a
    variante 1 @122 154 (etapa 2 da cadeia).
- **12/12, 16h29 — s117 (`_rapido`, heroínas 3–6) 4/4 OK, sem travamento. União: 995/998.**
  - Folha de conferência: `RT/COBERTURA_FALAS_12DEZ/JDAI_falas_curtas_capturas_12dez.png`. As 20 falas antes faltantes (19 curtas +
    variante 2) batem uma a uma com o PT da cena.
  - Faltam a variante 1 @122/154 (etapa 2 da cadeia) e a `_JDAI_0006A`@291 "O que foi?".
- **s118 (0006A, 0,15 s) não pegou a @291.** Causa achada no registro (`avancar_interrompido`): a regra de 12/12 que trata o `parar`
  como ação (○ caixa a caixa nos últimos 12 blocos, feita para as árvores em modo pular) também valia sem modo pular. Nesse caso
  passava as caixas finais sem capturar. Foi o que tirou do s113–s118 os finais de cena (0000A 266–270, 0001A 254–257, 0006A 290–293…);
  as caixas finais só tinham sido capturadas nos passes de 11/12.
  - **Correção:** a regra vale só com `pular` (backup `PF/_HISTORICO/piloto_antes_parar_so_pular_12dez.py`). Os planos de árvore e
    de cobertura (modo pular) não mudam. **s119** (0006A, `_rapido2`) lançado às 16h45.
- **12/12, 16h53 — s119 (0006A) OK:** com a correção, as caixas 290–293 foram capturadas. A @291 "O que foi?" (Daisuke) está no
  buffer `_b` da captura (o `_a` pegou o quadro de transição: mais um motivo para manter os `_b`). **União dos `_JDAI`: 996/998**;
  faltam só a variante 1 @122/154.
- **16h55 — cadeia relançada** (`scripts/rotas_sessao/cadeia_cobertura_12dez.sh s120_d2cob s121_jdai_manami_v1 s122_d1cob`), log
  `testes/visuais/etapaE_08dez/cadeia_cobertura_s120_s122.log`. Etapas: 12 partidas cob_d2 (planos v2, margem 40 nas janelas
  estreitas) → `_JDAI_0003A` `_rapido` (variante 1, depois do cob_d2_05) → 11 partidas cob_d1 (save periódico). Livre: 19 GiB.
- **13/12, 02h54 — cadeia concluída (código 0).**
  - **Etapa 1 (s120, D2):** 11/12 partidas registradas e com checkpoint `build/checkpoints/D2_ROTAS_11dez_cob_d2_02…12_*`.
    3 travamentos do emulador, recuperados no próprio lote.
  - **cob_d2_01 BLOQUEADA** depois de 4 tentativas (`s120_d2cob_estado/bloqueadas.tsv`). Não foi travamento:
    - a margem 40 resolveu a janela @157 (vista em @159 nas 4 tentativas);
    - o roteiro usa a MESMA janela `_AKYO_0000A`@166 duas vezes (Record 1 → 188; o laço volta; Record 0 → 185);
    - o piloto marcava as ações feitas por (cena, bloco), deu a 2ª como feita, e o laço 173→190 durou até o prazo;
    - o incidente s114 de 12/12 tinha a mesma causa.
    Correção: `ferramentas/ppsspp/piloto.py` passa a marcar cada ação pela identidade
    (backup `PF/_HISTORICO/piloto_antes_feitas_por_acao_13dez.py`; só esse plano tem ação repetida). A seleção foi simulada e
    segue 157 → 166 (R1) → 166 na volta (R0) → 215. **Repetir a cob_d2_01**: sozinha, rota independente.
  - **Etapa 2 (s121, `_JDAI_0003A` variante 1):** OK. @122 "......Hum." (`_a`) e @154 "Mole?" (`_b`) conferidas contra o PT
    (`testes/visuais/etapaE_09dez/s121_jdai_manami_v1r1/capturas/`). **União dos `_JDAI`: 998/998.**
  - **Etapa 3 (s122, D1):** 11/11 registradas, com 5 travamentos recuperados; um deles recuperado do save periódico
    (cob_d1_08, `AKYO_0137A`@92).
- **13/12 — DESCOBERTA (D1): os Records da janela são os obtidos NA PARTIDA.** O Novo jogo começa sem nenhum.
  - Na s122, 8 das 11 partidas caíram em `LAKA_0000` no fim do `AKYO_0200A`. Todas as ações anteriores foram feitas.
  - O planejador de cobertura (12/12) herdava do cartão os 64 Records.
  - A reexecução exata sem Records herdados dá **11/11 fins iguais ao jogo**. Com os Records herdados dá 3/11.
  - As decisões impossíveis previstas são exatamente as janelas que falharam no jogo: `AKYO_0145A`@198/@401 (sem janela, ou o
    Record não serve) e `AKYO_0183A`@47 (destino 112 em vez de 53 em todas).
  - O método dos 34 fins (`rotas_testemunhas_d1_08dez.py`) já começava sem Records.
  Correções:
  1. `rotas_cobertura_blocos_12dez.py`: no D1 a repetição só aplica um Record obtido na partida (backup
     `PF/_HISTORICO/rotas_cobertura_blocos_antes_records_partida_13dez.py`). Antes, as falas do ramo do Record eram contadas a
     mais: o rastro tinha 73 posições "fora", agora 0. As 3 partidas da Saori deixaram de ser inconsistentes. Só as partidas da
     s122 mudaram.
  2. `rotas_cobertura_max_12dez.py`: o D1 começa sem Records e é planejado POR HEROÍNA, com grafo exato projetado (como os 34
     fins). Cada partida é reexecutada de forma exata e só o ganho da reexecução conta (backup
     `PF/_HISTORICO/rotas_cobertura_max_antes_heroina_13dez.py`). O modo por intervalos fica com `--intervalo`.
  - Enumeração exata completa do D1, sem projeção, medida: 5.687.595 estados, 654 s, os 34 fins. O grafo do planejador
    (arestas + falas por estado) não cabe nos 14 GB, por isso a projeção por heroína.
- **Cobertura depois da s120–s122 e da correção:**
  - partidas repetidas: 98; OK: 96; inconsistentes: 2 (as antigas);
  - rastro: 41.988 posições conferidas, 0 fora;
  - **D1: 16.661/18.475 falas exibidas em jogo normal.** Faltam 1.814, em 185 trechos de 93 cenas; o mapa por intervalos
    considera 1.697 delas alcançáveis (limite superior);
  - **D2: 18.252/18.681.** Faltam 429: 240 são do `_JDAI_0003A` (cobertas pelas capturas, 998/998) e 189 de jogo normal (187
    alcançáveis no mapa exato; a cob_d2_01 cobre ≈ 110 delas: laço do prólogo, `_GSEN_0024A`, `_GSEN_0025A`).
- **13/12, 03h — AG22 em jogo normal:** as 7 caixas acima de 330 foram vistas.
  - 5 cortadas: `_GSEN_0025A`@20, `_JDAI_0003A`@254/@528, `_GSEN_0016A`@58 e `_FAYA_0030A`@130 (nas duas últimas, as descendentes);
  - 2 rentes e legíveis;
  - registro em `AG22_altura_escala_07dez/LEIA-ME.md` §6 (2 folhas PNG sem perdas); decisão do Mike.
- **03h26 — s123 (cob_d2_01 com o piloto corrigido): 2º defeito.**
  - Logo depois do □ da 1ª escolha em @166, o oráculo ainda estava em 173, dentro da janela; o salto vem um instante depois.
  - A 2ª escolha foi gasta na mesma passagem, e o laço voltou (`ciclo_parado` 173/174 a partir de 151 s). A partida não progredia:
    `PARAR_LOTE` + encerramento do PPSSPPSDL dessa sessão; o lote parou sozinho.
  - Cartão inteiro = checkpoint `D1_ROTAS_08dez_cob_d1_11_DSAO_0102E` (12/12 arquivos), sem gravação.
  - Correção em `piloto.py` (backup `PF/_HISTORICO/piloto_antes_bloqueio_janela_13dez.py`): depois de uma ação, outra ação na
    MESMA janela só fica disponível quando o oráculo sai dela (> janela_ate). Simulado: 166 R1 → (173 bloqueado) → 190 → volta →
    166 R0 → 215.
- **D1, planejamento por heroína (`rotas_cobertura_max_12dez.py`):** inviável, passou de 1,5 milhão de estados já na Kirino. O código
  fica, sem uso.
- **Novo método: `scripts/rotas_cobertura_d1_rotas_13dez.py`, por ENTRADA de rota** (111 s, só leitura).
  - Prefixos dos roteiros existentes, 80 distintos, reexecutados sem Records → 19 estados de entrada.
  - Enumeração exata de cada rota a partir deles: BKIR 67.739, CKUR 183.127, DSAO 53.363, EMAN 4.004, FAYA 1.039, GIFG 91 estados.
  - Guloso com reexecução exata de cada partida inteira: **10 partidas, todas confirmadas, cobrem 1.530 das 1.814 falas pendentes**
    (sobram 284; `ROTAS_D1_COBERTURA_ROTAS.tsv` e `_RESTO.tsv` em `COBERTURA_FALAS_12DEZ/`).
  - Planos `RT/planos_piloto/cob2_d1_01…10_*.json` (save periódico de 600 s, `max_seg` 7200); roteiros
    `COBERTURA_FALAS_12DEZ/roteiros/cob2_d1_*.tsv`. Os `cob_d1_*` da s122 ficam como registro do que foi jogado.
- **03h41 — cadeia relançada:** `cadeia_s124_s125.log` (s124 = cob_d2_01; s125 = 10 cob2_d1).
- **03h43 — s124: laço do prólogo resolvido no jogo.** Sequência:
  - @157 R1 → 165 OK;
  - @166 R1 → 190 OK (a 2ª escolha ficou bloqueada enquanto o oráculo estava em 173/174);
  - volta a 173 → @166 R0 → 186 (esperado 185) OK.
  A cob_d2_01 segue normalmente.
- **13/12, 16h20 — pedido "verificação objetiva do progresso"** (texto integral em
  `AG/PROMPT_MIKE_13DEZ_VERIFICACAO_PROGRESSO_LOTE.md`):
  - **Cadeia s124–s125:** terminou às 11h04, com 11/11 partidas registradas no fim planejado, 7 travamentos do emulador (3 recuperados
    do save periódico) e 0 rota bloqueada.
  - Das 11h04 às 16h20 o sistema ficou parado por um defeito meu no vigia: `pgrep -f` casava com o próprio vigia. Daqui em diante, o
    vigia espera só a marca de fim no log.
  - Números e tempos: `ROTAS_08DEZ/OTIMIZACAO_ARVORE_SAVES_12DEZ.md` §10.
  - Repetição da cobertura corrigida: janela repetida, hipóteses do traço e pares de sementes; detalhes em
    `COBERTURA_FALAS_12DEZ/LEIA-ME.md`, última seção.
  - **Cobertura: D1 18.195/18.475** (163 alcançáveis fora); **D2 18.339/18.681** (100 alcançáveis fora + 240 `_JDAI` vistos por
    captura + 2).
- **13/12, 16h43 — s126 lançada** (10 cob2_d2; log `testes/visuais/etapaE_08dez/lote_s126_d2cob2.log`).
  - A **s127** (20 cob3_d1; log `lote_s127_d1cob3.log`) entra sozinha depois da s126, pelo
    `scripts/rotas_sessao/encadear_s127_d1cob3_13dez.sh` (log `encadear_s127.log`).
  - Antes de lançar, o cartão foi conferido: igual ao checkpoint `D1_ROTAS_08dez_cob2_d1_10_CKUR_0200E` (12/12) e, na parte do D2, ao
    `D2_ROTAS_11dez_cob_d2_01__GSEN_0027B` (6/6).
  - Ao terminar:
    1. `python3 AG/scripts/rotas_cobertura_blocos_12dez.py AG/ROTAS_08DEZ/COBERTURA_FALAS_12DEZ`;
    2. a matriz v5;
    3. atualizar os documentos.
- **13/12, 17h20 — pedido "reta final, trabalho simultâneo e limite de horário"** (texto integral:
  `AG/PROMPT_MIKE_13DEZ_RETA_FINAL_LIMITE_HORARIO.md`; regras permanentes no CLAUDE.md, seção "Limite diário de horário").
  - **Guarda de horário e vigia.** `AG/scripts/rotas_sessao/guarda_lotes.py` (pid em `testes/visuais/etapaE_08dez/GUARDA.pid`) e
    `lote_destacado.sh` v2. Backup da v1: `PF/_HISTORICO/lote_destacado_v1_13dez.sh`.
    - Validados 8/8 cenários com lotes simulados (`testes/teste_guarda_lotes.sh`; resultado em
      `testes/teste_guarda_lotes_resultado.txt`).
    - A s126 foi registrada à mão pelo SID (134436). O encadeador antigo foi encerrado; a s127 está em `FILA_LOTES.tsv`, com as 20
      partidas ordenadas por ganho por cena.
    - Eventos: `EVENTOS_LOTES.log`; estado: `ESTADO_LOTES.txt`.
    - **Se a sessão do Claude cair:** às 00h45 o guarda cria PARAR_LOTE. Às 01h00–01h05 encerra a partida que estiver rodando, com o
      cartão quieto, copia o cartão para `build/checkpoints/ENCERRAMENTO_*` e escreve
      `testes/visuais/etapaE_08dez/ENCERRAMENTO_<data>.md`.
    - **Retomar só com autorização do Mike:** ler o ENCERRAMENTO, apagar o PARAR_LOTE e relançar o que faltou.
  - **Decisões do Mike:** índice único `AG/DECISOES_MIKE_13DEZ/LEIA-ME.md`.
  - **Classificação das lacunas e critério de encerramento:** `COBERTURA_FALAS_12DEZ/CLASSIFICACAO_LACUNAS_13DEZ.md`.
    - Ramo 268 do prólogo do D2 visto no jogo (s126, cob2_d2_03, `shot_alvo` @271–302).
    - As cob3_d1_02 e cob3_d1_01 levam capturas passivas das janelas com Record 0xFFFFFFFF (117 falas do D1).
  - **Limpeza (G13dez):** 939 MiB, registrados em `ESPACO_06DEZ/EXECUCAO_11DEZ/REGISTRO.tsv` com a lista
    `G13dez_capturas_b_identicas.tsv`.
    - 3 vídeos do PPSSPP documentados como sem uso (587 MiB).
    - 5.237 capturas `_b` byte a byte iguais à `_a` e não citadas (352 MiB).
  - **Próximo depois dos lotes, sem lote rodando:**
    1. repetir a cobertura;
    2. olhar as capturas das janelas 0xFFFFFFFF;
    3. aplicar o patch `AG/scripts/rotas_sessao/patches_pendentes/piloto_pular_passagens_14dez.diff`, com backup, e rodar a partida curta
       `planos_piloto/d2_curta_prologo166_BKIR0018A_14dez.json`: 9 falas do D2, as 4 do prólogo @174–183 e as 5 do ramo 160 do
       `_BKIR_0018A` (CLASSIFICACAO §5). Sem cartões anteriores: os ramos A/B já foram vistos;
    4. matriz v5;
    5. limpeza: reproduzir byte a byte as ISOs superadas F10/F11/F13 e a candidata final antiga do D1, nas raízes isoladas, e apagar
       pelo §8 (≈ 5,6 GiB). Fazer só sem lote rodando, porque a reconstrução disputa CPU com o PPSSPP.
- **13/12, 17h45–17h50 (com a s126 rodando, sem tocar em arquivos do lote):**
  - **AG22, variantes de formato calculadas** (`AG22_altura_escala_07dez/LEIA-ME.md` §7, `variantes_13dez/`).
    - A forma 1 (¶, escala do JP mantida) deixa as 5 caixas ≤ 300.
    - A forma 2 (＿ como no JP) não resolve.
    - O T-5 do índice de decisões foi corrigido. Nada aplicado.
  - **`_EMAN_0025A`@46/@355: código morto provado no OBJ.** part[85] só vale 0 ou 1, e a @355 exigiria 1 e 0 ao mesmo tempo.
  - **As 18 falas do prólogo condicionadas a save** (= as 18 do tipo 104) já tinham sido vistas no jogo: A s42, B s18/s32, C s103.
    - Saem pelo critério 2, sem partida nova.
    - D2: 82 alcançáveis pendentes antes da repetição pós-s126.
  - Nenhuma correção autorizada esperando aplicação: os itens do índice dependem do Mike.
- **13/12, 18h34–19h20:**
  - **s126 concluída** (16:42:55–18:33:30), 10/10 partidas registradas, todas OK na repetição.
    - 2 travamentos do emulador, ambos na partida 09: `_KIFK_0023A`@85 e `_KIFK_0002A`@1. A 3ª tentativa passou.
    - Perda ≈ 14,5 min de 1 h 51 min.
  - O guarda lançou a **s127** sozinho às 18:33:57 (SID 152522).
  - **Repetição corrigida** (5c consultas 1900 combinadas; curto-circuito do E): D2 18.339 → **18.418**, D1 18.195 → 18.210 (2 partidas
    da s127).
  - **D2: 12 pendentes reais**: 9 numa partida curta preparada, mais 1 + 2 registradas abaixo do limite de 3 falas por partida.
    Ver CLASSIFICACAO §5.
- **13/12, 19h25–19h45: Fuga de emergência.**
  - As 26 janelas 0xFFFFFFFF do D1 são a Fuga de emergência, oferecida depois de uma Conversa a Dois falhada.
  - As 117 falas são alcançáveis: 5 partidas = 117/117 pela reexecução exata. Ver CLASSIFICACAO §6.
  - **Ordem dos lotes alterada:**
    1. o guarda foi parado à mão às 19h36;
    2. PARAR_LOTE criado; a s127 para depois da cob3_d1_01, que acaba em ≈ 20h14;
    3. `scripts/rotas_sessao/trocar_s127_por_s128_13dez.sh`, em segundo plano, tira o PARAR_LOTE e lança a **s128** (Fuga, 5 partidas,
       log `testes/visuais/etapaE_08dez/lote_s128_d1fuga.log`); o `lote_destacado.sh` religa o guarda;
    4. a fila (`FILA_LOTES.tsv`) tem a **s127b**, as 15 partidas restantes da s127.
  - **Se a sessão do Claude cair antes do lançamento da s128:** a s127 para pelo PARAR_LOTE e nada mais roda, o que é seguro. Para
    retomar, com autorização do Mike, rodar o script de troca.
- **13/12, 19h47:** a s128 foi lançada (SID 158563).
  - **Defeito no `lote_destacado.sh` v2:** um GUARDA.pid velho (guarda morto por kill) era lido como "guarda ativo", porque sem
    `/proc/PID` o awk não lia linha nenhuma e saía com 0. A s128 ficou ≈ 25 s sem guarda.
  - O guarda foi religado à mão às 19h47m34s (pid 158695). A v2.1 corrige (backup `PF/_HISTORICO/lote_destacado_v2_antes_pid_velho_13dez.sh`).
  - `testes/teste_guarda_lotes.sh` ganhou o cenário I: **9/9 OK**.
- **13/12, 23h01: s128 concluída** (19:47:40–23:01:25): **5/5 partidas registradas**, cada uma no fim previsto (DSAO_0087A, EMAN_0070E,
  CKUR_0200E, BKIR_0150E, EMAN_0080E). Checkpoints `build/checkpoints/D1_ROTAS_08dez_fuga_d1_0{1..5}_*`.
  - 4 falhas por tempo esgotado (emulador parado), todas recuperadas:
    - DSAO t1 em `AKYO_0145A`@130, refeita do Novo jogo (o save de 629 s falhou);
    - DSAO t2 no vídeo de `DSAO_0087A`@244, retomada do save `DSAO_0029A`@23;
    - CKUR t1 em `AKYO_0039A`@25, refeita do Novo jogo, antes do 1º save;
    - BKIR t1 em `BKIR_0050A`@1, retomada do save `BKIR_0015A`@93.
  - Tempo perdido medido ≈ 42,5 min de 3 h 14 min (15,7 + 13,8 + 9,1 + 3,9).
  - 2 saves do jogo voltaram `save_jogo_falhou` (o cartão não mudou: `AKYO_0074A`@63 e `CKUR_0104A`@52); o lote seguiu normalmente.
  - O guarda lançou a **s127b** da fila às 23:01:43 (SID 169177). Às 00h45 ele cria o PARAR_LOTE.
- **13/12, 23h05–23h13: cobertura depois da s128.**
  - Mapa estático refeito com a Fuga (`falas_alcancaveis.tsv`): D1 +117 alcançáveis, nenhuma removida.
  - Repetição: 129 partidas, 127 OK, 53.971 posições do traço, 0 fora. Backup das saídas anteriores:
    `PF/_HISTORICO/COBERTURA_FALAS_antes_fuga_s128_13dez/`.
  - **D1 18.210 → 18.363/18.475** (+153: as **117 falas de Fuga todas cobertas** e mais 36). Restam **112 alcançáveis** em 29 trechos
    de 19 cenas, com 0 não alcançável.
  - D2: sem mudança, 18.418/18.681 (12 pendentes reais, CLASSIFICACAO §5).
  - Ganho restante das 15 partidas da s127b contra as lacunas atuais (`scripts/rotas_ganho_restante_13dez.py`, reexecução exata):
    - todas ≥ 3 (de 3 a 14 por partida);
    - total 82 das 112 se as 15 forem jogadas;
    - a ordem da fila se mantém.
- **14/12, 00h00: PARAR_LOTE do guarda** (a próxima partida, `cob3_d1_14`, passaria de 01h00). A s127b registrou 5 partidas até 23h48
  (cob3_d1_12, 07, 13, 17 e 18, todas GIFG). A `cob3_d1_03_DSAO_0102E` começou às 23h48.
  - **Defeito do guarda corrigido (só a estimativa):** `estimativas()` combinava as horas do log com a data de hoje. Num lote iniciado
    antes da meia-noite, a partida atual aparecia com "faltam ≈ 1473 min". A decisão de 00h00 ficou correta assim mesmo:
    - pela estimativa corrigida, a DSAO acaba ≈ 00h33;
    - a próxima, de ≈ 15 min, passaria das 00h45.
  - Correção: a data base volta 1 dia quando a 1ª hora do log fica depois de agora. Backup
    `PF/_HISTORICO/guarda_lotes_antes_data_meia_noite_14dez.py`.
  - Conferida com o log real da s127b: início 13/12 23:48:41, 48 cenas, 43,6 s/cena, fim previsto 00:33.
  - O guarda em execução continua com o código antigo; o 00h45 e o 01h00 dele usam o relógio, não o log.
  - **Pendente:** cenário J no `testes/teste_guarda_lotes.sh` (lote que atravessa a meia-noite), a rodar sem lote ativo.
- **14/12, 00h24–00h45: FECHAMENTO DO DIA 13/12.** Relatório §10: `testes/visuais/etapaE_08dez/ENCERRAMENTO_20261214.md`.
  - s127b: 6 partidas, sem falha. O guarda deu FIM_DO_DIA às 00:24:36, com 0 processo e 0 inibidor. O PARAR_LOTE continua.
  - Repetição: 135 partidas, 133 OK, 0 posição fora. Backup em `PF/_HISTORICO/COBERTURA_FALAS_antes_s127b_14dez/`.
    - **D1 18.399/18.475, restam 76 alcançáveis** (+36 da s127b, exatamente o previsto).
    - **D2 18.418/18.681, 12 pendentes reais.**
  - **PRÓXIMO PASSO EXATO (só com autorização do Mike):**
    1. Apagar `testes/visuais/etapaE_08dez/PARAR_LOTE`.
    2. Lançar a s127c pelo `scripts/rotas_sessao/lote_destacado.sh` com o mesmo comando da s127b (ver `lotes_registro.tsv` / log
       `lote_s127b_d1cob3.log`), só com os planos **cob3_d1_14, 19, 20, 04, 08, 15, 05, 09, 10** (pasta
       `ROTAS_08DEZ/planos_piloto/`). Ganho previsto +46; ficariam 30 no D1.
    3. Depois, patch `pular_passagens` + partida curta do D2 (+9).
    4. Cenário J do teste do guarda; matriz v5.
- **14/12, 16h02 — retomada autorizada** (`PROMPT_MIKE_14DEZ_RETOMADA_S127C.md`).
  - Estado conferido: fila vazia, 0 processo. sha256 do cartão em `testes/visuais/etapaE_08dez/cartao_antes_s129_14dez.sha256`.
    PARAR_LOTE removido.
  - **Patch `pular_passagens` aplicado** em `ferramentas/ppsspp/piloto.py` (compila). Backup
    `PF/_HISTORICO/piloto_antes_pular_passagens_14dez.py`.
  - **s129, erro meu:** lançada sem `DISCO=2`. O `d1_lote.sh` leu o oráculo do D1 e falhou 4 vezes no Novo jogo, sem jogar, e marcou
    um bloqueio FALSO (nota em `s129_d2curta_estado/NOTA_BLOQUEIO_FALSO.txt`). O cartão do D2 ficou inalterado (sha256 conferido).
  - **s127c** lançada pelo guarda às 16h07 (SID 7817), com as 9 cob3_d1.
  - Fila depois da s127c:
    1. **s129b**: a partida curta do D2, com `DISCO=2`;
    2. **s130**: `cob4_d1_01_DSAO_0102E`, 9 falas.
  - **s130 (tronco do D1):** as 30 lacunas previstas depois da s127c foram reclassificadas pela enumeração exata.
    - `AKYO_0080A`@6–45 exige part[18]=1, gravado só pelo sucesso da Conversa a Dois `AKYO_0078T` (@202). O Record 14
      (`AKYO_0080A`@23) abre a `DSAO_0029A`@52.
    - Uma partida (roteiro `COBERTURA_FALAS_12DEZ/roteiros/cob4_d1_01_DSAO_0102E.tsv`) cobre 9 falas. Réplicas na `AKYO_0078T`:
      @38, @82 e @181, porque a @112 errada zera o ganho.
    - Ferramentas: `rotas_ganho_restante_13dez.py --saida=` (lacunas previstas) e a variável `OREIMO_LACUNAS_D1` no
      `rotas_cobertura_d1_rotas_13dez.py`.
    - Saída: `COBERTURA_FALAS_12DEZ/planejamento_pos_s127c_14dez/`.
  - **Restam 21 depois da s127c e da s130 (enumeração exata a partir das 19 entradas de rota):**
    - GIFG, 13 falas: alcançáveis, no máximo 2 por partida. As entradas GIFG dão o mesmo grafo exato, de 91 estados, nas 8
      combinações de réplica da `AKYO_0020T`.
    - `BKIR_0125A`@205/206: 2 por partida.
    - `FAYA_0042A`@208: 1 por partida.
    - Ficam todas abaixo do limite de 3 falas por partida.
  - **LAKA_0000@567–571, 5 falas** (variante da 2ª visita, part[38]=1):
    - **já jogada em jogo normal** na s91r3 (`d1_20b`: traço na variante 2);
    - não contavam porque o traço deixa sis[79]∈{0,2}, e a repetição com sis[79] livre reabria o ramo sis[79]=1;
    - **novo passo 5d** na repetição: combinações dos valores aceitos pelo traço, certas = comuns. Backup
      `PF/_HISTORICO/rotas_cobertura_blocos_antes_5d_14dez.py`.
  - **Limpeza G14dez:** 570 capturas `_b` idênticas à `_a` e não citadas (23,7 MiB), por
    `scripts/limpeza_capturas_b_identicas_14dez.py`. Lista e REGISTRO em `ESPACO_06DEZ/EXECUCAO_11DEZ/`.
* **14/12, 20h38: s127c concluída** (16:07–20:38, log `testes/visuais/etapaE_08dez/lote_s127c_d1cob3.log`):
  - **9/9 partidas registradas no fim planejado:** cob3_d1_14 GIFG_0018E, 19 GIFG_0035E, 20 GIFG_0039E, 04 DSAO_0087A,
    08 EMAN_0090E, 15 DSAO_0102E, 05 BKIR_0140E, 09 BKIR_0150E, 10 CKUR_0200E. Checkpoints `build/checkpoints/D1_ROTAS_08dez_cob3_d1_*`.
  - 5 travamentos (TimeoutError), todos recuperados: 04 (1×), 05 (2×, retomadas pelo save do jogo em BKIR_0015A@24, espaço 5,
    posição conferida) e 10 (2×, refeita do Novo jogo).
  - A guarda lançou a s129b (D2 curta, com `DISCO=2`) da fila às 20:38:16. A cobertura vai ser refeita depois da s129b.
* **14/12, 21h10: s129b (D2 curta, `DISCO=2`) — jogada 4 vezes até o alvo, registrada como partida PARCIAL:**
  - As 4 tentativas fizeram o roteiro inteiro: Record 1 em @157; 1ª passagem pelo @166 sem escolha
    (`passagem_sem_escolha`: o patch `pular_passagens` funciona); Record 0 na 2ª passagem → @186; `_BKIR_0018A` pelo ramo 160
    (sis[76]=1). O piloto parou no alvo (PT@243/245).
  - Por que o lote marcou falha e "BLOQUEADA" (`s129b_estado/bloqueadas.tsv`): o `d1_lote.sh` só aceita "parou: alvo" com
    `salvar_no_fim`. Um plano parcial sem save no fim cai como falha. Isso custou ≈ 23 min em 3 repetições. Ajuste para quando não
    houver lote rodando: campo `parcial` no `d1_lote` (o registro faz-se então pelo caminho normal).
  - Cartão do D2 conferido: 6/6 sha256 iguais a `cartao_antes_s129_14dez.sha256` (saiu sem salvar).
  - Capturas conferidas (ex. `_BKIR_0018A`@178 = PT do ramo 160). Faltaram as de @175/181/183. **Defeito de captura do piloto (só
    da captura):** uma ação pendente de bloco anterior (2ª passagem do laço) passa à frente de `shot_blocos`. A partida está correta:
    o código de @166 sem escolha a @191→@166 é linear.
  - **Registro manual da tentativa 1** pelos scripts do lote: `rotas_separar_partida_08dez.py` + `rotas_registrar_partidas_08dez.py`.
    Depois acrescentei à linha a "1ª passagem sem escolha" do @166, que está no `piloto_log.tsv` e que o registrador ainda não grava.
    Backup `PF/_HISTORICO/PARTIDAS_JOGO_NORMAL_antes_passagem_s129b_14dez.tsv`.
  - **Repetição da cobertura** (backup `PF/_HISTORICO/rotas_cobertura_blocos_antes_parcial_14dez.py`):
    - passo **5e**: em partida parcial ("parada: [cena, bloco PT]", sem título), a última cena só conta até a parada (bloco PT → JP
      pelas âncoras). Aqui ficaram 78 falas do `_BKIR_0018A` depois do @243 fora da conta;
    - o parser lê "passagem sem escolha" como uma passagem sem decisão na ordem da janela.
    - As outras 144 partidas deram resultado idêntico.
* **Cobertura 14/12 21h29** (saídas anteriores em `PF/_HISTORICO/COBERTURA_FALAS_antes_s127c_s129b_14dez/`): 145 partidas, 143 OK,
  59.816 posições do traço, 0 fora.
  - **D1 18.450/18.475:** faltam 25. Delas, 9 vão para a s130 (`AKYO_0080A` + `DSAO_0029A`, em execução) e 13 para a s131 (réplicas
    GIFG, ramos b1–b7; a cob3_d1_20 cobriu `GIFG_0038T`@84/90/91, então o ramo extra não é preciso). 3 ficam abaixo do limite
    (`BKIR_0125A`@205/206, `FAYA_0042A`@208).
  - **D2 18.427/18.681:** +9, as 9 previstas.
    - Sobram 3 lacunas reais, abaixo do limite: `_DSAO_0031A`@20 e `_IYAM_0003T`@53–56.
    - O resto já está fechado: 9 tipo 104 (ramos A/B), por captura; 240 `_JDAI`, por captura (998/998); 2 código morto
      (`_EMAN_0025A`).
* **14/12, 21h34: s130 concluída** (21:10–21:34, 0 falha): cob4_d1_01 registrada no fim DSAO_0102E, 45 cenas. Record 14 usado em
  `DSAO_0029A`@52 → @64. Cobertura 21h42 (backup `PF/_HISTORICO/COBERTURA_FALAS_antes_s130_14dez/`): **D1 18.459/18.475 (+9, as
  9 previstas)**; D2 18.427 (sem mudança). 146 partidas, 60.209 posições do traço, 0 fora. Faltam no D1 16 = 13 GIFG (s131,
  lançada pela guarda às 21:34:40, SID 22422) + 3 abaixo do limite.
* **14/12, 21h45: prova de reconstrução das ISOs de fase — script pronto, ainda não rodado.**
  - Script `scripts/prova_reconstrucao_isos_fase_14dez.py`. Alvos: F10, F11, F13 e a candidata final antiga do D1 (≈ 5,6 GiB).
  - Usa o construtor da própria raiz, com o comando registrado na fase (`--disco 2 --base-jp`; D1 `--base-jp`).
  - Compara o sha256, apaga só a ISO de prova e grava o resultado em `ESPACO_06DEZ/EXECUCAO_11DEZ/PROVA_RECONSTRUCAO_14DEZ.tsv`.
  - Recusa rodar com emulador ou inibidor do lote ativos (testado: rc 3 com a s131) e fora do horário.
  - A exclusão das ISOs IGUAIS é um passo separado, com registro no REGISTRO.tsv.
* **14/12, 22h26: s131 concluída** (21:34–22:26):
  - Tronco GIFG t1–t5 salvo nos espaços 1–5. 2 falhas, recuperadas do save anterior conferido: t3 TimeoutError; t5 save falhou em
    GIFG_0033T@80.
  - **7/7 ramificações registradas** (b6, b1, b2, b3, b4, b5, b7) nos fins planejados.
  - A guarda registrou FIM_DO_DIA às 22:26:37: fila vazia, 0 processo, 0 inibidor.
* **Cobertura 14/12, 22h34** (backup `PF/_HISTORICO/COBERTURA_FALAS_antes_s131_14dez/`): 153 partidas, 151 OK, 60.786 posições
  do traço, 0 fora.
  - **D1 18.472/18.475; D2 18.427/18.681.**
  - **Auditoria funcional por fala ENCERRADA pelos critérios de 13/12.** Restam 6 lacunas registradas abaixo do limite (3 por disco).
    Detalhes: `COBERTURA_FALAS_12DEZ/CLASSIFICACAO_LACUNAS_13DEZ.md` §7.2.
  - Matriz v5 gerada: `AG/COBERTURA_JOGO_D1_D2_v5_12dez.tsv`.
* **14/12, 22h27–22h41 (sem lote):**
  - **Prova de reconstrução: 4/4 IGUAIS byte a byte**, com o construtor da própria raiz (F10 d7de8c53…, F11 89d5c7fe…, F13 a25a8bba…,
    D1_candidata_final 208c0cb0…; 96–125 s cada). Saída: `ESPACO_06DEZ/EXECUCAO_11DEZ/PROVA_RECONSTRUCAO_14DEZ.tsv`.
  - **Limpeza G15dez:** as 4 ISOs apagadas pelo §8 (5,6 GiB). Livre: 24 → 30 GiB.
    - Antes, conferido o uso: não estão na lista de protegidos vigente (`auditoria_espaco_camadas.py`). As referências são só
      inspeções das fases de novembro e listas de hash de 13/11.
    - Ficou um LEIA-ME de reconstrução em cada `iso_teste/`.
    - REGISTRO.tsv atualizado; backup em `PF/_HISTORICO/REGISTRO_espaco_antes_G15dez.tsv`.
    - Protegidos conferidos depois: entrega D1 53eab298, EXP D2 0f8c3adc, EXP D1 1ea0b2ba, ISOs do AG20/ORN149/F14/retomada,
      159 checkpoints.
  - **Guarda: `testes/teste_guarda_lotes.sh` 10/10 (A–J).** O J agora aparece na saída. Antes ia só para o arquivo de resultado;
    backup `PF/_HISTORICO/teste_guarda_lotes_antes_J_visivel_14dez.sh`. Depois da suíte: 0 inibidor, 0 processo.
  - **Ajustes de ferramenta registrados, NÃO feitos** (a auditoria funcional acabou; só importam se houver lotes novos, por exemplo
    a regressão de rotas depois de um build):
    1. `rotas_registrar_partidas_08dez.py` gravar `passagem_sem_escolha`;
    2. `d1_lote.sh` aceitar um plano `parcial` (alvo sem `salvar_no_fim`);
    3. `piloto.py` capturar `shot_blocos` antes de uma ação pendente de bloco anterior (laço).
* **14/12, 22h46–22h56: D-D1 decidido pelo Mike** (`PROMPT_MIKE_14DEZ_DD1_RECONSTRUCAO_D1.md`): reconstruir o D1 com E5+AG21+v6,
  como ISO de teste. Relatório: `DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`.
  - **Feito:** `build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez.iso` (md5 1ea0b2ba, sha256 9b67a1f8…).
    - Reconstruída do zero com a composição documentada da EXP do D1: construtor com anel legado + A3 22NOV_ap + E5 + `--hud`.
    - Saiu **bit a bit idêntica à EXP**, então as provas no jogo da EXP valem sem repetir partidas.
  - **Testes:**
    - validação × entrega: 0 diferença inesperada, idêntica a 07/12;
    - área segura: 0 linha acima de 484 u;
    - os demais são determinísticos, com entradas iguais: valem os resultados de 07/12.
  - Entrega 53eab298 intocada (md5, sha256 e mtime iguais antes e depois). G16dez: a base duplicada e a saída do construtor foram
    apagadas.
  - **A promoção (procedimento no §5 do relatório) espera a aprovação do Mike.**
* **14/12, 23h03–23h20: PROMOÇÃO DO D1 executada** (`PROMPT_MIKE_14DEZ_PROMOCAO_D1.md`):
  - Verificador de novo na ISO de teste: 14/17 sem `--base-jp`, saída idêntica a 07/12; 15/17 com `--base-jp`, igual. As 3 falhas
    continuam explicadas; nenhuma regressão inesperada.
  - Entrega anterior em `backups/disco1/…_md5-53eab298.iso` (md5, sha256 e cmp conferidos).
  - **Nova entrega D1 = md5 1ea0b2ba / sha256 9b67a1f8**, byte a byte igual à EXP de 07/12.
  - A ISO de teste e a sua recuperação foram apagadas (G17dez).
  - Relatório: `DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md` §6.
  - Fora da autorização: as demais candidatas e qualquer publicação (o Archive tem a 53eab298).
* **14/12, 23h19–23h21 (sem lote):**
  - **Limpeza G18dez:** base intermediária do D1 `Oreimo_D1_exp_base_07dez.iso` apagada (1,4 GiB). Era reprodutível (3 reproduções
    idênticas, md5 24ca10d7) e a D-D1 está decidida. Nota de reconstrução em `ISO_EXP_D1_07DEZ/LEIA-ME.md` §6. A
    `base_jp_fonte_aprovada_995c9a3e.iso` é única e fica. **Livre: 30 GiB.**
  - **Ajuste 1 de 3 feito:** `rotas_registrar_partidas_08dez.py` grava as passagens sem escolha (backup
    `PF/_HISTORICO/rotas_registrar_partidas_antes_passagem_14dez.py`).
    - Teste num registro temporário (`OREIMO_REG_PARTIDAS`): a s129b sai com "@166 1ª passagem sem escolha" antes do "Record 0".
    - Uma partida comum (s130) sai idêntica à linha registrada.
    - O registro real não foi tocado.
  - Ajustes 2 e 3 (`d1_lote` parcial e captura do piloto no laço) seguem registrados: exigem teste no emulador e só importam se
    houver lotes novos.
* **15/12, 00h15–00h21: início da conferência definitiva dos 27 itens** (`PROMPT_MIKE_15DEZ_CONFERENCIA_DEFINITIVA_27_ITENS.md`).
  - Só material existente: nada gerado de novo, nenhuma ISO, nenhum teste.
  - Pasta `CONFERENCIA_MIKE_15DEZ/`:
    - `INDICE.md` (item → material);
    - `CONFERENCIA_MIKE_15DEZ_PACOTE.zip` (47 MiB). Para enviar: o ZIP v2 em 2 partes (163 entradas, CRCs iguais) +
      `…_complementos.zip`. As 3 partes foram enviadas ao Mike.
  - **T-11** (`T11_revisao_editorial/`, tabela das 2.610 unidades):
    - 1.685 com revisão linguística da IA (G1 1.628, G4 14, V4 43);
    - 925 só com validação técnica (G2 665 + G3 260);
    - nenhuma com aprovação humana.
  - Achado: **no D2, todas as 19.004 unidades estão em rev1**. ≈ 16.370 delas estão fora do escopo do T-11, e o histórico de revisão
    delas ainda não foi levantado unidade a unidade (oferecido ao Mike).
  - **Aguardando as decisões do Mike. Nada aprovado nem aplicado.**
* **15/12, 13h00: G-1 APROVADO pelo Mike** (`PROMPT_MIKE_15DEZ_G1_APROVACAO_ET_ICON.md`).
  - O que foi aprovado:
    - D1: as 84 correções E5 já na entrega ficam;
    - D2: as 53 E5 aprovadas;
    - exclusões documentadas, ORN149 A27m4 e ORN118 LOVE preservados;
    - ORN120 e ORN126 seguem nas decisões próprias;
    - os demais recursos da conferência do G-1 estão aprovados.
  - Ainda não entra no manifesto: a aprovação vale para o 22NOV_aq, que não foi gerado.
  - Não reabrir.
  - **Pendência nova do G-11: ordem do nome do minijogo no Extras do D2.**
    - O `et_icon` (e o `et_icon2`) mostram TROCA-ROUPA / QUEBRA-BLOCOS. O glossário pede QUEBRA-BLOCOS / TROCA-ROUPA.
    - Os `bd_tbg` dos dois discos já seguem o glossário. O `et_icon` do D1 não tem o ícone do minijogo.
    - Candidatas em `G11_ET_ICON_ORDEM_15DEZ/`, feitas pela mesma chamada da v5 (reproduzida byte a byte) com só as linhas trocadas, mais
      a E5 A:
      - 0 pixel diferente fora do rótulo do minijogo;
      - A3 P8 idêntico.
    - Não estão no manifesto, nenhuma ISO foi gerada e não foram vistas no jogo.
    - **Aguarda a conferência do Mike** (o `et_icon2` também, porque não foi pedido explicitamente).
* **15/12, 13h22: G-11 (et_icon e et_icon2 do D2) APROVADO pelo Mike** (`PROMPT_MIKE_15DEZ_G11_APROVACAO_ET_ICON.md`).
  - Ordem aprovada: QUEBRA-BLOCOS TROCA-ROUPA.
  - Reservados para o 22NOV_aq, linhas 368/369: `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`. A reserva também registra as 53 linhas E5 do G-1.
  - Os PNGs aprovados ficaram só para leitura.
  - Conferência no PPSSPP: na ISO de teste consolidada.
  - Nenhuma ISO, nenhum manifesto gerado.
  - G-1 continua aprovado. No G-11 ainda falta decidir o bd_tbg V3 do D1; os demais itens seguem com o Mike.
* **15/12, 14h58: G-2 (NOVO × NEW, `sg_new`, D1 e D2) APROVADO e ENCERRADO pelo Mike** (`PROMPT_MIKE_15DEZ_G2_APROVACAO_SG_NEW.md`).
  - Sem entrada nova no 22NOV_aq: o sg_new (E5 A, md5 d0012a53…, o mesmo PNG nos dois discos) já é 1 das 84 linhas E5 do D1 e 1 das 53
    do D2. O D1 já está na entrega.
  - A reserva agora lista também as 84 do D1 (G-1, "manter"), para o 22NOV_aq refletir a entrega.
  - Nada gerado; nenhuma ISO. Os demais itens seguem com o Mike.
* **15/12, 15h36–15h48: G-3, nova revisão do lettering** (`PROMPT_MIKE_15DEZ_G3_NOVA_REVISAO_LETTERING.md`).
  - O Mike não aprovou N1/N2/N4 e pediu uma candidata refinada a partir da N2.
  - **CAND4** em `G3_LETTERING_CAND4_15DEZ/` (LEIA-ME, folhas, métricas), gerada por `scripts/lettering_os_icon_v3.py` + `scripts/g3_cand4_15dez.py`:
    - fase sub-pixel por letra;
    - pena de 0,90 × 0,85 px (peso da N2);
    - "?" com a anatomia do JP (5 px);
    - espaço entre R e ? de 1,7 px;
    - USAR? 26 px;
    - E5 B.
  - Vazados do USAR? = 5, como o JP (N2: 0).
  - USOU!!: visíveis e alfa idênticos à vigente; só o RGB dos transparentes (sangramento) foi requantizado pelo limite da P8. Na
    simulação 2×, a diferença chega a 6/255 (D1) e 15/255 (D2).
  - A divergência de métricas da CAND3 foi explicada: o LEIA-ME tinha números de uma geração anterior; os TSV estão certos (N2 = 0
    vazados). Nota de correção acrescentada.
  - Nada aplicado; nenhuma ISO. **G-3 continua pendente**, aguardando a conferência do Mike.
* **15/12, 16h10–16h13: G-3, ajuste fino da CAND4** (`PROMPT_MIKE_15DEZ_G3_AJUSTE_FINO_CAND4.md`).
  - O Mike achou a CAND4 boa e pediu o "?" do USAR? 1 px à esquerda.
  - **CAND4b** em `G3_LETTERING_CAND4b_15DEZ/` (script `scripts/g3_cand4_ajuste_15dez.py`): o "?" foi deslocado 1 px inteiro, com a
    mesma rasterização.
  - O que mudou: só x 26–34 das células 2–3. ESCOLHER, círculos e USOU!! estão iguais à CAND4 byte a byte. A3 P8 OK.
  - Consequência geométrica registrada: o vazado entre R e ? vira um entalhe semitransparente (vazados 5 → 0).
  - Nada aplicado; **G-3 continua pendente** até a conferência final do Mike.
* **15/12, 16h18: G-3 APROVADO pelo Mike** (`PROMPT_MIKE_15DEZ_G3_PIXEL_FINAL_APROVACAO.md`).
  - Versão final: CAND4b menos o pixel da placa em x 31, linha 29 das células 2–3, nos dois discos. Só esses 4 pixels mudaram
    (alfa 0, com o sangramento E5 B).
  - USOU!!, ESCOLHER e o resto estão iguais à CAND4b byte a byte. A3 P8 OK.
  - Texturas em `G3_LETTERING_FINAL_15DEZ/texturas_finais/` (só leitura), reservadas para o 22NOV_aq: linha 347 do D1 e linha 350 do D2,
    onde substituem a E5 B do v6.
  - Nenhuma ISO. O PPSSPP fica para a ISO de teste consolidada. O D1 só muda num novo build do D1.
* **15/12, 17h50: G-4 APROVADO e ENCERRADO pelo Mike** (`PROMPT_MIKE_15DEZ_G4_APROVACAO_USOU.md`): USOU!! pequeno e grande, D1 e D2.
  - Lettering do Mike preservado, E5 B mantida, pulsação de 250 ms (EBOOT) inalterada.
  - Sem entrada nova: as células 4/5 do `os_icon.gim` já estão nas texturas finais do G-3 (linhas 347/350); linha de referência
    G-4 em `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`. Franjas e animação: PPSSPP na ISO de teste consolidada. Nenhuma ISO.
  - Próximo: aguardar as decisões do Mike nos demais itens.
* **15/12, 18h35–18h45: G-5 NÃO aprovado; nova candidata** (`PROMPT_MIKE_15DEZ_G5_NOVA_CANDIDATA_FONTE_MENOR.md`, com o complemento "pular & auto").
  - Causa medida: a fonte PT da v1 e da P11 v2 tem altura-x de 7 linhas (EN 6), começa 2 linhas acima e tem massa ≈ 237 (EN 167–187).
  - Nova: PT montado com os glifos do EN original de cada disco, pixels crus. l = hastes do k e do i; r = haste e ombro do m;
    "& auto" = bloco original. Altura-x 8/26/44 e base 13/31/49 iguais ao EN; 0 cor nova; A3 idêntico; D1 com o degradê do JP.
  - Arquivos em `G5_INDICADORES_FONTE_EN_15DEZ/` (+zip): D2 md5 b8cfcae0, D1 md5 85c1567b. Nada no manifesto, nenhuma ISO.
  - **G-5 PENDENTE** até a conferência do Mike.
* **15/12, 18h52–18h56: G-5, "&" no tamanho original** (`PROMPT_MIKE_15DEZ_G5_AMPERSAND_ORIGINAL.md`).
  - Conferência pixel a pixel: o "& auto" do D1 já era idêntico ao original. No D2 havia 4 px de tom residual (< 3 % de cobertura)
    trocados pela cor da faixa; agora o bloco é copiado cru.
  - D2 novo md5 8f6d2e6b: só esses 4 px mudaram. D1 continua 85c1567b.
  - "&" e "& auto" idênticos ao original nos dois discos (só +9 px na horizontal). G-5 PENDENTE.
* **15/12, 20h06: G-5 APROVADO e ENCERRADO** (`PROMPT_MIKE_15DEZ_G5_APROVACAO_INDICADORES.md`).
  - Versões finais preservadas: D1 md5 85c1567b, D2 md5 8f6d2e6b (sha256 completos em `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`).
  - Protegidas: PNGs e a pasta `G5_INDICADORES_FONTE_EN_15DEZ/candidatas/` em somente leitura.
  - Reserva 22NOV_aq: D2 troca a linha 344; o D1 não tem linha no 22NOV_ap e entra só num novo build do D1.
  - PPSSPP (SELECT: modo pular, auto e os dois) na ISO de teste consolidada. Nenhuma candidata nova, nenhuma ISO, nenhuma verificação repetida.
  - Próximo: aguardar as decisões do Mike nos demais itens (G-6…G-10, G-12, G-13, resto do G-11, T-1…T-11, E-1/E-2, L-1).
* **15/12, 21h44: G-6 (ORN120, D2) APROVADO** (`PROMPT_MIKE_15DEZ_G6_APROVACAO_ORN120.md`).
  - Ícone 18/11 + raio (l.540, md5 08ed7840) e pequeno traduzido (l.541, md5 1378d50c): arquivos do 22NOV_ap, agora somente leitura.
  - Cut-in: traduzido de 30/11 (l.453) + E5 A → `G6_ORN120_FINAL_15DEZ/texturas_finais/` (md5 fe450e78). Visíveis e alfa idênticos;
    A3 idêntico; franja escura simulada 85 → 3 (JP 7), clara 104 → 133 (JP 74). Reserva: 3 linhas G-6 no `RESERVA_22NOV_aq.tsv`.
  - PPSSPP na ISO de teste consolidada. Nenhuma ISO. Próximo: aguardar as decisões do Mike (G-7…G-10, G-12, G-13, resto do G-11, T, E, L).
* **15/12, 21h58–22h: G-7 (ORN126), candidata com o recuo do JP** (`PROMPT_MIKE_15DEZ_G7_ORN126_RECUO_JP.md`).
  - Mesmo gerador do aprovado (`IF/scripts/records_126.py`; x 17 reproduz o aprovado pixel a pixel); só muda o início: x 23,4 → recuo 8,70 px.
  - O "!" fica 0 % visível (cai na coluna 127, transparente); o "s" fica inteiro. md5 b54684ea. Folha JP × EN × PT atual × candidata com a medida.
  - Variação adicional; **G-7 PENDENTE**. Nada no manifesto, nenhuma ISO. Pequeno e cut-in não tocados.
* **15/12, 22h13: G-7 (ORN126) APROVADO e ENCERRADO** (`PROMPT_MIKE_15DEZ_G7_APROVACAO_ORN126.md`), ciente do "!" fora da área visível.
  - Reserva 22NOV_aq: l.546 → candidata md5 b54684ea; l.547 (pequeno, ace03604) e l.459 (cut-in 30/11, bcaa264f) sem alteração. Os 3 somente leitura.
  - PPSSPP na ISO de teste consolidada. Nenhuma ISO. Próximo: aguardar o Mike (G-8…G-10, G-12, G-13, resto do G-11, T, E, L).
* **15/12, 22h15–22h26: G-7, derivados com o recuo do JP** (`PROMPT_MIKE_15DEZ_G7_COMPLEMENTO_DERIVADOS.md`) em `G7_ORN126_DERIVADOS_15DEZ/`.
  - Pequeno: algoritmo de 18/11 (reproduz o vigente com o ícone anterior); 156 px mudam; md5 d3e8f95c.
  - Cut-in: o de 30/11 com os 768 px do texto trocados (o "Pegou!" fica byte a byte) + E5 A; franjas escura/clara 0/771 (JP 0/736; 30/11 1.303/0); md5 a055e53e.
  - Aguardam a conferência do Mike; a reserva continua com os anteriores (l.547/459). Nenhuma ISO.
* **15/12, 22h28: G-7 DEFINITIVAMENTE APROVADO e ENCERRADO** (`PROMPT_MIKE_15DEZ_G7_APROVACAO_DERIVADOS.md`).
  - Reserva 22NOV_aq: l.546 ícone b54684ea; l.547 → pequeno d3e8f95c; l.459 → cut-in + E5 A a055e53e (hashes completos na reserva). Os 3 somente leitura.
  - Resta só o PPSSPP na ISO de teste consolidada. Nenhuma ISO. Próximo: aguardar o Mike (G-8…G-10, G-12, G-13, resto do G-11, T, E, L).
* **15/12, 22h36–22h38: T-8, simulação dos títulos longos rediagramada** (`PROMPT_MIKE_15DEZ_T8_DICAS_TITULOS_LONGOS_LAYOUT.md`) em `T8_DICAS_TITULOS_LONGOS_15DEZ/`.
  - Reproduz a folha de 06/12 pixel a pixel; depois: título em 2 linhas (quebra natural), descrição desce 24 px; tinta no pontilhado 0 nas 6 (antes 51–1.931), rodapé 0.
  - Não verificado se o jogo aceita título em 2 linhas. T-8 PENDENTE. Nada aplicado, nenhuma ISO.
* **16/12, 00h20: G-8 APROVADO VISUALMENTE e T-8 com a diagramação aprovada visualmente** (`PROMPT_MIKE_16DEZ_G8_APROVACAO_ORN149_T8_DIAGRAMACAO.md`).
  - G-8: os 3 recursos A27m4 do ORN149 conferem com os hashes de 04/12 e estão somente leitura; já estão no 22NOV_ap (l.482/550/551),
    sem entrada nova na reserva. Animação, áudio e comportamento ficam para o PPSSPP da ISO de teste consolidada.
  - T-8: análise técnica estática em `T8_DICAS_TITULOS_LONGOS_15DEZ/ANALISE_TECNICA_16DEZ.md`. Descida da descrição: viável por texto
    (o JP do D1 2720 já usa linhas vazias). Título em 2 linhas e possível uso da mesma string em outras telas: não comprovados.
  - **Próximo passo do T-8 (dia, fora de 00h45–07h00):** teste no PPSSPP isolado com a ISO entregue do D1 só leitura e gravação das 6
    strings na RAM (§3 da análise), sem ISO nova. Pendente até essa validação. Nada aplicado, nenhuma ISO.
  - **16/12, ≈00h30: teste em memória AUTORIZADO** (`PROMPT_MIKE_16DEZ_T8_AUTORIZACAO_TESTE_MEMORIA.md`). Só depois das 07h00 **e** da
    autorização de retomada do Mike. Ordem: (1) confirmar no save `build/checkpoints/D1_ROTAS_11dez_album_completo` que as 6 páginas
    existem; (2) ISO entregue do D1 só leitura; (3) gravar as 6 strings na RAM, capturar cada página (sw 1× e GL 2×), medir ícone,
    espaçamentos e rodapé; (4) abrir todas as telas que reutilizam as palavras-chave (seleção antes do USAR?, barras de escolha);
    (5) restaurar tudo e conferir o cartão por sha256. Limitação = documentar antes de propor outra solução. 00h44: nada rodou; dia encerrado.
* **16/12, 15h06–16h46: teste em memória do T-8 FEITO** (`PROMPT_MIKE_16DEZ_T8_RETOMADA_TESTE_MEMORIA.md`; relatório
  `T8_DICAS_TITULOS_LONGOS_15DEZ/teste_memoria_16dez/LEIA-ME.md`; sessões `testes/visuais/T8_16dez/s01–s05`).
  - Descrição com `_` inicial: funciona (24 px abaixo, quebras da folha, 0 px no ícone, rodapé 0; No. 08 termina em y 237).
  - Título em 2 linhas: NÃO suportado (`_`, U+FF3F, U+000A); o `_` também aparece na Lista O.R.E. e na barra antes do USAR?.
    Limitação registrada; nenhuma alternativa proposta.
  - "2536" da folha = página 3/3 do No. 06 (título real 2534 "Cachoeira casamenteira do Kiyomizu-dera", que na entrega vai até x≈339).
  - Restauração: memória byte a byte (5 sessões), cartão = backup `build/checkpoints/T8_CARTAO_ANTES_TESTE_MEMORIA_16dez` (sha256),
    config isolada sw1x, ISO entregue md5 1ea0b2ba igual. Checkpoint novo (save legítimo antes da janela de Record do BKIR_0058A):
    `build/checkpoints/T8_16dez_slot6_BKIR0058A_bloco81`. Vídeo GL 2×: `build/ppsspp/config/ppsspp/PSP/VIDEO/NPJH50568_2026-12-16_16-36-38.avi` (162 MB).
  - **Próximo passo:** decisão do Mike sobre o T-8. Nada mais em andamento.

* **16/12 (noite): revisão do diagnóstico do T-8** (`PROMPT_MIKE_16DEZ_T8_REVISAO_DIAGNOSTICO_TITULOS.md`; relatório
  `T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez/LEIA-ME.md`):
  - Sem captura nova, sem teste em memória, sem ISO e sem mudança de tradução, fonte ou EBOOT. Deslocamento de 24 px da descrição preservado.
  - "2536" da folha = pág. 3/3 do No. 06 (título real 2534). Pelas medidas reais da entrega, **D1: 5 títulos invadem** (06, 08, 18, 46, 64; excedente 23–71 px). O **No. 22 não invade** (x 290). **D2: 0** (maior x 281; métrica conferida no No. 50).
  - Métrica do D1 corrigida (o simulador superestimava 7–16 px). A coluna `en` do `envpsp.tsv` do D1 está desalinhada na lista O.R.E.: o levantamento lê o EN por número de entrada; o TSV não foi alterado.
  - Folhas: `FOLHA_T8_titulos_reais_D1_entrega.png` e `FOLHA_T8_erro_2536_folha_x_jogo.png`.
  - Esperas: sempre com `timeout` ou contador; antes de dizer "nada em andamento", conferir as tarefas do Agent Map. Nenhuma tarefa em segundo plano aberta.
  - **Próximo passo:** decisão do Mike sobre o T-8.
* **16/12 (noite), investigação localizada dos 5 títulos** (`PROMPT_MIKE_16DEZ_T8_INVESTIGACAO_TITULOS_LOCALIZADA.md`;
  `T8_DICAS_TITULOS_LONGOS_15DEZ/INVESTIGACAO_TITULOS_LOCALIZADA_16DEZ.md`), só estática, nada alterado:
  - O layout das Dicas está no envpsp (D1 2799–2813, D2 2854–2868): título em (55, 42) com escala 0,82, global.
  - Não há comando de escala por string no envpsp. Espaços mais estreitos não bastam.
  - **Sem EBOOT, fonte ou encurtamento, não há solução localizada.** Alternativas: A (escala global ≈0,63), B (mover o ícone), C (EBOOT, escala automática só no título que não cabe), D (EBOOT, 2 linhas), E (redação).
  - **Próximo passo:** decisão do Mike.
* **16/12 (noite), simulação visual da alternativa C** (`PROMPT_MIKE_16DEZ_T8_SIMULACAO_ALTERNATIVA_C.md`;
  `T8_DICAS_TITULOS_LONGOS_15DEZ/simulacao_alternativa_C_16dez/LEIA-ME.md`; só simulação, nada alterado):
  - Folha 1× com JP/EN simulados, PT vigente real e PT C, mais a folha ampliada 2× e a validação do simulador.
  - C: escala de 76 a 91 % e 0 px na área do ícone. Duas leituras: motor estimado, com espaçamento irregular nas escalas pequenas, e redução uniforme.
  - **Próximo passo:** decisão do Mike.
* **16/12 (noite), alternativa C NÃO aprovada; nova proposta do T-8** (`PROMPT_MIKE_16DEZ_T8_NOVA_PROPOSTA_TITULO_2_LINHAS.md`;
  `T8_DICAS_TITULOS_LONGOS_15DEZ/proposta_titulo_2linhas_16dez/LEIA-ME.md`; só simulação e análise, nada alterado):
  - Título a 0,82 em 2 linhas (28 px entre elas). Descrição a 0,7, deslocada 28 px só nas 9 páginas das 5 entradas. Quebras naturais recalculadas, texto intacto, 0 px no ícone e no rodapé.
  - Quebra nova do No. 06 para conferência.
  - Patch localizado viável em princípio: U+000A no texto, mais a divisão do título só na rotina da página de Dicas.
  - Faltam: localizar a rotina (ponto de parada no PPSSPP), testar o U+000A na barra do Record e fazer a ISO de teste. **Tudo só com autorização.**
  - **Próximo passo:** decisão do Mike.
* **16/12 (noite), diagramação em 2 linhas APROVADA VISUALMENTE; investigação pelo depurador** (`PROMPT_MIKE_16DEZ_T8_APROVACAO_2LINHAS_INVESTIGACAO_DEPURADOR.md`;
  `T8_DICAS_TITULOS_LONGOS_15DEZ/DIAGNOSTICO_DEPURADOR_16DEZ.md`; só RAM, tudo restaurado, cartão 12/12, ISO 1ea0b2ba intacta):
  - Título das Dicas: 0x6aba8@**0x6b9f8** `jal 0x80494`. Pontos de execução no jogo (s08): só roda na página de Dicas, e não na barra do Record nem na Lista O.R.E.
  - Descrição: laço 0x6bac8–0x6bb38; o y vem da global 0x08A9C41C (80).
  - U+000A (s06/s07): 0 px na lista, nas Dicas sem patch e na barra do Record (controle `_` = 660 px). Depois de USAR, a palavra-chave não é desenhada em outro lugar.
  - Folga do rodapé dos Nº 08/64 com a descrição em y 108: 2 px (última tinta y 241).
  - Estratégia proposta: desvio único em 0x6b9f8 + global do y. A área do código NÃO foi localizada (PRX com 111.483 relocações; prova exigida).
  - Depurador: `scripts/t8_depurador_16dez.py`, modos novos `leitores`/`exec`. Sessões `testes/visuais/T8_16dez/s07_*`, `s08_*`.
  - **Próximo passo:** autorização do Mike (área do código → prova na RAM → ISO de teste do D1).
* **17/12, 00h28: pedido "T-8 — correção completa da diagramação das Dicas nos dois discos"** (`PROMPT_MIKE_17DEZ_T8_CORRECAO_COMPLETA_DICAS_D1_D2.md`).
  Recebido perto do limite de 00h45, por isso só foi registrado; **nada executado**, nenhum PPSSPP aberto.
  - Escopo: verificar as 165 páginas (D1 87, D2 78) pelo padrão aprovado. Corrigir as 156 descrições e os 5 títulos longos do D1.
  - Autorizado:
    - localizar e provar uma área segura no EBOOT do D1;
    - prova temporária só em memória no PPSSPP;
    - capturas reais das páginas corrigidas (as 9 longas, "Tratar como estranho", "Irmão mais velho da Kirino, não é?", ORN149 e
      amostras dos dois discos), separadas das capturas de diagnóstico.
  - Proibido: EBOOT/fontes/oficiais/saves/manifesto permanentes; ISO.
  - As capturas s06 (margem) são de **diagnóstico** (título ainda em 1 linha sobre o ícone): não são resultado.
  - Levantamento a reutilizar:
    - `AG06_dicas_sobre_icone/revisao_E4/` (`REVISAO_DICAS_D1_D2.tsv`: 157 descrições, 156 revisadas; `envpsp_D{1,2}_PROPOSTA.tsv`);
    - `T8_DICAS_TITULOS_LONGOS_15DEZ/proposta_titulo_2linhas_16dez/` (quebras aprovadas das 5 entradas);
    - `revisao_diagnostico_16dez/` (títulos D1/D2);
    - `DIAGNOSTICO_DEPURADOR_16DEZ.md` (0x6b9f8, global do y 0x08A9C41C, relocações).
  - **Próximo passo (só depois que o Mike autorizar a retomada, a partir de 07h00):**
    1. conferir o E4 contra o padrão: 1 linha em branco; descrição deslocada 28 px só nas páginas de título em 2 linhas; 0 px no
       ícone e no rodapé;
    2. área segura no EBOOT do D1 (prova estática e no jogo; se não houver, parar e informar);
    3. prova em memória: código + textos do E4 na RAM (D1 e D2);
    4. capturas reais, alternância 1↔2 linhas, outras telas, desempenho;
    5. restaurar e conferir a integridade.
* **17/12 (madrugada), pedido "execução imediata, sem restrição de horário" do T-8** (`PROMPT_MIKE_17DEZ_T8_EXECUCAO_IMEDIATA_SEM_HORARIO.md`;
  o limite de horário foi dispensado pelo Mike só para este trabalho). **FEITO: correção aplicada em ISOs de TESTE; T-8 PENDENTE da conferência do Mike.**
  Relatório completo: `T8_CORRECAO_COMPLETA_17DEZ/LEIA-ME.md`.
  - ISOs de teste:
    - `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez.iso` (md5 0a2dfc09…: envpsp + EBOOT);
    - `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez.iso` (md5 f3275816…: só envpsp).
    - Nada promovido. Entrega 1ea0b2ba e EXP D2 0f8c3adc conferidas. Os `envpsp.tsv` oficiais não foram tocados.
  - 165/165 páginas no padrão.
    - D1: 76 rediagramadas com o mesmo texto, 9 aprovadas em 16/12 e 1 mantida.
    - D2: 74 rediagramadas com o mesmo texto.
    - **5 com a redação compacta do E4, porque o texto atual não cabe em 7 linhas** (D1 2533; D2 2610, 2611, 2614, 2700). Isso é texto
      alterado e **aguarda decisão editorial do Mike**.
    - 8 páginas fora do levantamento E4 também invadiam a figura e foram corrigidas.
  - EBOOT do D1 (`ferramentas/eboot_dicas_titulo.py`, não ligado ao construir):
    - desvio em 0x6b9f8 para código novo em 0x21b150 (79 instruções);
    - área = strings de erro CRI 0x21b148–0x21b7b8, sem nenhuma relocação;
    - complementos: âncora 0 acessos; jogo s09 = só o carregador;
    - testes s10/s12b: taxa de acesso ao dado, alternância 0 px, Lista O.R.E. e barra do Record sem mudança.
  - Medidas reais com captura estável (s14–s17): letra sobre a figura ou o rodapé → D1 84/87 → 0/87; D2 78/78 → 0/78. x máximo 294; última
    tinta y 241/237.
  - Conferência: `T8_CORRECAO_COMPLETA_17DEZ/conferencia/` (165 pares ANTES × DEPOIS 1:1, folhas gerais DEPOIS e folhas de DIAGNÓSTICO ANTES).
  - Cartão 12/12 igual a `T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`; nenhum PPSSPP aberto.
  - **Próximo passo:** conferência visual do Mike + decisão sobre as 5 redações → promoção (envpsp oficiais + EBOOT no build do D1) no
    22NOV_aq / ISOs consolidadas.
* **17/12 (tarde), pedido "as 5 páginas com redação compactada"** (`PROMPT_MIKE_17DEZ_T8_CINCO_PAGINAS_REDACAO.md`): o Mike considerou a
  diagramação DEPOIS visualmente satisfatória (preservar: fontes, figuras, espaçamentos, quebras). **FEITO, aguardando a conferência:**
  `T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez/LEIA-ME.md`.
  - Comparação JP/EN/vigente/compactada página a página.
    - Nova redação em D1 2533 e D2 2610, 2611, 2614. As linhas foram escolhidas à mão e as larguras conferidas.
    - A 2700 fica com a compactada (só reordena a 1ª frase).
  - Gerador `scripts/t8_dicas_layout_17dez.py` (dicionário `REDACAO_17DEZ`); as outras 161 páginas são byte a byte iguais.
  - ISOs de teste v2:
    - `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v2.iso` (b676d4c6);
    - `…D2_TESTE_T8_DICAS_17dez_v2.iso` (0c2d0a56).
    - As v1 continuam em `build/iso_teste/`. O `t8_iso_teste_17dez.py` ganhou um sufixo opcional.
  - Capturas:
    - sw 1×: s18 e s19 (as 37 páginas não alteradas do D2 são iguais às da v1);
    - OpenGL 2×: s20 e s21, por vídeo; a configuração isolada foi trocada e restaurada, com o sha256 conferido.
    - Medidas: 0 px na figura e no rodapé; x máx. 290; última tinta y 237.
  - Folhas: `CONFERENCIA_D*_*.png`. Cartão intacto; nenhum PPSSPP aberto.
  - **Próximo passo:** aprovação definitiva do Mike → promoção (envpsp oficiais + EBOOT no build do D1) no 22NOV_aq / ISOs consolidadas.
* **17/12 (tarde), pedido "aprovação da v2 e encerramento"** (`PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md`): v2 APROVADA
  VISUALMENTE (diagramação, 5 títulos em 2 linhas, 5 redações, EBOOT localizado). Protegida em `T8_APROVADO_V2_17DEZ/` (cópias somente
  leitura + sha256 + procedimento de promoção).
  - As duas verificações que faltavam foram FEITAS:
    - barra do Record com as 5 palavras-chave: s23 (v2) × s24 (entrega) = 0 px; método da s07, 2º ciclo (objeto da mestre redirecionado
      antes de a barra surgir; RAM restaurada); s22 = método descartado. Relatório: `T8_CORRECAO_COMPLETA_17DEZ/barra_record_17dez/`.
    - OpenGL 2× das 9 páginas de título longo: s28, sobre a v3.
* **17/12 (tarde), pedido "revisão linguística completa das Dicas"** (`PROMPT_MIKE_17DEZ_T8_REVISAO_LINGUISTICA_DICAS.md`): substitui o
  "encerre o T-8 e prossiga para o G-9". **T-8 PENDENTE; G-9 NÃO iniciado.** Candidata v3: `T8_REVISAO_LINGUISTICA_17DEZ/LEIA-ME.md`.
  - 120 entradas revisadas com JP/EN/PT. 58 strings em 50 entradas: D1 27 páginas; D2 29 páginas + 2 títulos ("Sete Estrelas do Norte",
    "O famoso armário", termos das cenas).
  - O título do No. 50 do D2 foi mantido por causa da arte "PODRE" aprovada.
  - Mesmo padrão visual. 14 páginas com linhas manuais. Medidas reais: 0 px na figura e no rodapé, x máx 293, última tinta y 237;
    regressão 14 páginas iguais (13 × 0 px; 1 × 3 px).
  - ISOs v3: D1 5b8b5a68 (EBOOT = v2), D2 8a5781a0. Sessões s25–s28. Conferência: `CONFERENCIA_CASOS_REVISADOS.md` + 57 pares.
  - Scripts novos: `t8_revisao_material_17dez.py`, `t8_revisao_linguistica_17dez.py`, `t8_medir_v3_17dez.py`, `t8_folhas_v3_17dez.py`,
    `t8_relatorio_v3_17dez.py`, `t8_barra_record_17dez.py`. Alterados (com backup em PF/_HISTORICO): `t8_iso_teste_17dez.py`
    (`T8_TSV_DIR`) e `t8_capturar_dicas_17dez.py` (`T8_NOS`).
  - Cartão = `T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`; config sw 1× (backup `testes/visuais/T8_17dez/ppsspp_ini_sw1x_antes_gl_v3_17dez.ini`);
    nenhum PPSSPP aberto.
  - **Próximo passo:** conferência linguística e visual do Mike dos 58 casos → aplicar os aprovados sobre a v2 protegida → encerrar o T-8
    → G-9.
* **17/12, pedido do ZIP de conferência** (`PROMPT_MIKE_17DEZ_T8_ZIP_CONFERENCIA_V3.md`): `T8_REVISAO_LINGUISTICA_17DEZ/CONFERENCIA_MIKE_T8_v3_17dez.zip`
  enviado ao Mike. Contém os casos, os textos completos JP/EN/PT v2/PT v3 com as 58 justificativas, a tabela e os 57 pares. Nenhuma
  alteração, ISO ou teste. **Aguardando a decisão do Mike sobre os casos; T-8 pendente; G-9 não iniciado.**
* **17/12 (tarde), conferência da v3 e refinamento final** (`PROMPT_MIKE_17DEZ_T8_CONFERENCIA_V3_REFINAMENTO_14.md`):
  - Diagramação satisfatória. **44 das 58 alterações da v3 APROVADAS** (`T8_REFINAMENTO_V4_17DEZ/APROVADAS_V3_44.tsv`).
  - 14 refinadas na **v4**: `T8_REFINAMENTO_V4_17DEZ/LEIA-ME.md` + `CONFERENCIA_14_REFINAMENTOS.md` + 14 pares v3 | v4.
  - ISOs v4: D1 9fdcd954 (EBOOT = aprovado), D2 01c879fa.
  - Capturas s29 (D1) e s30 (D2): 14/14 no padrão. Regressão: 6 páginas, só piscar do fundo.
  - ZIP `CONFERENCIA_MIKE_T8_v4_17dez.zip` enviado.
  - Barra do Record e OpenGL 2× não repetidos: nenhum título nem página de título longo mudou.
  - Scripts novos: `t8_refinamento_v4_17dez.py`, `t8_v4_medir_folhas_17dez.py`, `t8_relatorio_v4_17dez.py`.
  - v2, v3 e oficiais intactos; cartão = checkpoint; config sw 1×.
  - **T-8 PENDENTE só da conferência dos 14 ajustes; G-9 NÃO iniciado.**
  - **Próximo passo:** decisão do Mike sobre os 14 → consolidar v3 aprovada + v4 aprovada → encerrar o T-8 → G-9.
* **17/12 (tarde), T-8 APROVADO DEFINITIVAMENTE E ENCERRADO** (`PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`):
  - A v4 é a referência definitiva: 165 páginas, 58 alterações e o patch do EBOOT do D1.
  - Protegida em `T8_APROVADO_V4_17DEZ/` (somente leitura; SHA256SUMS 23 arquivos): envpsp TSV e .dat, `EBOOT_D1_PATCH_T8.json`,
    58 alterações, diagramação final, layout, scripts de reprodução, `EVIDENCIAS.md`.
  - Procedimento de integração no LEIA-ME:
    - `scripts/t8_integrar_build_17dez.py` (verifica por padrão; `--aplicar` só no build consolidado, com autorização);
    - regressão nova `testes/teste_t8_dicas_aprovado.py <disco> <ISO>`: v4 OK; v3, entrega e EXP acusam as diferenças certas.
  - 3 linhas T-8 na `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`. Oficiais intocados; nada promovido; sem v5.
  - **Próximo: G-9 (bd_thelp01).**
* **17/12 (tarde), G-9 (bd_thelp01) apresentado ao Mike** (`G9_BD_THELP01_17DEZ/LEIA-ME.md`; só material existente):
  - PT atual (Noto Sans, md5 165653e2) × PT corrigida de 20/11 (glifos do EN do D2, md5 2349a899, igual nos dois discos; só a área do
    texto muda × JP).
  - Tela "Ajuda" do minijogo: acessível só no D2 e nunca capturada no jogo.
  - **Aguarda a decisão do Mike;** nada aplicado.
* **17/12 (tarde), G-9 APROVADO** (`PROMPT_MIKE_17DEZ_G9_APROVACAO_BD_THELP01.md`):
  - PT corrigida de 20/11 (md5 2349a899) nos dois discos, protegida em `G9_BD_THELP01_APROVADO_17DEZ/`. 2 linhas na
    `RESERVA_22NOV_aq.tsv`: é linha nova no manifesto e substitui a imagem do construtor (`ajuda_bloco`).
  - START no minijogo verificado na ISO EXP do D2, sessões `testes/visuais/G9_17dez/s01` (descartada) e `s02`: a pausa congela a
    partida, e Continuar retoma do mesmo ponto. "Pausar o jogo" está correto. Cartão = checkpoint.
  - **Pendente (registrado):** tela Ajuda em sw 1× e GL 2× na ISO de teste consolidada do D2. D1 não acessível (igual ao JP); não
    desbloquear.
  - **Próximo: G-10 (14 degraus nos balões do D2).**
* **17/12 (tarde), G-10 apresentado** (`G10_14_DEGRAUS_17DEZ/LEIA-ME.md`; só material existente):
  - 14 candidatas de 01/12. Cada uma difere da versão do 22NOV_ap em 1–11 px (48 no total); nenhuma conflita com a E5.
  - O `KIFK_0030TA_final` já está no manifesto (l.578) e fica fora.
  - **Aguarda a decisão do Mike.** G-9 tem a verificação pendente registrada (tela Ajuda na ISO consolidada do D2).
* **17/12 (tarde), G-10 APROVADO** (`PROMPT_MIKE_17DEZ_G10_APROVACAO_BOTOES_PAUSA_PENDENTE.md`):
  - 14 balões somente leitura, 14 linhas do D2 na `RESERVA_22NOV_aq.tsv`; PPSSPP por amostra no teste consolidado.
  - **Pendência separada (adiada pelo Mike):** botões/textos do menu de pausa do minijogo (Continuar / Personagens / Título; o
    "ersonagens" cortado é o G-12/AG20). Fica para análise e correção futura, sem misturar com o G-10.
- **17/12 — G-11 (resto) e G-12** (`PROMPT_MIKE_17DEZ_G11_BD_TBG_V3_G12_TRES_BOTOES.md`):
  - **bd_tbg V3 no D1: candidata apresentada** (`AG/G11_BD_TBG_V3_D1_17DEZ/LEIA-ME.md`).
    - O JP do D1 tem o logotipo verde (o do D2 é rosa), então a V3 do D2 não serve para o D1.
    - O script `AG/scripts/g11_bd_tbg_v3_d1_17dez.py` reproduz a V3 do D2 pixel a pixel e gera a do D1: md5 cb770a9c, 826 px só na
      faixa, 197 cores da paleta do JP (ajuste ≤ 2 níveis por causa do P8).
    - A PT vigente da entrega também tem o logotipo reduzido a 21 cores.
    - Folhas 1×/4×/8×/16× enviadas. Aguarda conferência.
    - Sem PPSSPP: o minijogo não existe no D1. Sem ISO. A ordem do et_icon aprovada não foi reaberta.
  - **G-12:** escopo registrado = revisão gráfica futura dos três botões da pausa (Continuar, Personagens, Título); continua adiado.
- **17/12 — G-11 ENCERRADO** (`PROMPT_MIKE_17DEZ_G11_APROVACAO_BD_TBG_D1.md`):
  - bd_tbg V3 do D1 APROVADO como apresentado (md5 cb770a9c; sha256 bae08679…), protegido em `AG/G11_BD_TBG_V3_D1_APROVADO_17DEZ/`
    (somente leitura, SHA256SUMS 7/7, procedimento de integração).
  - Reserva do 22NOV_aq: 1 linha nova do D1. Ciclo A3 em memória: P8 sem quantização, 0 px; GIM sha256 144a0860….
  - A V3 rosa do D2 (l.352) não foi alterada. Sem ISO e sem PPSSPP no D1.
  - G-12 continua adiado (revisão futura dos três botões da pausa). Próximo item: G-13.
- **17/12 — G-13 apresentado** (`AG/G13_JINSEI_SOUDAN_17DEZ/LEIA-ME.md`):
  - Pictograma 「人生相談」 de 30×31 px no 7º ícone do `et_icon2` do D2 (base = versão aprovada no G-11, l.369). O EN manteve o kanji; a
    textura usa 255/256 cores.
  - Opções: A (manter) ou B (recriar em PT, cerca de 3,3 px por letra). Nenhuma candidata e nenhuma ISO.
  - Aguardando a decisão do Mike.
- **17/12 — G-11 REABERTO para conferência tipográfica** (`PROMPT_MIKE_17DEZ_G11_CONFERENCIA_TIPOGRAFICA_BD_TBG.md`; `AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/LEIA-ME.md`):
  - O "a" da V3 (D1 e D2) é de 2 andares e o do JP é de 1.
  - Com a Jost `ss01` (a.alt), o "a" ajusta ao JP com erro 2,4 (antes 5,1), e as posições das 19 letras ficam com RMS de 0,16 px (antes 0,32).
  - As demais letras já eram iguais.
  - Reaproveitar os glifos do JP não melhora: faltam 8 de 24 letras, a colagem erra até 0,44 px e há contaminação das vizinhas.
  - **V4:** D2 md5 999efb95, D1 md5 e47f4b13; cerca de 710 px ≠ V3, só na faixa; 0 px fora.
  - Folhas 1×/8×/20× enviadas. V3 preservadas; reserva do D1 marcada PENDENTE; G-11 pendente; sem ISO. G-13 aguarda decisão (A/B).
- **17/12 — G-11 ENCERRADO DEFINITIVAMENTE** (`PROMPT_MIKE_17DEZ_G11_APROVACAO_V4_G13_ALTERNATIVAS.md`):
  - bd_tbg V4 aprovadas: D1 e47f4b13 (sha256 93c0ce09…), D2 999efb95 (sha256 90d77bd0…). Protegidas em `AG/G11_BD_TBG_V4_APROVADO_17DEZ/`
    (somente leitura, SHA256SUMS 22/22, procedimento de integração).
  - Ciclo A3 em memória: P8, sem quantização, 0 px (GIM D1 31d51578…, D2 506bfb14…).
  - Reserva do 22NOV_aq: a linha do D1 passou da V3 para a V4; linha nova para a l.352 do D2 (V4 no lugar da V3).
  - V3 preservadas como histórico. Sem V5. Sem ISO. G-12 continua adiado (três botões). Próximo: G-13, alternativas A/B.
- **17/12 (tarde) — G-13: A × B reapresentadas** (`AG/G13_JINSEI_SOUDAN_17DEZ/LEIA-ME.md`, atualização):
  - Candidata B (md5 52b3944c) = "CONSELHOS / DE VIDA" com o lettering do cartaz PT, reduzido na mesma escala.
  - Cores do kanji (0 nova); 738 px, só na área do pictograma.
  - Mais leve que o kanji (tinta 257 contra 549).
  - Folhas 8×/3× e simulação no menu (captura real de 11/12). Sem ISO. Aguardando a escolha do Mike.
- **17/12 — G-11 confirmado (V4); G-13 ADIADO** (`PROMPT_MIKE_17DEZ_G13_ADIADO_CG312A_T1.md`):
  - A candidata B não foi aprovada (pequena, fina, peso inferior). Fica só como referência; não aplicar.
  - Revisão gráfica futura em conjunto: cartaz CG312A com "SALA DE CONSELHOS DE VIDA" em uma linha + pictograma com peso, proporção,
    legibilidade e acabamento equivalentes ao JP.
  - O kanji JP fica temporariamente, sem aprovação definitiva. G-12 continua adiado (três botões). Próximo item: T-1.
- **17/12 — T-1 reapresentado** (`AG/T1_JDAI_0001A_169_17DEZ/LEIA-ME.md`):
  - Contexto completo (@162–@172), JP/EN/ES/PT.
  - Achado: o PT do @168 acrescenta "ninguém", que não está no JP.
  - Opções A/B/C (só a @169) e D/E (@168 + @169); recomendada a D ("…esta guerra não pode ser revelada." / "A quem?").
  - Todas cabem na caixa. Nada aplicado; aguardando a escolha do Mike.
- **17/12 — T-1 ENCERRADO** (`PROMPT_MIKE_17DEZ_T1_APROVACAO_D_T2.md`):
  - Alternativa D aplicada no `traducao/disco2/cenas/_JDAI_0001A.txt`: @168 "…esta guerra＿não pode ser revelada.", @169 "A quem?",
    @171 intacta; ST ok.
  - Backup em `PF/_HISTORICO/T1_JDAI_0001A_17DEZ/`.
  - OBJ em memória: 267 blocos, só os blocos de texto 168/169 mudam.
  - Registro novo `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`.
  - `testes/teste_estado_d2_pos_A6.py` + elo EDIT: TUDO OK (14 negativos).
  - Protegido em `AG/T1_APROVADO_17DEZ/`; reserva do 22NOV_aq; PPSSPP no consolidado. Próximo item: T-2.
- **17/12 — T-2 reapresentado** (`AG/T2_APERTE_PRESSIONE_17DEZ/LEIA-ME.md`): 「ボタンを押してください」 em 14 tokens; só os tokens 3215 e 4545 do D1
  dizem "Aperte um botão."; opções A (recomendada) / B / C. Nada aplicado; aguardando o Mike.
- **17/12 — T-2: alternativa A APROVADA e ENCERRADO** (`AG/PROMPT_MIKE_17DEZ_T2_APROVACAO_A_T3.md`):
  - Só o D1 3215 e 4545 passam de "Aperte um botão." para "Pressione um botão", no `traducao/disco1/sistema/envpsp.tsv` oficial (pt + NT).
    - sha256 8b699f83 → 35d2a554; backup em `PF/_HISTORICO/T2_ENVPSP_D1_17DEZ/`; registro novo `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv`.
    - Script: `AG/scripts/t2_aplicar_17dez.py`. Resultado: `AG/T2_APERTE_PRESSIONE_17DEZ/RESULTADO_T2_APLICACAO.json`.
  - envpsp.dat montado em memória (com `envpsp_numeros.tsv`):
    - 6.302 tokens, e só 3215/4545 mudam.
    - Com o patch do HUD da A3, o envpsp = entrega do D1, exceto esses 2.
    - O envpsp montado sem o HUD difere da entrega só em 3133/3135, os 2 registros do próprio HUD.
  - T-8: 3215/4545 ficam fora das Dicas. A integração simulada mantém o T-2 e a v4; `t8_integrar_build_17dez.py` (verificação) OK.
  - Protegido em `AG/T2_APROVADO_17DEZ/`; reserva do 22NOV_aq. O D1 só muda num build novo; nenhuma ISO.
- **17/12 — T-3 apresentado** (`AG/T3_COMENTARIOS_CG2_17DEZ/LEIA-ME.md`): 『ＣＧコメンタリーその２』 aparece em 6 tokens.
  - "das CGs 2" no D1 3213 **e no D2 3253**; "de CG 2" no D1 4714/4716 e no D2 4765/4767.
  - O `ED` §3 tinha omitido o D2 3253.
  - Alternativas: A (recomendada; D1 3213 + D2 3253 → "Comentários de CG 2") / B / C. Nada aplicado; aguardando o Mike.
- **17/12 — T-3: alternativa A APROVADA e ENCERRADO** (`AG/PROMPT_MIKE_17DEZ_T3_APROVACAO_A_T4.md`): "Comentários de CG 2" nas 6 ocorrências.
  - Só o D1 3213 e o D2 3253 mudaram nos `envpsp.tsv` oficiais:
    - D1: sha256 35d2a554 → dc29433d;
    - D2: cbe52fdf → 40a2af42;
    - backups em `PF/_HISTORICO/T3_ENVPSP_D1_D2_17DEZ/`; script `AG/scripts/t3_aplicar_17dez.py`.
  - envpsp.dat em memória: só o token alterado muda.
    - O estado anterior, com o HUD, é igual à entrega do D1 (salvo T-2) e à EXP do D2 (0 diferenças).
    - T-2 preservado; T-8 sem conflito.
  - Registros: D1 `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv`; D2 `traducao/disco2/APROVACOES_EDITORIAIS_D2_INTERFACE.tsv` (novo,
    separado do registro de cenas do teste de estado do D2).
  - Protegido em `AG/T3_APROVADO_17DEZ/`; reserva do 22NOV_aq (2 linhas).
- **17/12 — T-4 apresentado** (`AG/T4_DISC2_BONUS_17DEZ/LEIA-ME.md`): o aviso existe no D1 3214 **e no D2 3254**.
  - 『データ連動特典』 em 14 tokens; só 3214/3254 = "Bônus de Integração".
  - "com o Disc 2" diverge do JP Ｄｉｓｃ２で ("no Disc 2").
  - Alternativas A / B (recomendada) / C; "Disc 2" mantido (20 tokens uniformes). Nada aplicado.
- **17/12 — T-4: alternativa B APROVADA e ENCERRADO** (`AG/PROMPT_MIKE_17DEZ_T4_APROVACAO_B_T5.md`).
  - Aviso D1 3214 / D2 3254: linhas 2–3 → "※Neste estado, fazendo a "Conexão de dados" no Disc 2," / "o "Bônus de conexão de dados"
    é liberado."; a 1ª linha (□) e "Disc 2" ficam.
  - sha256: D1 dc29433d → 656d4d89; D2 40a2af42 → c3df9080. Backups em `PF/_HISTORICO/T4_ENVPSP_D1_D2_17DEZ/`.
  - envpsp em memória: só 3214/3254 mudam; T-2, T-3 e T-8 preservados.
  - Registros D1/D2 (interface); `AG/T4_APROVADO_17DEZ/`; reserva do 22NOV_aq (2 linhas).
- **17/12 — T-5 (AG22) reapresentado** (`AG/T5_AG22_CAIXAS_ALTURA_17DEZ/LEIA-ME.md`; script `AG/scripts/t5_simular_caixas_17dez.py`).
  - Simulação calibrada nas capturas reais: fonte da ISO, fundo da captura com o texto removido por inpaint, ±3 px.
  - As linhas ficam em posições fixas (base 225/246/267) e o ampliado cresce para baixo.
  - Casos reais: 4 caixas (`_GSEN_0025A`@20, `_JDAI_0003A`@254/@528, `_FAYA_0030A`@130).
  - O `_GSEN_0016A`@57 = caixa normal (comparação no jogo). O critério "≤ 330" foi abandonado.
  - Recomendação: A (¶) nas 4; nada nas outras 3. Nada aplicado; aguardando o Mike.
- **17/12 — T-5: alternativas ¶/escala NÃO aprovadas; NOVO CRITÉRIO** (`AG/PROMPT_MIKE_17DEZ_T5_NOVO_CRITERIO_ESCALA_100.md`):
  todos os diálogos PT em 100 %, sem ampliação/redução; só diálogos; sem dividir caixas.
  - Levantamento e comparações em `AG/T5_ESCALA_100_17DEZ/LEIA-ME.md` (scripts `t5_levantamento_escalas_17dez.py` e
    `t5_comparacoes_escala_17dez.py`):
    - D1: nenhuma escala em diálogo (só o bloco de teste ほげほげ de `AASTARTPOINT`).
    - D2: 368 falas, 575 trechos, 77 escalas (40–300 %), iguais no JP, EN e PT.
  - A 100 % (simulado com o construtor):
    - 0 caixa nova e 0 a menos; 0 linha > 480; AG22 resolvido (10 casos, inclusive 3 novos);
    - 30 ＿ dispensáveis (27 iguais ao JP: manter; 3 a mais que o JP: tirar?).
  - JP simulado com `jpn0.pgf` (escala 0,75 medida na captura JP s60). A redução ainda não foi validada no jogo.
  - Nada aplicado; aguardando o Mike.
- **17/12 (≈21h10–21h30) — T-5 APROVADO: diálogos PT em 100 % nos dois discos**
  (`AG/PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md`):
  - Aplicado: 368 falas do D2 (135 cenas) sem ｛N：｝; 2 ＿ retiradas (FAYA_0006G@73, GSEN_0027E@80). KIFK_0015A@108 mantida
    (quebra do AG19; sem ela, 486 u).
  - Registros: backup `PF/_HISTORICO/T5_ESCALA_100_D2_17DEZ/`; 368 linhas T-5 no `APROVACOES_EDITORIAIS_D2.tsv`; cópia protegida
    `AG/T5_APROVADO_17DEZ/`; reserva 22NOV_aq (1 linha).
  - Testes: teste_estado_d2_pos_A6 TUDO OK (regra nova + elo EDIT com REG); área segura 37.166/37.166 (4 exceções do D2 retiradas);
    verificar 0/0.
  - Regressão nova: `testes/teste_dialogos_escala_100.py` TUDO OK. `teste_auditoria_d2.py`: itens T-5 OK; o fim quebra por falta de
    "AS 232 FALAS/" (falha anterior a esta etapa).
  - Pendente: capturas reais na ISO de teste consolidada do D2.
  - Em seguida: auditoria linguística geral D1+D2 (mesmo pedido; propostas só para conferência, nada aplicado).
- **17/12 (≈21h35) — auditoria linguística geral D1+D2, 1ª etapa** (mesmo pedido; `AG/AUDITORIA_LINGUISTICA_17DEZ/LEIA-ME.md`):
  - Varredura automática de 100 % (37.156 falas).
  - Leitura manual de 572 falas do D2: `_AKYO_0000A` inteira + as 368 do T-5.
  - **70 propostas** aguardando conferência (`PROPOSTAS.md`/`.tsv`; layout simulado: 0 caixa nova).
    - ALTA: L01 (exemplo @795), L23 (D1 AKYO_0038T@140), L24 (D1 BKIR_0107A@328), L28 (D2 _DSAO_0012A@108).
  - Normas para decisão: travessão (§4) e ponto final (§5).
  - Terminologia escolar coerente com o glossário (recomendação: manter).
  - T-6: 18 falas lidas, sem problema; aguardam aprovação.
  - GLOSSARIO e FORMATOS atualizados com a regra do T-5.
  - Nada aplicado.
  - Próximo: decisão do Mike sobre as propostas e normas; depois, leitura manual por lotes (prioridades no §1 do LEIA-ME).

### 17/12 (noite) — etapa 2 da auditoria linguística (10 pontos)
- Pedido salvo: `PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`. Material: `AUDITORIA_LINGUISTICA_17DEZ/etapa2/` (LEIA-ME por ponto) e o ZIP de conferência.
- T-5 confirmado pelo Mike (KIFK_0015A@108 mantida); conferência visual pendente na ISO consolidada.
- Teste/ferramenta históricos restaurados (6/6 sha256); `teste_estado_d2_pos_A6.py` TUDO OK; envpsp D1 656d4d89 / D2 c3df9080; cenas D1 sem alteração desde 01/11; entrega D1 1ea0b2ba.
- Nada aplicado; nenhuma ISO. Próximo: decisões do Mike (L0 do `PLANO_REVISAO_LINGUISTICA.md`): 80 propostas, 60 de pontuação, norma do travessão, reticências R-A/B/C, níveis escolares A/B/C, T-6; depois L1 (aplicação com registro) e L2 (D2 sem revisão documentada, 1.902 falas).

### 22/12 — retomada na nuvem; etapa L1, lotes 1 e 2
**22/12/2026 — PROJETO RETOMADO (modo nuvem, ramo `arquivo-completo`; pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_22DEZ_RETOMADA_NUVEM_LOTES_1_2.md`).**
A suspensão de 17/12 está encerrada e a ordem de apagar arquivos locais não vale mais. **Etapa L1, lotes 1 e 2: 119 falas aprovadas em 17/12
aplicadas ao fonte** (50 propostas + 18 do T-6, agora ST ok + 51 de pontuação final; D1 16, D2 103):
`traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/aplicacao/LEIA-ME.md`. Testes sem jogo OK; **pendente na etapa local**: OBJ em memória
(`teste_estado_d2_pos_A6.py` e `teste_dialogos_escala_100.py` completos). Nenhuma ISO; entrega do D1 intocada. **Próximo: lote 3** (17 propostas + 5 de
pontuação a reavaliar, para aprovação do Mike) → L2 (1.901 falas do D2, 1.862 em BKIR) → L5 (travessão e reticências R-A).

### 22/12 — lote 3 preparado, aguardando aprovação
26 falas (22 a reavaliar + 4 novas ligadas a elas): 24 a alterar, 2 a manter. Nada aplicado. `AUDITORIA_LINGUISTICA_17DEZ/lote3_22dez/CONFERENCIA_LOTE3.md`; entrada do aplicador pronta e simulada (0 recusadas).

### 22/12 — lote 3 aprovado e aplicado; etapa L1 concluída no fonte
A suspensão de 17/12 está encerrada e a ordem de apagar arquivos locais não vale mais. **Etapa L1 CONCLUÍDA NO FONTE: lotes 1, 2 e 3 = 143 falas aprovadas
e aplicadas** (119 + 24 do lote 3, aprovado em 22/12; D1 18, D2 125; ST ok só nas 18 do T-6): `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/aplicacao/LEIA-ME.md`.
Testes sem jogo OK; **pendente na etapa local**: OBJ em memória (`traducao/AUDITORIA_GLOBAL_06DEZ/ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md`). Nenhuma ISO; entrega do D1
intocada. **Próximo: L2** (leitura JP × PT de 1.901 falas do D2, 1.862 em BKIR; autorizada em 17/12) → L5 (travessão e reticências R-A).

### 22/12 — L2, bloco 1 lido; propostas aguardando aprovação
- `_BKIR_0000A` a `_BKIR_0010A`: 889 falas + 11 títulos lidos contra o JP. 37 propostas (17 médias, 20 leves; nenhum erro grave), 101 falas separadas para revisão humana, 10 travessões para o L5.
- `AUDITORIA_LINGUISTICA_17DEZ/L2_22dez/bloco1/CONFERENCIA_L2_BLOCO1.md`; entrada do aplicador simulada (37 aceitas, 0 recusadas). **Nada aplicado.**
- Próximo: decisão do Mike; depois `_BKIR_0011A` em diante (1.012 falas restantes, contando as 39 soltas).

### 22/12 — L2, bloco 2 lido; blocos 1 e 2 aguardam aprovação conjunta
- `_BKIR_0011A` a `_BKIR_0018A`: 500 falas + 8 títulos lidos. 13 propostas (L2-38 a L2-50; 7 médias, 6 leves), 92 falas separadas para revisão humana, 15 travessões para o L5 (2 já corrigidos em propostas).
- `AUDITORIA_LINGUISTICA_17DEZ/L2_22dez/bloco2/CONFERENCIA_L2_BLOCO2.md`. Entradas dos dois blocos juntas simuladas: 50 aceitas, 0 recusadas. **Nada aplicado.**
- Mike pré-aprovou as médias 01–04, 08–12 e 14–17 do bloco 1, para aplicar só no lote conjunto.
- Ao aplicar a L2-44 (título de `_BKIR_0016A`), mudar também o envpsp 5137 do D2 e o registro de interface.
- Restam 512 falas: `_BKIR_0019A` a `_BKIR_0025A` (473) + 39 soltas.

### 22/12 — L2: blocos 1 e 2 aplicados; bloco 3 lido, aguardando aprovação
- Aplicadas 50 falas (item `L2_B12`) + envpsp 5137 do D2; commit 965d3b40. L2-41 mantida com "o senhor" (a Ayase usa em 9 falas da cena). Testes da nuvem OK.
- Bloco 3 (`_BKIR_0019A` a `_BKIR_0025A` + 39 soltas): 18 propostas, L2-51 a L2-68 (1 grave, 5 médias, 12 leves); 76 separadas. Simulação: 18 aceitas, 0 recusadas. **Nada aplicado.**
- Consolidado: `AUDITORIA_LINGUISTICA_17DEZ/L2_22dez/LEIA-ME.md`.
- Próximo: aprovação do bloco 3 e decisão do Mike sobre L3, L4 e L5. Etapa local (OBJ em memória) continua pendente e agora cobre também o L2.

### 22/12 — L2 encerrado no fonte; L5 levantado, aguardando aprovação
- Bloco 3 do L2 aprovado e aplicado (18 falas, item `L2_B3`, commit 9a25d42d); testes da nuvem OK.
- L5: 3.480 falas propostas (A 2.911, B 135, C 434) em `AUDITORIA_LINGUISTICA_17DEZ/L5_22dez/`. Simulação: 0 recusadas. **Nada aplicado.**
- Próximo: aprovação do Mike → aplicar os lotes C, B e A com `ling_aplicar_17dez.py --sem-obj`, criar a regressão, rodar os testes. Depois: títulos, D1 (176 falas), L3 e L4.

### 22/12 — L5 aplicado ao fonte (lotes A, B e C)
- 3.480 falas, 0 recusadas (itens `L5_A`, `L5_B`, `L5_C`). Testes da nuvem OK; regressão nova `testes/teste_pontuacao_travessao_reticencias.py`.
- Pendente do Mike: lote D (11 falas), 4 títulos, `_GSEN_0022A`@52, 176 falas do D1 com "......", e a decisão sobre L3 e L4.
- Pendente na etapa local: OBJ em memória (L1, L2 e L5) com `AG/ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md`.

### 22/12 — L5: lote D e 4 títulos aplicados; levantamento do D1
- Item `L5_D`: 11 falas e 4 títulos do D2 (cena + envpsp). Testes da nuvem OK; teste permanente com regra nova para os títulos e 196 exceções.
- `_GSEN_0022A`@52 pré-aprovada: aplicar na etapa local com `--caixas` (opção nova do aplicador, ensaiada com OBJ sintético).
- **Correção antes da etapa local:** o `v_obj` do `teste_estado_d2_pos_A6.py` usa a posição no OBJ montado; com as caixas extras, acusaria falas sem erro. Usar
  `AG/scripts/teste_estado_d2_indice_22dez.py` (importa o teste sem alterá-lo; ensaio sintético OK; com o RES.DAT ainda não rodou).
- Aguardam o Mike: D1 lotes E (113), F (6), G (19); 198 falas com "——"; L3 e L4 sem autorização.

### 23/12 — L5: lotes E, F e G aplicados ao D1; travessão duplo lido uma a uma
- 138 falas do D1 aplicadas (itens `L5_E`, `L5_F`, `L5_G`). Teste permanente nos dois discos, 263 exceções. Testes da nuvem OK.
- Travessão duplo: 301 falas classificadas; aguardam o Mike o lote H (186) e o lote I (18 dúvidas). Depois disso: regra nova no teste permanente, etapa local e decisão sobre o L3.

### 23/12 — L5 encerrado no fonte (lotes H e I)
- Travessão duplo: 203 falas aplicadas (itens `L5_H`, `L5_I`); regra V5 na regressão permanente (303 exceções). Total do L5: 3.832 falas. Testes da nuvem OK.
- Falta: etapa local (`ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md`, com `_GSEN_0022A`@52). L3 e L4 só com autorização do Mike.

### 23/12 — L3 iniciado (só leitura e propostas)
- 15.338 falas do D2 em 15 blocos por rota: `AUDITORIA_LINGUISTICA_17DEZ/L3_23DEZ/` (`LEIA-ME.md`, `MAPA_L3.tsv`).
- Bloco 1 (fim da rota Kirino, 832 falas) lido: 43 propostas (8 médias, 33 leves, 2 títulos com envpsp), 61 falas separadas. Nada aplicado.
- Próximo: decisão do Mike sobre o bloco 1; depois, bloco 2 (Kuroneko, 1.254 falas).

### 23/12 — L3: bloco 1 aplicado, bloco 2 lido
- Bloco 1: 43 unidades aplicadas ao fonte (item `L3_B1`), 2 títulos também no envpsp do D2 (5193, 5197). Testes da nuvem OK; nada visto no jogo.
- Bloco 2 (rota Kuroneko, 1.254 falas) lido: 27 propostas (1 grave, 6 médias, 19 leves, 1 título com envpsp 5265), 213 falas separadas. Nada aplicado.
- Próximo: decisão do Mike sobre o bloco 2; depois, bloco 3 (Saori, 1.117 falas). Para o bloco 8: `_FAYA_0002A`@170 tem o mesmo caso das L3-04 e L3-47.

### 23/12 — L3: bloco 2 aplicado; parado antes do bloco 3
- Bloco 2: 27 unidades aplicadas ao fonte (item `L3_B2`), 1 título também no envpsp do D2 (5265). Testes da nuvem OK; nada visto no jogo.
- O Mike aprovou só o bloco 2: o bloco 3 (Saori, `_DSAO_0000A` a `_DSAO_0016A`, 1.117 falas) só começa com autorização.
