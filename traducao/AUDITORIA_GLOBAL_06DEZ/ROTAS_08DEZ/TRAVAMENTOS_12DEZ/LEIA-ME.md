# Travamentos do emulador isolado — estatística (§7 do complemento de 12/12/2026)

Só leitura dos registros que já existiam. Nenhum teste novo, nenhuma configuração alterada.
Script: `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_travamentos_12dez.py` → `sessoes_piloto.tsv` (uma linha por sessão de piloto:
disco, erro, lote, tempo de jogo até o último evento, tipo do último evento, cena@bloco).

## Números medidos (sessões `testes/visuais/etapaE_*/s*/piloto_log.tsv`, até o s112)
- 130 sessões de piloto: D1 91, D2 39. Com erro de tempo do piloto (`TimeoutError`, jogo parado): **37** (D1 33, D2 4).
- Tempo de jogo somado nessas sessões: D1 33,7 h → **0,98 travamento por hora**; D2 6,4 h → 0,63 por hora (só 4 casos: a diferença
  entre os discos não é conclusiva).
- Tempo até o travamento: de 0 a 36,6 min (mediana 10,3 min). Não depende de partida longa.
- Momento: 23 durante o avanço de texto (`ciclo_parado`), 10 logo na entrada de uma cena (bloco 1), 4 durante vídeo.
- Posição: 34 posições diferentes entre os 37 casos (uma sem cena registrada). Só 3 se repetiram, cada uma duas vezes (`AKYO_0000A`@1 no vídeo inicial,
  `AKYO_0035A`@1, `AKYO_0080A`@1), e as mesmas posições passaram sem travar em outras tentativas (ex.: o r1 do s109 passou pelo
  `AKYO_0035A`@1). **Não há ponto do jogo que trave de forma reprodutível**: é falha aleatória do emulador isolado, não defeito da
  tradução nem da ISO.

## Impacto e decisão (proporcional)
- Desde o save periódico (600 s, `salvar_a_cada_seg`) e a retomada pelo save do jogo, cada travamento custa reabrir o emulador e
  carregar o último save: no máximo ≈ 10 min de jogo refeito, em vez da partida inteira. s108: 3 travamentos, todos recuperados; s110:
  nenhum. Com o `d1_lote.sh` v7, uma rota que falhe 4 vezes fica marcada e o lote segue.
- Com esse custo, não vale abrir uma investigação de configuração agora. Se a taxa subir ou uma posição passar a travar sempre, o próximo
  passo é **um único teste de variável**: o mesmo trecho (ex.: entradas de cena do D1) com uma só opção de E/S do emulador alterada na
  configuração isolada, comparando a taxa por hora. A entrada de cena (10 de 37) e o vídeo (4) sugerem leitura de disco, mas é hipótese,
  não conclusão.
