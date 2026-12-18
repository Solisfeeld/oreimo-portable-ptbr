# Lote 100: GIFG_0017T (Conversa a Dois), GIFG_0018E (BAD END: telefonema do pai), GIFG_0019A e GIFG_0020A (fotos no
# Parque Rinkai) lidas inteiras. Fiéis: @0017T@42 ベタな手 → "truque manjado"; @91 "onz" preservado do JP; @0018E@18 e
# @25 falas longas completas; @72 女装趣味 → "hobby de se vestir de mulher"; @76; @0020A@27 completa; @94 憎たらしい妹 →
# "irmã odiosa"; @96–@97 completos; @106 見直した → "Passei a te ver com outros olhos"; @182. Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: reação a gesto em público e o "ensaio"/"parceira de treino" entre irmãos
# (@0017T@48–@53, @128–@177); acusação do pai de atos indecentes com as amigas menores da irmã (@0018E@70).
LOTE = "100_GIFG_0017T_0020A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = {"GIFG_0017T": (48, 53, 128, 133, 138, 139, 144, 154, 157, 162, 163, 168, 172, 173, 177),
       "GIFG_0018E": (70,)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)",
                     "\"ensaio\" de encontro entre irmãos / acusação de conduta indecente com menores")
            for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("GIFG_0017T", "GIFG_0018E", "GIFG_0019A", "GIFG_0020A")]
