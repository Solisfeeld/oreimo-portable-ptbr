# Lote 055: DSAO_0029A e DSAO_0030G lidas inteiras (o noivado arranjado; a "ideia brilhante"). Partes neutras fiéis.
# 0029A @93/@99 マジでおじゃるか → "Falas sério, vossa mercê?" (registro arcaico de corte recriado); @359 思い立ったが吉日
# → "Não se deixa pra amanhã o que se decide hoje": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: a fantasia de "Romeu e Julieta" de Kyousuke (0029A @257–@269) e o trecho de
# duplo sentido erótico com contato físico (0030G @53–@86) — Saori, menor de idade.
LOTE = "055_DSAO_0029A_0030G"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
grupos = {("DSAO_0029A", (257, 259, 261, 267, 268, 269)): ("romance/intimidade (contexto)",
                                                          "insinuação de romance proibido envolvendo Saori (menor de idade)"),
          ("DSAO_0030G", (53, 54, 56, 57, 59, 60, 62, 63, 64, 65, 66, 77, 78, 84, 85, 86)):
              ("conteúdo sugestivo (contexto)", "duplo sentido erótico e contato físico com Saori (menor de idade)")}
DECISOES = {(c, i): (FORA, cl, m) for (c, ids), (cl, m) in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("DSAO_0029A", "DSAO_0030G")]
