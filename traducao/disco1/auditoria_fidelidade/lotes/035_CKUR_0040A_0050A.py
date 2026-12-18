# Lote 035: CKUR_0040A, 0043T, 0045A, 0050A lidas inteiras. Partes neutras fiéis (Kuroneko se afasta; "missão" e
# "dia prometido"; conversa com Saori).
# FORA DO ESCOPO, sem julgamento semântico: Kirino acusando Kyousuke de "dar em cima" da Kuroneko (0043T) e a dica de
# Saori de que Kuroneko ficaria contente se ele "tomasse a iniciativa" (0050A @92) — personagem menor de idade.
LOTE = "035_CKUR_0040A_0050A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0043T": (105, 109, 114, 121, 122, 123, 129, 133, 138, 142), "CKUR_0050A": (92,)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0040A", "CKUR_0043T", "CKUR_0045A", "CKUR_0050A")]
