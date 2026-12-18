# Lote 071: EMAN_0033T, 0035A, 0039A, 0040T lidas inteiras. Partes neutras fiéis (cardápio de marmita: soba, hiyayakko,
# enguia; o sono depois do almoço). 0033T @54 育ち盛りの男子の胃 → "estômago de um garoto em fase de crescimento": fiel.
# FORA DO ESCOPO, sem julgamento semântico: a marmita da namorada e "quero que o Kyou-chan fique contente" (0033T);
# o colo oferecido e a descrição das coxas de Manami (0035A @112–@138); o encanto pela voz dela (0039A @16–@18); o pedido
# de andar de braço dado "feito casalzinho" (0040T) — Manami, menor de idade.
LOTE = "071_EMAN_0033T_0040T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
R, S = "romance/intimidade (contexto)", "conteúdo sugestivo (contexto)"
grupos = {("EMAN_0033T", (33, 97, 101, 134, 201, 208, 211, 216, 218, 219, 220, 226, 227, 231, 235, 236, 241, 246, 247,
                          253, 254, 260, 266, 269, 270, 274, 275, 280, 281, 287, 288, 292)):
              (R, "romance/namoro Kyousuke × Manami (menor de idade)"),
          ("EMAN_0035A", (23, 29, 35, 37, 38, 39, 40, 46, 53, 54, 69, 75, 76, 82, 83, 89)):
              (R, "romance/namoro Kyousuke × Manami (menor de idade)"),
          ("EMAN_0035A", (112, 122, 123, 124, 125, 126, 127, 128, 129, 131, 132, 133, 134, 136, 137, 138)):
              (S, "colo oferecido e descrição das coxas de Manami (menor de idade)"),
          ("EMAN_0039A", (16, 17, 18)): (R, "encanto romântico de Kyousuke por Manami (menor de idade)"),
          ("EMAN_0040T", (35, 36, 40, 46, 49, 54, 59, 63, 64, 68, 70, 75, 78, 82, 83, 86, 87, 93, 96, 100, 101, 106, 107,
                          108, 114, 118, 122, 123, 128, 132, 140, 144, 147, 151, 155, 156, 160, 165, 169, 170, 176, 182, 183,
                          188, 189, 194, 200, 203, 207, 208, 210, 215, 219, 220, 224, 225, 232, 233, 235, 241, 242, 247)):
              (R, "pedido de andar de braço dado como casal (Manami, menor de idade)")}
DECISOES = {(c, i): (FORA, cl, m) for (c, ids), (cl, m) in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("EMAN_0033T", "EMAN_0035A", "EMAN_0039A", "EMAN_0040T")]
