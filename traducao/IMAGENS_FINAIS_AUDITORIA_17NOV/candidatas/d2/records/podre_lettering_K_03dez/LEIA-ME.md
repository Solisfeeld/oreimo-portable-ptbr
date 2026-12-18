# ORN149 "PODRE" — rodada K (EXPERIMENTAL, 03/12/2026)

**Nada aqui está formalizado nem aprovado.** A matriz J (sha256 cb832959…, aprovada pelo Mike em 03/12, manifesto `22NOV_ao`)
continua sendo a vigente. Não foram tocados: J e derivados (`ORN149_definitivos_J_03dez/`), manifesto `22NOV_ao`, A3, ISOs/builds,
ORN120, ORN126, outros Records, D1, consolidações anteriores. Não há derivados definitivos (main/CUT) das K: só SIMULAÇÕES.

## 1. Leitura do retoque do Mike

`IF/referencias_mike/ORN149_retoque_K_Mike_03dez.png` (373×365, md5 0a2d9b39…, somente leitura). Alinhado ao cut-in:
`retoque(y, x) = cut-in 3× bilinear(y+2, x+8)` → `retoque_Mike_alinhado_384.png` e `retoque_Mike_na_grade_128.png`.
- P e O sem alteração; D, R e E **descidos** (D ≈ +4,5 px e −1,5 x; R ≈ +3,5; E ≈ +2,5 e mais alto).
- As áreas brancas extras (apoio da seleção) e o traço depois do E são auxiliares do esboço: não foram reproduzidos.
- Objetivo declarado pelo Mike: preencher o **miolo** (vazio perto da mão e da caveira), com espaçamento óptico coerente
  tendo o ROTTEN original como referência.

## 2. Método

- Letras redesenhadas a partir das máscaras-fonte 8× (camadas independentes, uma só reamostragem por letra), mesmo
  render da J (`RF.render` sobre a base anexo25) e mesma correção de furo isolado (`tapa_furos`, alfa < 64).
- P **idêntico** à J em todas (integração atrás da cabeça, borda vermelha, pé e fumaça aprovados).
- Personagem, caveira, mão, vórtice, brilho, cópia EN, junções e camada "Pegou!": **byte a byte iguais à J** (conferido).
- Miolo medido = y 42–77, x 82–114 (px² de letra branca dentro dele).
- Espaçamento-alvo = ROTTEN original: menor distância 1,5–2,25 px e vão médio 3,1–4,1 px entre letras vizinhas
  (ROTTEN: menores 0,79–2,02, vãos médios 2,36–3,74).
- K2/K3: `layout_miolo` — cada letra fica a ≥ 1,25 px da personagem/caveira e acima de y 77 (camada do Pegou);
  busca (`podre_lettering_K_busca_03dez.py`) maximiza a ocupação do miolo dentro da faixa de espaçamento.

## 3. Candidatas

| | ideia | miolo px² | px ≠ J | P–O | O–D | D–R | R–E (menor/vão médio) | sha256 |
|---|---|---|---|---|---|---|---|---|
| J | controle (aprovada) | 196,7 | 0 | 1,70/4,57 | 1,98/3,41 | 1,67/3,57 | 1,46/3,89 | cb832959… |
| K1 | interpretação fiel do retoque (D maior; D, R, E descidos) | 275,6 | 1369 | 1,70/4,57 | 1,86/3,41 | 1,74/3,59 | 1,25/3,96 | 690aaa6e… |
| K2 | refinada: arco descendente até a mão, D alto e condensado | 366,5 | 1943 | 1,88/4,67 | 2,13/3,53 | 1,94/3,16 | 1,68/4,05 | 32b5dc1f… |
| K3 | criativa: idem com O mais alto, D e R maiores | 341,5 | 2008 | 1,86/4,48 | 2,14/3,55 | 1,90/3,39 | 1,67/4,05 | b68f1e19… |

Brancura no pequeno 64×48 (separação entre letras; maior = mais legível), P–O/O–D/D–R/R–E:
J 94,6/130,5/122,3/107,6 · K1 94,6/134,3/**80,7**/115,1 · K2 100,3/**73,4**/102,3/111,2 · K3 110,9/136,1/128,9/111,9.

## 4. Validação técnica (todas)

128×128, ≤ 256 cores, transparência canônica, ciclo GIM formato 5 idêntico, 0 brancos soltos, 0 buracos de 1 px,
regiões protegidas e fora da região de letras idênticas à J. Detalhes em `<K>/medidas.json`.
**Resíduo do K3:** pico de luminância em (23,70) — pixel (241,0,0,112) que **já existe igual na J** (alfa parcial natural do
contorno P–O); no K3 o vizinho (22,71) ficou opaco (202 → 255), então o pixel passa a ler como um ponto 1 px mais escuro no
contorno vermelho. Não foi corrigido (a regra `tapa_furos` só cobre alfa < 64; estendê-la seria regra nova). Se o K3 for o
escolhido, tratar esse pixel antes de qualquer formalização.

## 5. Avaliação crítica (minha, não do Mike)

- **K1** segue o retoque à risca, mas o ganho no miolo é pequeno e o D–R fica apertado no pequeno (80,7). Pouco ganho sobre a J.
- **K2** é a que mais preenche o miolo, mas o D alto e inclinado domina o P e o O–D fecha no pequeno (73,4): pior legibilidade.
- **K3** preenche bem o miolo (+74 % sobre a J), faz a palavra descer em cascata até perto da mão — a mesma direção do "TEN"
  do ROTTEN — com espaçamento dentro do padrão do ROTTEN e a **melhor separação no pequeno** entre todas, J inclusive.
  P/D equilibrados (D maior que na J, sem passar o P). No cut-in, o E termina acima do "Pegou!" sem tocar.

**Recomendação:** K3 é superior à J para o objetivo pedido (miolo) sem perder leitura; sugiro que o Mike compare K3 × J nas
folhas 1, 6 e 7. Se escolher a K3: tratar o pixel (23,70), gerar main/CUT em pasta nova, novo manifesto só com autorização e
teste no PPSSPP. Até lá, a J segue vigente.

## 6. Descartados (preservados)

- `../podre_lettering_K_03dez_v1_rascunho/`: 1ª passada K (espaçamento fora do padrão do ROTTEN: O–D 3,5–4,7, R–E 1,15–1,26).
- Ensaios K1a/K2a/K3a e o registro automático J→retoque (enganado pelo fundo branco do esboço) — só no scratchpad, não usados.

## 7. Reprodução (a partir de `IF/scripts`)

```
../../../build/venv/bin/python podre_lettering_K_busca_03dez.py        # opcional: refaz a busca
../../../build/venv/bin/python podre_lettering_K_03dez.py              # exige pasta de saída ausente
../../../build/venv/bin/python folha_podre_lettering_K_03dez.py        # 8 folhas
```

## 8. Arquivos

- `<K>/ORN149_ornament_<K>.png` (nativo, 0444), `letras_8x.npz`, máscaras por letra, `mascara_regiao.png`,
  `px_alterados_vs_J.png`, `SIMULACAO_pequeno_…`, `SIMULACAO_cutin_…`, `medidas.json`.
- Folhas `ORN149_PODRE_K_{1..8}_*_03dez.png`: ícones 1×/3× em preto/branco/cinza/xadrez; retoque × interpretações;
  6×/12×; detalhes 24×; máscaras e mapas de diferença vs J; pequeno; cut-in com o Pegou limpo; tabela de medidas.
- `SHA256SUMS`.
