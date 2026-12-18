# Lote 099: GIFG_0014T (Conversa a Dois: "pena de morte"), GIFG_0015E (BAD END com a Manami) e GIFG_0016A (Kuroneko e
# Saori; mal-entendido do "otokonoko") lidas inteiras. Fiéis: @0014T@70 甘くすると、すぐつけあがる → "é só eu amolecer
# um pouco que você já se acha"; @139 死刑 → "pena de morte"; @158 往年のギャグ → "piada de antigamente"; @0015E@29
# 馬鹿丁寧 → "com toda a paciência do mundo"; @0016A@66/@69 fala da Saori completa ("deveras"); @130/@133 男の娘 →
# "otokonoko (menino-menina)" + definição completa; @142 ドン引き → "horrorizada"; @191 fala da Kuroneko completa.
# Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: o passeio dos irmãos comparado a um encontro de casal (@0014T@106–@117).
LOTE = "099_GIFG_0014T_0016A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("GIFG_0014T", i): (FORA, "romance/intimidade (contexto)",
                                "passeio entre irmãos comparado a encontro de casal (menor de idade)")
            for i in (106, 111, 112, 117)}
VERIFICADAS = [(c, None) for c in ("GIFG_0014T", "GIFG_0015E", "GIFG_0016A")]
