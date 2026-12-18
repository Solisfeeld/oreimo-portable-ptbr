# Lote 015: AKYO_0136T, 0137A, 0138T lidas inteiras (AKYO_0135A já concluída no lote 014: só tinha @1–@33). Fiéis.
# 0136T @143/@146/@153: piada da ノーパン atribuída a Manami (colegial) → FORA DO ESCOPO (conteúdo sugestivo), sem
# julgamento semântico. 0137A @105 『おまえの存在しない』京都 e @106 生八つ橋: fiéis. 0138T @179 ドＳ → "sádica de
# carteirinha": fiel.
LOTE = "015_AKYO_0136T_0138T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("AKYO_0136T", i): (FORA, "conteúdo sugestivo (contexto)",
            "piada sobre ficar sem calcinha atribuída a Manami (personagem menor de idade)") for i in (143, 146, 153)}
VERIFICADAS = [(c, None) for c in ("AKYO_0135A", "AKYO_0136T", "AKYO_0137A", "AKYO_0138T")]
