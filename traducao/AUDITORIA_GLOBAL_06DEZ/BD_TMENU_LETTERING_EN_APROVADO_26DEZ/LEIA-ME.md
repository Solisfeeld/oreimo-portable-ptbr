# `bd_tmenu` (botões Iniciar / Ajuda / Sair do título do minijogo), D1 e D2, aprovado pelo Mike em 26/12/2026

| Disco | Arquivo | PNG md5 | GIM (formato 5) md5 |
|---|---|---|---|
| D1 | `D1_bd_tmenu.png` | `5cc295d15ec5cf8df3821f4b24943256` | `0311d14ea1b59cf304f05ccfb5c15e1c` |
| D2 | `D2_bd_tmenu.png` | `b2ee93d9286dedd89aa095977b5bc0cb` | `8e60790e5887fbcdcb7d61cb7bcaa68e` |

- **Fundo:** saiu a caixa cinza quase transparente em volta dos botões (alfa 4 no D1 e 16 no D2, vinda da quantização da v3) e saíram
  os pontinhos soltos. Agora o fundo tem alfa 0. O contorno das manchas não mudou de forma; só voltaram ao original os poucos pixels da
  borda em que a letra antiga encostava.
- **Letras:** as do próprio EN, na altura e no peso da legenda original (maiúscula de cerca de 14 px; antes, 19 px).
  - De `bd_tmenu`: S, a, r ("Start") e i ("Exit"). De `bd_pmenu`: n, u ("Continue") e c ("Chara select").
  - Ajustadas: `I` (haste do H de "Help"); `A` ("Album", `al_bg`) e `d` ("Q Load", `qs_bg`), reduzidas.
  - Montada: `j` (o `i` com gancho curto, pela cauda do `y` de "Retry"), porque não existe em nenhuma textura.
- **Espaçamento final:** +1 px entre `a` e `r` em "Iniciar" (D1, largura 49 px) e +1 px entre `S` e `a` em "Sair" (D2, largura 31 px).
- **Estados:** mesmo desenho no não selecionado e no selecionado; só muda a cor.
- **Validação:** PNG → GIM → PNG idêntico; 218 cores no D1 e 227 no D2.
- **Reserva:** 2 linhas no `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv` (linhas 348 e 351 do 22NOV_ap). Substituem a v3 de 16/11.
- **Falta:** ver a tela de título do minijogo no PPSSPP, na ISO de teste consolidada. No D1 o minijogo não é acessível.
