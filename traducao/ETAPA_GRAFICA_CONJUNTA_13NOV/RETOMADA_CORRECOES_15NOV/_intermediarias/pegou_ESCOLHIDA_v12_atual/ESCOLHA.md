# "Pegou!" — candidata ESCOLHIDA visualmente pelo Mike (16/11): a "v12 atual"

Escolha feita na comparação H29 (linha "v12 atual"), confirmada pelos arquivos: `comparacoes/H29a_Pegou_v13_nativo.png` e
`H29b` (gerados 18:03) leem `_intermediarias/pegou_v12/final/` (gerado 17:52, com `--ajuste-x 5:-1,10:-1,113:-1`) — os
mesmos arquivos das folhas H28. NÃO é a v13. NÃO integrado oficialmente; 121 cut-ins NÃO regenerados; CUT_ORN47 intocado.

Geometria (desenho-mestre único): letra 118 × 44 px (cobertura ≥ 0,5); letras da v11 (contornos do Figma ajustados à ref5),
condensação c = 0,837 com hastes preservadas a 50 %; vãos 1,6 px entre caixas (u–! 2,34); camada da letra idêntica em todos
os cut-ins (só translação de px inteiros). Posição nas amostras: D1 05/10 letra x 4–122, y 77–121; D2 113 x 5–123, y 80–124.

Reprodução: `python3 scripts/pegou_v12.py SAIDA --alfa 0.5 --ajuste-x 5:-1,10:-1,113:-1` (venv build/venv), a partir de
`ajuste_ref5.json` (cópia aqui) e das referências `_trabalho/pegou_v5/ref4_figma_mike.png` e `ref5_pegou_mike.png`.
Na propagação: a regra de posição (−1 px sobre o centro visual) foi escolhida por amostra — rever para os demais cut-ins
sem mudar a geometria. Scripts copiados aqui como estavam no momento da escolha.
