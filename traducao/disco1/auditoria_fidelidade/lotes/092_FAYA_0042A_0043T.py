# Lote 092: FAYA_0042A (Kyousuke conta à Ayase o pedido da Kirino; a Kirino aparece; telefonema da Kuroneko) e
# FAYA_0043T (confronto, Conversa a Dois) lidas inteiras. Fiéis nas partes neutras: @0042A@60; @140 『親友』 → "melhor
# amiga" entre aspas; @162 現場押さえた → "pegar os dois no flagra"; @177 タチ悪ィ → "Que coisa mais maligna" (ok);
# @178 修羅場 → "barraco" (termo da rota); @205–@208 metalinguagem do jogo; @0043T@145 motivo da Comiket completo.
# Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: falas sobre o namoro Kyousuke–Ayase e a revelação (@0042A@54, @68–@108,
# @183–@188, @211) e o confronto da Kirino sobre o namoro, com subtexto de ciúme entre irmãos (@0043T@56–@139,
# @149–@169, @180–@181). Personagens menores de idade / romance entre irmãos.
LOTE = "092_FAYA_0042A_0043T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "namoro com Ayase (menor de idade) / ciúme entre irmãos"
IDS = {"FAYA_0042A": (54, 68, 70, 76, 77, 79, 80, 87, 88, 94, 95, 96, 97, 98, 99, 107, 108, 183, 185, 187, 188, 211),
       "FAYA_0043T": (56, 72, 77, 84, 93, 98, 103, 108, 112, 117, 118, 124, 125, 129, 139, 149, 150, 157, 169, 180, 181)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
