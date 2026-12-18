# ORN149 PODRE — disposição das letras pelo anexo 23 (03/12) — CANDIDATA, não formalizada

Base: `podre_pe_P_R_rotten_03dez/ORN149_ornament_pe_P_R.png` (sha256 cc4b2865…). O pedido de descer só o E
(`podre_E_desce_03dez/`) foi desconsiderado pelo Mike; aquelas variantes ficam preservadas, sem uso.
Referência: `IF/referencias_mike/ORN149_ref_lettering_anexo23_03dez.png` (825×793, sha256 14fa9296…).
Script: `scripts/podre_lettering_anexo23_03dez.py`; folhas: `scripts/folha_podre_lettering_anexo23_03dez.py`.

## Resultado
`ORN149_ornament_anexo23.png` — sha256 e93fae7e6b1ef15497fc9d96fe394d5c0416126e32ea064cd6cec9d0a63fb861.
128×128, P8 de 256 cores (247 da base + 9 vagas), transparente (255,255,255,0) em 2902 px, ciclo GIM formato 5 idêntico.
1327 px alterados (y 16–65, x 61–127); fora da região, idêntico à base byte a byte.

## Registro
Ampliação 6,000× do ícone (tx 0,0; ty −9,5 px), ajustada pela vermelhidão R − G fora das letras (personagem, caveira, vórtice); rms 1,36.

## Transformação por letra (θ > 0 = anti-horário; em torno do centroide; escala 1,000)
| letra | aplicado | dx | dy | θ | eixo antes → novo |
|---|---|---|---|---|---|
| P | intacta (medido +0,00 / +0,05 px, −0,27°: ruído) | 0 | 0 | 0 | 111,5° |
| O | rotação + translação | −0,07 | +0,02 | +9,85° | 129,9° → 120,0° |
| D | translação inteira 8× (medido +0,29 / −0,82 px, +0,27°) | +0,25 | −0,875 | 0 | 114,2° |
| R | rotação + translação | +0,43 | +0,36 | +10,17° | 111,3° → 101,1° |
| E | rotação + translação | +2,42 | −4,41 | +5,14° | 112,8° → 107,6° |

* Medida: máscara 8× de cada letra casada com a brancura do anexo (erro truncado: os traços grosseiros do Paint são outliers).
* Escala livre, como conferência: 0,965–0,982 para todas, inclusive o P, que não foi mexido (viés do limiar) → sem mudança de dimensão.
* Limiares: |θ| < 0,5° e |d| < 0,1 px → intacta; |θ| < 0,5° → só translação, sem reamostrar.
* O, R, E: uma única reamostragem bilinear da máscara 8× suavizada (σ 1/8 px), limiar 0,5. Áreas 8× iguais a ±0,1 %.
  Desenho, contraformas, irregularidades, perna do R e pé do P preservados.

## Espaçamento (menor distância entre máscaras, px) atual → novo
P–O 2,48 → 2,19; O–D 2,16 → 2,25; D–R 1,75 → **0,84**; R–E 1,86 → 1,50.
O D–R fica bem mais justo, como no anexo (o R girado aproxima o topo esquerdo da base do D).

## Efeitos
* Contorno vermelho, cabinhos (plumas do EN ancoradas no topo de cada letra), fumaça do P, vórtice entre as letras e fundo sob as
  letras pelo mesmo compositor da base; aplicado como base + (novo − atual) em pré-multiplicado, só onde a saída muda.
* Brilho vermelho forte no raio 36: 1494 → 1520 px — é o fundo vermelho que as letras deixaram à mostra, não o brilho mudado.
* Intactos (px a px): pé do P, fumaça acima do P (anexo 22), cópia do EN, junção, personagem, caveira.
* A borda direita do E fica a 5,0 px da borda da imagem (antes 6,6).

## Arquivos
`lettering_{antes,novo}.png`, `contorno_fumaca_{antes,novo}.png`, `px_alterados.png`, `mascara_regiao.png`,
`anexo23_na_grade_128.png`, `letras_8x.npz`, `medidas.json`; folhas `ORN149_PODRE_anexo23_{1_icones,2_6x,3_lettering_12x,4_lettering_24x,5_camadas,6_tabela}_03dez.png`
(cópias em `IF/folhas/`).

Pequeno e cut-in NÃO gerados — aguardam aprovação.
