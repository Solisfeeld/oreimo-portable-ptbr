# "Pegou!" × "Get!" — proporções (pedido do Mike, 17/11) — SÓ AMOSTRA, nada propagado

Medido só o PREENCHIMENTO (sem contorno e sombra): "Get!" = máscara do miolo do gerador (est["miolo"]); "Pegou!" = camada v12.
`scripts/medir_proporcoes.py`, `folhas/medidas_B.json`. D1 05/10 (verde), D2 113/117 (laranja; o 117 usa a caixa padrão do D2,
a máscara dele é contaminada pela arte).

| preenchimento | "Get!" | "Pegou!" v12 atual | amostra (g × 0,6) |
|---|---|---|---|
| topo / fundo (D2) | 80 / 122 | 80 / 123 | 80 / 123 |
| base das letras sem descendente (D2) | 122 | 115 (−7) | 118 (−4) |
| idem D1 | 120 | 112 (−8) | 115 (−5) |
| altura da maiúscula (G × P) | 43–44 | 35 | 37 |
| altura do "e" | 30 | 25 | 27 |
| largura | 101 | 118 | 118 |
| hastes verticais | 9–11 | 7 (P 9) | 7 (P 9) |
| traços horizontais | 4–8 | 4–5 | 4–5 |

**Diagnóstico**: a altura total e o topo são os mesmos do "Get!"; a diferença vem da DESCENDENTE do "g": ela ocupa os últimos
~8 px da faixa, então P/e/o/u/! terminam 7–8 px acima da linha de baixo das guias → a palavra parece achatada na vertical e
esticada na horizontal (largura ÷ altura da maiúscula 3,37 × 2,35 do "Get!"). Não é deslocamento (topo e centro corretos) nem
espessura: as hastes de 7 px são mais finas em valor absoluto, mas em relação à largura de cada letra são iguais ou mais pesadas
que as do "Get!" (e: 7/19 × 9/30) — engrossar não corrigiria a proporção.

**Amostra** (`amostra_g060_T44/`, D1 05/10 e D2 113/117): a menor correção possível sem mexer no desenho das letras — só a
descendente do "g" encurtada a 60 % e a palavra escalada SÓ na vertical (× 1,077) até a mesma altura total (44 px), mesmo topo,
mesma largura (118), mesmas hastes (7/9), mesmos traços horizontais, mesmos contornos/sombras/degradês, mesma posição. Ganho:
base 3 px mais baixa (gap 8 → 5 px D1; 7 → 4 px D2), P 35 → 37 px. Testadas e descartadas: g × 0,5 (+1 px) e × 0,4 (+2 px), que
achatam o gancho do "g"; altura total 46 (o "g" passaria da guia de baixo e a sombra seria cortada no D2).
O resto da diferença é inerente a uma palavra com descendente na mesma faixa de uma sem descendente.

Folhas: `folhas/B_pegou_1x.png`, `B_pegou_4x.png`, `B_pegou_preench_4x.png` (guias do Mike em ciano; base das letras em vermelho).
**Nada regenerado além dessas 4 amostras; os cut-ins existentes ficam como estão até a decisão do Mike.**
