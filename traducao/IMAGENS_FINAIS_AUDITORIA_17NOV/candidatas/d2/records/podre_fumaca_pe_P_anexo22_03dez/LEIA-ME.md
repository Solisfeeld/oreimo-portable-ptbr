# ORN149 PODRE — anexo 22: fumaça acima do P + pé do P (03/12) — CANDIDATA, não formalizada

Base: `podre_fumaca_P_03dez/B/ORN149_ornament_B.png` (sha256 09128248…; variante B = pluma original do R do EN).
Referência: `IF/referencias_mike/ORN149_ref_fumaca_P_e_pe_anexo22_03dez.png` (retoque do Mike no Paint, 151×153).
Registro do anexo na grade 128: sx 3,000, sy 2,999, origem ≈ (29,0; 1,5) — mínimos quadrados sobre B.
Script: `scripts/podre_fumaca_pe_P_anexo22_03dez.py`; folhas: `scripts/folha_podre_fumaca_pe_P_anexo22_03dez.py`.

## Resultado
`ORN149_ornament_anexo22.png` — 128×128, P8 de 256 cores (0 cores novas), transparente (255,255,255,0) em 2948 px,
ciclo GIM formato 5 idêntico. 85 px alterados no total; fora das duas regiões, idêntico a B byte a byte.

## 1. Fumaça acima do P (68 px, y 2–9, x 58–73)
* Isolado o retoque: anexo − B renderizada do mesmo jeito (bilinear na grade do anexo → média 3×3 de volta), canal R.
* Núcleo = onde o retoque difere de B > 12 no R (47 px, componentes ≥ 2 px); anel de transição de 1 px a meio peso (34 px).
* Alfa novo = alfa de B + ΔR/241; cor = vermelho da própria base (sem vermelho novo nem saturação a mais).
* Diferença média ao retoque na zona: 19,6 (B) → 8,0. Alfa somado 41,0 → 39,0 (mesma massa, redistribuída).
* Intactos: fumaça da cabeça (cópia do EN), junção, branco do P (nenhum px com letra), linhas 0–1 (fora do anexo).
* Ignorado: um ΔG de pincel em y 8, x 63–66, sobre a borda branca do P (o pedido era não mexer no branco).

## 2. Pé do P (17 px, y 31–39, x 54–59)
* Polígono PE_P a 8× seguindo as isolinhas do retoque; zona só na borda direita da haste (x ≥ 55,5, y ≥ 30) e na base (y ≥ 38).
* Borda direita B → nova: y 31 58,25→58,0; 33 58,125→57,75; 35,5 57,875→57,25; 36,5 57,875→57,5; 37,5 57,875→57,75; 38,5 58,0→57,625.
  Base 39,25→39,375. Borda esquerda inalterada em y 30–38,5 (canto inferior y 39: 53,75→53,5, pela base nova).
* O retoque estreita a haste em y 33–36 (cintura ≈ 57,2) e a abre de novo em y 37–38,5 (≈ 57,7): é a protuberância lateral.
  Isso afina a haste em até ~0,6 px nessa altura, como no retoque.
* Região limitada aos px em que a letra mudou + 1 px de contorno; nesses px o vermelho nunca perde alfa
  (o contorno recalculado recuaria junto e abriria furos semitransparentes em x 59–63 — corrigido antes da entrega).
* Restante do P (topo, bojo, contraforma, borda esquerda da haste) idêntico; demais letras idênticas.

## Arquivos
* `px_alterados_fumaca.png`, `px_alterados_pe_P.png`, `mascara_regiao_fumaca.png`, `mascara_regiao_pe_P.png`
* `lettering_P_novo.png`, `P_8x_pe.png` (máscara 8×: branco igual, vermelho saiu, azul entrou)
* `contorno_fumaca_B.png`, `contorno_fumaca_novo.png`, `anexo22_na_grade_128.png`, `mascaras.npz`, `medidas.json`
* Folhas `ORN149_PODRE_anexo22_{1_icones,2_6x,3_fumaca,4_pe_P,5_camadas}_03dez.png` (cópias em `IF/folhas/`).

Derivados (pequeno, cut-in, A×B dos seis px) NÃO gerados — aguardam aprovação desta candidata.
