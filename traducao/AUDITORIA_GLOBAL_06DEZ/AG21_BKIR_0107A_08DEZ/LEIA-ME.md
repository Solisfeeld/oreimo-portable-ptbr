# AG21 — janela de Record do `BKIR_0107A` (D1): o que cada entrada faz (item 4 do pedido de 08/12/2026). NADA ALTERADO

Fontes: OBJ do JP extraído, OBJ da entrega (`entrega/Oreimo_Disco1_PTBR.iso`, só leitura) e da EXP do D1
(`build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`); simulador `AG/scripts/rotas_estatico_08dez.py` (semântica no
`ROTAS_08DEZ/LEIA-ME.md` §1; com `--iso=` sobre a entrega e a EXP → `ROTAS_08DEZ/D1_ENTREGA/` e `D1_EXP/`).

## 1. A cena
`BKIR_0107A` (rota Kirino do D1). A Kirino humilha a Saori e a Kuroneko na frente do Kyousuke (blocos 206–213). Janela 214 (Record 27,
2 falas) e, logo depois, a janela 217 (Record 28), que fica aberta enquanto passam as falas 218–221 (「おい、桐乃止めろって…」…).
Três saídas (JP):
- **nenhum Record:** 218 → … → 403 = salto (703) para **`BKIR_0140E`** (72 falas);
- **Record 27 na janela 214:** 404 → … → 464 = salto para **`BKIR_0109E`**;
- **Record 28 na janela 217:** 465 → 「それが今の……新しい自分とやらの本音なのか？」 (466) → ramo de 31 falas → 615 (1300 modo 5,
  Record 28) → 617 = salto para **`BKIR_0150E`**.
- O O.R.E. 28 é obtido em `BKIR_0105A`@60 (mesma partida, duas cenas antes).

## 2. As duas entradas (Record, destino, nº de falas em que é aceita)
| versão | entrada 1 | entrada 2 | efeito de usar o O.R.E. 28 |
|---|---|---|---|
| JP | (28, 465, **0**) | (28, 465, **4**) | ramo 466–615 → `BKIR_0150E` |
| entrega D1 | (28, 466, **0**) | (28, **465**, **4**) | 465 da entrega = o salto 703 do fim do ramo do Record 27 → vai **direto ao `BKIR_0109E`** (o destino do Record 27, sem nenhuma fala); o ramo do Record 28 inteiro some e o `BKIR_0150E` não vem por aqui |
| EXP D1 | (28, 466, 0) | (28, 466, 4) | igual ao JP (o PT tem 1 bloco a mais antes, por isso 466) |

- **Entrada 1 (contagem 0):** exibida, mas nunca aceita, nas três versões. É inerte (resto do roteiro original); corrigi-la ou não
  muda nada no jogo.
- **Entrada 2 (contagem 4):** a única que funciona. Condição: ter o O.R.E. 28 e usá-lo durante as 4 falas seguintes à janela.
- **Não é divergência de tradução** (o texto das falas está certo nas duas ISOs). É **divergência funcional** da entrega: o
  remapeamento antigo do 1301 (corrigido no construtor em 17/11, M7) errou o destino da entrada ativa. **As duas entradas não são
  duplicadas por engano:** representam a mesma ação, e só a 2ª é ativa. Nada há a mudar no recurso; a EXP já está certa.
- Efeito medido: falas alcançáveis do `BKIR_0107A` — JP 166/166, **entrega 136/167 (31 inalcançáveis)**, EXP 167/167. O
  `BKIR_0150E` continua alcançável na entrega por `BKIR_0125A`. O ramo não tem CG do Álbum.

## 3. As outras 3 cenas da correção M7 (`CKUR_0178A`, `EMAN_0015A`, `EMAN_0041A`)
Na entrega, os destinos estão certos; só o número de falas em que a janela fica aberta difere em ±1 (por causa das caixas do PT):
`CKUR_0178A`@33 4 (JP/EXP 3); `EMAN_0015A`@161 5 (EXP 6); `EMAN_0041A`@94 6 (EXP 7). Não muda o caminho. O AG21 é o único destino
errado.

## 4. Reprodução no jogo
- **EXP — reproduzido em jogo normal (08/12/2026, 15h22, sessão s90r5, plano `ROTAS_08DEZ/planos_piloto/d1_16_AG21_EXP_BKIR_0107A_rec28.json`):**
  partida da rota Kirino desde o Novo jogo, O.R.E. 28 obtido no `BKIR_0105A` e usado na janela 217 do `BKIR_0107A` (captura "USOU!!"
  `testes/visuais/etapaE_08dez/s90r5/capturas/BKIR_0107A_217_record_3usou_a.png`/`_b.png`). O jogo seguiu para o índice PT 467 (= JP @466
  「それが今の……新しい自分とやらの本音なのか？」, início do ramo de 31 falas), passou pelo PT 603 e terminou em `BKIR_0150E`: 74/74 cenas do
  roteiro, nenhuma fora dele (`PARTIDAS_JOGO_NORMAL.tsv`, linha `s90r5/d1_16_…`; checkpoint `build/checkpoints/D1_ROTAS_08dez_d1_16_AG21_EXP_BKIR_0107A_rec28`).
- **Entrega — REPRODUZIDO em jogo normal (s110, 12/12, 05h23–06h01).**
  - Plano `arv_d1_AG21_ENTREGA_BKIR_0107A_rec28.json`: mesma rota e ações do `d1_AG21_ENTREGA_…`, mais o save periódico do próprio
    jogo. O s109, sem save, parou depois de 4 travamentos aleatórios do emulador; no s110 não houve travamento.
  - As 13 ações foram feitas, até o O.R.E. 28 na janela 217 (capturas `testes/visuais/etapaE_08dez/s110_d1r1/capturas/BKIR_0107A_217_record_2usar_*`
    e `_3usou_*`).
  - **Em menos de 1 s o jogo trocou para `BKIR_0109E`** (log do piloto: ação às 2028,5 s, cena `BKIR_0109E` às 2029,3 s), sem passar
    pelo ramo de 31 falas, exatamente como previsto. Na EXP, o mesmo ponto vai a PT 467 → `BKIR_0150E`.
  - Cenas: as 73 primeiras são iguais ao roteiro; só o fim difere (`BKIR_0109E` × `BKIR_0150E` da rota correta). Linha
    `s110/d1r1_arv_d1_AG21_…` de `RT/PARTIDAS_JOGO_NORMAL.tsv`; checkpoint `build/checkpoints/D1_ROTAS_08dez_arv_d1_AG21_ENTREGA_BKIR_0107A_rec28`.
  - A entrega só foi lida: md5 53eab298… igual antes e depois. O cartão isolado do D1 foi restaurado do checkpoint
    `D1_ROTAS_08dez_arv_d1_39_GIFG_0035E` (12/12 sha256 conferidos); cartão do D2 inalterado.
**Decisão do Mike:** só "se e quando" o D1 será reconstruído; a EXP já tem a correção.
