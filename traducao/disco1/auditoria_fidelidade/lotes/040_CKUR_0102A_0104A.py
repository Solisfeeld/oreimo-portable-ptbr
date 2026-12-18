# Lote 040: CKUR_0102A, 0103A, 0104A lidas inteiras. Partes neutras fiéis (Akagi; Kirino e "se a Kuroneko fosse minha
# irmã"; conselho do pai sobre desencontros). 0103A @154 リア充 → "garota com a vida resolvida": fiel.
# FORA DO ESCOPO, sem julgamento semântico: "caloura fofa" de Akagi (0102A @128) e o pai supondo que Kuroneko é namorada
# de Kyousuke (0104A @19–@28, @68–@69) — personagem menor de idade.
LOTE = "040_CKUR_0102A_0104A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0102A": (128,), "CKUR_0104A": (19, 21, 23, 25, 26, 27, 28, 68, 69)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0102A", "CKUR_0103A", "CKUR_0104A")]
