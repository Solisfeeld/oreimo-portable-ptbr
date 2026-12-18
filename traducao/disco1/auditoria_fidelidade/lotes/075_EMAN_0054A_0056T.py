# Lote 075: EMAN_0054A e EMAN_0056T lidas inteiras. Conferidas e fiéis só as unidades neutras (títulos; levar as coisas
# para casa no fim do semestre, 0054A @13–@35). O resto (rota Manami: relação romântica com personagem menor de idade)
# vai para FORA DO ESCOPO, sem julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "075_EMAN_0054A_0056T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0054A": {1, 14, 15, 21, 22, 24, 25, 26, 28, 29, 31, 32, 34, 35}, "EMAN_0056T": {1}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: relação romântica com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
