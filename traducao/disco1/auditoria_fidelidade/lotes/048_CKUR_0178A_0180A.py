# Lote 048: CKUR_0178A, 0179G, 0180A lidas inteiras (o mal-entendido do "ついてけねーわ"; o "pacto"; o inferno do prazo).
# Partes neutras fiéis. 0180A @42 黙りなさい話しかけないで気が散るわ → frase sem pausa reproduzida sem vírgulas (fiel);
# @125/@126 aula sobre offset: fiel.
# FORA DO ESCOPO, sem julgamento semântico: "proteger o meu mundo, com você nele"/"caloura, amiga, irmã" (0178A); o
# beijo e o "pacto" (0179G inteira); o clima de casal depois do manuscrito (0180A @148/@154/@167) — Kuroneko, menor de
# idade.
LOTE = "048_CKUR_0178A_0180A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0178A": (66, 72, 73, 74, 75, 79, 80, 110, 147),
          "CKUR_0179G": (1, 16, 17, 23, 24, 30, 32, 38, 44, 45, 51, 52, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76,
                         77, 78, 79, 80, 81, 82, 84, 85, 86, 91),
          "CKUR_0180A": (148, 154, 167)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0178A", "CKUR_0179G", "CKUR_0180A")]
