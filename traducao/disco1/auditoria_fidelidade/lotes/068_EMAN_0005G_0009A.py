# Lote 068: EMAN_0005G, 0006A, 0007T, 0008G, 0009A lidas inteiras (Manami propõe namoro; o acidente com a Kirino).
# Partes neutras fiéis: a "simpatia" das modelos com o mascote (0008G @37–@49) e o acidente em que Manami salva a Kirino
# (0009A @209–@419). 0009A @356 火事場のバカ力 → "força sobre-humana da hora do aperto": fiel.
# FORA DO ESCOPO, sem julgamento semântico: "charme de garota/cintura", o pedido de namoro, "o quanto você gosta de
# mim", noivado, dar as mãos (0005G, 0006A, 0007T, 0008G @24–@26/@50–@55, 0009A @26–@205 e @423/@429) — Manami, menor de
# idade.
LOTE = "068_EMAN_0005G_0009A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance/namoro Kyousuke × Manami (personagem menor de idade)"
grupos = {"EMAN_0005G": (16, 26, 27, 28, 29, 31, 32, 34, 36, 37, 42, 43),
          "EMAN_0006A": (17, 23, 24, 26, 29, 30),
          "EMAN_0007T": (35, 38, 48, 52, 53, 59, 60, 66, 70, 71, 76, 79, 82, 87, 90, 91, 95, 99, 100, 104, 107, 111, 116,
                         117, 123, 126, 132, 140, 145, 146, 150, 157, 160, 165, 166, 172),
          "EMAN_0008G": (24, 25, 26, 50, 51, 53, 54, 55),
          "EMAN_0009A": (26, 32, 33, 35, 36, 37, 38, 39, 46, 47, 48, 49, 51, 54, 55, 61, 62, 64, 65, 66, 68, 74, 76, 83, 84,
                         90, 91, 92, 95, 96, 98, 99, 100, 101, 107, 108, 110, 111, 117, 120, 122, 123, 124, 125, 126, 127,
                         128, 137, 143, 144, 150, 151, 157, 159, 160, 166, 167, 169, 170, 176, 177, 179, 180, 186, 187, 189,
                         190, 198, 201, 202, 203, 204, 205, 423, 429)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("EMAN_0005G", "EMAN_0006A", "EMAN_0007T", "EMAN_0008G", "EMAN_0009A")]
