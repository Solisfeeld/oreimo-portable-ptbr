# Lote 049: CKUR_0190E, 0195E, 0200E, 0210E lidas inteiras (finais da rota Kuroneko; fim do bloco CKUR). Partes neutras
# fiéis (venda na Comiket; o erro na data da gráfica; o castigo do cosplay). 0190E @20 痴話喧嘩 → "briga de namoradas"
# (idiomático, como nas outras ocorrências).
# FORA DO ESCOPO, sem julgamento semântico: a frase que Kyousuke "não ouviu" (0190E @53–@62); "por mais fofa que seja a
# roupa / se tá se sentindo sozinha" (0195E @75–@77); o final de casal com Kuroneko chamando Kirino de 義妹 (0210E) —
# Kuroneko, menor de idade.
LOTE = "049_CKUR_0190E_0210E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "romance Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0190E": (53, 54, 55, 56, 62), "CKUR_0195E": (75, 76, 77),
          "CKUR_0210E": (19, 20, 33, 39, 52, 58, 65, 73, 86, 87, 88, 89, 90, 91, 92, 93, 95, 96, 97, 98, 99, 101, 102, 103,
                         104, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0190E", "CKUR_0195E", "CKUR_0200E", "CKUR_0210E")]
