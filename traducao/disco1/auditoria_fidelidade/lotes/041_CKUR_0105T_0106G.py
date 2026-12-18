# Lote 041: CKUR_0105T e CKUR_0106G lidas inteiras (Kuroneko recusa ajuda e desmaia; Kyousuke a leva à enfermaria).
# Partes neutras fiéis. 0105T @124 この道に殉じた…本望 → "por ter me entregado a este caminho, seria também o que desejo":
# fiel.
# FORA DO ESCOPO, sem julgamento semântico: segurar a mão (0106G @28–@30) e a descrição do corpo de Kuroneko enquanto
# é carregada (0106G @36/@37) — personagem menor de idade.
LOTE = "041_CKUR_0105T_0106G"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("CKUR_0106G", i): (FORA, "romance/intimidade (contexto)",
            "afeto romântico/contato físico e descrição do corpo de Kuroneko (menor de idade)") for i in (28, 29, 30, 36, 37)}
VERIFICADAS = [(c, None) for c in ("CKUR_0105T", "CKUR_0106G")]
