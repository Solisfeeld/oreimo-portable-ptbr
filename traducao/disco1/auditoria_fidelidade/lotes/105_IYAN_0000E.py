# Lote 105: IYAN_0000E (if · Yuri proibido: a Ayase aparece, o bolo da Kuroneko e da Saori, os e-mails de ameaça, a
# suspeita final) lida inteira (@1–@1429). Fiéis: @1 禁断の百合編 → "Yuri proibido"; @30 オワタ＼(＾o＾)／ → "acabou
# \(^o^)/"; @57 fala longa completa; @200; @282 兄貴ヅラ → "bancar o irmão mais velho"; @696 兄さん → "nii-san"
# (Kuroneko); @824–@825 e @1088–@1089 textos das ameaças completos; @905 サブアドレス → "endereço secundário";
# @1147 精神はヤバくなり → "ficar mal da cabeça"; @1368 聖母 → "Virgem Maria"; @1371–@1381 dedução completa;
# @1383 ま　さ　か → "Não... pode... ser...?". Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: a cena de consolo/abraço entre a Ayase e a Kirino, no enquadramento "yuri"
# da rota (@1349–@1368, além das já marcadas). Personagens menores de idade.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "105_IYAN_0000E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "IYAN_0000E"
todas = restantes(C, set())
F = {i for i in todas if 1349 <= i <= 1368}
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "intimidade entre personagens menores de idade no enquadramento \"yuri\" da rota") for i in F}
VERIFICADAS = [(C, sorted(set(todas) - F))]
