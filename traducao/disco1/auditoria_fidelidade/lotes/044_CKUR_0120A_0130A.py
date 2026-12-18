# Lote 044: CKUR_0120A, 0125T, 0130A lidas inteiras (na casa da Kuroneko; o curso de mangá). Partes neutras fiéis.
# 0125T @70 本物の妹属性 → "queda genuína por irmãzinhas": fiel. 0130A @194 猫の手も借りたい → "pedir ajuda até pro gato"
# (trocadilho com Kuroneko preservado).
# FORA DO ESCOPO, sem julgamento semântico: expectativa/desapontamento por estarem sozinhos em casa (0120A @37–@47;
# 0125T @192–@203) e a piada sobre as irmãs pequenas de Kuroneko serem "tão fofas" / Kyousuke "pervertido" (0125T @104,
# @109, @110, @124) — personagens menores de idade.
LOTE = "044_CKUR_0120A_0130A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
grupos = {("CKUR_0120A", (37, 38, 44, 45, 47)): ("romance/intimidade (contexto)",
                                                  "tensão romântica por estarem a sós (Kuroneko, menor de idade)"),
          ("CKUR_0125T", (192, 198, 199, 203)): ("romance/intimidade (contexto)",
                                                  "tensão romântica por estarem a sós (Kuroneko, menor de idade)"),
          ("CKUR_0125T", (104, 109, 110, 124)): ("conteúdo sugestivo (contexto)",
                                                  "piada de interesse de Kyousuke pelas irmãs pequenas de Kuroneko (crianças)")}
DECISOES = {(c, i): (FORA, cl, m) for (c, ids), (cl, m) in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0120A", "CKUR_0125T", "CKUR_0130A")]
