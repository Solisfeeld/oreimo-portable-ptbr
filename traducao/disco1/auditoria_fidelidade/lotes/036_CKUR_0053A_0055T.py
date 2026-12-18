# Lote 036: CKUR_0053A e CKUR_0055T lidas inteiras (Akiba com Saori e Kuroneko). Fiéis.
# 0055T @240 「…………ええ」 (concordando com "você não vai contar, né") → "............Não.": resposta correta em PT a uma
# pergunta negativa (sem inversão). @64 拒絶している → "estou rejeitando você": fiel.
# FORA DO ESCOPO, sem julgamento semântico: Saori insinuando que Kuroneko "está contente" com a presença de Kyousuke
# (0053A @94/@97) e o "achei meio triste" de Kyousuke (0055T @124) — personagem menor de idade.
LOTE = "036_CKUR_0053A_0055T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0053A": (94, 97), "CKUR_0055T": (124,)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0053A", "CKUR_0055T")]
