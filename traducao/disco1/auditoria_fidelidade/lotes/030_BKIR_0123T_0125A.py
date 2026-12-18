# Lote 030: BKIR_0123T e BKIR_0125A lidas inteiras (o "último recurso": jogar SisSis com a irmã; recuperação da memória).
# Partes neutras fiéis. 0125A @526/@628 「……ったわよ」 → "......oltou, sim.": o corte do início de 戻った é recriado.
# FORA DO ESCOPO, sem julgamento semântico: "conquistar a Rinko" com a irmã; a irmã corada/"tão legal"/"tão fofa"
# (insinuação romântica entre irmãos); resumo do enredo de romance entre irmãos de SisSis e o "perigo" de jogá-lo ao lado
# da irmã (menor de idade).
LOTE = "030_BKIR_0123T_0125A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("BKIR_0125A", i): (FORA, "romance/intimidade (contexto)",
            "insinuação de romance entre irmãos (Kirino, menor de idade) / enredo de romance entre irmãos de SisSis")
            for i in (15, 17, 271, 334, 335, 369, 373, 374, 375, 376, 383, 384, 443, 445, 531, 633)}
VERIFICADAS = [(c, None) for c in ("BKIR_0123T", "BKIR_0125A")]
