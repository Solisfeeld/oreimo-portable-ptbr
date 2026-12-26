# "Pegou!" com a sombra do JP: `CUT_ORN23`, `28`, `29` e `57` (D1), aprovado pelo Mike em 25/12/2026

| Arquivo | Linha no 22NOV_ap | PNG md5 | GIM (formato 5, 17.616 bytes) md5 |
|---|---|---|---|
| `D1/CUT_ORN23.png` | 392 | `6bac61434d5af3ef67028a515b3a3047` | `2d79cf1dbdd1863644c057c3e2d5a1a7` |
| `D1/CUT_ORN28.png` | 397 | `e64719844c38d59c267450c0080933a5` | `a315ae1a76ff57755d3ffbf37dc20a47` |
| `D1/CUT_ORN29.png` | 398 | `4e5ee0510eb8f323ae916847b6c8d331` | `76aad52531e3e611501c9e7b0047d7fe` |
| `D1/CUT_ORN57.png` | 425 | `d7f3ad254cf3679a0df1c52bd974126a` | `65144b4752b0f9bf9718b37cb3b2789e` |

- **Verde:** opaco e com o degradê do "Get!" JP de cada cut-in até a linha 124 (antes a arte e a moldura vazavam pela letra).
- **Borda:** transição verde → branco só com tons entre as duas cores; contorno branco puro.
- **Sombra:** cinza neutro medido no JP (128,128,128 no 23; 129,128,127 no 28; 129,128,128 no 29; 129,129,129 no 57), sólida,
  com um só deslocamento para todas as letras: 1,88 px à direita e 1,94 px para baixo, sem desfoque.
- **Arte em volta:** onde ficava a sombra antiga (preta e translúcida), voltou a arte dos ícones JP `ORN23`, `28` e `57`. No 29, foi
  usada a arte sem o "NEW" do projeto (`ornamentos.novo(so_base=True)`). Diferenças só de paleta, em pontos isolados.
- **Validação:** PNG → GIM → PNG idêntico pixel a pixel, até 256 cores, texels transparentes em branco (regra E5).
- **Falta:** ver no PPSSPP, na ISO de teste consolidada.
- **Reserva:** 4 linhas no `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`. Substituem o lote final de 30/11.
