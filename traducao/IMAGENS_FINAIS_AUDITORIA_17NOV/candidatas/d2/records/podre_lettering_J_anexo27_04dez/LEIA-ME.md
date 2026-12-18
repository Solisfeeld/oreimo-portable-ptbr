# ORN149 PODRE — J reposicionada pela referência do Mike (anexo 27, Paint, 04/12) — EXPERIMENTAL, NADA FORMALIZADO

**Estado.**
- Candidatas **A27** e **A27b**, sem aprovação registrada.
- Depois desta rodada, o Mike pediu para refazer o **pé do P**, que termina em cunha. A versão com o pé novo é
  `../podre_lettering_J_A27_peP_04dez/`, e esta pasta fica como base dela (o "P atual").
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs e builds intocados.
- Pequeno e cut-in: SIMULAÇÕES. PPSSPP: não testado.

## Referência

`REFERENCIA_anexo27_Mike.png`, cópia de `referencias_mike/ORN149_ref_J_posicao_anexo27_04dez.png` (sha256 582bc256…).
- É uma captura a 3× exatos, com origem (8, 7). Foi alinhada pela personagem (erro médio 2,5 níveis).
- Posição medida em relação à J, com ajuste sub-pixel de translação + escala:

| | baixo | lado | escala | posição inteira adotada |
|---|---|---|---|---|
| lettering (as 5 letras juntas) | 2,90 px | 0,94 px para a direita | 1,00 | **3 px abaixo, 1 px à direita** |
| caveira | 0,97 px | 1,4 px para a esquerda | 1,00 | **1 px abaixo, 1 px à esquerda** (erro 14,7, contra 18,6 com 2 px à esquerda) |

## Variantes

| Variante | Caveira | ícone sha256 | md5 |
|---|---|---|---|
| **A27** | 1 px abaixo, 1 px à esquerda (a posição da referência) | 29b63e9027828af28eb848199edff02d8d2e0080cb2df8126dfea7821f2dc7c0 | 90d3d88af1cdac89d1b17077cd821fd9 |
| A27b | 1 px abaixo, 2 px à esquerda | 6a9a100f781c5a381731040188e4ba9fc13cf3551bf04d380afb9c537e08c6d9 | 72aec6c21fd86852e3d6df7d2345d380 |

## Geração

A mesma de `podre_lettering_J_refino_04dez.gera`:
- o lettering da J é transladado;
- a caveira é movida na cena do compositor;
- o render é o da J.

**Acabamento único: a ponta do O.** Ela fica a 1,6 px da caveira, dentro da faixa que o compositor reserva em volta dela. Nesses px
(fundo vermelho uniforme) os valores vêm da J transladada, e o O fica igual ao da J.

## Medidas (A27)

- P: 1,19 px da cabeça, nada recortado.
- Caveira: 4,12 px da personagem e 2,24 da cópia EN, mais longe da mão que na J (3,61). Distância ao O 1,62 px e ao D 6,45 px.
- Margem do E: 4,5 px.
- Personagem, cópia EN e junção idênticas à J.
- 256 cores; ciclo GIM ok nos três formatos.

## Folhas

`folhas/Ja27_1`…`_6`: referência × candidatas a 3×, 6× e 12× (junção e caveira), 1×, simulações, sobreposição e tabela.
