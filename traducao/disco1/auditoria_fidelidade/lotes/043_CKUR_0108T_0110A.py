# Lote 043: CKUR_0108T e CKUR_0110A lidas inteiras (o "porquê" de Kuroneko; começo do trabalho de assistente). Fiéis.
# 0108T @224 神への捧げ…名作への貢 → "oferecem aos deuses… tributo a uma obra-prima": fiel.
# FORA DO ESCOPO, sem julgamento semântico: "segundas intenções em entrar na minha casa" e "quero ver o seu quarto"
# (0110A @229/@230/@232/@248/@250) — personagem menor de idade.
LOTE = "043_CKUR_0108T_0110A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("CKUR_0110A", i): (FORA, "romance/intimidade (contexto)",
            "insinuação de intenções românticas ao entrar na casa/quarto de Kuroneko (menor de idade)")
            for i in (229, 230, 232, 248, 250)}
VERIFICADAS = [(c, None) for c in ("CKUR_0108T", "CKUR_0110A")]
