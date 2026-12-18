# Lote 052: DSAO_0008A, 0009G, 0010A lidas inteiras (Saori "empresta" a coleção; a foto; a internação). Partes neutras
# fiéis. 0008A @52 のれんに腕押し → "falar com a parede": fiel. 0010A @23 女子高生 → "colegial": segue o JP.
# FORA DO ESCOPO, sem julgamento semântico: título "mensagem transbordante de amor" e a reação de Kyousuke à foto da
# Saori, incluindo "libido sem rumo" (0009G @1, @29–@32) — personagem menor de idade.
LOTE = "052_DSAO_0008A_0010A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("DSAO_0009G", i): (FORA, "conteúdo sugestivo (contexto)",
            "reação de Kyousuke (\"libido\") à foto da Saori, menor de idade") for i in (1, 29, 30, 31, 32)}
VERIFICADAS = [(c, None) for c in ("DSAO_0008A", "DSAO_0009G", "DSAO_0010A")]
