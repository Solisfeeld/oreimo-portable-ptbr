# ORN149 PODRE — disposição das letras pelo anexo 24 (03/12) — CANDIDATA, não formalizada

Base: `podre_lettering_anexo23_03dez/ORN149_ornament_anexo23.png` (sha256 e93fae7e…), a candidata mais recente; o anexo 24 foi
feito sobre ela (fora das letras, rms 0,54). Referência: `IF/referencias_mike/ORN149_ref_lettering_anexo24_03dez.png` (569×451,
sha256 a65bb38f…; fundo cinza 128 = transparência). Script: `scripts/podre_lettering_anexo24_03dez.py`;
folhas: `scripts/folha_podre_lettering_anexo24_03dez.py`.

## Resultado
`ORN149_ornament_anexo24.png` — sha256 96185d67667e882da57a85cd8c041ebc6205175ad8c8ed95505d2218430b3b83.
128×128, P8 de 256 cores (247 da base + 9 vagas), transparente (255,255,255,0) em 2926 px, ciclo GIM formato 5 idêntico.
1271 px alterados (y 16–67, x 61–127); fora da região, idêntico à base byte a byte.

## Registro
Recorte ≈6× do ícone (sx 6,008, sy 6,000, tx −206,7, ty −25,5); partida pelos centroides do P e da caveira, ajuste pela vermelhidão
R − G fora das letras.

## O que o retoque mudou em relação à candidata do anexo 23 (θ > 0 = anti-horário)
P +0,04 / +0,02 px, −0,47° (ruído) · O −9,59° (volta à inclinação aprovada) · D −0,28 / +0,31 px, +0,72° ·
R −0,42 / −0,21 px, −4,89° · E −2,91 / +5,72 px, −5,38°.

## Transformação aplicada (a partir das máscaras 8× aprovadas, antes do anexo 23 — uma única reamostragem)
| letra | modo | dx | dy | θ |
|---|---|---|---|---|
| P | intacta | 0 | 0 | 0 |
| O | intacta (medido −0,02 / −0,04 px, +0,58°) | 0 | 0 | 0 |
| D | translação inteira 8× (medido −0,03 / −0,58 px, +0,67°) | 0 | −0,625 | 0 |
| R | rotação + translação (1 reamostragem) | +0,02 | +0,16 | +5,43° |
| E | translação inteira 8× (medido −0,47 / +1,32 px, −0,23°) | −0,5 | +1,375 | 0 |

* Limiar de ângulo 0,75°: no mesmo ajuste, o P, que não foi mexido, mede −0,47° (−0,92° com escala livre) — rotações menores são ruído.
  Translação < 0,1 px e ângulo abaixo do limiar → letra intacta; só ângulo abaixo → translação inteira na grade 8×, sem reamostrar.
* Escala livre ≈0,96–0,98 para todas, inclusive o P → sem mudança de dimensão (aplicado rígido). Áreas 8× iguais (R ±1 px 8×).
* Assim O, D e E continuam sendo as máscaras aprovadas sem nenhuma reamostragem; só o R foi reamostrado (uma vez).

## Espaçamento (menor distância, px): aprovadas | anexo 23 | NOVO
P–O 2,48 | 2,19 | 2,48 · O–D 2,16 | 2,25 | 1,94 · D–R 1,75 | 0,84 | 1,19 · R–E 1,86 | 1,50 | 1,62.
E à borda direita: 7,1 px (anexo 23: 5,0; aprovadas: 6,6).

## Efeitos
Contorno vermelho, cabinhos, fumaça do P, vórtice entre as letras e fundo sob as letras pelo mesmo compositor; aplicado como
base + (novo − atual) em pré-multiplicado, só onde a saída muda. Intactos px a px: pé do P, fumaça acima do P (anexo 22), cópia do EN,
junção, personagem, caveira. Vermelho forte no raio 36: 1520 → 1512 px (fundo coberto/descoberto pelas letras).

## Arquivos
`lettering_{antes,novo}.png`, `contorno_fumaca_{antes,novo}.png`, `px_alterados.png`, `mascara_regiao.png`, `anexo24_na_grade_128.png`,
`letras_8x.npz`, `medidas.json`; folhas `ORN149_PODRE_anexo24_{1_icones,2_6x,3_lettering_12x,4_lettering_24x,5_camadas,6_tabela}_03dez.png`
(cópias em `IF/folhas/`). Candidatas anteriores (anexo 23, E rebaixado, pé do P…) preservadas.

Pequeno e cut-in NÃO gerados — aguardam aprovação.
