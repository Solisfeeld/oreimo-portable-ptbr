# Lote 023: BKIR_0045A, 0048T, 0050A, 0053G, 0055A lidas inteiras. Partes neutras fiéis (conversa com o pai, "My City").
# 0045A @58 妹都市（マイシティー）: PT "My City" segue a leitura em rubi; o trocadilho do kanji 妹 se perde (limitação, não erro).
# FORA DO ESCOPO, sem julgamento semântico: 0053G — romance adulto de Kyousuke mostrado à irmã (menor de idade);
# 0055A @63–@77 — menção ao love hotel em que os irmãos entraram na véspera de Natal (menor de idade).
LOTE = "023_BKIR_0045A_0055A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
S = "conteúdo sugestivo (contexto)"
DECISOES = {**{("BKIR_0053G", i): (FORA, S, "romance adulto de Kyousuke lido pela irmã (menor de idade)")
               for i in (45, 46, 52, 59)},
            **{("BKIR_0055A", i): (FORA, S, "love hotel com a irmã (menor de idade) e reação de Kirino")
               for i in (63, 64, 66, 71, 72, 73, 74, 75, 76, 77)}}
VERIFICADAS = [(c, None) for c in ("BKIR_0045A", "BKIR_0048T", "BKIR_0050A", "BKIR_0053G", "BKIR_0055A")]
