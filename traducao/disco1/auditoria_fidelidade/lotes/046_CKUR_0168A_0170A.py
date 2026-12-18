# Lote 046: CKUR_0168A e CKUR_0170A lidas inteiras (as irmãs da Kuroneko; a mesa digitalizadora quebra; "o que eu sou
# para você?"). Partes neutras fiéis. 0168A @59/@62 ビッチさん → "Vadia" (intensidade do JP mantida; fala de criança
# repetindo o apelido).
# FORA DO ESCOPO, sem julgamento semântico: as irmãs supondo namoro/casamento e o "pacto" (0168A); a pergunta sobre o
# que Kuroneko é para Kyousuke e a resposta "amiga/irmã/caloura" que a magoa (0170A @165–@265) — personagem menor de
# idade.
LOTE = "046_CKUR_0168A_0170A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0168A": (48, 51, 52, 53, 77, 78, 82, 83, 84, 85, 86, 88, 89, 90, 91, 92, 95, 96, 123, 124),
          "CKUR_0170A": (165, 172, 178, 180, 181, 182, 183, 184, 193, 197, 198, 204, 206, 213, 214, 215, 221, 227, 230,
                         231, 237, 243, 245, 247, 248, 255, 256, 262, 263, 265)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0168A", "CKUR_0170A")]
