# Lote 073: EMAN_0044T a EMAN_0049A lidas inteiras. Conferidas e fiéis as unidades neutras: títulos; Kuroneko avistada no
# parque e a desculpa de Kyousuke (0045A @127–@166); Kuroneko irritada e enigmática (0047A, exceto @40); a volta até
# Manami (0049A). 0047A @25/@55/@62 無様 → "deplorável"; @66 刻が呼んでいる → "O 'Tempo' me chama": fiéis.
# O resto (rota Manami: namoro com personagem menor de idade; reação romântica de Kuroneko) vai para FORA DO ESCOPO, sem
# julgamento semântico.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "073_EMAN_0044T_0049A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
NEUTRAS = {"EMAN_0044T": {1},
           "EMAN_0045A": {1, 127, 129, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158,
                          159, 160, 164, 165, 166},
           "EMAN_0046A": {1, 16, 17, 22},
           "EMAN_0047A": {1, 14, 15, 17, 22, 23, 25, 27, 28, 29, 31, 33, 34, 36, 37, 39, 50, 52, 53, 55, 56, 62, 63, 64, 66,
                          70},
           "EMAN_0048A": {1, 16, 17},
           "EMAN_0049A": {1, 15, 22, 23, 25, 26, 27, 28, 34, 35, 37, 38, 39, 40}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", "rota Manami: namoro com personagem menor de idade")
            for c, n in NEUTRAS.items() for i in restantes(c, n)}
VERIFICADAS = [(c, sorted(n)) for c, n in NEUTRAS.items()]
