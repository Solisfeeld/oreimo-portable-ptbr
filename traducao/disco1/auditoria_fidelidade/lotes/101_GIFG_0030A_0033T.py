# Lote 101: GIFG_0030A (peregrinação em Akiba; os otakus fotografam a Kirino) e GIFG_0033T (no café, Conversa a Dois)
# lidas inteiras. Fiéis: @0030A@24 聖地巡礼 → "Peregrinação aos lugares sagrados"; @27–@28 "face oculta"/otaku completos;
# @30 黒いのやぐるぐる眼鏡 → "a de preto e a dos óculos espiral"; @106 自業自得 → "colher o que plantou"; @112–@120;
# @0033T@41 カメコ → "fotógrafos amadores"; @99 逆切れ → "descontando em mim"; @160 『なう』 → "now" (gíria do Twitter,
# explicada); @165 何様 → "Quem você pensa que é?". Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: pose descrita como provocante e foto de ângulo baixo de personagem menor de
# idade (@0030A@80–@84, @99); elogio/rubor entre irmãos (@0033T@49–@62, @105, @192).
LOTE = "101_GIFG_0030A_0033T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = {"GIFG_0030A": (80, 82, 84, 99), "GIFG_0033T": (49, 56, 57, 62, 105, 192)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)",
                     "sexualização de personagem menor de idade / afeto entre irmãos com subtexto")
            for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
