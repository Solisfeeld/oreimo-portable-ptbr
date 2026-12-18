# Lote 077: EMAN_0062A, 0064T, 0066A lidas inteiras. Conferidas e fiéis só as unidades neutras (títulos; Kyousuke pede
# conselho à Kirino e a visita à doceria; falas de Kirino e Kyousuke sem conteúdo romântico; o resfriado de Manami).
# 0062A @96 体の良い振り文句 → "um jeito educado de dar o fora": fiel. 0064T @154 超が百個つくほど鈍感 → "lerdo com cem
# 'super' na frente": fiel.
# O resto (rota Manami: declaração e relação romântica com personagem menor de idade) vai para FORA DO ESCOPO, sem
# julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "077_EMAN_0062A_0066A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0062A": {1, 12, 13, 23, 24, 41, 43, 44, 45, 51, 52, 58, 59, 61, 62, 63, 115, 117, 118, 121, 127, 128,
                          130, 132, 133, 135, 157, 158, 163, 165, 166, 172, 174, 180},
           "EMAN_0064T": {1, 47, 48, 61, 62, 100, 114, 118, 123, 124, 129, 160, 165, 170, 173, 174, 233, 234, 241, 245,
                          246, 251, 256, 263},
           "EMAN_0066A": {1, 37, 43, 49, 50, 52, 58, 62, 146, 147, 153, 158, 159, 161, 169, 170, 171, 173, 174, 177, 178,
                          179, 191, 193, 194}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: relação romântica com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
