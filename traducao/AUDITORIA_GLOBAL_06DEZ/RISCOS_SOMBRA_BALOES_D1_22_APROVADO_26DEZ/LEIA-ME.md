# Riscos claros e sombra em 22 balões de réplica do D1, aprovados pelo Mike em 26/12/2026

- **Risco claro (21):** faixa de 1 px ao lado do texto, herdada de novembro, porque faltavam tons do balão na paleta. Saiu de todos:
  `TKA0078B`, `TKA0082D`, `TKA0136A`, `TKA0136E`, `TKB0004C`, `TKB0025D`, `TKB0083A`, `TKB0083D`, `TKB0103D`, `TKC0043A`, `TKC0055C`, `TKC0125B`, `TKD0026C`, `TKD0072D`, `TKD0080F`, `TKE0007A`, `TKE0013E`, `TKE0044A`, `TKE0044C`, `TKF0011C`, `TKG0005C`.
- **Sombra (1):** o `TKD0026F` tinha dois tons de cinza. O JP dele tem a sombra mais clara, e o PT misturava as duas. Ficou só a sombra padrão dos outros
  balões (balão limpo do `TKA0032B`), como no `TKA0032D`.
- **Método:** o mesmo de `AG/PONTUACAO_BALOES_30_APROVADO_26DEZ/`: balão inteiro refeito a partir do balão limpo do JP, borda verde dos 123 e camada exata do
  texto (Pillow 11.1.0). Texto, fonte e posição não mudaram.
- **Validação:** os 22 com PNG → GIM → PNG idêntico e até 256 cores; nenhum resto de texto, risco ou falha na borda.
- **Auditoria do `TKD0026F`:** comparar com o JP do `TKA0032B` (0 falha). Contra o JP dele, a auditoria acusa 1 px (x 270, y 105, junto do botão), que é
  só a diferença da sombra; no `TKA0032B` JP esse pixel é igual.
- **Substitui:** `TKA0078B`, `TKA0136E`, `TKB0083D`, `TKD0026F` também estão no lote dos 123 (`AG/BORDA_VERDE_BALOES_D1_123_APROVADO_26DEZ/`). Para eles, **vale este lote**.
- **Transparência do G-1:** nenhum dos 22 a tem.
- **Reserva:** no `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`, 4 linhas trocadas e 18 novas.
- **Falta:** ver no PPSSPP, num build novo do D1.
