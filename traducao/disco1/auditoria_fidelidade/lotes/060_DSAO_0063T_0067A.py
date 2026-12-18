# Lote 060: DSAO_0063T, 0064G, 0065A, 0067A lidas inteiras. Partes neutras fiéis (o estado da Saori; a conversa com o
# pai: "a infelicidade dos filhos é responsabilidade dos pais"). 0063T @115 年貢の納め時 → "hora de pagar o tributo"
# (sentido de "acabou para mim"; a piada de @156 depende do literal): fiel.
# FORA DO ESCOPO, sem julgamento semântico: "tapete vermelho com Kyousuke" (0063T @165/@166); as fotos de cosplay
# provocante da Saori e as reações de Kyousuke (0064G); "regenerá-la de corpo e alma" do noivo adulto e "cheiro de coisa
# adulta" (0065A @67/@76); a mãe insinuando namoro com Manami (0067A @25–@33) — personagens menores de idade.
LOTE = "060_DSAO_0063T_0067A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
R, S = "romance/intimidade (contexto)", "conteúdo sugestivo (contexto)"
grupos = {("DSAO_0063T", (165, 166)): (R, "insinuação de casamento Kyousuke × Saori (menor de idade)"),
          ("DSAO_0064G", (1, 37, 38, 46, 47, 48, 53, 54, 60, 61, 62, 63, 72, 74, 75, 76, 77, 78, 79, 80, 82, 83, 84, 85,
                          86, 96, 97, 99, 100, 101)): (S, "fotos de cosplay provocante da Saori (menor de idade) e reações"),
          ("DSAO_0065A", (67, 76)): (S, "insinuação sexual do noivo adulto em relação à Saori (menor de idade)"),
          ("DSAO_0067A", (25, 26, 27, 29, 31, 33)): (R, "mãe insinua namoro com Manami (menor de idade)")}
DECISOES = {(c, i): (FORA, cl, m) for (c, ids), (cl, m) in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("DSAO_0063T", "DSAO_0064G", "DSAO_0065A", "DSAO_0067A")]
