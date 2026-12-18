# Lote 066: DSAO_0100E, 0102E, 0105E, 0110E lidas inteiras (finais da rota Saori; fim do bloco DSAO). Partes neutras
# fiéis. 0102E/0105E ざんねん　きょうすけの　ものがたりは　これで　おわってしまった！ → "QUE PENA! A AVENTURA DE KYOUSUKE
# TERMINOU AQUI!" (paródia de tela de game over preservada).
# FORA DO ESCOPO, sem julgamento semântico: a cerimônia de casamento com Saori, "as minhas primeiras vezes", "ムラッと",
# "a minha esposa é a mais fofa do mundo" (0110E @12–@68) — a idade de Saori no epílogo não é afirmada; ela era menor
# durante a rota.
LOTE = "066_DSAO_0100E_0110E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = (12, 13, 15, 17, 18, 19, 20, 21, 22, 23, 24, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 53, 54,
       55, 56, 57, 58, 59, 63, 65, 66, 67, 68)
DECISOES = {("DSAO_0110E", i): (FORA, "romance/intimidade (contexto)",
            "casamento e insinuação sexual com Saori (menor durante a rota; idade no epílogo não afirmada)") for i in IDS}
VERIFICADAS = [(c, None) for c in ("DSAO_0100E", "DSAO_0102E", "DSAO_0105E", "DSAO_0110E")]
