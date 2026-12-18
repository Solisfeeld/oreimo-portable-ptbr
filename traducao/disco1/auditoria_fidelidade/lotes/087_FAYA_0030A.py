# Lote 087: FAYA_0030A (ida à Comiket de verão com a Ayase; trem lotado; fila) lida inteira. Fiéis: @44 recado da Manami
# completo; @107 どぉ～せ俺なんか → "Afinaaal, ninguém confia em mim"; @113 根に持ってる → "guardando rancor";
# @116 descrição do calor completa; @192 友達 → "as amigas" (Kuroneko, confirmado em @199). Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: subtexto de "encontro"/namoro (@24–@28, @33, @35, @40, @42) e o mal-entendido
# de assédio no trem com a Ayase, menor de idade (@55–@82).
LOTE = "087_FAYA_0030A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = (24, 25, 26, 27, 28, 33, 35, 40, 42, 55, 56, 57, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 79, 80, 81, 82)
DECISOES = {("FAYA_0030A", i): (FORA, "romance/intimidade (contexto)",
                                "subtexto romântico / mal-entendido de toque físico envolvendo Ayase (menor de idade)")
            for i in IDS}
VERIFICADAS = [("FAYA_0030A", None)]
