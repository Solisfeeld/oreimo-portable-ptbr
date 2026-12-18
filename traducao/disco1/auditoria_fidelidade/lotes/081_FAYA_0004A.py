# Lote 081: FAYA_0004A lida inteira (Ayase joga a versão para todas as idades de SisSis). Partes neutras fiéis (as falas
# hostis da Rinko lidas no jogo; Ayase achando a Rinko parecida com a Kirino). @261 さすがに引くわ！この変態！通報しますよ！ →
# Kyousuke devolvendo à Ayase as frases dela: fiel.
# FORA DO ESCOPO, sem julgamento semântico: atração de Kyousuke por Ayase (@26–@31); pedido da versão adulta e reação
# (@260–@264); trechos de romance entre irmãos do jogo e as reações a eles (@296–@370).
LOTE = "081_FAYA_0004A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "atração por Ayase (menor de idade) / romance entre irmãos no jogo SisSis"
IDS = (26, 27, 28, 30, 31, 260, 261, 264, 296, 301, 306, 311, 325, 330, 342, 355, 356, 362, 363, 369, 370)
DECISOES = {("FAYA_0004A", i): (FORA, "romance/intimidade (contexto)", M) for i in IDS}
VERIFICADAS = [("FAYA_0004A", None)]
