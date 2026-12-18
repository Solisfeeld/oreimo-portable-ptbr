# Lote 104: HKYM_0000E (if · Um certo mistério em Kyoto: Kyousuke e Akagi, a porta antiga, o "Fushimi Inari Oculto",
# paródia 8-bit, volta à escola e o mundo alterado pelo desejo) lida inteira (@1–@704).
# Fiéis: @23; @33 男二人 → "Dois marmanjos"; @87 魑魅魍魎 → "espírito e assombração"; @88 不毛 → "infinitamente inútil";
# @169 往年の８bit機 → "console 8-bit das antigas"; @179 京都千二百年 completo; @182 ゆとり世代 → "geração yutori";
# @226 piada geográfica (Fushimi × Sanjo/Higashiyama) completa; @255 ご都合主義 → "conveniência de roteiro";
# @372 ショボイ → "xexelento"; @496 onomatopeias; @505–@507. Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: o desejo do Akagi sobre a irmã e "mudar as leis" (@241–@244, @388); o
# carinho da Kirino alterada (@484–@496) e a sequência de posse/ciúme da irmã (@528–@674). Romance entre irmãos /
# personagem menor de idade.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "104_HKYM_0000E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "HKYM_0000E"
todas = restantes(C, set())
F = {241, 242, 243, 244, 388, 484, 485, 491, 492, 495, 496} | {i for i in todas if 528 <= i <= 674}
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "desejo/obsessão romântica entre irmãos (personagem menor de idade)") for i in todas if i in F}
VERIFICADAS = [(C, sorted(set(todas) - F))]
