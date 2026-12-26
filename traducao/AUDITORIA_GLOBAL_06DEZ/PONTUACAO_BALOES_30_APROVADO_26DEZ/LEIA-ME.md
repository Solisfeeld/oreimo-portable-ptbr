# Pontuação padronizada em 30 balões de réplica (D1 e D2), aprovada pelo Mike em 26/12/2026

**Decisão dos 57 balões encerrada:** 30 padronizados (26 no D1 e 4 no D2) e 27 mantidos como estão.

- **Regra:** `!?` no lugar de `?!`; `...` no meio e no fim; `......` só no silêncio que abre a fala. É a mesma regra das reticências dos diálogos (17/12).
- **Mantidos (27), já seguem a regra:** `TKA0078D`, `TKB0025B`, `TKB0123C`, `TKC0067C`, `TKC0093C`, `TKC0175E`, `TKD0003A`, `TKD0003B`, `TKD0003D`, `TKD0026E`, `TKD0063B`, `TKD0072A`, `TKD0072F`, `TKE0007A`, `TKE0013A`, `TKE0013D`, `TKE0013E`, `TKE0040C`, `TKE0040D`, `TKE0064A`, `TKF0011C`, `TKG0011C`, `TKG0033A`, `TKG0033C`, `CKUR_0001TC`, `GSEN_0005TC`, `KIFK_0019TA`.
- **Método:** cada balão foi refeito inteiro a partir do balão limpo do JP (sem texto), com a borda e a camada exata do texto por cima.
  A camada do texto só coincide com a dos outros balões com o Pillow 11.1.0.
- **Borda:** no D1, verde, igual à dos 123 (`AG/BORDA_VERDE_BALOES_D1_123_APROVADO_26DEZ/`). No D2, laranja, com 1,24 px (D2 aprovado: 1,20; JP: 1,29).
- **Paleta:** tons sem uso deram lugar a tons do balão limpo. A falta deles deixava riscos claros de 1 px ao lado do texto.
- **`TKA0032D`:** a sombra, que tinha dois tons, ficou com o tom padrão dos outros balões.
- **Validação:** os 30 com PNG → GIM → PNG idêntico e até 256 cores; nenhum resto de texto e nenhuma falha na borda nas auditorias de 30/11 e 01/12.
- **Substitui:** 17 destes balões também estão no lote dos 123. Para eles, **vale este lote**; os PNGs de lá ficam como histórico:
  `TKA0032D`, `TKA0036D`, `TKA0043B`, `TKA0070D`, `TKA0070E`, `TKA0138D`, `TKB0004A`, `TKB0004B`, `TKB0033C`, `TKC0067B`, `TKE0033C`, `TKE0056C`, `TKG0005A`, `TKG0014D`, `TKG0017A`, `TKG0017B`, `TKG0033B`.
- **`FAYA_0009TB` (D2):** estava no G-10 (correção de 1 pixel, 17/12). Este arquivo substitui aquele; os outros 13 do G-10 continuam valendo.
- **Transparência do G-1:** mantida nos 6 que a têm: `TKG0005A`, `TKG0014D`, `TKG0017A`, `TKG0017B`, `TKG0033B`, `TKG0038C`.
- **Reserva:** no `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`, 17 linhas dos 123 e 1 do G-10 trocadas por estas, e 12 novas. A ressalva da linha das 84 do G-1 inclui os 6.
- **Atenção no build:** `traducao/disco1/sistema/tukkomi.tsv` e `BALOES_91.tsv` (D2) ainda têm o texto antigo. Estes PNGs entram depois do build, pelo manifesto.
- **Falta:** ver no PPSSPP.

| Disco | Balão | Antes | Agora |
|---|---|---|---|
| D1 | `TKA0032D` | Não posso recusar?! | Não posso recusar!? |
| D1 | `TKA0036D` | Ladra de tempo?! | Ladra de tempo!? |
| D1 | `TKA0043B` | O que tá dizendo?! | O que tá dizendo!? |
| D1 | `TKA0070D` | Que é isso?! | Que é isso!? |
| D1 | `TKA0070E` | Que é isso?! | Que é isso!? |
| D1 | `TKA0136C` | Banana?! | Banana!? |
| D1 | `TKA0138D` | Perfeita onde?! | Perfeita onde!? |
| D1 | `TKA0138E` | Como assim?! | Como assim!? |
| D1 | `TKB0004A` | Como assim?! | Como assim!? |
| D1 | `TKB0004B` | Coisa de otaku?! | Coisa de otaku!? |
| D1 | `TKB0020D` | Tá louca?! | Tá louca!? |
| D1 | `TKB0033C` | Que história é essa?! | Que história é essa!? |
| D1 | `TKC0067B` | Me deixar na vontade?! | Me deixar na vontade!? |
| D1 | `TKE0033C` | Hiyayakko?! | Hiyayakko!? |
| D1 | `TKE0056C` | Tá maluca?! | Tá maluca!? |
| D1 | `TKE0064D` | Kirino...... | Kirino... |
| D1 | `TKG0005A` | Bom, sinceramente...... | Bom, sinceramente... |
| D1 | `TKG0005D` | Olha...... | Olha... |
| D1 | `TKG0014B` | Ngh......! | Ngh...! |
| D1 | `TKG0014C` | Assim...... | Assim... |
| D1 | `TKG0014D` | Pena de morte...... é? | Pena de morte... é? |
| D1 | `TKG0017A` | Chega, não quero mais......! | Chega, não quero mais...! |
| D1 | `TKG0017B` | Francamente...... | Francamente... |
| D1 | `TKG0033B` | Não dá pra entender...... | Não dá pra entender... |
| D1 | `TKG0033D` | Ah...... | Ah... |
| D1 | `TKG0038C` | Eu sabia...... | Eu sabia... |
| D2 | `EMAN_0015TC` | Outra parte...... | Outra parte... |
| D2 | `FAYA_0009TB` | Então...... | Então... |
| D2 | `FAYA_0013TA` | Sem ninguém olhando...... | Sem ninguém olhando... |
| D2 | `FAYA_0017TB` | Segurar a sua mão...... | Segurar a sua mão... |
