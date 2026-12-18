# Lote 012: AKYO_0072A, AKYO_0074A, AKYO_0078T lidas inteiras. Fiéis.
# 0072A @216 痴話喧嘩 → "briga de casal" (expressão idiomática fiel, dita por Saori sobre a briga das amigas).
# 0078T @46/@51: Saori provoca Kyousuke com 嫉妬 diante de uma moça 婚期が近い (tema de casamento com personagem menor de
# idade) → FORA DO ESCOPO, sem julgamento semântico. O restante do tema お見合い (enredo) foi conferido: fiel.
LOTE = "012_AKYO_0072A_0078T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("AKYO_0078T", i): (FORA, "romance/intimidade (contexto)",
            "Saori insinua ciúme romântico de Kyousuke pelo encontro arranjado (personagem menor de idade)") for i in (46, 51)}
VERIFICADAS = [("AKYO_0072A", None), ("AKYO_0074A", None), ("AKYO_0078T", None)]
