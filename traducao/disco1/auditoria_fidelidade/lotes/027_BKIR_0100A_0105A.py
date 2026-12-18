# Lote 027: BKIR_0100A, 0101G, 0102A, 0103T, 0105A lidas inteiras. Fiéis.
# 0102A @90 指切りの罰 → paródia recriada; @91 本気と書いてマジ → "Sério com S maiúsculo": adaptação fiel.
# FORA DO ESCOPO, sem julgamento semântico: 0102A @60 (Kyousuke "feliz que você encoste em mim") e @69 ("declaro meu
# amor?") — flerte com Ayase (menor de idade).
LOTE = "027_BKIR_0100A_0105A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("BKIR_0102A", i): (FORA, "romance/intimidade (contexto)",
            "flerte de Kyousuke com Ayase (personagem menor de idade)") for i in (60, 69)}
VERIFICADAS = [(c, None) for c in ("BKIR_0100A", "BKIR_0101G", "BKIR_0102A", "BKIR_0103T", "BKIR_0105A")]
