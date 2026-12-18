# Lote 029: BKIR_0109E, 0110A, 0113G, 0115A, 0120A lidas inteiras. Partes neutras fiéis (Comiket, balde de água,
# DOGEZA, "último recurso").
# FORA DO ESCOPO, sem julgamento semântico: rua de love hotels com a irmã (0110A @42/@43/@49); o hotel em que entraram
# juntos (0113G @25/@31/@43/@44/@50); jogo +18 que Kyousuke quer jogar com a irmã e o duplo sentido de ヤる
# (0120A @122/@123/@129/@144/@145/@154) — personagem menor de idade.
LOTE = "029_BKIR_0109E_0120A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
S = "conteúdo sugestivo (contexto)"
grupos = {("BKIR_0110A", (42, 43, 49)): "rua de love hotels percorrida com a irmã (menor de idade)",
          ("BKIR_0113G", (25, 31, 43, 44, 50)): "menção ao love hotel com a irmã (menor de idade)",
          ("BKIR_0120A", (122, 123, 129, 144, 145, 154)): "jogo +18 a ser jogado com a irmã; duplo sentido de ヤる (menor de idade)"}
DECISOES = {(c, i): (FORA, S, m) for (c, ids), m in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("BKIR_0109E", "BKIR_0110A", "BKIR_0113G", "BKIR_0115A", "BKIR_0120A")]
