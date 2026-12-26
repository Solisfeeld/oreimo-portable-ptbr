# Borda verde dos 123 balões de réplica do D1, aprovada pelo Mike em 26/12/2026

- **O que são:** os 119 contornos de 30/11 (AG14) mais `TKA0078A`, `TKA0078C`, `TKA0078D` e `TKF0032C`, que só tinham verde escurecido.
- **O que mudou:** a borda verde em volta das letras, onde o texto passa do balão, foi refeita inteira: contínua, sem branco encostando na sombra e
  sem verde escurecido. Texto, fonte, posição, botão □ e o resto do balão não mudaram.
- **Método:** balão limpo tirado do próprio JP, depois a borda na cor da borda do JP e, por cima, a camada exata do texto, sem o brilho branco
  sobre a borda. A camada do texto só coincide com a dos PNGs com o Pillow 11.1.0.
- **Espessura:** calibrada pelo JP. Média de 1,58 px no JP, 1,34 px antes e 1,59 px agora (medida em 41 balões).
- **`TKA0032D`:** o balão limpo veio do `TKA0043B`, porque o JP dele tem a sombra mais clara e o PT já usa a sombra padrão.
- **Candidatas de 30/11** (`IF/candidatas/contorno_baloes_30nov/d1/`): recusadas pelo Mike. Não usar.

| Auditorias do projeto | Antes | Agora |
|---|---|---|
| Balões com falha na borda (30/11) | 119 | 0 |
| Balões com verde escurecido (01/12) | 54 | 0 |

- **Validação:** os 123 com PNG → GIM → PNG idêntico, sem nenhuma cor que o balão já não tivesse.
- **Transparência do G-1:** 18 dos 123 já tinham a E5. Estes PNGs partiram dela, então **são os que valem**, aplicados depois das 84 do G-1:
  `TKB0063A`, `TKB0123A`, `TKC0035A`, `TKC0100C`, `TKC0108A`, `TKD0026E`, `TKF0043D`, `TKG0005A`, `TKG0005B`, `TKG0011C`, `TKG0014A`, `TKG0014D`, `TKG0017A`, `TKG0017B`, `TKG0033B`, `TKG0033C`, `TKG0038A`, `TKG0038D`.
- **Reserva:** 123 linhas novas no `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`, e a ressalva dos 18 na linha das 84 do G-1.
- **Falta:** ver no PPSSPP, num build novo do D1.
