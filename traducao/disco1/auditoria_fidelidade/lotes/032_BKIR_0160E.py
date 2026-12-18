# Lote 032: BKIR_0160E lida inteira (final verdadeiro da rota Kirino). Partes neutras fiéis. @121 この……きょ →
# "esta... mú..." (corte de 曲 recriado).
# FORA DO ESCOPO, sem julgamento semântico: "fome de amor" (@66–@69), a "declaração" (@132–@134), a música para o
# "Onii-chan insubstituível" e o sorriso/piscadela (@144–@169), a reflexão final sobre a irmã "tão fofa" (@336–@338) —
# insinuação romântica entre irmãos (Kirino, menor de idade).
# CONFIRMADA (interface, não fidelidade ao JP): os avisos de O.R.E. citam o botão 『はじめから』 como "Initial start", mas o
# botão da tela de título foi traduzido para "Novo jogo" em 19/10 (GLOSSARIO §botões; envpsp já usa "Novo jogo"). Ocorre em
# BKIR_0160E @371, FAYA_0044A @382, LAKA_0000 @607, MGIM_0000 @936 (registradas já aqui para não se perderem).
LOTE = "032_BKIR_0160E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
IS = ("CONFIRMADA", "inconsistência de interface (rótulo de botão desatualizado)",
      "『はじめから』 = botão do título, traduzido como \"Novo jogo\" em 19/10 (GLOSSARIO; envpsp.tsv já diz \"Novo jogo\"). "
      "O aviso ainda diz \"Initial start\" (rótulo inglês antigo). Sugestão (só registro): trocar \"Initial start\" por "
      "\"Novo jogo\".")
DECISOES = {**{("BKIR_0160E", i): (FORA, "romance/intimidade (contexto)",
                                    "insinuação romântica entre irmãos (Kirino, menor de idade)")
               for i in (66, 67, 68, 69, 132, 133, 134, 144, 146, 148, 149, 150, 152, 157, 169, 336, 337, 338)},
            **{k: IS for k in (("BKIR_0160E", 371), ("FAYA_0044A", 382), ("LAKA_0000", 607), ("MGIM_0000", 936))}}
VERIFICADAS = [("BKIR_0160E", None)]
