# Ajuste fino 17/11 — cut-ins / emblemas (candidatas isoladas; NADA integrado)

Pedido do Mike (17/11), sem reabrir o desenho do "Pegou!" e sem mexer no que estava certo. Base = a rodada 1 da propagação
(`../candidatas/`). Lista completa (corrigidos e intactos, com md5/sha256): `AJUSTE_FINAL_LISTA.tsv`. Folhas: `folhas/`.

## 1. LUTAR / DEFENDER do tamanho do kana JP — `emblema/`, cut-ins `candidatas/D2/CUT_ORN153.png`, `CUT_ORN154.png`

* Medido: kana JP (たたかう / ぼうぎょ) = **14 px** de altura, y 57–70; PT atual (emblema v2) = 16 px, y 55–70 (a v2 repetia uma
  linha de haste) → por isso parecia maior.
* Candidata: a mesma fonte de pixel (módulo 2 px), **7 linhas = 14 px, na faixa do kana (y 57–70)**, mesmo centro horizontal,
  mesma sombra, moldura e transparência (funções de `emblema_d2.py` sem alteração; `scripts/emblema_14px.py`). Largura das
  letras inalterada (LUTAR 50 px; DEFENDER 78 px — 8 letras contra 4 kana).
* Mesma correção nos ícones do emblema (`image_ornament` 128×128 = base do cut-in, e `image_main` 64×48), para o texto ser o
  mesmo nas três texturas.
* Folhas `B_lutar_defender.png`, `B_lutar_defender_zoom.png` (guias azuis: topo e base do kana).

## 2. Posição do "Pegou!" — referência: a v4 ("versão do meio")

* Conferidos os 119 contra a v4, pixel a pixel (`scripts/conferir_posicao_vs_v4.py` → `../validacao/POSICAO_vs_v4_D{1,2}.tsv`):
  * **D2 (56)**: faixa vertical idêntica à v4 (y 80–124) em todos; x: +1 px (centralizado no "Get!", como a amostra 113
    aprovada) → **já estavam certos; intactos**. (Os 117/118 deslocados da folha que o Mike mandou eram da 1ª passada e já
    tinham sido corrigidos nesta rodada.)
  * **D1 padrão (59)**: topo do "Pegou!" = topo da v4 (y 77; a v4 só é 2 px mais alta porque o "g" dela descia abaixo do
    "Get!") → mesma posição das amostras 05/10 aprovadas → **intactos**.
  * **D1 23, 28, 29, 57** ("Get!" JP mais baixo, y 81–124): a v12 estava 1 px (29: 2 px) acima — o limite de quadro da v12 a
    empurrava. **Corrigidos**: topo no topo do "Get!"/v4 (y 81–124), a sombra encosta na borda de baixo e é cortada como a do
    próprio "Get!" JP desses cut-ins (que vai até a linha 127). A composição dava a volta com a sombra para o topo do quadro
    (deslocamento circular) — detectado na validação e corrigido (linhas 0–5 = base). Camada da letra idêntica.
* Folha `A_posicao_D1.png` (JP | v4 | rodada 1 | nova; guias azuis na faixa do "Get!").

## 3. Emblema dos dois abraçados (D2 ORN118 / CUT_ORN118) — VERSÃO INGLESA ORIGINAL, sem alteração

Decisão definitiva do Mike (17/11): `orn118/DECISAO_EN_ORIGINAL.md`. Ícone e ícone pequeno = texturas EN originais (0 px de
diferença); cut-in = "Pegou!" v12 sobre o ícone EN original. Rejeitadas (só registro): "Amor/AMOR" (`_DESCARTADO_AMOR/`) e "LOVE"
girado para a inclinação JP (`orn118/_REJEITADA_inclinacao_jp/`). Folha: `../proporcoes/folhas/A_love_EN_restaurado.png`.

## Validação

* **Defeito achado no teste e corrigido**: na 1ª montagem da ISO de teste, os ícones ORN118 (128 e 64×48) passavam de 256 cores
  (o alfa JP era restaurado DEPOIS do mapeamento de paleta e criava combinações novas) e o encoder os requantizava (5.385 e 746 px
  ≠ PNG). Agora cada pixel recebe só cores da paleta JP com o MESMO alfa do JP → 251 e 246 cores, alfa = JP, ciclo GIM 0 px nas
  6 texturas de ícone (ORN118/153/154, 128 e 64×48) e nos 7 cut-ins.

`candidatas/VALIDACAO_D{1,2}.tsv`: 7/7 com camada da letra e contorno idênticos ao mestre, ciclo GIM (P8) 0 px, paleta ≤ 256,
fundo = base. D1 23/28/29/57: "corte" = só a última linha da sombra na borda de baixo (como o "Get!" JP). PPSSPP: ver
`../validacao/TESTES_PPSSPP_V12.tsv` (V12A).

**Nada integrado. O manifesto de pré-integração (oficial e a cópia v12) continua apontando para a rodada 1; os 7 cut-ins + 6
ícones daqui entram só se o Mike aprovar.**
