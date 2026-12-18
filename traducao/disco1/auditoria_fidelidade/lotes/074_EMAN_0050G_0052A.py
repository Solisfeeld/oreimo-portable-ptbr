# Lote 074: EMAN_0050G e EMAN_0052A lidas inteiras. Conferidas e fiéis as unidades neutras: o banho e o despertar
# (0050G @13, @35–@42, @103–@112, só a parte sem conteúdo sugestivo); a volta sozinho, o recado ao Rock e a Kirino sem
# jantar (0052A). 0052A @105 任務とか役目 → "missão" e "incumbência": fiel.
# O resto (rota Manami: namoro/noivado com personagem menor de idade; sonho de conteúdo sugestivo) vai para FORA DO
# ESCOPO, sem julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "074_EMAN_0050G_0052A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0050G": {13, 35, 36, 37, 41, 42, 103, 104, 105, 107, 108, 109, 110, 111, 112},
           "EMAN_0052A": {1, 13, 14, 15, 36, 37, 39, 40, 47, 48, 55, 56, 58, 59, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93,
                          94, 95, 101, 102, 104, 105, 106, 108, 110, 112, 113, 115, 116, 118, 119, 122, 123, 131, 132, 133,
                          139, 140, 141, 142, 144, 146, 147, 149, 150, 152, 153, 154, 324, 330, 331, 337, 338, 339, 341,
                          342, 344, 345, 346, 352, 353, 355, 362}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: namoro com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
