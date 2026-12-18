# Lote 078: EMAN_0070E, 0080E, 0090E (finais da rota Manami; fim do bloco EMAN). Conferidas e fiéis só as unidades
# neutras: títulos, avisos de opção e a abertura do festival de fogos (0070E @14–@17). O resto (encontros românticos com
# personagem menor de idade) vai para FORA DO ESCOPO, sem julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "078_EMAN_0070E_0090E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0070E": {1, 14, 15, 16, 17, 167, 169}, "EMAN_0080E": {1, 253, 255}, "EMAN_0090E": {1, 126, 128}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: relação romântica com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
