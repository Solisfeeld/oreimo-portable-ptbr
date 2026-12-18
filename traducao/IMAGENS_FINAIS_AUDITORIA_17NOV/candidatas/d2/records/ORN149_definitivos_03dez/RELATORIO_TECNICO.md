# ORN149 PODRE — relatório técnico das versões definitivas (03/12)

**Aprovação visual:** Mike, 03/12. **Não formalizado:** manifesto (22NOV_an), A3, ORN120, D1, ISOs e builds intocados.
Conferência por `scripts/conferir_ORN149_definitivos_03dez.py`, só leitura (`conferencia_tecnica.json`).

## 1. Arquivos (cópias byte a byte; `cmp` idêntico; 0444)

| Arquivo | Origem aprovada | sha256 | md5 | bytes |
|---|---|---|---|---|
| `ORN149_ornament.png` | `podre_R_retoque_02dez/ORN149_ornament_R_retoque.png` | 7bb141d7b10439ab521dc7452e10b001a69c1f45860500bba1c52f4ae037d85d | ae2d726b18eab6ad85da5d0a5d756275 | 22471 |
| `ORN149_main.png` | `podre_pequeno_refino_02dez/ORN149_main_refino.png` | 6a9c939868b763f710d84b268442f0ed4fabb9cd378213a0a9567fb233010bbc | f7a63f744eeb3a1d12743fa9fc3b1b6f | 5594 |
| `CUT_ORN149.png` | `podre_pegou_limpo_02dez/CUT_ORN149.png` | 43fcc70bcd183bd267f59ec0e4cd7d29bc0dd716aba97e3e49915bfe75de6035 | 3937e033f7ef50cdd56917914b40db4c | 21906 |

## 2. Conferência técnica

| Item | Ícone | Pequeno | Cut-in |
|---|---|---|---|
| Idêntico ao aprovado | sim | sim | sim |
| Dimensões | 128×128 | 64×48 (colunas 48–63 transparentes) | 128×128 |
| Cores (≤ 256) | 256 | 225 (paleta do pequeno EN) | 256 |
| Transparentes / cor única | 3211 / (255,255,255,0) | 1103 / (238,0,0,0) | 2458 / (221,0,0,0) |
| Ciclo GIM (formato 5 = P8, o da textura JP) | idêntico | idêntico | idêntico |

- **Transparência:** cada arquivo tem uma única cor transparente. Ela é a mesma do arquivo de referência do formato: ícone = ORN102
  formalizado; pequeno = pequeno EN; cut-in = cut aprovado do lote_final_c. A cor do pixel transparente não aparece no jogo: o ciclo GIM
  é idêntico.
- **Matriz do PODRE preservada:** o ícone é a matriz, byte a byte.
- **Resíduos de fundo antigo no cut-in:**
  - 0 px de vermelho do vórtice antigo fora da forma.
  - Fora da zona do Pegou, 1 px fica mais perto do ícone antigo do que da matriz: é quantização. Ali o ícone antigo e a matriz quase
    coincidem, com diferença de 9.
  - A diferença máxima para a matriz fora da zona é 18,5, só pelo limite de 256 cores.
- **Camada do "Pegou!":**
  - 1 componente visível, 0 px soltos, 0 px rosados ou vermelhos, tom R−GB no máximo 2,4.
  - `camadas/pegou_isolado.png` é idêntico à camada usada.
  - Os opacos são os do cut aprovado, byte a byte.
  - Erro de quantização: médio 0,71, máximo 19.

## 3. Correspondência do recorte da sombra nas bordas inferior e direita

Faixas y 124–127 e x 124–127. "Lettering aprovado" = o Pegou sobre fundo vazio, estimado pelos 56 cut-ins do D2 (mínimo
pré-multiplicado entre fundos diferentes).

| Borda | px com sombra: limpa × aprovado | mesma área | dif. de alfa (média / máx) | vs. cut aprovado onde o fundo antigo era vazio |
|---|---|---|---|---|
| inferior | 80 × 77 | 509/512 | 0,58 / 22,6 | 305 px, dif. máx 8,3 |
| direita | 133 × 122 | 501/512 | 1,11 / 21,0 | 479 px, dif. máx 10,5 |

- **Recorte (área):** corresponde. As 3 + 11 diferenças são caudas de alfa 2–9, onde o próprio cut aprovado tem alfa 4–13. Não há
  sombra cortada nem ampliada na borda da textura.
- Onde o cut aprovado mostra o Pegou sem fundo (784 px de borda), a diferença é de no máximo 10,5 níveis de alfa.

## 4. Inconsistência medida (sem alteração; para decisão do Mike)

Em cerca de 6 px de **sombra pura** junto às bordas inferior e direita, a sombra limpa fica de 10 a 23 níveis de alfa (4 a 9%) **mais
escura** que o lettering aprovado. Nesses px, 5 a 15 cut-ins aprovados concordam no mesmo valor.

| px (y, x) | aprovado | limpo |
|---|---|---|
| (127, 57) | 58 | 81 |
| (119, 125) | 110 | 127 |
| (117, 126) | 110 | 125 |
| (127, 67) | 58 | 69 |
| (127, 68) | 19 | 31 |
| (87, 127) | 19 | 30 |

Outros ~10 px com diferença > 10 têm só 1–2 cut-ins de referência, então não são conclusivos.

- **Causa:** o lettering aprovado veio de um mestre em alta resolução com composição por área (`lote_final_30nov/log_d2.txt`). Junto
  à borda da textura, ele dá uma sombra um pouco mais fraca que o compositor 1× do disco. Testei o modo de borda do desfoque:
  `BORDER_CONSTANT` reduz a diferença máxima para 17,3, mas não explica tudo. No interior a diferença máxima é 6,7.
- **Visibilidade:** é sombra cinza neutra a 4–9% de opacidade, fora das letras. Não aparece nas folhas aprovadas.
- **Nada foi alterado.** Se o Mike quiser a sombra da borda idêntica à do lettering aprovado, a correção seria trocar só o alfa desses
  px confiáveis pelo valor de consenso dos cut-ins. Isso pede uma nova candidata e nova aprovação.

## 5. O que mudou em relação ao manifesto vigente (22NOV_an)

| Linha | Hoje no manifesto | Definitivo |
|---|---|---|
| `image_ornament/ORN149.gim` | `candidatas/d2/records/ORN149_ornament.png` (md5 7ec0669a…, arte de 18/11) | matriz PODRE nova (lettering reconstruído) |
| `image_main/ORN149.gim` | `candidatas/d2/records/ORN149_main.png` (md5 2e7e3e0d…) | pequeno da matriz nova com refino localizado |
| `CUT_ORN149.gim` | `lote_final_c_30nov/D2/CUT_ORN149.png` (md5 f1cc52eb…; ícone antigo) | Pegou limpo sobre a matriz nova |
