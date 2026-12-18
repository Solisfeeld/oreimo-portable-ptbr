# Lote 108: KIFK_0001A (rota Kanako: o pedido do "SisSis" pela Ayase, as saídas com a Kanako, o filme, o fim de tarde)
# lida inteira. Fiéis nas partes neutras: @24 汗びっしょり → "suando em bicas"; @49 根気強い → "persistente"; @66
# 全年齢版 → "versão livre"; @97 厄介な女 → "mulher problemática"; @135 何年待たせる → "Quantos anos você ia me deixar
# esperando"; @137–@138 いじめっ娘 → "garota mais tirana"; @175–@176 金のかかる女 → "mulher que custa caro"; @181 連れない
# → "tão fria"; @419. Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: braço dado como "recompensa", convite/flerte, acusação de "lolicon", conversa
# sobre romance/namorados e a cena do filme reencenada (@149–@154, @187, @221–@251, @266–@412, com exceções neutras).
# Personagem menor de idade.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "108_KIFK_0001A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "KIFK_0001A"
todas = restantes(C, set())
F = {149, 150, 151, 153, 154, 187, 221, 228, 230, 232, 233, 234, 245, 251} | {i for i in todas if 266 <= i <= 412}
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "flerte/encontro e conversa romântica com a Kanako (menor de idade)") for i in todas if i in F}
VERIFICADAS = [(C, sorted(set(todas) - F))]
