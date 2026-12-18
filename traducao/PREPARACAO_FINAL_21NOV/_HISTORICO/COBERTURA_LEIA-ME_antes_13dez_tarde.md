# Cobertura por FALA das partidas normais (12/12/2026) — pedido de 12/12, complemento item B

**Pergunta:** os 64 fins vistos em jogo normal cobrem todo o texto? **Não.** Os fins são cenas; dentro delas há ramos (janelas de
Record não usadas, réplicas não dadas, condições, variantes inteiras de cena) que nenhuma partida atravessou.

## Método (só leitura; nada no jogo, nas ISOs ou na tradução mudou)

1. `scripts/rotas_cobertura_blocos_12dez.py` repete cada partida registrada em `PARTIDAS_JOGO_NORMAL.tsv` sobre os OBJ do JP. A
   estrutura é igual à das EXPs (E11: 0 erro de salto/opção). A repetição usa as decisões registradas (Records usados, réplicas) e só
   aceita caminhos que reproduzem a sequência de cenas vista no jogo. A da entrega (s110) fica de fora, porque o AG21 muda o BKIR_0107A.
   - Regras do jogo usadas, conferidas no traço: a fala seguinte a uma janela de Record ou a um balão de réplica é exibida com a
     janela aberta, e o salto vem depois dela. A janela aceita o Record por n falas, e o piloto, no modo pular, às vezes o usa algumas
     falas depois.
2. **Validação independente:** as **37.816** posições (cena, bloco PT) que o piloto leu na memória do jogo durante as partidas
   foram convertidas para o JP (pelas âncoras = blocos de controle). **0 ficaram fora** do caminho repetido; 14 são falas exibidas com
   uma janela usada (regra acima).
3. `scripts/rotas_alcance_falas_12dez.py`: falas **alcançáveis** pelo mapa estático, com os mesmos cenários do `rotas_estatico_08dez.py`.
   Consistência: no D1, 0 fala coberta fora do mapa. No D2, as 758 fora do mapa são todas dos `_JDAI` (só abrem pelo menu Extras,
   fora do mapa a partir do Novo jogo).
4. `scripts/rotas_cobertura_max_12dez.py`: plano guloso das partidas que mais cobrem. Cada partida vai do Novo jogo a qualquer 705,
   com o cartão no estado atual. O ganho é **estimativa** do mapa estático (no D1 por intervalos: pode superestimar). O que vale é
   a cobertura medida depois, pela repetição das partidas feitas.

## Resultado (antes das partidas de cobertura)

| | D1 | D2 |
|---|---|---|
| falas do JP (sem `_AASTARTPOINT`) | 18.475 | 18.681 |
| cobertas pelas partidas normais | 15.938 (86,3 %) | 15.670 (83,9 %) |
| fora | 2.537 em 261 trechos de 118 cenas | 3.011 em 159 trechos de 87 cenas |
| — das quais alcançáveis no mapa | 2.420 | 2.769 |
| — não alcançáveis no mapa | 117 | 242 (inclui `_JDAI`, medidos por captura: 859/878) |
| partidas de cobertura planejadas (ganho ≥ 20 falas) | 11 (cobririam ≈ 2.266) | 13 (cobririam ≈ 2.708) |

Arquivos:
- `por_partida.tsv`: cada partida, com falas cobertas, ambiguidades e traço conferido.
- `lacunas_D{1,2}.tsv`: cada trecho não coberto, com a entrada (janela/réplica/condição/salto) e a 1ª fala JP.
- `por_cena_D{1,2}.tsv`: falas e não cobertas por cena.
- `falas_alcancaveis.tsv`.
- `ROTAS_D{1,2}_COBERTURA_MAX.tsv` e `_RESTO.tsv`: plano guloso e o que sobra.
- `roteiros/`: uma linha por partida, entrada do `rotas_plano_piloto_08dez.py`.
- Planos: `RT/planos_piloto/cob_d1_NN_*.json` (D1, com save periódico) e `rota7_EMAN_0029E_sem_oculos.json` (D2).

**Maior lacuna:** a rota da Manami no D2 tem 1.602 de 3.343 falas nunca exibidas.
- Quase todas formam a 2ª cópia das cenas `_EMAN_0005A`…`_EMAN_0030E` (variante "sem óculos", part[85] = 1), atribuída no
  `_EMAN_0004A`@236 quando se usa o Record 32 「メガネ無しの麻奈実」 na janela @191.
- A partida s85 não o usou. A mesma variante grava sis[5] = 1 no GOOD END e abre a variante 2 do `_JDAI_0003A`.
- Partida dedicada: s112 (`rota7_EMAN_0029E_sem_oculos`).

Ambiguidades: em 67 partidas há condições sobre variáveis do sistema que o registro não fixa. Os dois lados reproduzem as
mesmas cenas, e as falas que diferem entre os lados (incertas) NÃO contam como cobertas.

## Resultado depois das partidas de cobertura (13/12/2026)

Partidas feitas:
- s112: Manami sem óculos;
- s120: 11 partidas cob_d2; a cob_d2_01 ficou bloqueada por um defeito do piloto, já corrigido, e será repetida;
- s122: 11 partidas cob_d1.

Repetição (com a correção dos Records do D1, abaixo): **98 partidas; 96 OK; 2 inconsistentes** (as antigas: s79b/2 e a Conexão s99,
que não tem lista de cenas). **Traço: 41.988 posições conferidas, 0 fora.**

| | D1 | D2 |
|---|---|---|
| falas do JP (sem `_AASTARTPOINT`) | 18.475 | 18.681 |
| exibidas em jogo normal (repetição das partidas) | **16.661** | **18.252** |
| fora | 1.814 em 185 trechos de 93 cenas | 429 em 27 trechos de 17 cenas |
| — `_JDAI` (vistos por captura, abaixo) | — | 240 |
| — de jogo normal, alcançáveis no mapa | ≤ 1.697 (mapa por intervalos: limite superior) | 187 (mapa exato) |
| — não alcançáveis no mapa | 117 | 2 |

Não dou percentual do D1 como "do alcançável": o universo alcançável dele ainda não está determinado com exatidão (ver abaixo).

**Cenários extras (`_JDAI`), medidos por captura caixa a caixa:**
- **998/998 caixas vistas e conferidas contra o PT.** O denominador real é 998, não 878: 878 = 6 heroínas + Manami variante 1, e
  a variante 2 da Manami tem 120 caixas.
- As 20 falas curtas que faltavam estão na folha `JDAI_falas_curtas_capturas_12dez.png`, e a variante 1 @122/@154 foi capturada na
  s121.
- Os `_JDAI` correm em **modo auto forçado pela cena** (o bloco 1500 existe só nas cenas T e nos `_JDAI`). Falas curtas avançam em
  ≈ 1 s. A captura usou `observar` a 0,3 s (0,15 s no `_JDAI_0006A`) e manteve os buffers `_b`; numa das falas, só o `_b` tinha a
  caixa.

**Correção dos Records do D1 (13/12).**
- **Achado:** no D1, a janela de Record só aceita Records obtidos **na partida**; o Novo jogo começa sem nenhum. O planejador e a
  repetição supunham os 64 Records do cartão.
- **Consequência:** 8 das 11 partidas cob_d1 caíram em `LAKA_0000`. O Record de `AKYO_0145A`@198/@401 (afeição da heroína) e o de
  `AKYO_0183A`@47 não serviram.
- **Prova:** reexecução exata sem Records herdados, 11/11 fins iguais ao jogo; com eles, 3/11.
- **Repetição corrigida:** aplica só Record obtido na partida. Antes contava o ramo do Record (as 73 posições do traço "fora" eram
  isso).
- **Planejador do D1 corrigido:** começa sem Records e trabalha por heroína, com grafo exato projetado e reexecução exata de cada
  partida.
- **Enumeração exata completa do D1, medida:** 5.687.595 estados, 654 s, os 34 fins; o grafo do planejador não cabe na memória
  sem a projeção.
