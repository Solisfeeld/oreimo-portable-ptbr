# Lote 031: BKIR_0130G, 0140E, 0150E lidas inteiras (finais da rota Kirino). Fiéis.
# 0130G @48 「…………ね」 → "............gada." (fim de ありがとね, recriado). 0140E @168 器用貧乏 → "quem faz de tudo não é
# mestre em nada"; 0150E @35 乙女心と秋の空 → "coração de donzela é como céu de outono": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: 0130G @66 (irmã corada); 0150E @86/@88/@89/@107 (insinuação de algo "esquisito"
# entre os irmãos; Kirino menor de idade).
LOTE = "031_BKIR_0130G_0150E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {**{("BKIR_0130G", 66): (FORA, "romance/intimidade (contexto)", "insinuação romântica entre irmãos (menor de idade)")},
            **{("BKIR_0150E", i): (FORA, "conteúdo sugestivo (contexto)",
                                    "insinuação de intimidade entre irmãos (Kirino, menor de idade)") for i in (86, 88, 89, 107)}}
VERIFICADAS = [(c, None) for c in ("BKIR_0130G", "BKIR_0140E", "BKIR_0150E")]
