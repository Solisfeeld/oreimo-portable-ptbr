# Lote 093: FAYA_0044A (clímax da rota Ayase: telefonema da Manami, confronto, término, final) lida inteira.
# Fiéis nas partes neutras: @16 地味子 → "Sem-graça" (GLOSSARIO); @22–@23 "Mana-chan" e a dúvida do narrador;
# @56–@61; @75 celular na cara; @79 秘密 → "Segredo."; @92; @336 兄貴 → "maninho" (GLOSSARIO); @339 frase-título;
# @377/@379 avisos de opções. @382 permanece CONFIRMADA (interface, "Initial start").
# FORA DO ESCOPO, sem julgamento semântico: o namoro com a Ayase e a reação da Manami (@24–@35, @62–@91); o confronto
# Kirino × Ayase sobre o irmão e a declaração mútua de posse entre irmãos (@113–@208); o término (@217–@305); o
# desfecho (@327–@334). Personagens menores de idade / romance entre irmãos.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "093_FAYA_0044A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "FAYA_0044A"
NEUTRAS = {1, 16, 20, 21, 22, 23, 41, 43, 45, 51, 56, 57, 58, 59, 60, 61, 74, 75, 76, 77, 78, 79, 80, 81, 92, 110, 111,
           311, 313, 319, 320, 331, 332, 336, 337, 338, 339, 377, 379}
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "namoro/término com Ayase (menor de idade); posse/ciúme entre irmãos; sentimentos da Manami")
            for i in restantes(C, NEUTRAS)}
VERIFICADAS = [(C, sorted(NEUTRAS))]
