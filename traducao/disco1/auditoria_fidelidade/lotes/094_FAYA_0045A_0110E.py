# Lote 094: FAYA_0045A (desfecho alternativo do confronto), FAYA_0100E (NORMAL END) e FAYA_0110E (BAD END) lidas
# inteiras. Fiéis nas partes neutras: @0100E@14 薄い本 → "livro fininho"; @21 お袋たち → "a mãe e o pai"; @51 『戦利品』
# → "espólios"; @61–@64 reflexão final completa; @0110E@111 泣き喚く → "aos gritos e prantos"; avisos de opções.
# Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: a fala do Kyousuke à irmã e a pergunta "se eu não fosse sua irmã"
# (@0045A@43–@127, salvo reações neutras); o término/ciúme/acusação de traição no BAD END (@0110E@21–@92).
# Personagens menores de idade / romance entre irmãos.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "094_FAYA_0045A_0110E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "namoro com Ayase (menor de idade) / sentimentos entre irmãos"
NEUTRAS = {"FAYA_0045A": {1, 18, 23, 24, 37, 38, 41, 47, 60, 61, 69, 75, 77, 79, 104, 108},
           "FAYA_0100E": set(), "FAYA_0110E": {1, 111, 112, 114, 140, 142}}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M)
            for c, n in NEUTRAS.items() if c != "FAYA_0100E" for i in restantes(c, n)}
VERIFICADAS = [("FAYA_0045A", sorted(NEUTRAS["FAYA_0045A"])), ("FAYA_0100E", None),
               ("FAYA_0110E", sorted(NEUTRAS["FAYA_0110E"]))]
