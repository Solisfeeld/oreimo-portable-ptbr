# Lote 067: EMAN_0000A e EMAN_0003A lidas inteiras (início da rota Manami). Partes neutras fiéis (volta da viagem;
# ligação da Kirino; "conselho de vida"). 0003A @84 展開を裏切る → "trair o roteiro": fiel.
# FORA DO ESCOPO, sem julgamento semântico: "seu rosto me acalma", "gosto desse seu jeito", "será que ela também...?"
# (0000A); o ciúme de Manami pelas garotas ao redor de Kyousuke e o pedido que ela faz (0003A @140–@236) — Manami,
# menor de idade.
LOTE = "067_EMAN_0000A_0003A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance Kyousuke × Manami (personagem menor de idade)"
grupos = {"EMAN_0000A": (33, 39, 40, 46, 47, 49, 50, 51, 61, 108, 109, 110),
          "EMAN_0003A": (140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 151, 153, 155, 161, 163, 164, 170, 171, 172, 178,
                         179, 181, 182, 183, 184, 186, 187, 189, 190, 198, 199, 209, 215, 216, 218, 219, 220, 221, 223, 224,
                         226, 227, 235, 236)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("EMAN_0000A", "EMAN_0003A")]
