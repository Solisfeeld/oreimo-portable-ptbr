# Lote 089: FAYA_0033A (Ayase × Kuroneko; cosplay; aparece a Kanako) e FAYA_0034T (Kanako, Conversa a Dois) lidas
# inteiras. Fiéis: @0033A@46 スイーツ２号 → "Patricinha nº 2"; @52/@67 邪気眼電波女 → "pirada do olho maligno" (termo
# do GLOSSARIO); @75 ビッチ → "Vadia" (insulto, mantém intensidade); @116 脳の代わりに綿 → "algodão no lugar do cérebro";
# @138 煉獄の炎 completo; @322 クソガキ → "pirralha"; @364 信者 → "fã" (adequado); @0034T@165 くそがき → "Pirralha".
# Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: insinuação de que a Ayase se aproximou do Kyousuke (@0033A@95); ciúme/sondagem
# da relação com a Kuroneko (@0033A@176–@209, falas da Ayase); "chance de aumentar a afeição" (@0033A@237); o falso
# "namorado" diante da Kanako (@0034T@77–@141). Personagens menores de idade.
LOTE = "089_FAYA_0033A_0034T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "subtexto romântico / falso namoro envolvendo Ayase (menor de idade)"
IDS = {"FAYA_0033A": (95, 176, 183, 187, 200, 206, 209, 237),
       "FAYA_0034T": (77, 82, 88, 94, 99, 104, 105, 108, 114, 118, 121, 123, 136, 140, 141)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
