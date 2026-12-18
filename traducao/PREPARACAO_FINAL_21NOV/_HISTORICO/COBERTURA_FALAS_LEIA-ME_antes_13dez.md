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
