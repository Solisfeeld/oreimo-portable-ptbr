# Lote 097: GIFG_0005T (Conversa a Dois), GIFG_0008A, GIFG_0009E (BAD END) e GIFG_0010A (shopping; encontro com a Ayase)
# lidas inteiras. Fiéis: @0005T@34 地雷踏んじまった → "Pisei numa mina"; @109 ドＳ → "supersádica"; @0008A@15 鬼軍曹 →
# "sargento demoníaco"; @0009E@46 『してやったり』 → "te peguei"; @0010A@18 ごった煮 → "muvuca danada"; @125 fala longa
# completa; @187 異様なまでの愛情 → "amor anormal"; @226 虚脱感 → "prostração". Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: a armação da Kirino acusando o irmão de lhe mostrar material adulto
# (@0009E@27–@33) e a suspeita de "fetiche por irmã" (@0010A@204–@218). Personagem menor de idade / tema entre irmãos.
LOTE = "097_GIFG_0005T_0010A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IDS = {"GIFG_0009E": (27, 29, 31, 33), "GIFG_0010A": (204, 205, 206, 212, 213, 214, 216, 217, 218)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)",
                     "insinuação sexual envolvendo irmã menor de idade (armação/suspeita de fetiche)")
            for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("GIFG_0005T", "GIFG_0008A", "GIFG_0009E", "GIFG_0010A")]
