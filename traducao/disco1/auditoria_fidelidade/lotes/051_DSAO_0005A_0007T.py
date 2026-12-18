# Lote 051: DSAO_0005A e DSAO_0007T lidas inteiras. Partes neutras fiéis (fuga do maid café; Kyousuke guarda a coleção).
# 0005A @30 君子危うきに近寄らず → "homem prudente não se aproxima do perigo"; @145 越後屋の黄金のお菓子 → "docinho dourado
# do Echigoya"; @154 殿が御無体を → "Que crueldade, meu senhor!": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: o jogo de "flags" entre Saori e Kyousuke, a "palpitada" dele, "garota de
# verdade", "rapazes na puberdade", "donzela do seu coração" (DSAO_0007T) — Saori, menor de idade.
LOTE = "051_DSAO_0005A_0007T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "flerte/insinuação romântica Kyousuke × Saori (personagem menor de idade)"
IDS = (41, 46, 49, 56, 60, 61, 67, 75, 80, 81, 85, 88, 95, 97, 99, 100, 110, 114, 115, 121, 124, 131, 133, 134, 135, 139,
       140, 144, 145, 150, 189, 194, 198, 205, 263, 267, 271, 272, 273, 277, 283, 286, 287, 292)
DECISOES = {("DSAO_0007T", i): (FORA, "romance/intimidade (contexto)", M) for i in IDS}
VERIFICADAS = [(c, None) for c in ("DSAO_0005A", "DSAO_0007T")]
