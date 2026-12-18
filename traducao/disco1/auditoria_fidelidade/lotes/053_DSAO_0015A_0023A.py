# Lote 053: DSAO_0015A, 0020A, 0023A lidas inteiras. Partes neutras fiéis (perguntas à Kirino; a alta da Saori; o chat).
# 0015A @196 馬鹿なの？死ぬの？ → "você é burro? Quer morrer?" (bordão de internet mantido); 0023A @17 ＫＹ → "sem noção";
# @103 仏の顔も三度まで → "Nem Buda aguenta mais de três vezes": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: a "promessa para o futuro" como sentido de guardar algo de uma garota
# (0015A @172–@181) e a piada das "três medidas" da Saori (0023A @38–@40) — personagem menor de idade.
LOTE = "053_DSAO_0015A_0023A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
grupos = {("DSAO_0015A", (172, 178, 179, 180, 181)): ("romance/intimidade (contexto)",
                                                      "interpretação romântica ('promessa para o futuro') do gesto da Saori (menor de idade)"),
          ("DSAO_0023A", (38, 39, 40)): ("conteúdo sugestivo (contexto)", "piada das três medidas da Saori (menor de idade)")}
DECISOES = {(c, i): (FORA, cl, m) for (c, ids), (cl, m) in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("DSAO_0015A", "DSAO_0020A", "DSAO_0023A")]
