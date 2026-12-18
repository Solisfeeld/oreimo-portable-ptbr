# Lote 059: DSAO_0058T e DSAO_0060A lidas inteiras (decidir entre amigos e família; Kirino manda o irmão a Akiba).
# Partes neutras fiéis. 0058T @144 笑えばいいと思うよ → "Acho que você deveria sorrir" (citação mantida); 0060A @69 アッシー
# → "chofer": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: "virar da minha família"/"tomá-la como esposa", "me rapta", "fugir pra
# casar", "pensa tanto assim em mim", "sentimental" (0058T) — Saori, menor de idade.
LOTE = "059_DSAO_0058T_0060A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = (100, 105, 107, 108, 109, 115, 119, 120, 126, 238, 241, 294, 299, 300, 305, 306, 309, 313, 317, 320, 321, 322,
       326, 331, 332, 333, 334, 338, 340, 344, 345, 348, 349, 354, 355, 360, 364, 368, 369, 370)
DECISOES = {("DSAO_0058T", i): (FORA, "romance/intimidade (contexto)",
            "insinuação de casamento/romance entre Kyousuke e Saori (menor de idade)") for i in IDS}
VERIFICADAS = [(c, None) for c in ("DSAO_0058T", "DSAO_0060A")]
