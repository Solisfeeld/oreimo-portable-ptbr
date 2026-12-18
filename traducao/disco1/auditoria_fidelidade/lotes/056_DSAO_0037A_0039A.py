# Lote 056: DSAO_0037A, 0038T, 0039A lidas inteiras (como convencer o noivo; o "caso de sucesso" da Ayase). Partes
# neutras fiéis. 0038T @176 酸いも甘いも噛み分けた → "já provou o doce e o amargo da vida"; 0039A @116 炎の妖精ＭＡＤ →
# "vídeo MAD da Fada do Fogo": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: a metáfora da aluna do fundamental como "pista de neve que ninguém pisou",
# "ideal pra ensinar do zero" (0038T @181–@186) e "Lovely My Angel Ayase-tan" (0039A @55) — personagens menores de idade.
# Triagem mecânica: 0038T @181 JP 誰も踏み込んだことの無い白銀のゲレンデ → PT "neve virgem, onde ninguém pisou" — conferir
# se "virgem" acentua o duplo sentido.
LOTE = "056_DSAO_0037A_0039A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
S = "conteúdo sugestivo (contexto)"
DECISOES = {("DSAO_0038T", 181): (FORA, S, "metáfora de duplo sentido sobre alunas do fundamental (menores); triagem "
                                   "mecânica: JP 白銀のゲレンデ (pista de esqui branco-prateada) → PT 'neve virgem' — conferir"),
            **{("DSAO_0038T", i): (FORA, S, "metáfora de duplo sentido sobre alunas do fundamental (menores)")
               for i in (182, 183, 186)},
            ("DSAO_0039A", 55): (FORA, "romance/intimidade (contexto)",
                                 "atração declarada de Kyousuke por Ayase (menor de idade)")}
VERIFICADAS = [(c, None) for c in ("DSAO_0037A", "DSAO_0038T", "DSAO_0039A")]
