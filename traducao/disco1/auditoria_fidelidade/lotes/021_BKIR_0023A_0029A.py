# Lote 021: BKIR_0023A, 0025T, 0027A, 0028G, 0029A lidas inteiras. Fiéis.
# 0025T @32 黒猫……？ → "Kuroneko...? Gato preto?": o glossário é necessário para a piada (em JP o nome já significa
# "gato preto"; Kirino entende literalmente) — adaptação fiel, não acréscimo de informação.
# 0028G: título 俺の妹でハァハァするわけがない e o comentário de Kyousuke sobre a imagem da irmã (menor de idade) →
# FORA DO ESCOPO (conteúdo sugestivo), sem julgamento semântico.
LOTE = "021_BKIR_0023A_0029A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("BKIR_0028G", i): (FORA, "conteúdo sugestivo (contexto)",
            "título/comentário sugestivo de Kyousuke sobre imagem da irmã (menor de idade)") for i in (1, 57, 66, 67)}
VERIFICADAS = [(c, None) for c in ("BKIR_0023A", "BKIR_0025T", "BKIR_0027A", "BKIR_0028G", "BKIR_0029A")]
