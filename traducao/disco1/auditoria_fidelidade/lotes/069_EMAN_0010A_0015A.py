# Lote 069: EMAN_0010A, 0012G, 0013T, 0015A lidas inteiras (Manami vem acordar Kyousuke; Kirino descobre o namoro).
# Partes neutras fiéis (tentativas de acordar, o machucado, a briga com a Kirino). 0015A @213/@259/@289 地味子 →
# "Sem-graça" (apelido de Kirino para Manami, consistente).
# FORA DO ESCOPO, sem julgamento semântico: o "aquilo" para acordar (beijo) e a namorada vindo ao quarto (0012G
# @100–@122, 0013T), o namoro anunciado à Kirino e as reações (0015A) — Manami, menor de idade.
LOTE = "069_EMAN_0010A_0015A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance/namoro Kyousuke × Manami (personagem menor de idade)"
grupos = {"EMAN_0012G": (100, 106, 112, 113, 122),
          "EMAN_0013T": (31, 39, 47, 52, 56, 76, 82, 99, 115, 116, 120, 123, 129, 132, 138, 139, 143, 148, 149, 153, 161,
                         164, 169, 175, 180, 181),
          "EMAN_0015A": (47, 48, 54, 55, 65, 66, 72, 93, 95, 103, 104, 105, 106, 129, 130, 147, 148, 159, 160, 162, 163,
                         165, 166, 168, 170, 171, 173, 174, 180, 181, 189, 190, 192, 193, 199, 200, 207, 213, 214, 220, 243,
                         249, 250, 252, 253, 259, 260, 262, 289)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("EMAN_0010A", "EMAN_0012G", "EMAN_0013T", "EMAN_0015A")]
