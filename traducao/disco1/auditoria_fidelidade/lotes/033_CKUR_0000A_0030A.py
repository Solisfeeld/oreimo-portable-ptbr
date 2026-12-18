# Lote 033: CKUR_0000A, 0001A, 0010A, 0020A, 0030A lidas inteiras (início da rota Kuroneko). Partes neutras fiéis.
# 0010A @115 ガチホモ → "gay de verdade": fiel.
# FORA DO ESCOPO, sem julgamento semântico: provocações de Manami sobre Kyousuke gostar da Kuroneko ("caloura fofa",
# "não precisa ficar com vergonha", "você se preocupa com ela"), a lembrança da "maldição" (beijo) e o constrangimento
# romântico de Kuroneko com Kyousuke (Kuroneko, menor de idade).
LOTE = "033_CKUR_0000A_0030A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0000A": (48, 49, 50, 88, 89), "CKUR_0010A": (14, 19, 20), "CKUR_0020A": (40, 43, 45),
          "CKUR_0030A": (83, 84, 90)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0000A", "CKUR_0001A", "CKUR_0010A", "CKUR_0020A", "CKUR_0030A")]
