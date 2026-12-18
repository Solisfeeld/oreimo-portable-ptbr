# Lote 080: FAYA_0002A e FAYA_0003A lidas inteiras. Partes neutras fiéis (Ayase descobre que Kyousuke assumiu a culpa e
# pede desculpas; ela quer entender o hobby da Kirino; a versão para todas as idades de SisSis explicada pela Kirino).
# 0002A @175–@179 a mensagem "Ao grande mentiroso do Onii-san" e o P.S.: fiéis.
# FORA DO ESCOPO, sem julgamento semântico: o pretexto do "laço de amor" entre os irmãos (0002A @112–@114; 0003A
# @40–@94); "a relação com a Ayase começou a se mover" (0002A @217); jogar com a Ayase o jogo de romance entre irmãos e a
# reação de Kyousuke a ela (0003A @397–@515, exceto a explicação neutra da Kirino) — personagens menores de idade.
LOTE = "080_FAYA_0002A_0003A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance entre irmãos (pretexto) / insinuação romântica com Ayase (menores de idade)"
grupos = {"FAYA_0002A": (112, 113, 114, 217),
          "FAYA_0003A": (40, 41, 42, 43, 45, 65, 66, 89, 90, 91, 93, 94, 397, 404, 405, 413, 419, 420, 422, 423, 424, 430,
                         431, 437, 440, 441, 447, 449, 451, 452, 454, 455, 500, 505, 506, 512, 513, 515)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("FAYA_0002A", "FAYA_0003A")]
