# Lote 047: CKUR_0175T lida inteira (a discussão depois da mesa quebrada). Parte sobre o manuscrito, o dinheiro e o
# "Bad End" fiel (@155/@156 袋のネズミ/窮鼠猫を噛む → "encurralados feito ratos"/"rato encurralado morde o gato": fiel).
# FORA DO ESCOPO, sem julgamento semântico: o que os dois são um para o outro — "existência insignificante?", "irmãos de
# mentira", "drama juvenil de mentira", "minha caloura é só você", "querer te ver sorrir" (Kuroneko, menor de idade).
# Triagem mecânica: @183 JP 善意も好意も (好意 = simpatia/afeição) → PT "da sua boa vontade, da sua gentileza" — conferir.
LOTE = "047_CKUR_0175T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "definição da relação Kyousuke × Kuroneko (personagem menor de idade)"
IDS = (32, 34, 38, 41, 43, 47, 48, 52, 53, 57, 61, 65, 66, 71, 72, 75, 87, 245, 250, 251, 255, 258, 261, 277, 280, 285,
       286, 291, 295, 320, 339, 344, 347, 348, 352, 356, 357, 361, 362, 367, 368, 384, 387, 390, 391, 397, 398)
DECISOES = {**{("CKUR_0175T", i): (FORA, "romance/intimidade (contexto)", M) for i in IDS},
            ("CKUR_0175T", 183): (FORA, "romance/intimidade (contexto)",
                                  M + "; triagem mecânica: JP 好意 (simpatia/afeição) → PT 'gentileza' — conferir")}
VERIFICADAS = [("CKUR_0175T", None)]
