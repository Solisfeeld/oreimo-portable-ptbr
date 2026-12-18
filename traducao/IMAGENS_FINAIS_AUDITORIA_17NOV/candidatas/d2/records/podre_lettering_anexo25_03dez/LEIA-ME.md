# ORN149 PODRE — ajuste do lettering pelo anexo 25 (03/12) — CANDIDATA, não formalizada

- **Base:** matriz aprovada `../podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png` (sha256 96185d67…), que fica intocada.
  A consolidação `../ORN149_definitivos_anexo24_03dez/` também fica intocada.
- **Referência:** `IF/referencias_mike/ORN149_ref_lettering_anexo25_03dez.png` (254×249, sha256 28f9f227…). É o cut-in a ≈2× com o O e o D
  mexidos no Paint. As bordas brancas finas são da seleção, não desenho.
- **Script:** `scripts/podre_lettering_anexo25_03dez.py`. **Folhas:** `scripts/folha_podre_lettering_anexo25_03dez.py`.
- **Derivados** (pequeno, cut-in): NÃO gerados.

## Resultado
`ORN149_ornament_anexo25.png`:
- sha256 2ecd399ed1960ab53b56de93f871e48a8a917c50585c4d00fe9c545fd3c5857d, md5 6b994543f61af674436561cceecc25da, 22940 B.
- 128×128, P8 de 256 cores (247 da base + 9 vagas).
- Transparente (255,255,255,0) em 2923 px.
- Ciclo GIM formato 5 idêntico.
- 870 px alterados (y 15–67, x 59–124). Fora da região, idêntica à base byte a byte.

## Medida e aplicação
- **Registro:** escala 2,000, rms 9,85 (vermelhidão, fora das letras e acima do "Pegou!").
- **O que o retoque mexe:** só o O e o D. No P, no R e no E o erro do ajuste cai ≤ 2,6% e o mapa de diferença é nulo, então ficam intactos.
- **Escala do D:** a escala livre tem viés de 0,955, medido nas letras de tamanho inalterado. Daí o D sai 1,002 / 0,955 = **×1,049**
  (área de 180,9 para 199,1 px²).
- **Espaçamento (pedido explícito):**
  - O retoque sozinho deixaria P–O 1,23 / O–D 2,30 / D–R 1,98 / R–E 1,62 px.
  - O reequilíbrio foi feito em passos de 1/8 px, com P e R fixos e uma compensação mínima no E.
  - O ficou 0,375 px mais à direita e 0,5 px mais abaixo que no retoque, D +0,125 px e E +0,25 px.

| Letra | Aplicado (em relação à matriz atual) |
|---|---|
| P | intacta (pé do P byte a byte) |
| O | translação inteira 8×: dx −1,125, dy 0 (sem reamostrar) |
| D | rotação +5,22°, escala ×1,049, dx −0,78, dy −0,93 — uma reamostragem a partir da D original |
| R | intacta (perna corrigida preservada) |
| E | translação inteira 8×: dx +0,25 (compensação mínima; sem reamostrar) |

**Menor distância entre as letras (px):**

| Par | Atual | Só o retoque | **Novo** |
|---|---|---|---|
| P–O | 2,48 | 1,23 | **1,85** |
| O–D | 1,94 | 2,29 | **1,86** |
| D–R | 1,19 | 1,98 | **1,86** |
| R–E | 1,62 | 1,62 | **1,86** |

O E fica a 6,9 px da borda direita (antes 7,1).

## Efeitos
- Contorno vermelho, cabinhos, vórtice entre as letras e fundo sob as letras foram recalculados pelo mesmo compositor do anexo 24. O delta
  pré-multiplicado entra só onde a saída muda.
- A região do pé do P e a fumaça do anexo 22 ficaram excluídas. Assim, 2 px vermelhos de contorno em x 59 ficam byte a byte.
- Intactos, conferidos px a px: pé do P, fumaça do P, cópia do EN, junção, personagem e caveira.
- Brilho forte no raio 36: 1512 → 1510 px.

## Arquivos
- `lettering_{antes,novo}.png`, `contorno_fumaca_{antes,novo}.png`
- `px_alterados.png`, `mascara_regiao.png`, `anexo25_na_grade_128.png`
- `letras_8x.npz` (antes_ / retoque_ / novo_), `medidas.json`
- Folhas `ORN149_PODRE_anexo25_{1_icones,2_6x,3_lettering_12x,4_lettering_24x,5_camadas,6_tabela}_03dez.png`, com cópias em `IF/folhas/`
