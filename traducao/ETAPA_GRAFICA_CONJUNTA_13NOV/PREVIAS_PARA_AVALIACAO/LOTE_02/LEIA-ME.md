# Lote 2 — carimbos dourados (ponta e fonte) e contorno dos balões de réplica do Disco 2

Tudo aqui é proposta em cópia isolada. Nada foi integrado, nenhuma ISO oficial mudou e nenhuma imagem está aprovada.
Estas correções **não foram testadas no PPSSPP**: só conferi que cada PNG entra no formato da textura (P8) sem perda.

## O que avaliar

| Arquivo | Assunto | Decisão pedida |
|---|---|---|
| `01`–`04_ponta_…png` | Ponta superior esquerda da explosão (G12), nos 4 carimbos de explosão | P1 ou P2 |
| `05_carimbos_fonte_uniforme_A_e_B.png` | Tamanho de fonte uniforme nas 7 frases (G15) | A ou B |
| `06`–`07_anel_laranja_…png` | Contorno externo das letras nos balões do Disco 2 (G14), com zoom | aprovar ou ajustar |
| `08_anel_laranja_todos_os_61_baloes.png` | Os 61 balões corrigidos, antes e depois | conferência geral |

## 1. Ponta superior esquerda (sua linha vermelha)

**O que existe no JP.** Atrás de 京介 a explosão tem uma ponta: borda esquerda vertical em x ≈ 38,7, ápice em
(38,7; 20,0) e borda de cima descendo de leve até um vale em (70,6; 22,5), onde começa a ponta grande. No JP ela aparece
como a faixa amarela entre o 京 e o 介. A faixa 2 de cada prévia mostra essa medição em azul sobre o JP (a linha é só
anotação). O trecho atrás do 介 não é visível; ali usei a reta que liga os dois trechos visíveis.

**O que estava errado.** A reconstrução de 27/10 ligava o bico esquerdo direto a um vale mais baixo, em (65,9; 32,5).
Cerca de 400 px do balão ficaram de fora, escondidos atrás do nome. A minha proposta anterior (v4/v7, "entalhe") também
estava errada: enchia a região com uma rampa reta que não existe no JP. Foi descartada.

**O que a v9 faz.** O balão limpo é refeito a partir do JP com a ponta na geometria medida (faixa 4). Fora do texto,
os pixels são os do JP, então as pontas voltam ao dourado original. Para o nome há duas opções:

- **P1** — "Kyousuke" na mesma posição de antes. A ponta fica inteira, mas atrás das letras: o topo das minúsculas
  coincide com a borda dela, então quase nada muda à vista.
- **P2** — "Kyousuke" 4 px mais baixo (só nas explosões). O ápice e a borda de cima da ponta aparecem acima de "ous",
  como aparecem entre os kanjis no JP. Em "Nem pensar!!" o nome encosta no topo da frase (no JP, 介 também encosta em 嫌).

Os carimbos ovais (t003/004/007) não têm ponta: o canto atrás do nome confere com o espelho do lado direito (0 px de
diferença) e não mudou de forma.

## 2. Tamanho de fonte (G15)

Antes: 31 / 48 / 42 / 47 / 48 / 47 / 38. O nome "Kyousuke" já era 26 em todos e continua.

- **A** — todas em 31, o maior tamanho em que "Nem pensar!!" cabe. Uniformidade total; as frases curtas ficam pequenas
  no balão.
- **B** — todas em 38, com "Nem pensar!!" em 31 (não cabe na largura; não distorci nem quebrei em duas linhas, que não
  cabem na altura). Uma exceção, frases mais cheias.

Nas duas, cada frase mantém o mesmo centro de antes; fonte, degradê, contorno e sombra são os aprovados em 28/10.
A prévia 05 usa o nome em P2; se você preferir P1, gero a combinação.

## 3. Contorno externo das letras (G14)

Causa: o gerador pinta o anel das letras que saem do balão com o verde fixo do Disco 1. No Disco 2 a borda é laranja.

- Disco 1: 242 de 242 balões com borda verde e anel verde. Nada a corrigir.
- Disco 2: os 81 balões JP têm borda e anel laranja; no PT, 61 tinham anel verde. Os outros 20 não saem do balão.

Correção: só a camada de cor. Cada tom de verde vira o laranja correspondente, tirado da própria arte japonesa
(o molde do balão é o mesmo nos dois discos, recolorido: (90,213,0) → (215,153,2) e os tons intermediários).
Letras pretas, contorno branco, tamanho, posição e transparência não mudam (0 pixels de alfa alterados).

Observação que não corrigi: nos dois discos o anel PT é cerca de 0,6 px mais largo que o JP. No Disco 1 isso foi
medido e aprovado em 30/10.

## Conferência dos outros balões (silhueta)

- Carimbos ovais: canto atrás do nome igual ao espelho do JP.
- 323 balões de réplica: comparados com o molde de cada forma (mediana dos JP, que revela o que cada texto escondia).
  Nenhum pedaço faltando nem sobrando no PT em relação ao JP.

## Arquivos

- Carimbos: `RECURSOS_CORRIGIDOS/imagens/d1d2_s2_t00K_v9{A,B}_r{0,4}.png` (r0 = P1, r4 = P2).
- Balões: `RECURSOS_CORRIGIDOS/imagens/baloes_d2_anel/<recurso>_v1.png`.
- Versões anteriores dos carimbos (v3, v4, v7, v8): `RECURSOS_CORRIGIDOS/imagens/_superadas/` e `_v1_descartadas/`.
- Scripts: `scripts/refazer_carimbos_v9.py`, `corrigir_anel_baloes_d2.py`, `auditar_baloes_modelo.py`,
  `verificar_codificacao.py`, `previa_*.py`.
