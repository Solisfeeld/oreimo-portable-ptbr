# Lote 034: CKUR_0035T e CKUR_0038A lidas inteiras (Kuroneko se afasta de Kyousuke). Partes neutras fiéis.
# 0035T @287 見苦しいわ → "É deprimente.": nuance próxima (penoso de ver), aceitável.
# FORA DO ESCOPO, sem julgamento semântico: "arrumou alguém de quem gosta?/fiquei aliviado", "vou sentir saudade",
# a menção a Manami como rival e a tristeza de Kyousuke (0035T); o apoio de Manami ao interesse de Kyousuke (0038A) —
# insinuação romântica com Kuroneko (personagem menor de idade).
LOTE = "034_CKUR_0035T_0038A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0035T": (122, 127, 128, 134, 142, 155, 156, 157, 161, 183, 186, 303), "CKUR_0038A": (128, 141, 142)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0035T", "CKUR_0038A")]
