# ORN149 PODRE — E mais baixo: A / B / C / D (03/12) — CANDIDATAS, não formalizadas

Base (= A, cópia byte a byte): `podre_pe_P_R_rotten_03dez/ORN149_ornament_pe_P_R.png` (sha256 cc4b2865…).
Script: `scripts/podre_E_desce_03dez.py`; folhas: `scripts/folha_podre_E_desce_03dez.py`.

| var. | desloc. | sha256 | px alterados | centro do E (y) | menor dist. R–E | folga horiz. mín./mediana |
|---|---|---|---|---|---|---|
| A | 0 | cc4b2865… | 0 | 51,61 | 1,86 px | 2,50 / 4,25 |
| B | +0,5 px | aecbb147… | 350 | 52,11 | 2,21 px | 2,75 / 4,25 |
| C | +1,0 px | d7540592… | 425 | 52,61 | 2,60 px | 3,00 / 4,38 |
| D | +1,5 px | 3af89ad7… | 467 | 53,11 | 2,98 px | 3,12 / 4,62 |

Referência (mesmas máscaras 8×): menor distância P–O 2,48, O–D 2,16, D–R 1,75 (média 2,13).
A reta pelos centros de P, O, D e R prevê o centro do E em y 52,59 (≈ C). Distância do E à borda: direita 6,6 px (inalterada);
de baixo 63,8 → 62,3 px.

## Método
* Translação vertical inteira na grade 8× (+4 / +8 / +12 linhas): a máscara do E é deslocada, não reamostrada. x, desenho, área
  (11620 px 8×), inclinação (eixo 112,8°) idênticos; P, O, D, R idênticos.
* Cabinho de fumaça do E: a pluma atual transladada junto (cúbica subpixel); deslocamento medido 0,46 / 1,00 / 1,46 px;
  massa 29,34 → 28,72 / 29,34 / 28,72 (−2 % só nos meios-pixels, pela interpolação).
* Contorno vermelho, fumaça genérica e suavização do vórtice recalculados pelo mesmo compositor da base; aplicados como
  base + (novo − atual) em pré-multiplicado, só nos px em que a saída muda (fora da personagem e da caveira). Na área que o E
  deixa, aparecem os traços do vórtice do fundo reconstruído (sem cópia de letra, sem halo duplo).
* Paleta: só os px alterados, com as cores da base fora deles fixas (252 + 4 vagas = 256); erro médio ≈ 1,8, máx. ≈ 16.
  Px que o compositor quer opacos e a quantização deixaria com alfa < 255 → cor opaca mais próxima.
* Intactos (conferido px a px): pé do P, fumaça acima do P (anexo 22), cópia do EN, junção, personagem, caveira, branco das outras
  letras; brilho vermelho forte no raio 36: 1494 px nas quatro (D 1495).
* 128×128, ≤ 256 cores, transparente (255,255,255,0), ciclo GIM formato 5 idêntico nas três.

## Arquivos
`{A,B,C,D}/`: ornamento, `lettering_*`, `contorno_fumaca_*`; B/C/D também `px_alterados_*` e `mascara_regiao_*`.
`letras_E_8x.npz` (R e E de cada variante a 8×), `medidas.json`, folhas `ORN149_PODRE_E_desce_{1_icones,2_6x,3_R_E,4_camadas}_03dez.png`
(cópias em `IF/folhas/`).

Derivados NÃO gerados — aguardam a escolha e a aprovação.
