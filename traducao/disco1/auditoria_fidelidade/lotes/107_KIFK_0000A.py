# Lote 107: KIFK_0000A (rota Kanako: o "empresário" reconhecido, o show, a chantagem e o restaurante) lida inteira.
# Fiéis: @24 何を隠そう → "Não é segredo nenhum"; @114 偉い年下ばかり → "mais novos admiráveis"; @174 アホ → "tapada";
# @187 芋づる式 → "uma coisa puxa a outra"; @191/@333 fala manhosa completa; @211 タメ口 → "falando de igual pra igual";
# @229 デブ → "gorducha"; @234 completa; @273 trocadilho 腹立った/腹減った → "raiva"/"fome" (sentido mantido);
# @304 餓鬼 → "gaki". Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: acusação de toque físico em personagem menor de idade (@65–@76) e o jogo de
# "host"/"lady" com a Kanako (@246–@265).
LOTE = "107_KIFK_0000A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = (65, 67, 73, 74, 76, 246, 247, 248, 249, 250, 251, 252, 253, 254, 258, 259, 260, 261, 262, 263, 264, 265)
DECISOES = {("KIFK_0000A", i): (FORA, "romance/intimidade (contexto)",
                                "toque físico / jogo de flerte (\"host\") com a Kanako (menor de idade)") for i in IDS}
VERIFICADAS = [("KIFK_0000A", None)]
