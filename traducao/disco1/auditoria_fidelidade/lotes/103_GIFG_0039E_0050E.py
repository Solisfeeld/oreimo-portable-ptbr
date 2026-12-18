# Lote 103: GIFG_0039E (BAD END: interrogatório do pai), GIFG_0040A, GIFG_0042A (jogos "no limite"; o xampu) e
# GIFG_0050E (final) lidas inteiras. Fiéis: @0039E@78 嫌な予感どころの話じゃない → "muito pior que um mau
# pressentimento"; @103 濡れ衣 → "acusação falsa"; @0040A@55–@57 reflexão completa; @0042A@11 やかましい桐乃のお供 →
# "serviço de acompanhante da Kirino barulhenta"; @13 ドン引き → "fiquei chocado"; @60; @0050E@19 間抜け → "tonto".
# Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: acusação de olhar/assediar a própria irmã (@0039E@89–@96) e a cena do banho
# (@0042A@35–@49). Personagem menor de idade / tema entre irmãos.
LOTE = "103_GIFG_0039E_0050E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = {"GIFG_0039E": (89, 90, 92, 94, 96), "GIFG_0042A": (35, 39, 41, 42, 43, 44, 45, 46, 47, 48, 49)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)",
                     "acusação de assédio à irmã / cena de banho com personagem menor de idade")
            for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("GIFG_0039E", "GIFG_0040A", "GIFG_0042A", "GIFG_0050E")]
