# Lote 038: CKUR_0080A, 0085G, 0090A, 0093T lidas inteiras. Partes neutras fiéis (busca pela Kuroneko, futebol com
# Akagi, confronto na entrada da escola).
# FORA DO ESCOPO, sem julgamento semântico: o apoio de Manami a Kyousuke e Kuroneko (0080A @52) e a cena em que Kyousuke
# vê Kuroneko de maiô na piscina (0085G @103–@118) — personagem menor de idade.
LOTE = "038_CKUR_0080A_0093T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("CKUR_0080A", 52): (FORA, "romance/intimidade (contexto)",
                                  "Manami torce pelo casal Kyousuke × Kuroneko (menor de idade)"),
            **{("CKUR_0085G", i): (FORA, "conteúdo sugestivo (contexto)",
                                    "Kyousuke observa Kuroneko (menor de idade) de maiô na piscina")
               for i in (103, 107, 111, 112, 116, 118)}}
VERIFICADAS = [(c, None) for c in ("CKUR_0080A", "CKUR_0085G", "CKUR_0090A", "CKUR_0093T")]
