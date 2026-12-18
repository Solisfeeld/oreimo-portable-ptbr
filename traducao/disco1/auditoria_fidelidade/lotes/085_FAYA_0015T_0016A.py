# Lote 085: FAYA_0015T (Saori conhece a Ayase; Conversa a Dois) e FAYA_0016A (Saori ajuda; foto de cosplay; despedida)
# lidas inteiras. Partes neutras fiéis: @0015T@41 美しい女性 → "bela moça"; @0015T@94 アホか → "Tá maluca!?";
# @0015T@183 調子がいい → "Sempre com essa lábia"; @0016A@80 かしこまりましたでござる → "Entendido, deveras!" (registro
# da Saori). Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: a Saori supõe um encontro romântico e Kyousuke confirma (@0015T@142–@153);
# a piada de cunho sexual sobre a Ayase (@0015T@189–@200); Kyousuke contemplando a Ayase de maid (@0016A@159, @179–@181);
# o gancho romântico do fim (@0016A@257–@278). Personagem menor de idade.
LOTE = "085_FAYA_0015T_0016A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica/sexual envolvendo Ayase (menor de idade)"
IDS = {"FAYA_0015T": (142, 146, 152, 153, 189, 195, 200),
       "FAYA_0016A": (159, 179, 180, 181, 257, 258, 260, 266, 268, 273, 274, 275, 276, 277, 278)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
