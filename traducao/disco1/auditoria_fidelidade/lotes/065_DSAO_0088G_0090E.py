# Lote 065: DSAO_0088G e DSAO_0090E lidas inteiras (o "agradecimento" de Saori; o final da rota com o noivado).
# Partes neutras fiéis. 0090E @65 クソビッチ女 → "vadia" (intensidade mantida); @116 美女キタ────(ﾟ∀ﾟ)── e @117 ｋｔｋｒ →
# "Chegou uma beldaaaade" / "uhuu": gírias de internet preservadas.
# FORA DO ESCOPO, sem julgamento semântico: carinho na cabeça e o "agradecimento" com beijo (0088G); atração de Kyousuke
# pela Saori sem óculos e o noivado com ele (0090E @116–@117, @165–@312) — Saori, menor de idade.
LOTE = "065_DSAO_0088G_0090E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
grupos = {"DSAO_0088G": (24, 29, 31, 53, 55, 56, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87),
          "DSAO_0090E": (116, 117, 165, 166, 168, 169, 171, 174, 176, 177, 179, 181, 182, 184, 185, 186, 187, 188, 189, 190,
                         191, 195, 196, 198, 201, 202, 203, 204, 205, 206, 208, 209, 210, 211, 213, 214, 215, 221, 222, 223,
                         224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 248, 259, 262, 264, 277, 284, 285, 295, 301,
                         311, 312)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "romance/noivado Kyousuke × Saori (menor de idade)")
            for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("DSAO_0088G", "DSAO_0090E")]
