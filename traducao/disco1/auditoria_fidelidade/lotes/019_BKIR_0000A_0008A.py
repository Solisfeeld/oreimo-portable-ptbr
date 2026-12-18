# Lote 019: BKIR_0000A, 0002G, 0003A, 0004T, 0005A, 0008A lidas inteiras. Partes neutras fiéis (lembrancinha recusada,
# "era tudo um sonho", preocupação da mãe).
# BKIR_0002G: Kyousuke flagra Kirino (aluna do fundamental) trocando de roupa → FORA DO ESCOPO (conteúdo sugestivo),
# sem julgamento semântico.
LOTE = "019_BKIR_0000A_0008A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("BKIR_0002G", i): (FORA, "conteúdo sugestivo (contexto)",
            "Kyousuke flagra a irmã (menor de idade) sem roupa; roupas íntimas espalhadas")
            for i in (47, 59, 60, 61, 71, 83, 84, 85, 87)}
VERIFICADAS = [(c, None) for c in ("BKIR_0000A", "BKIR_0002G", "BKIR_0003A", "BKIR_0004T", "BKIR_0005A", "BKIR_0008A")]
