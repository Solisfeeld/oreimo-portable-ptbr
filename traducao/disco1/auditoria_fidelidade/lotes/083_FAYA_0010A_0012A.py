# Lote 083: FAYA_0010A, 0011T, 0012A lidas inteiras (fim do semestre; Ayase convida Kyousuke p/ o sábado; Kirino na rua).
# Partes neutras fiéis: @0011T@115 呼吸するくらいしか予定がない → "o único compromisso... é respirar"; @0011T@122 引かれた →
# "ela se assustou" (aceitável); @0012A@39 キモいって → "Nojento." Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: flerte/expectativa romântica de Kyousuke com a Ayase (menor de idade).
LOTE = "083_FAYA_0010A_0012A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "flerte / expectativa romântica com Ayase (menor de idade)"
IDS = {"FAYA_0010A": (27, 33, 39, 40, 41, 42),
       "FAYA_0011T": (60, 75, 79, 83, 159, 160, 161, 186, 202),
       "FAYA_0012A": (24, 26, 28, 29, 73, 74)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
