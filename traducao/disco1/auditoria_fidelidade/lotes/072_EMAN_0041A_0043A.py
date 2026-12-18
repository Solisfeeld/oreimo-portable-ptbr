# Lote 072: EMAN_0041A, 0042G, 0043A lidas inteiras. Conteúdo: namoro na rota Manami (personagem menor de idade).
# Conferidas e fiéis só as unidades neutras (títulos; Kyousuke conferindo a carteira, 0043A @38–@40). O resto vai para
# FORA DO ESCOPO, sem julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "072_EMAN_0041A_0043A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0041A": {1}, "EMAN_0042G": {1}, "EMAN_0043A": {1, 38, 39, 40}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: namoro com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
