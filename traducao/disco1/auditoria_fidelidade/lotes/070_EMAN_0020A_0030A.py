# Lote 070: EMAN_0020A e EMAN_0030A lidas inteiras (ida à escola; as duas marmitas). Partes neutras fiéis (doces da
# família Tamura; Akagi e a cantina; a marmita da mãe). 0030A @95 『お兄ちゃんのパン……』 → "Onii-chan no Pan..." (título
# cortado mantido); @102 固い友情の誓い → "juramento de amizade inabalável": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: o clima de casal na ida à escola (0020A) e a marmita da namorada, "aura de
# casalzinho", "lembranças da juventude", "fiquei feliz" (0030A) — Manami, menor de idade.
LOTE = "070_EMAN_0020A_0030A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance/namoro Kyousuke × Manami (personagem menor de idade)"
grupos = {"EMAN_0020A": (30, 31, 32, 33, 44, 45, 52, 59, 66, 72, 73, 75, 76, 103, 110, 112, 113, 137, 138),
          "EMAN_0030A": (30, 31, 44, 52, 53, 55, 56, 63, 70, 72, 73, 74, 89, 92, 115, 116, 118, 119, 126, 127, 129, 139,
                         141, 142, 144, 145, 151, 157, 158, 161, 162, 164, 196, 209, 211, 212, 213, 214, 218, 219, 220, 221,
                         229, 244)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("EMAN_0020A", "EMAN_0030A")]
