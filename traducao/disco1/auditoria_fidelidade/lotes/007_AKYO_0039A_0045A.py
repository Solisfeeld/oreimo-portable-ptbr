# Lote 007: AKYO_0039A, AKYO_0040A, AKYO_0043T, AKYO_0045A lidas inteiras. Fiéis (0039A @336–337: 両雄並び立たず →
# idiomatismo 'dois bicudos não se beijam', adaptação fiel). Flerte Kyousuke × Manami (colegial) e o tema da 'cachoeira
# casamenteira' → FORA DO ESCOPO, sem julgamento semântico.
LOTE = "007_AKYO_0039A_0045A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "flerte/insinuação romântica Kyousuke × Manami (colegial)"
DECISOES = {**{("AKYO_0043T", i): (FORA, "romance/intimidade (contexto)", M)
               for i in (76, 77, 80, 83, 88, 89, 93, 99, 103, 104, 111, 119, 122, 127, 128, 134, 135, 139)},
            **{("AKYO_0045A", i): (FORA, "romance/intimidade (contexto)", M)
               for i in (25, 27, 28, 29, 35, 41, 42, 48, 51, 57, 58, 60, 66, 67, 114, 115, 116, 122, 123, 124,
                         167, 173, 174, 180, 181, 182, 183, 184)}}
VERIFICADAS = [("AKYO_0039A", None), ("AKYO_0040A", None), ("AKYO_0043T", None), ("AKYO_0045A", None)]
