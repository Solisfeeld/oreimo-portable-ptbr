# Lote 014: AKYO_0086A, 0088A, 0090A, 0134A lidas inteiras; AKYO_0135A só até @33 (fim da leitura — continua no lote 015).
# Fiéis. 0086A @54 近親相姦上等の変態兄貴 → "irmão pervertido que acha incesto ótimo": descrição fiel do mal-entendido do
# enredo (sem conteúdo íntimo). 0134A @91/@93 いやらしいこと → "indecência": acusação de Ayase, fiel.
# Atração declarada de Kyousuke por Ayase (aluna do fundamental) → FORA DO ESCOPO, sem julgamento semântico.
LOTE = "014_AKYO_0086A_0135A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "atração romântica declarada de Kyousuke por Ayase (personagem menor de idade)"
DECISOES = {**{("AKYO_0086A", i): (FORA, "romance/intimidade (contexto)", M) for i in (34, 35)},
            **{("AKYO_0134A", i): (FORA, "romance/intimidade (contexto)", M) for i in (84, 85, 129)}}
VERIFICADAS = [(c, None) for c in ("AKYO_0086A", "AKYO_0088A", "AKYO_0090A", "AKYO_0134A")] + \
              [("AKYO_0135A", [1, 13, 14, 19, 25, 26, 32, 33])]
