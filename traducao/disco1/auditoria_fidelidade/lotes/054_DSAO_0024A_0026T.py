# Lote 054: DSAO_0024A, 0025G, 0026T lidas inteiras (Kuroneko e os mooks; encontro no parque; o "interrogatório").
# Partes neutras fiéis. 0026T @294 異議あり → "Protesto!"; @270–@283 piada do katsudon na sala de interrogatório: fiel.
# FORA DO ESCOPO, sem julgamento semântico: "a Saori sem óculos é bonita demais" (0025G @48–@51); piadas de "rota" e de
# "rota de harém" com Saori, Kuroneko e Kirino (0026T) — personagens menores de idade (e a irmã).
LOTE = "054_DSAO_0024A_0026T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica/harém envolvendo Saori, Kuroneko e Kirino (menores de idade)"
grupos = {"DSAO_0025G": (48, 49, 50, 51),
          "DSAO_0026T": (42, 236, 237, 242, 396, 399, 403, 404, 407, 410, 411, 426, 427, 431)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("DSAO_0024A", "DSAO_0025G", "DSAO_0026T")]
