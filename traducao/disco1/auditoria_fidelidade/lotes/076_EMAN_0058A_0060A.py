# Lote 076: EMAN_0058A e EMAN_0060A lidas inteiras. Conferidas e fiéis só as unidades neutras (títulos; ida ao parque;
# a lembrança de infância e a menção a Ayase como origem do conselho, 0058A @126–@133/@260–@269; a ligação de Manami
# avisando que está doente, 0060A @14–@29). O resto (rota Manami: relação romântica com personagem menor de idade) vai
# para FORA DO ESCOPO, sem julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "076_EMAN_0058A_0060A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0058A": {1, 64, 65, 71, 74, 126, 127, 133, 260, 261, 267, 268, 269},
           "EMAN_0060A": {1, 14, 25, 26, 27, 28, 29}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: relação romântica com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
