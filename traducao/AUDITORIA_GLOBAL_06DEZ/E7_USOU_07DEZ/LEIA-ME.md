# E7 — USOU!! pequeno e grande × SET!! do original, nos dois discos (07/12/2026)

Pedido do Mike (07/12, item 3): comparar com o SET!! do JP; separar transparência, tipografia e animação; preservar a edição manual
dele e a pulsação; apresentar candidata só com melhoria concreta; se a vigente estiver correta, mantê-la e aplicar só a correção de
transparência. Medidas: `MEDIDAS_E7.tsv`. Folha: `FOLHA_E7_USOU_SET.png` (textura 1:1 ×6 sobre bege e noite + simulação 2×). Script:
`AG/scripts/e7_usou_set_07dez.py`. Células do `image_main/os_icon.gim` (64×240): 4 = pequeno, 5 = grande (64×40 cada).

## 1. Transparência (defeito técnico)
| fonte | cél. 4: transparentes vizinhos escuros / franja esc./clara 2× | cél. 5 |
|---|---|---|
| D2 JP (SET!!) | 0/192 · 0/179 | 0/182 · 0/299 |
| **D2 v6 = ISO 22NOV_ap** | **138/138 · 37/97** | **143/143 · 22/194** |
| **D2 v6 + correção B (E5)** | 0/138 · **0**/115 | 0/143 · **0**/209 |
| D1 JP (SET!!) | 14/133 · 0/0 | 23/143 · 0/0 |
| D1 entregue = D1 v6 | 0/138 · 0/4 | 0/142 · 0/14 (ou 0/17) |

- **D2:** confirmado. É o P10 (linha escura à direita do pequeno, medida no jogo). A correção B zera a franja escura nos dois
  tamanhos, com a franja clara abaixo da do JP. Ela entra na ISO experimental, junto com o resto da textura (ESCOLHA/USAR? do v6),
  pela candidata `E5_TRANSPARENCIAS_07DEZ/candidatas/D2__image_main__os_icon.gim__CANDIDATA_B.png`.
- **D1:** sem defeito de transparência nas células 4/5. A sombra escura do D1 é do original. A correção do os_icon do D1 no E5
  (B) mexe nas outras células.

## 2. Tipografia (comparação com o SET!!; nenhuma candidata)
| medida | SET!! JP (D1 = D2) | USOU!! vigente (D1 v6 = D2 v6) |
|---|---|---|
| pequeno: caixa da tinta branca | x 8–32 (25) × y 16–25 (10) | x 6–34 (29) × y 16–25 (10) |
| grande: caixa da tinta branca | x 2–37 (36) × y 12–27 (16) | x 2–37 (36) × y 12–27 (16) |
| largura pequeno/grande | 0,69 | 0,81 |
| px brancos / meios-tons, pequeno | 134 / 24–29 (≈ 19 %) | 192 / 2–3 (≈ 1 %) |
| px brancos / meios-tons, grande | 319 / 60–64 (≈ 19 %) | 323 / 116–118 (≈ 36 %) |

- **Alturas e posições iguais às do original** nos dois tamanhos. Nada é cortado (coluna 63 vazia).
- **Diferenças inerentes ao texto:** USOU!! tem 6 caracteres no espaço que o SET!! ocupa com 5. Por isso:
  - o pequeno fica 4 px mais largo, com proporção 0,81 contra 0,69;
  - no grande, as letras ficam condensadas: hastes de 3 px e contraformas de 1 px, como no U = ###.###. Isso dá as "linhas" vermelhas
    de 1 px dentro das letras.
- **Diferença de acabamento:** no JP, os dois tamanhos têm a mesma proporção de meios-tons. No PT, o pequeno é quase binário e o grande
  é mais macio. Na pulsação de 250 ms isso aparece como uma alternância entre "duro" e "macio".
- Não há defeito técnico: nada cortado, nada fora de lugar, nada ilegível. Fica como observação para a avaliação artística do Mike.
- **Nenhuma candidata:** a edição manual do Mike (USOU!! v4) não foi alterada. Uma nova rodada de lettering só faz sentido se o Mike
  pedir, com essa diferença de acabamento como ponto de partida.

## 3. Animação (característica do original)
A pulsação pequeno ↔ grande a cada 15 quadros (250 ms, 2 Hz) foi medida no jogo na etapa D (s13). Vem do código do EBOOT, que não
foi alterado; é a mesma do JP. Nada a mudar.

## 4. Decisão aplicada
Mantida a versão vigente do USOU!! nos dois discos. Na ISO experimental do D2 entra só a correção de transparência (B), no lote E5.
No D1 não há correção a fazer nas células 4/5.

## Encerramento (07/12/2026, noite)
Por decisão do Mike, o acabamento do USOU!! fica como está e a investigação está encerrada (detalhes em
`acabamento_07dez/LEIA-ME.md` §5). Não haverá variante tipográfica nova.
